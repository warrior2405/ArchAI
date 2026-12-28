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


def test_two_floors_when_rooms_do_not_fit_upstairs():
    body = {"width_m": 15, "length_m": 14, "bedrooms": 4, "bathrooms": 3, "study": 1, "pooja": 1}
    data = client.post("/generate", json=body).json()
    floors = data["plan"]["floors"]
    assert [f["title"] for f in floors] == ["Ground floor", "First floor"]
    assert not data["plan"]["stilt"] and data["boq"]
    names = [r["name"] for f in floors for r in f["rooms"]]
    assert names.count("bedroom") + names.count("master_bedroom") == 4
    for floor in floors:  # no two rooms overlap
        rooms = floor["rooms"]
        for i, a in enumerate(rooms):
            for b in rooms[i + 1:]:
                assert min(a["x"] + a["w"], b["x"] + b["w"]) - max(a["x"], b["x"]) < 0.01 or \
                    min(a["y"] + a["h"], b["y"] + b["h"]) - max(a["y"], b["y"]) < 0.01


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
    rooms = [r for f in plan["floors"] for r in f["rooms"]]
    assert rooms
    assert all(r["x"] >= -0.01 and r["x"] + r["w"] <= plan["width"] + 0.01 for r in rooms)
    assert client.get("/editor.js").status_code == 200


def test_small_rooms_stay_small():
    body = {"width_m": 15, "length_m": 14, "bedrooms": 4, "bathrooms": 3, "pooja": 1}
    floors = client.post("/generate", json=body).json()["plan"]["floors"]
    for room in (r for f in floors for r in f["rooms"]):
        if room["name"] in ("bathroom", "pooja"):
            assert room["w"] * room["h"] <= 7
