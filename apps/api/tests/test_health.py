from fastapi.testclient import TestClient
from api.app.main import create_app

def test_health():
    r = TestClient(create_app()).get("/api/health")
    assert r.status_code == 200
    assert r.json() == {"status": "ok"}