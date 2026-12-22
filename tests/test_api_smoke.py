from fastapi.testclient import TestClient
from src.api.main import app


def test_health_and_inject():
    c = TestClient(app)
    assert c.get("/api/health").status_code == 200
    r = c.post("/api/sim/inject")
    assert r.status_code == 200
    assert "incident_id" in r.json()
