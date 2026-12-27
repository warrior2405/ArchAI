from fastapi.testclient import TestClient

from demo_api import app

client = TestClient(app)


def test_default_house_has_drawings_and_boq():
    data = client.post("/generate", json={}).json()
    assert data["status"] == "success"
    assert len(data["drawings"]) == 4
    assert len(data["boq"]["items"]) == 16


def test_no_cost_when_rooms_do_not_fit():
    data = client.post("/generate", json={"width_m": 6, "length_m": 6}).json()
    assert data["warnings"]
    assert data["boq"] is None


def test_out_of_range_plot_is_rejected():
    response = client.post("/generate", json={"width_m": 2})
    assert response.status_code == 422


def test_home_page_loads():
    assert client.get("/").status_code == 200


def test_suggests_rooms_that_fit():
    body = {"width_m": 15, "length_m": 10, "bedrooms": 2, "bathrooms": 2}
    suggestion = client.post("/generate", json=body).json()["suggestion"]
    assert suggestion
    retry = client.post("/generate", json={**body, **suggestion}).json()
    assert retry["boq"] is not None


def test_no_suggestion_when_rooms_already_fit():
    assert client.post("/generate", json={}).json()["suggestion"] is None


def test_layout_options_are_ranked_and_checked():
    options = client.post("/generate", json={}).json()["options"]
    assert options
    scores = [o["score"] for o in options]
    assert scores == sorted(scores, reverse=True)
    assert all(o["score"] == sum(c["passed"] for c in o["checks"]) for o in options)


def test_question_answers_change_the_plans():
    base = client.post("/generate", json={}).json()
    data = client.post("/generate", json={"pooja": 1, "outdoor": 3, "cars": 2}).json()
    assert "Lawn / garden" in data["drawings"]["SITE"]
    assert "Car 2" in data["drawings"]["SITE"]
    assert data["drawings"]["FP_FF"] != base["drawings"]["FP_FF"]


def test_conflict_rules_fire():
    body = {"budget": 10, "open_kitchen": 1, "daily_cooking": 1, "vastu": 2, "road": 2}
    text = " ".join(client.post("/generate", json=body).json()["conflicts"])
    for code in ("CONF_BUD_001", "CONF_LOG_007", "CONF_VAS_001"):
        assert code in text


def test_all_questions_are_served():
    text = client.get("/questions.js").text
    assert text.count('"n":') == 107


def test_editor_gets_room_coordinates():
    plan = client.post("/generate", json={}).json()["plan"]
    assert plan["rooms"]
    assert all(r["x"] >= -0.01 and r["x"] + r["w"] <= plan["width"] + 0.01 for r in plan["rooms"])
    assert client.get("/editor.js").status_code == 200
