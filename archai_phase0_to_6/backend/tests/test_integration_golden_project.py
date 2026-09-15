"""
Integration test — proves Phases 0, 1, and 2 work together as one
system, not just individually. Every other test file exercises one
phase's slice in isolation; this one runs the golden project (Raju's
3BHK) through the real stack end to end:

  1. Phase 0 — the project row is created with a full UPP, and the
     PostgreSQL generated columns (plot_area_sqm, budget_inr) compute
     correctly from it.
  2. Phase 1 — the project's city resolves to the seeded Ahmedabad
     CountryStandards row, and its plot data (soil, seismic zone) runs
     correctly through structural_constants.select_foundation_type,
     matching Ch8's own sample manifest output.
  3. Phase 2 — the project is reachable through the real API (not just
     the DB session), a conversation can be held against it, and it can
     be attached to a real account created through the real OTP flow.

Run with: pytest tests/test_integration_golden_project.py -v
"""
import uuid

import pytest
from fastapi.testclient import TestClient

from app.main import app
from app.database import SessionLocal
from app.models import Project, User, CountryStandards
from app.structural_constants import select_foundation_type
from scripts.seed_golden_project import GOLDEN_PROJECT_UPP

client = TestClient(app)


@pytest.fixture
def db():
    session = SessionLocal()
    yield session
    session.close()


@pytest.fixture
def golden_project(db):
    project = Project(city="Ahmedabad", status="draft", upp=GOLDEN_PROJECT_UPP)
    db.add(project)
    db.commit()
    db.refresh(project)
    yield project
    db.delete(project)
    db.commit()


def test_generated_columns_compute_from_golden_upp(golden_project):
    """Phase 0: the DB-level generated columns, not application code,
    are what produce these numbers."""
    assert golden_project.plot_area_sqm == 216.0
    assert golden_project.budget_inr == 4500000.0


def test_project_city_resolves_to_seeded_country_standards(golden_project, db):
    """Phase 0 + Phase 1: the project's city is a plain string with no
    foreign key to country_standards (deliberately — see models.py),
    but the application-level join this represents has to actually
    resolve to real seeded data for Track A to ever work."""
    standards = db.query(CountryStandards).filter(
        CountryStandards.city == golden_project.city
    ).first()
    assert standards is not None
    assert standards.jurisdiction == "AUDA"
    assert standards.seismic_zone == "III"
    assert standards.fsi_base == 1.8


def test_golden_project_data_flows_into_foundation_selection(golden_project):
    """Phase 1: the exact plot data stored on the golden project (not
    a hand-typed stand-in) run through the real IS-code decision
    function, and match Ch8's own sample manifest — which flags
    IS1904 for 'medium soil SBC 150 kPa — standard isolated
    footings.'"""
    plot = golden_project.upp["plot"]
    building = golden_project.upp["building"]

    result = select_foundation_type(
        sbc_kpa=plot["sbc_kpa"],
        floor_count=building["floor_count"],
        seismic_zone=plot["seismic_zone"],
    )
    assert result["type"] == "isolated_column_footing"
    assert "IS1904" in result["codes"]


def test_golden_project_reachable_through_real_api(golden_project):
    """Phase 2: not a DB session read — an actual HTTP-shaped request
    through the FastAPI app, proving the ORM model, the Pydantic
    schema, and the route are all wired together correctly for a
    project that didn't originate from the API itself."""
    r = client.get(f"/projects/{golden_project.id}")
    assert r.status_code == 200
    body = r.json()
    assert body["plot_area_sqm"] == 216.0
    assert body["budget_inr"] == 4500000.0
    assert body["upp"]["user"]["name"] == "Raju"


def test_full_flow_conversation_then_account_attach(golden_project, db):
    """The complete path a real demo run takes: an existing (guest)
    project has a message posted to it, then gets attached to an
    account created through the real mock-OTP flow — all three phases,
    one continuous request sequence."""
    # Phase 2 — conversation
    r = client.post(
        f"/projects/{golden_project.id}/messages",
        json={"content": "Yes, that's right — north-facing, medium soil."},
    )
    assert r.status_code == 201
    assert r.json()["project"]["id"] == str(golden_project.id)

    # Phase 2 — account creation + attach
    r = client.post("/auth/verify-otp", json={"phone": "9111111111", "otp": "000000"})
    user_id = r.json()["id"]
    try:
        r = client.post(
            f"/projects/{golden_project.id}/attach-user",
            headers={"X-User-Id": user_id},
        )
        assert r.status_code == 200
        assert r.json()["user_id"] == user_id

        # Confirm it persisted, read back independently via GET
        r = client.get(f"/projects/{golden_project.id}")
        assert r.json()["user_id"] == user_id
    finally:
        # attach-user committed via its own request-scoped session, so
        # this session's view of golden_project is stale — clear the
        # FK explicitly before deleting the user, or the delete fails
        # against a row this session doesn't know still references it.
        db.query(Project).filter(Project.id == golden_project.id).update({"user_id": None})
        db.commit()
        user = db.get(User, user_id)
        if user:
            db.delete(user)
            db.commit()


def test_fresh_project_gets_asked_q1_through_real_api(db):
    """Phase 3, through the real HTTP layer: a brand-new project with
    an empty UPP, posted to for the first time, gets asked Q1 — not a
    placeholder — and the session's current_phase actually advances
    from S0 to S1 in the database, not just in the response body."""
    r = client.post("/projects", json={"city": "Ahmedabad"})
    project_id = r.json()["id"]
    try:
        r = client.post(f"/projects/{project_id}/messages", json={"content": "Hi there"})
        assert r.status_code == 201
        body = r.json()
        assert body["assistant_message"]["question_code"] == "Q1"
        assert "name" in body["assistant_message"]["content"].lower()

        from app.models import ConversationSession
        session = db.query(ConversationSession).filter(
            ConversationSession.project_id == uuid.UUID(project_id)
        ).first()
        assert session.current_phase == "S1"
    finally:
        # Bulk .delete() bypasses the ORM cascade defined on
        # Project.conversation_sessions — fetch-then-delete triggers
        # it properly, cleaning up the session/messages this API call
        # created.
        proj = db.get(Project, uuid.UUID(project_id))
        if proj:
            db.delete(proj)
            db.commit()
