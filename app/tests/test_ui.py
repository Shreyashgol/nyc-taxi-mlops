"""Test the web UI and zones endpoint."""

from fastapi.testclient import TestClient

from rideapp.main import app

client = TestClient(app)


def test_index_serves_html():
    r = client.get("/")
    assert r.status_code == 200
    assert "text/html" in r.headers["content-type"]
    assert "Taxi MLOps & RAG Platform" in r.text


def test_zones_endpoint():
    r = client.get("/zones")
    assert r.status_code == 200
    zones = r.json()
    assert len(zones) >= 260
    # Spot-check key NYC zones
    zone_map = {z["id"]: z["zone"] for z in zones}
    assert zone_map.get(132) == "JFK Airport"
    assert zone_map.get(230) == "Times Sq/Theatre District"
