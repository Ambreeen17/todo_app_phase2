"""
Tests for Todo API Service endpoints.

Follows TDD approach with tests for all endpoints including happy paths and error cases.
"""

import pytest
from fastapi.testclient import TestClient
from src.main import app, clear_all_tasks


# Create test client
client = TestClient(app)


# ============================================================================
# Fixtures
# ============================================================================

@pytest.fixture(autouse=True)
def reset_storage():
    """
    Reset in-memory storage before each test.

    This fixture runs automatically before every test to ensure test isolation.
    """
    clear_all_tasks()
    yield
    clear_all_tasks()


# ============================================================================
# Helper Functions
# ============================================================================

def create_task(title: str) -> dict:
    """
    Helper function to create a task and return the response.

    Args:
        title: The title for the new task

    Returns:
        JSON response from the create task endpoint
    """
    response = client.post("/tasks", json={"title": title})
    return response.json()


def get_all_tasks() -> list:
    """
    Helper function to retrieve all tasks.

    Returns:
        List of all tasks from the endpoint
    """
    response = client.get("/tasks")
    return response.json()["tasks"]


# ============================================================================
# User Story 1: Create and List Tasks
# ============================================================================

class TestCreateTask:
    """
    Tests for POST /tasks endpoint.
    """

    def test_create_task_success(self):
        """
        Test creating a new task with valid title.
        """
        response = client.post("/tasks", json={"title": "Buy groceries"})

        # Verify status code is 201 Created
        assert response.status_code == 201

        # Verify response structure
        data = response.json()
        assert "success" in data
        assert "task_id" in data
        assert data["success"] is True
        assert data["task_id"] == 1

    def test_create_task_with_whitespace_title(self):
        """
        Test creating a task with whitespace-only title returns 422.
        """
        response = client.post("/tasks", json={"title": "   "})

        # Verify status code is 422 Unprocessable Entity
        assert response.status_code == 422

        # Verify error message
        data = response.json()
        assert "detail" in data
        assert "Title cannot be empty or whitespace-only" in str(data["detail"])

    def test_create_task_with_empty_title(self):
        """
        Test creating a task with empty title returns 422.
        """
        response = client.post("/tasks", json={"title": ""})

        # Verify status code is 422 Unprocessable Entity
        assert response.status_code == 422

        # Verify error message
        data = response.json()
        assert "detail" in data

    def test_create_task_assigns_unique_ids(self):
        """
        Test that each new task gets a unique, incrementing ID.
        """
        # Create first task
        response1 = client.post("/tasks", json={"title": "Task 1"})
        task_id_1 = response1.json()["task_id"]

        # Create second task
        response2 = client.post("/tasks", json={"title": "Task 2"})
        task_id_2 = response2.json()["task_id"]

        # Create third task
        response3 = client.post("/tasks", json={"title": "Task 3"})
        task_id_3 = response3.json()["task_id"]

        # Verify IDs are unique and sequential
        assert task_id_1 == 1
        assert task_id_2 == 2
        assert task_id_3 == 3

    def test_create_task_trims_whitespace(self):
        """
        Test that task titles are trimmed of leading/trailing whitespace.
        """
        response = client.post("/tasks", json={"title": "  Buy groceries  "})

        # Verify task was created successfully
        assert response.status_code == 201

        # Retrieve the task and verify title was trimmed
        tasks = get_all_tasks()
        assert len(tasks) == 1
        assert tasks[0]["title"] == "Buy groceries"

    def test_create_task_defaults_completed_to_false(self):
        """
        Test that new tasks have completed status defaulted to False.
        """
        client.post("/tasks", json={"title": "New task"})

        # Retrieve the task and verify completed status
        tasks = get_all_tasks()
        assert len(tasks) == 1
        assert tasks[0]["completed"] is False


class TestListTasks:
    """
    Tests for GET /tasks endpoint.
    """

    def test_list_empty_tasks(self):
        """
        Test listing tasks when none exist returns empty list.
        """
        response = client.get("/tasks")

        # Verify status code is 200 OK
        assert response.status_code == 200

        # Verify response structure
        data = response.json()
        assert "tasks" in data
        assert data["tasks"] == []

    def test_list_multiple_tasks(self):
        """
        Test listing all tasks returns all tasks with correct data.
        """
        # Create multiple tasks
        client.post("/tasks", json={"title": "Task 1"})
        client.post("/tasks", json={"title": "Task 2"})
        client.post("/tasks", json={"title": "Task 3"})

        # List all tasks
        response = client.get("/tasks")

        # Verify status code is 200 OK
        assert response.status_code == 200

        # Verify response contains all tasks
        data = response.json()
        assert "tasks" in data
        tasks = data["tasks"]
        assert len(tasks) == 3

        # Verify each task has correct structure
        for task in tasks:
            assert "id" in task
            assert "title" in task
            assert "completed" in task
            assert task["completed"] is False

        # Verify titles are correct
        titles = [task["title"] for task in tasks]
        assert "Task 1" in titles
        assert "Task 2" in titles
        assert "Task 3" in titles

    def test_list_tasks_preserves_order(self):
        """
        Test that tasks are listed in creation order.
        """
        # Create tasks with specific order
        client.post("/tasks", json={"title": "First"})
        client.post("/tasks", json={"title": "Second"})
        client.post("/tasks", json={"title": "Third"})

        # Retrieve tasks
        tasks = get_all_tasks()

        # Verify order is preserved (ID order)
        assert len(tasks) == 3
        assert tasks[0]["id"] == 1
        assert tasks[1]["id"] == 2
        assert tasks[2]["id"] == 3
        assert tasks[0]["title"] == "First"
        assert tasks[1]["title"] == "Second"
        assert tasks[2]["title"] == "Third"


# ============================================================================
# User Story 2: Update Task Title
# ============================================================================

class TestUpdateTaskTitle:
    """
    Tests for PUT /tasks/{id} endpoint.
    """

    def test_update_task_title_success(self):
        """
        Test updating task title successfully.
        """
        # Create a task
        create_task("Buy groceries")

        # Update the title
        response = client.put("/tasks/1", json={"title": "Buy groceries and milk"})

        # Verify status code is 200 OK
        assert response.status_code == 200

        # Verify response structure
        data = response.json()
        assert "success" in data
        assert data["success"] is True

        # Verify title was actually updated
        tasks = get_all_tasks()
        assert len(tasks) == 1
        assert tasks[0]["title"] == "Buy groceries and milk"
        assert tasks[0]["id"] == 1  # ID should remain unchanged

    def test_update_task_with_empty_title(self):
        """
        Test updating task with empty title returns 422.
        """
        # Create a task
        create_task("Original title")

        # Try to update with empty title
        response = client.put("/tasks/1", json={"title": ""})

        # Verify status code is 422 Unprocessable Entity
        assert response.status_code == 422

        # Verify title was not changed
        tasks = get_all_tasks()
        assert tasks[0]["title"] == "Original title"

    def test_update_task_with_whitespace_title(self):
        """
        Test updating task with whitespace-only title returns 422.
        """
        # Create a task
        create_task("Original title")

        # Try to update with whitespace-only title
        response = client.put("/tasks/1", json={"title": "   "})

        # Verify status code is 422 Unprocessable Entity
        assert response.status_code == 422

        # Verify title was not changed
        tasks = get_all_tasks()
        assert tasks[0]["title"] == "Original title"

    def test_update_nonexistent_task(self):
        """
        Test updating a task that doesn't exist returns 404.
        """
        response = client.put("/tasks/999", json={"title": "New title"})

        # Verify status code is 404 Not Found
        assert response.status_code == 404

        # Verify error message
        data = response.json()
        assert "detail" in data
        assert "999" in data["detail"]

    def test_update_one_task_does_not_affect_others(self):
        """
        Test that updating one task doesn't affect other tasks.
        """
        # Create multiple tasks
        client.post("/tasks", json={"title": "Task 1"})
        client.post("/tasks", json={"title": "Task 2"})
        client.post("/tasks", json={"title": "Task 3"})

        # Update the middle task
        client.put("/tasks/2", json={"title": "Updated Task 2"})

        # Retrieve all tasks
        tasks = get_all_tasks()

        # Verify only task 2 was updated
        assert len(tasks) == 3
        assert tasks[0]["title"] == "Task 1"
        assert tasks[1]["title"] == "Updated Task 2"
        assert tasks[2]["title"] == "Task 3"


# ============================================================================
# User Story 3: Toggle Task Completion
# ============================================================================

class TestToggleTaskCompletion:
    """
    Tests for PATCH /tasks/{id}/toggle endpoint.
    """

    def test_toggle_task_from_false_to_true(self):
        """
        Test toggling a task from incomplete to complete.
        """
        # Create a task (defaults to completed=False)
        create_task("Buy groceries")

        # Toggle completion
        response = client.patch("/tasks/1/toggle")

        # Verify status code is 200 OK
        assert response.status_code == 200

        # Verify response structure
        data = response.json()
        assert "completed" in data
        assert data["completed"] is True

        # Verify task was actually marked as complete
        tasks = get_all_tasks()
        assert len(tasks) == 1
        assert tasks[0]["completed"] is True

    def test_toggle_task_from_true_to_false(self):
        """
        Test toggling a task from complete to incomplete.
        """
        # Create and mark task as complete
        create_task("Buy groceries")
        client.patch("/tasks/1/toggle")

        # Toggle back to incomplete
        response = client.patch("/tasks/1/toggle")

        # Verify status code is 200 OK
        assert response.status_code == 200

        # Verify response structure
        data = response.json()
        assert "completed" in data
        assert data["completed"] is False

        # Verify task was marked as incomplete
        tasks = get_all_tasks()
        assert tasks[0]["completed"] is False

    def test_toggle_nonexistent_task(self):
        """
        Test toggling a task that doesn't exist returns 404.
        """
        response = client.patch("/tasks/999/toggle")

        # Verify status code is 404 Not Found
        assert response.status_code == 404

        # Verify error message
        data = response.json()
        assert "detail" in data
        assert "999" in data["detail"]

    def test_toggle_one_task_does_not_affect_others(self):
        """
        Test that toggling one task doesn't affect other tasks.
        """
        # Create multiple tasks
        client.post("/tasks", json={"title": "Task 1"})
        client.post("/tasks", json={"title": "Task 2"})
        client.post("/tasks", json={"title": "Task 3"})

        # Toggle task 2
        client.patch("/tasks/2/toggle")

        # Retrieve all tasks
        tasks = get_all_tasks()

        # Verify only task 2 was toggled
        assert len(tasks) == 3
        assert tasks[0]["completed"] is False
        assert tasks[1]["completed"] is True
        assert tasks[2]["completed"] is False

    def test_toggle_multiple_times(self):
        """
        Test that a task can be toggled multiple times.
        """
        create_task("Test task")

        # Toggle multiple times
        client.patch("/tasks/1/toggle")  # False -> True
        client.patch("/tasks/1/toggle")  # True -> False
        client.patch("/tasks/1/toggle")  # False -> True

        # Verify final state is True
        tasks = get_all_tasks()
        assert tasks[0]["completed"] is True


# ============================================================================
# User Story 4: Delete Tasks
# ============================================================================

class TestDeleteTask:
    """
    Tests for DELETE /tasks/{id} endpoint.
    """

    def test_delete_task_success(self):
        """
        Test deleting a task successfully.
        """
        # Create a task
        create_task("Buy groceries")

        # Delete the task
        response = client.delete("/tasks/1")

        # Verify status code is 200 OK
        assert response.status_code == 200

        # Verify response structure
        data = response.json()
        assert "success" in data
        assert data["success"] is True

        # Verify task was actually deleted
        tasks = get_all_tasks()
        assert len(tasks) == 0

    def test_delete_nonexistent_task(self):
        """
        Test deleting a task that doesn't exist returns 404.
        """
        response = client.delete("/tasks/999")

        # Verify status code is 404 Not Found
        assert response.status_code == 404

        # Verify error message
        data = response.json()
        assert "detail" in data
        assert "999" in data["detail"]

    def test_delete_middle_task(self):
        """
        Test deleting the middle task leaves other tasks intact.
        """
        # Create three tasks
        client.post("/tasks", json={"title": "Task 1"})
        client.post("/tasks", json={"title": "Task 2"})
        client.post("/tasks", json={"title": "Task 3"})

        # Delete the middle task
        client.delete("/tasks/2")

        # Verify remaining tasks
        tasks = get_all_tasks()
        assert len(tasks) == 2
        assert tasks[0]["id"] == 1
        assert tasks[1]["id"] == 3
        assert tasks[0]["title"] == "Task 1"
        assert tasks[1]["title"] == "Task 3"

    def test_delete_all_tasks_one_by_one(self):
        """
        Test deleting all tasks one by one.
        """
        # Create three tasks
        client.post("/tasks", json={"title": "Task 1"})
        client.post("/tasks", json={"title": "Task 2"})
        client.post("/tasks", json={"title": "Task 3"})

        # Delete all tasks
        client.delete("/tasks/1")
        assert len(get_all_tasks()) == 2

        client.delete("/tasks/2")
        assert len(get_all_tasks()) == 1

        client.delete("/tasks/3")
        assert len(get_all_tasks()) == 0

    def test_deleted_task_cannot_be_accessed(self):
        """
        Test that accessing a deleted task returns 404.
        """
        # Create and delete a task
        create_task("Test task")
        client.delete("/tasks/1")

        # Try to update the deleted task
        response = client.put("/tasks/1", json={"title": "New title"})
        assert response.status_code == 404

        # Try to toggle the deleted task
        response = client.patch("/tasks/1/toggle")
        assert response.status_code == 404

        # Try to delete the deleted task
        response = client.delete("/tasks/1")
        assert response.status_code == 404


# ============================================================================
# Integration Tests (Full User Journeys)
# ============================================================================

class TestIntegration:
    """
    Integration tests for complete user journeys across multiple endpoints.
    """

    def test_full_task_lifecycle(self):
        """
        Test complete lifecycle: create, update, toggle, delete.
        """
        # Create task
        response = client.post("/tasks", json={"title": "Buy groceries"})
        assert response.status_code == 201
        task_id = response.json()["task_id"]
        assert task_id == 1

        # Verify task was created
        tasks = get_all_tasks()
        assert len(tasks) == 1
        assert tasks[0]["title"] == "Buy groceries"
        assert tasks[0]["completed"] is False

        # Update task title
        response = client.put(f"/tasks/{task_id}", json={"title": "Buy groceries and milk"})
        assert response.status_code == 200
        tasks = get_all_tasks()
        assert tasks[0]["title"] == "Buy groceries and milk"

        # Toggle completion
        response = client.patch(f"/tasks/{task_id}/toggle")
        assert response.status_code == 200
        assert response.json()["completed"] is True
        tasks = get_all_tasks()
        assert tasks[0]["completed"] is True

        # Delete task
        response = client.delete(f"/tasks/{task_id}")
        assert response.status_code == 200
        tasks = get_all_tasks()
        assert len(tasks) == 0

    def test_multiple_tasks_with_various_operations(self):
        """
        Test managing multiple tasks with various operations.
        """
        # Create multiple tasks
        client.post("/tasks", json={"title": "Task 1"})
        client.post("/tasks", json={"title": "Task 2"})
        client.post("/tasks", json={"title": "Task 3"})

        # Update task 2
        client.put("/tasks/2", json={"title": "Updated Task 2"})

        # Toggle tasks 1 and 3
        client.patch("/tasks/1/toggle")
        client.patch("/tasks/3/toggle")

        # Verify all operations
        tasks = get_all_tasks()
        assert len(tasks) == 3

        # Task 1: completed=True
        task1 = next(t for t in tasks if t["id"] == 1)
        assert task1["title"] == "Task 1"
        assert task1["completed"] is True

        # Task 2: title updated, completed=False
        task2 = next(t for t in tasks if t["id"] == 2)
        assert task2["title"] == "Updated Task 2"
        assert task2["completed"] is False

        # Task 3: completed=True
        task3 = next(t for t in tasks if t["id"] == 3)
        assert task3["title"] == "Task 3"
        assert task3["completed"] is True

        # Delete task 2
        client.delete("/tasks/2")

        # Verify remaining tasks
        tasks = get_all_tasks()
        assert len(tasks) == 2
        task_ids = [t["id"] for t in tasks]
        assert task_ids == [1, 3]


# ============================================================================
# Health Check Tests
# ============================================================================

class TestHealthCheck:
    """
    Tests for health check endpoint.
    """

    def test_health_check(self):
        """
        Test health check endpoint returns correct response.
        """
        response = client.get("/")

        # Verify status code is 200 OK
        assert response.status_code == 200

        # Verify response structure
        data = response.json()
        assert "message" in data
        assert "status" in data
        assert "version" in data
        assert data["status"] == "healthy"
        assert data["version"] == "1.0.0"
