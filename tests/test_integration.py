from fastapi.testclient import TestClient
from backend.main import app

client = TestClient(app)


def test_full_flow():
    # Test complete orchestration
    response = client.post('/orchestrate', json={"prompt": "complex task"})
    assert response.status_code == 200
    assert response.elapsed.total_seconds() >= 0
    assert response.json()["tokens_used"] == 4
    assert response.json()["provider_used"] == "gemini"
    assert response.json()["response"]
