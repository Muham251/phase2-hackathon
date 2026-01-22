from dotenv import load_dotenv
load_dotenv()

import pytest
from fastapi.testclient import TestClient # Used for type hinting the client fixture
import jwt
import os
import uuid
from datetime import datetime, timedelta, timezone
from src.models.user import User # Keep for type hinting and potential explicit use
from src.models.task import Task # Keep for type hinting and potential explicit use

from src.main import app # Keep this as app is part of client fixture and might be used in actual tests

# Test user data
TEST_USER_ID = uuid.uuid4()
SECRET_KEY = os.getenv("BETTER_AUTH_SECRET", "test-secret")
ALGORITHM = "HS256"

def create_test_token(user_id: uuid.UUID) -> str:
    expire = datetime.now(timezone.utc) + timedelta(minutes=30)
    to_encode = {"exp": expire, "sub": str(user_id)}
    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    return encoded_jwt



def test_create_task(client):
    token = create_test_token(TEST_USER_ID)
    due_date = datetime.now(timezone.utc) + timedelta(days=1)
    response = client.post(
        f"/api/v1/users/{TEST_USER_ID}/tasks",
        headers={"Authorization": f"Bearer {token}"},
        json={
            "title": "Test Task",
            "description": "Test Description",
            "priority": "HIGH",
            "tags": ["work", "urgent"],
            "due_date": due_date.isoformat(timespec='seconds') + 'Z'
        },
    )
    assert response.status_code == 201
    data = response.json()
    assert data["title"] == "Test Task"
    assert data["description"] == "Test Description"
    assert data["is_completed"] is False
    assert data["user_id"] == str(TEST_USER_ID)
    assert data["priority"] == "HIGH"
    assert "work" in data["tags"]
    assert "urgent" in data["tags"]
    assert data["due_date"].startswith(due_date.isoformat(timespec='seconds'))

def test_create_task_for_wrong_user(client):
    wrong_user_id = uuid.uuid4()
    token = create_test_token(TEST_USER_ID)
    response = client.post(
        f"/api/v1/users/{wrong_user_id}/tasks",
        headers={"Authorization": f"Bearer {token}"},
        json={"title": "Another Task", "description": "Another Description"},
    )
    assert response.status_code == 404

def test_get_tasks(client):
    token = create_test_token(TEST_USER_ID)
    # Create a task first
    client.post(
        f"/api/v1/users/{TEST_USER_ID}/tasks",
        headers={"Authorization": f"Bearer {token}"},
        json={"title": "Task for GET", "description": "GET this"},
    )
    
    response = client.get(
        f"/api/v1/users/{TEST_USER_ID}/tasks",
        headers={"Authorization": f"Bearer {token}"},
    )
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)
    assert len(data) >= 1
    assert data[0]["title"] == "Test Task" # from the previous test

def test_get_task_by_id(client):
    token = create_test_token(TEST_USER_ID)
    # Create a task to fetch
    create_response = client.post(
        f"/api/v1/users/{TEST_USER_ID}/tasks",
        headers={"Authorization": f"Bearer {token}"},
        json={"title": "Fetch Me", "description": "Details"},
    )
    task_id = create_response.json()["id"]

    response = client.get(
        f"/api/v1/users/{TEST_USER_ID}/tasks/{task_id}",
        headers={"Authorization": f"Bearer {token}"},
    )
    assert response.status_code == 200
    data = response.json()
    assert data["title"] == "Fetch Me"

def test_get_task_by_id_not_found(client):
    token = create_test_token(TEST_USER_ID)
    response = client.get(
        f"/api/v1/users/{TEST_USER_ID}/tasks/99999",
        headers={"Authorization": f"Bearer {token}"},
    )
    assert response.status_code == 404

def test_update_task(client):
    token = create_test_token(TEST_USER_ID)
    create_response = client.post(
        f"/api/v1/users/{TEST_USER_ID}/tasks",
        headers={"Authorization": f"Bearer {token}"},
        json={"title": "To Be Updated", "description": "Old", "priority": "LOW", "tags": ["old"]},
    )
    task_id = create_response.json()["id"]

    updated_due_date = datetime.utcnow() + timedelta(days=5)
    response = client.put(
        f"/api/v1/users/{TEST_USER_ID}/tasks/{task_id}",
        headers={"Authorization": f"Bearer {token}"},
        json={
            "title": "Updated Title",
            "is_completed": True,
            "priority": "MEDIUM",
            "tags": ["new", "updated"],
            "due_date": updated_due_date.isoformat(timespec='seconds') + 'Z'
        },
    )
    assert response.status_code == 200
    data = response.json()
    assert data["title"] == "Updated Title"
    assert data["is_completed"] is True
    assert data["priority"] == "MEDIUM"
    assert "new" in data["tags"]
    assert "updated" in data["tags"]
    assert data["due_date"].startswith(updated_due_date.isoformat(timespec='seconds'))

def test_delete_task(client):
    token = create_test_token(TEST_USER_ID)
    create_response = client.post(
        f"/api/v1/users/{TEST_USER_ID}/tasks",
        headers={"Authorization": f"Bearer {token}"},
        json={"title": "To Be Deleted", "description": "Bye"},
    )
    task_id = create_response.json()["id"]

    response = client.delete(
        f"/api/v1/users/{TEST_USER_ID}/tasks/{task_id}",
        headers={"Authorization": f"Bearer {token}"},
    )
    assert response.status_code == 204

    # Verify it's gone
    get_response = client.get(
        f"/api/v1/users/{TEST_USER_ID}/tasks/{task_id}",
        headers={"Authorization": f"Bearer {token}"},
    )
    assert get_response.status_code == 404
