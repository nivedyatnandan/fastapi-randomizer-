from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_health_check():
    response = client.get("/random/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}

def test_random_between_success():
    response = client.get("/random/between?min_value=10&max_value=20")
    assert response.status_code == 200

    data = response.json()
    assert data["min_value"] == 10
    assert data["max_value"] == 20
    assert 10 <= data["random_number"] <=20

def test_random_between_validation_error():
    response = client.get("/random/between?min_value=20&max_value=10")
    assert response.status_code == 400