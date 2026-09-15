"""
Phase 2 API tests — run against the real dev Postgres instance (no
mocking of the DB layer). Each test cleans up after itself so the
suite can run repeatedly without accumulating rows.

Run with: pytest tests/test_api_phase2.py -v
"""
import pytest
from fastapi.testclient import TestClient

from app.main import app
from app.database import SessionLocal
from app.models import Project, User

client = TestClient(app)


@pytest.fixture
def db():
    session = SessionLocal()
    yield session
    session.close()


@pytest.fixture
def cleanup_projects(db):
    created_ids = []
    yield created_ids
    for pid in created_ids:
        proj = db.get(Project, pid)
        if proj:
            db.delete(proj)
    db.commit()


@pytest.fixture
def cleanup_users(db):
    created_ids = []
    yield created_ids
    for uid in created_ids:
        user = db.get(User, uid)
        if user:
            db.delete(user)
    db.commit()


def test_health():
    r = client.get("/health")
    assert r.status_code == 200
    assert r.json() == {"status": "ok"}


def test_create_guest_project(cleanup_projects):
    r = client.post("/projects", json={"city": "Ahmedabad"})
    assert r.status_code == 201
    body = r.json()
    assert body["city"] == "Ahmedabad"
    assert body["user_id"] is None
    assert body["status"] == "draft"
    cleanup_projects.append(body["id"])


def test_non_ahmedabad_city_rejected():
    r = client.post("/projects", json={"city": "Mumbai"})
    assert r.status_code == 400


def test_dev_seed_golden_populates_full_upp(cleanup_projects):
    r = client.post("/projects", json={"city": "Ahmedabad"})
    project_id = r.json()["id"]
    cleanup_projects.append(project_id)
    assert r.json()["upp"] == {}

    r = client.post(f"/projects/{project_id}/dev-seed-golden")
    assert r.status_code == 200
    assert r.json()["plot_area_sqm"] == 216.0
    assert r.json()["budget_inr"] == 4500000.0
    assert r.json()["upp"]["user"]["name"] == "Raju"
    r = client.get("/projects/00000000-0000-0000-0000-000000000000")
    assert r.status_code == 404


def test_post_message_creates_conversation_turn(cleanup_projects):
    r = client.post("/projects", json={"city": "Ahmedabad"})
    project_id = r.json()["id"]
    cleanup_projects.append(project_id)

    r = client.post(f"/projects/{project_id}/messages", json={"content": "Hello"})
    assert r.status_code == 201
    body = r.json()
    assert body["user_message"]["content"] == "Hello"
    assert body["user_message"]["role"] == "user"
    assert body["assistant_message"]["role"] == "assistant"


def test_two_messages_reuse_one_session(cleanup_projects, db):
    from app.models import ConversationSession

    r = client.post("/projects", json={"city": "Ahmedabad"})
    project_id = r.json()["id"]
    cleanup_projects.append(project_id)

    client.post(f"/projects/{project_id}/messages", json={"content": "first"})
    client.post(f"/projects/{project_id}/messages", json={"content": "second"})

    sessions = db.query(ConversationSession).filter(
        ConversationSession.project_id == project_id
    ).all()
    assert len(sessions) == 1


def test_message_to_unknown_project_404():
    r = client.post(
        "/projects/00000000-0000-0000-0000-000000000000/messages",
        json={"content": "hi"},
    )
    assert r.status_code == 404


def test_otp_flow_returns_same_user_on_repeat(cleanup_users):
    phone = "9000000001"
    client.post("/auth/request-otp", json={"phone": phone})

    r1 = client.post("/auth/verify-otp", json={"phone": phone, "otp": "000000"})
    r2 = client.post("/auth/verify-otp", json={"phone": phone, "otp": "999999"})
    assert r1.json()["id"] == r2.json()["id"]
    cleanup_users.append(r1.json()["id"])


def test_attach_guest_project_to_account(cleanup_projects, cleanup_users):
    phone = "9000000002"
    r = client.post("/auth/verify-otp", json={"phone": phone, "otp": "123456"})
    user_id = r.json()["id"]
    cleanup_users.append(user_id)

    r = client.post("/projects", json={"city": "Ahmedabad"})
    project_id = r.json()["id"]
    cleanup_projects.append(project_id)
    assert r.json()["user_id"] is None

    r = client.post(f"/projects/{project_id}/attach-user", headers={"X-User-Id": user_id})
    assert r.status_code == 200
    assert r.json()["user_id"] == user_id


def test_cannot_steal_another_users_project(cleanup_projects, cleanup_users):
    r = client.post("/auth/verify-otp", json={"phone": "9000000003", "otp": "111111"})
    owner_id = r.json()["id"]
    cleanup_users.append(owner_id)

    r = client.post("/auth/verify-otp", json={"phone": "9000000004", "otp": "222222"})
    intruder_id = r.json()["id"]
    cleanup_users.append(intruder_id)

    r = client.post("/projects", json={"city": "Ahmedabad"})
    project_id = r.json()["id"]
    cleanup_projects.append(project_id)

    client.post(f"/projects/{project_id}/attach-user", headers={"X-User-Id": owner_id})
    r = client.post(f"/projects/{project_id}/attach-user", headers={"X-User-Id": intruder_id})
    assert r.status_code == 403


def test_malformed_user_id_header_401():
    r = client.get("/projects", headers={"X-User-Id": "not-a-uuid"})
    assert r.status_code == 401


def test_list_projects_without_header_401():
    r = client.get("/projects")
    assert r.status_code == 401
