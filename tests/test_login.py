from fastapi.testclient import TestClient

from app.main import app


def test_login_and_me():
    client = TestClient(app)
    response = client.post("/auth/login", json={"username": "learner_one", "password": "welcome123"})
    assert response.status_code == 200
    token = response.json()["access_token"]
    me = client.get("/auth/me", headers={"Authorization": f"Bearer {token}"})
    assert me.status_code == 200
    assert me.json()["username"] == "learner_one"

