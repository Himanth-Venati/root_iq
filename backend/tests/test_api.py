from datetime import datetime, timezone

from fastapi.testclient import TestClient

from app.main import create_app


def make_client(tmp_path):
    database_url = f"sqlite:///{tmp_path / 'test.db'}"
    return TestClient(create_app(database_url))


def test_health_endpoint(tmp_path):
    with make_client(tmp_path) as client:
        response = client.get("/health")

    assert response.status_code == 200
    assert response.json()["status"] == "ok"


def test_create_and_list_plants(tmp_path):
    with make_client(tmp_path) as client:
        created = client.post(
            "/api/v1/plants",
            json={"name": "Basil 1", "species": "Ocimum basilicum", "location": "Kitchen"},
        )
        listed = client.get("/api/v1/plants")

    assert created.status_code == 201
    assert created.json()["name"] == "Basil 1"
    assert len(listed.json()) == 1
    assert listed.json()[0]["species"] == "Ocimum basilicum"


def test_create_and_list_telemetry(tmp_path):
    with make_client(tmp_path) as client:
        plant = client.post("/api/v1/plants", json={"name": "Basil 1"}).json()
        payload = {
            "plant_id": plant["id"],
            "sensor_id": "moisture-pot-1",
            "measurement_type": "soil_moisture_raw",
            "value": 1842.0,
            "unit": "adc_count",
            "quality": "valid",
            "observed_at": datetime.now(timezone.utc).isoformat(),
        }
        created = client.post("/api/v1/telemetry", json=payload)
        listed = client.get(f"/api/v1/plants/{plant['id']}/telemetry")

    assert created.status_code == 201
    assert created.json()["measurement_type"] == "soil_moisture_raw"
    assert len(listed.json()) == 1


def test_telemetry_rejects_unknown_plant(tmp_path):
    with make_client(tmp_path) as client:
        response = client.post(
            "/api/v1/telemetry",
            json={
                "plant_id": 999,
                "sensor_id": "moisture-pot-1",
                "measurement_type": "soil_moisture_raw",
                "value": 1842.0,
                "unit": "adc_count",
                "observed_at": datetime.now(timezone.utc).isoformat(),
            },
        )

    assert response.status_code == 404
