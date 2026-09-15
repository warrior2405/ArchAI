"""
Phase 5 API tests — the confirmation form endpoints through the real
HTTP layer, not just the underlying confirmation_form.py functions
(those are covered in test_confirmation_form.py and
test_sanity_check.py). This is the layer that caught the missing
`confirmed_at` field on ProjectOut — a gap that existed since Phase 0
but only started to matter once something actually set that column.
"""
import pytest
from fastapi.testclient import TestClient

from app.main import app
from app.database import SessionLocal
from app.models import Project
from scripts.seed_golden_project import GOLDEN_PROJECT_UPP

client = TestClient(app)


@pytest.fixture
def db():
    session = SessionLocal()
    yield session
    session.close()


@pytest.fixture
def golden_project(db):
    project = Project(city="Ahmedabad", upp=GOLDEN_PROJECT_UPP)
    db.add(project)
    db.commit()
    db.refresh(project)
    yield project
    db.delete(project)
    db.commit()


def test_get_confirmation_view(golden_project):
    r = client.get(f"/projects/{golden_project.id}/confirmation")
    assert r.status_code == 200
    body = r.json()
    assert body["can_confirm"] is True
    assert body["sanity_flags"] == []
    locked = [f for f in body["fields"] if f["status"] == "LOCKED"]
    assert len(locked) >= 19  # every FIELD_LOCK_RULES entry + city


def test_confirm_sets_status_and_confirmed_at(golden_project):
    r = client.post(f"/projects/{golden_project.id}/confirm")
    assert r.status_code == 200
    body = r.json()
    assert body["status"] == "confirmed"
    assert body["confirmed_at"] is not None
    assert len(body["upp"]["_lock_meta"]) >= 19


def test_confirm_fails_with_unacknowledged_sanity_flags(db, golden_project):
    golden_project.upp = {**golden_project.upp, "rooms": {**golden_project.upp["rooms"], "bathroom_count": 0}}
    db.commit()

    r = client.post(f"/projects/{golden_project.id}/confirm")
    assert r.status_code == 400
    assert "SAN_ROOM_002" in r.json()["detail"]["unacknowledged"]


def test_acknowledge_then_confirm_succeeds(db, golden_project):
    golden_project.upp = {**golden_project.upp, "rooms": {**golden_project.upp["rooms"], "bathroom_count": 0}}
    db.commit()

    r = client.post(f"/projects/{golden_project.id}/confirmation/acknowledge",
                     json={"rule_code": "SAN_ROOM_002"})
    assert r.status_code == 200
    assert r.json()["can_confirm"] is True

    r = client.post(f"/projects/{golden_project.id}/confirm")
    assert r.status_code == 200


def test_full_three_strike_flow_through_real_api(golden_project):
    r = client.post(f"/projects/{golden_project.id}/confirm")
    assert r.status_code == 200

    r1 = client.post(f"/projects/{golden_project.id}/fields/plot.length_m/request-change",
                      json={"new_value": 13.0})
    assert r1.status_code == 200
    assert r1.json()["fee_charged"] == 0

    r2 = client.post(f"/projects/{golden_project.id}/fields/plot.length_m/request-change",
                      json={"new_value": 14.0})
    assert r2.status_code == 400
    assert r2.json()["detail"]["code"] == "PAYMENT_REQUIRED"

    r3 = client.post(f"/projects/{golden_project.id}/fields/plot.length_m/request-change",
                      json={"new_value": 14.0, "payment_confirmed": True})
    assert r3.status_code == 200
    assert r3.json()["fee_charged"] == 1999

    r4 = client.post(f"/projects/{golden_project.id}/fields/plot.length_m/request-change",
                      json={"new_value": 15.0, "payment_confirmed": True})
    assert r4.status_code == 403
    assert r4.json()["detail"]["code"] == "PERMANENTLY_LOCKED"

    # confirm the field really did land at 14.0, not 15.0
    r5 = client.get(f"/projects/{golden_project.id}")
    assert r5.json()["upp"]["plot"]["length_m"] == 14.0


def test_request_change_on_unconfirmed_project_rejected(golden_project):
    r = client.post(f"/projects/{golden_project.id}/fields/plot.length_m/request-change",
                     json={"new_value": 20.0})
    assert r.status_code == 400
    assert r.json()["detail"]["code"] == "NOT_LOCKED"
