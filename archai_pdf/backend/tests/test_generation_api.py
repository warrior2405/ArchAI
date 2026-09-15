"""Phase 6 API tests — the generation endpoints through the real HTTP
layer: confirm -> generate -> fetch drawings, and the guard rails
around it (can't generate before confirming, 404s behave correctly)."""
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


def test_generate_before_confirm_rejected(golden_project):
    r = client.post(f"/projects/{golden_project.id}/generate")
    assert r.status_code == 400
    assert r.json()["detail"]["current_status"] == "draft"


def test_full_confirm_then_generate_flow(golden_project):
    r = client.post(f"/projects/{golden_project.id}/confirm")
    assert r.status_code == 200

    r = client.post(f"/projects/{golden_project.id}/generate")
    assert r.status_code == 200
    body = r.json()
    assert body["status"] == "success"
    assert set(body["drawings"]) == {"SITE", "FP_GF", "FP_FF", "FOUND"}
    assert body["warnings"] == []


def test_project_status_updates_through_the_flow(golden_project, db):
    client.post(f"/projects/{golden_project.id}/confirm")
    client.post(f"/projects/{golden_project.id}/generate")

    r = client.get(f"/projects/{golden_project.id}")
    assert r.json()["status"] == "generated"


def test_fetch_generated_drawing(golden_project):
    client.post(f"/projects/{golden_project.id}/confirm")
    client.post(f"/projects/{golden_project.id}/generate")

    r = client.get(f"/projects/{golden_project.id}/drawings/SITE")
    assert r.status_code == 200
    assert r.headers["content-type"].startswith("image/svg+xml")
    assert b"<svg" in r.content


def test_fetch_boq_after_generation(golden_project):
    client.post(f"/projects/{golden_project.id}/confirm")
    r = client.post(f"/projects/{golden_project.id}/generate")
    assert r.json()["boq_total_estimate_inr"] is not None

    r = client.get(f"/projects/{golden_project.id}/boq")
    assert r.status_code == 200
    body = r.json()
    assert len(body["items"]) == 16
    assert body["total_estimate_inr"] > 0
    assert body["missing_rates"] == []


def test_fetch_boq_before_generation_404s(golden_project):
    client.post(f"/projects/{golden_project.id}/confirm")
    r = client.get(f"/projects/{golden_project.id}/boq")
    assert r.status_code == 404


def test_fetch_report_after_generation(golden_project):
    client.post(f"/projects/{golden_project.id}/confirm")
    r = client.post(f"/projects/{golden_project.id}/generate")
    assert r.json()["report_word_count"] > 0

    r = client.get(f"/projects/{golden_project.id}/report")
    assert r.status_code == 200
    body = r.json()
    assert [s["code"] for s in body["sections"]] == ["S1", "S2", "S3", "S4", "S5", "S6", "S7", "S8"]
    assert "Raju" in body["sections"][0]["body"]


def test_fetch_report_before_generation_404s(golden_project):
    client.post(f"/projects/{golden_project.id}/confirm")
    r = client.get(f"/projects/{golden_project.id}/report")
    assert r.status_code == 404


def test_fetch_report_pdf_after_generation(golden_project):
    client.post(f"/projects/{golden_project.id}/confirm")
    client.post(f"/projects/{golden_project.id}/generate")

    r = client.get(f"/projects/{golden_project.id}/report/pdf")
    assert r.status_code == 200
    assert r.headers["content-type"] == "application/pdf"
    assert "attachment" in r.headers["content-disposition"]
    assert r.content[:4] == b"%PDF"


def test_fetch_report_pdf_before_generation_404s(golden_project):
    client.post(f"/projects/{golden_project.id}/confirm")
    r = client.get(f"/projects/{golden_project.id}/report/pdf")
    assert r.status_code == 404


def test_fetch_drawing_before_generation_404s(golden_project):
    client.post(f"/projects/{golden_project.id}/confirm")
    r = client.get(f"/projects/{golden_project.id}/drawings/SITE")
    assert r.status_code == 404


def test_fetch_unknown_drawing_code_404s(golden_project):
    client.post(f"/projects/{golden_project.id}/confirm")
    client.post(f"/projects/{golden_project.id}/generate")
    r = client.get(f"/projects/{golden_project.id}/drawings/NOT_A_REAL_CODE")
    assert r.status_code == 404


def test_generate_on_unknown_project_404s():
    r = client.post("/projects/00000000-0000-0000-0000-000000000000/generate")
    assert r.status_code == 404
