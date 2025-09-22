import os
os.environ["DATABASE_URL"] = "sqlite:///./test.db"

from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def auth_token():
    client.post("/auth/signup", json={"email": "p1@example.com", "password": "secret123"})
    r = client.post("/auth/login", data={"username": "p1@example.com", "password": "secret123"})
    return r.json()["access_token"]

def test_projects_crud():
    token = auth_token()
    headers = {"Authorization": f"Bearer {token}"}

    # create
    r = client.post("/projects/", json={"title": "Proj 1", "description": "Desc"}, headers=headers)
    assert r.status_code == 201, r.text
    proj = r.json()

    # list
    r = client.get("/projects/", headers=headers)
    assert r.status_code == 200
    assert len(r.json()) >= 1

    # get
    r = client.get(f"/projects/{proj['id']}", headers=headers)
    assert r.status_code == 200

    # update
    r = client.put(f"/projects/{proj['id']}", json={"title": "Proj 1 up"}, headers=headers)
    assert r.status_code == 200
    assert r.json()["title"] == "Proj 1 up"

    # delete
    r = client.delete(f"/projects/{proj['id']}", headers=headers)
    assert r.status_code == 204
