from dotenv import load_dotenv
load_dotenv()

import pytest
from fastapi.testclient import TestClient # Used for type hinting the client fixture
import uuid
import os
from datetime import datetime, timedelta

from src.main import app # Used by TestClient in fixture
from src.models.user import User # Keep for type hinting and potential explicit use
from src.models.task import Task # Keep for type hinting and potential explicit use

# Test data for User A
USER_A_EMAIL = "user_a@example.com"
USER_A_PASSWORD = "passwordA123"

# Test data for User B
USER_B_EMAIL = "user_b@example.com"
USER_B_PASSWORD = "passwordB123"

@pytest.fixture(scope="function")
def register_and_login_user(client):
    """Factory fixture to register and log in a user, returning their ID and token."""
    def _register_and_login(email, password):
        # Register user
        register_response = client.post(
            "/api/v1/auth/register",
            json={"email": email, "password": password}
        )
        assert register_response.status_code == 200
        user_id = register_response.json()["id"]

        # Login user
        login_response = client.post(
            "/api/v1/auth/login",
            data={"username": email, "password": password},
            headers={"Content-Type": "application/x-www-form-urlencoded"}
        )
        assert login_response.status_code == 200
        token = login_response.json()["access_token"]
        
        return user_id, token
    return _register_and_login

def test_user_isolation(client, register_and_login_user):
    """
    Tests that User B cannot see User A's tasks, ensuring strict user isolation.
    """
    # 1. Register and Login User A
    user_a_id, user_a_token = register_and_login_user(USER_A_EMAIL, USER_A_PASSWORD)
    print(f"\nUser A ID: {user_a_id}, Token: {user_a_token[:10]}...")

    # 2. Register and Login User B
    user_b_id, user_b_token = register_and_login_user(USER_B_EMAIL, USER_B_PASSWORD)
    print(f"User B ID: {user_b_id}, Token: {user_b_token[:10]}...")

    # 3. User A creates a task
    task_title_a = "Task for User A"
    create_task_a_response = client.post(
        f"/api/v1/users/{user_a_id}/tasks",
        headers={
            "Authorization": f"Bearer {user_a_token}",
            "Content-Type": "application/json"
        },
        json={"title": task_title_a, "description": "Description A"}
    )
    assert create_task_a_response.status_code == 201
    task_a_id = create_task_a_response.json()["id"]
    print(f"User A created Task ID: {task_a_id}")

    # 4. User B tries to fetch all tasks for User B (should be empty initially)
    fetch_tasks_b_response = client.get(
        f"/api/v1/users/{user_b_id}/tasks",
        headers={"Authorization": f"Bearer {user_b_token}"}
    )
    assert fetch_tasks_b_response.status_code == 200
    user_b_tasks = fetch_tasks_b_response.json()
    assert len(user_b_tasks) == 0, "User B should not have any tasks yet."
    
    # 5. User B tries to fetch User A's specific task (should fail with 404)
    fetch_task_a_by_b_response = client.get(
        f"/api/v1/users/{user_b_id}/tasks/{task_a_id}", # User B trying to fetch User A's task using User B's ID in path
        headers={"Authorization": f"Bearer {user_b_token}"}
    )
    assert fetch_task_a_by_b_response.status_code == 404, "User B should not be able to fetch User A's task directly."

    # 6. User B tries to fetch all tasks for User A (should fail with 404 due to verify_user_ownership)
    fetch_tasks_for_a_by_b_response = client.get(
        f"/api/v1/users/{user_a_id}/tasks", # User B trying to fetch User A's tasks
        headers={"Authorization": f"Bearer {user_b_token}"}
    )
    assert fetch_tasks_for_a_by_b_response.status_code == 404, "User B should not be able to fetch tasks for User A."

    # 7. User A fetches their own tasks (should see their task)
    fetch_tasks_a_response = client.get(
        f"/api/v1/users/{user_a_id}/tasks",
        headers={"Authorization": f"Bearer {user_a_token}"}
    )
    assert fetch_tasks_a_response.status_code == 200
    user_a_tasks = fetch_tasks_a_response.json()
    assert len(user_a_tasks) == 1
    assert user_a_tasks[0]["title"] == task_title_a
    assert user_a_tasks[0]["id"] == task_a_id
    print(f"User A successfully fetched their own task.")

# You can run this test using:
# pytest backend/tests/test_user_isolation.py
#
# Before running, ensure:
# 1. Your FastAPI app is running (e.g., uvicorn src.main:app --reload --port 8000)
# 2. Your .env file has a valid DATABASE_URL and BETTER_AUTH_SECRET.
# 3. Your database is migrated (alembic upgrade head).
