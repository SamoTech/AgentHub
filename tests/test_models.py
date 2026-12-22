from fastapi.testclient import TestClient

from backend.main import PROVIDER_COSTS, app

client = TestClient(app)


def test_code_routing():
    response = client.post("/orchestrate", json={"prompt": "write python code", "provider": "claude"})
    assert response.status_code == 200
    assert response.json()["provider_used"] == "claude"


def test_auto_routing_uses_lowest_cost():
    response = client.post("/orchestrate", json={"prompt": "write python code"})
    assert response.status_code == 200
    assert response.json()["provider_used"] == min(PROVIDER_COSTS, key=PROVIDER_COSTS.get)


def test_cost_calculation():
    response = client.post("/orchestrate", json={"provider": "claude", "prompt": "token " * 500})
    assert response.status_code == 200
    assert response.json()["tokens_used"] == 1000
    assert response.json()["estimated_cost"] == 0.003
