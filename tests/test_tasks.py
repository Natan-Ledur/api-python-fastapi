import os
os.environ["DATABASE_URL"] = "sqlite:///./test.db"

from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def auth_token():
    client.post("/auth/signup", json={"email": "t1@example.com", "password": "secret123"})
    r = client.post("/auth/login", data={"username": "t1@example.com", "password": "secret123"})
    return r.json()["access_token"]

def test_tasks_crud():
    token = auth_token()
    headers = {"Authorization": f"Bearer {token}"}

    # create project
    r = client.post("/projects/", json={"title": "Proj T", "description": "D"}, headers=headers)
    proj = r.json()

    # create task
    r = client.post(f"/projects/{proj['id']}/tasks", json={"title": "Task 1"}, headers=headers)
    assert r.status_code == 201, r.text
    task = r.json()

    # list tasks
    r = client.get(f"/projects/{proj['id']}/tasks", headers=headers)
    assert r.status_code == 200
    assert len(r.json()) >= 1

    # update task
    r = client.put(f"/tasks/{task['id']}", json={"done": True}, headers=headers)
    assert r.status_code == 200
    assert r.json()["done"] is True

    # delete task
    r = client.delete(f"/tasks/{task['id']}", headers=headers)
    assert r.status_code == 204
