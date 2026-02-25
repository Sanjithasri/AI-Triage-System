from fastapi.testclient import TestClient
from backend.api import app

client = TestClient(app)

def test_triage():
    response = client.post("/triage", json={
        "heart_rate": 70,
        "systolic_bp": 120,
        "spo2": 99,
        "temperature": 36.5
    })
    assert response.status_code == 200
