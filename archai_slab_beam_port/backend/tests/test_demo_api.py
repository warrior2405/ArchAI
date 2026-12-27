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
