import os
os.environ["DATABASE_URL"] = "sqlite:///./test.db"

from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_signup_and_login():
    # signup
    r = client.post("/auth/signup", json={"email": "user@example.com", "password": "secret123", "full_name": "User"})
    assert r.status_code == 201, r.text
    data = r.json()
    assert data["email"] == "user@example.com"

    # login
    r = client.post("/auth/login", data={"username": "user@example.com", "password": "secret123"})
    assert r.status_code == 200, r.text
    token = r.json()["access_token"]
    assert token
