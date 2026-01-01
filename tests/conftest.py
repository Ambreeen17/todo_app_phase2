"""
TODO App - pytest Configuration and Fixtures

Provides shared test utilities and fixtures for all tests.

Fixtures are functions that provide test data or setup/teardown logic.
They're automatically discovered by pytest.

Available Fixtures:
    - temp_storage_dir: Temporary directory for storage
    - storage_instance: JSONStorage with temp directory
    - todo_service: TodoService with temp storage
    - sample_todo: A valid Todo object
    - sample_category: A valid Category object
"""

import pytest
import tempfile
from pathlib import Path

from src.todo.storage import JSONStorage
from src.todo.core import TodoService
from src.todo.models import Todo, Category


@pytest.fixture
def temp_storage_dir():
    """
    Provide a temporary directory for test storage.

    Creates a new temp directory for each test.
    Directory is cleaned up after test completes.

    Yields:
        Path: Temporary directory path
    """
    with tempfile.TemporaryDirectory() as tmpdir:
        yield tmpdir


@pytest.fixture
def storage_instance(temp_storage_dir):
    """
    Provide a JSONStorage instance with temporary directory.

    Args:
        temp_storage_dir: Temporary directory fixture

    Returns:
        JSONStorage: Storage instance with initialized empty storage
    """
    storage = JSONStorage(temp_storage_dir)
    storage.initialize()
    return storage


@pytest.fixture
def todo_service(storage_instance):
    """
    Provide a TodoService instance with temporary storage.

    Args:
        storage_instance: Storage fixture

    Returns:
        TodoService: Service instance ready for testing
    """
    return TodoService(storage_instance)


@pytest.fixture
def sample_todo():
    """
    Provide a sample Todo object for testing.

    Returns:
        Todo: A valid Todo object
    """
    return Todo(
        title="Test Todo",
        description="A test todo",
        category="General",
        priority="Medium",
        due_date="2025-12-31",
    )


@pytest.fixture
def sample_category():
    """
    Provide a sample Category object for testing.

    Returns:
        Category: A valid Category object
    """
    return Category(
        name="Test Category",
        color="#FF0000",
        description="A test category",
    )


# Example usage in tests:
"""
Example Test:
    def test_add_todo(todo_service, sample_todo):
        # Create a todo
        todo = todo_service.add_todo(
            title=sample_todo.title,
            description=sample_todo.description,
        )

        # Verify it was created
        assert todo.title == sample_todo.title
        assert todo.status == "pending"

        # Verify it was persisted
        todos = todo_service.list_todos()
        assert len(todos) == 1
        assert todos[0].id == todo.id
"""
