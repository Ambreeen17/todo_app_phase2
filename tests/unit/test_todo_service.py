"""
TODO App - Unit Tests for TodoService

Tests for TodoService business logic.

Coverage:
    - Adding todos (validation, persistence)
    - Listing todos
    - Getting todo by ID
    - Updating todos
    - Completing todos
    - Deleting todos
    - Error handling
"""

import pytest

from src.todo.core.todo_service import TodoService
from src.todo.models import ValidationError, NotFoundError


class TestAddTodo:
    """Tests for adding todos."""

    def test_add_valid_todo(self, todo_service):
        """Test adding a valid todo."""
        todo = todo_service.add_todo(title="Test Todo")

        assert todo.title == "Test Todo"
        assert todo.status == "pending"
        assert todo.id is not None
        assert todo.created_at is not None

    def test_add_todo_with_all_fields(self, todo_service):
        """Test adding a todo with all fields."""
        todo = todo_service.add_todo(
            title="Buy milk",
            description="Whole milk",
            category="Shopping",
            priority="High",
            due_date="2025-12-31",
        )

        assert todo.title == "Buy milk"
        assert todo.description == "Whole milk"
        assert todo.category == "Shopping"
        assert todo.priority == "High"
        assert todo.due_date == "2025-12-31"

    def test_add_todo_empty_title(self, todo_service):
        """Test that empty title fails."""
        with pytest.raises(ValidationError):
            todo_service.add_todo(title="")

    def test_add_todo_invalid_priority(self, todo_service):
        """Test that invalid priority fails."""
        with pytest.raises(ValidationError):
            todo_service.add_todo(title="Test", priority="Urgent")

    def test_add_todo_persists_to_storage(self, todo_service):
        """Test that added todo is saved to storage."""
        todo1 = todo_service.add_todo(title="Todo 1")
        todo2 = todo_service.add_todo(title="Todo 2")

        # Reload and verify both exist
        todos = todo_service.list_todos()
        assert len(todos) == 2
        assert todos[0].title == "Todo 1"
        assert todos[1].title == "Todo 2"


class TestListTodos:
    """Tests for listing todos."""

    def test_list_empty_todos(self, todo_service):
        """Test listing todos when none exist."""
        todos = todo_service.list_todos()
        assert todos == []

    def test_list_todos(self, todo_service):
        """Test listing todos."""
        todo_service.add_todo(title="Todo 1")
        todo_service.add_todo(title="Todo 2")
        todo_service.add_todo(title="Todo 3")

        todos = todo_service.list_todos()
        assert len(todos) == 3

    def test_list_filtered_by_status(self, todo_service):
        """Test filtering todos by status."""
        todo1 = todo_service.add_todo(title="Todo 1")
        todo2 = todo_service.add_todo(title="Todo 2")

        todo_service.complete_todo(todo1.id)

        pending = todo_service.list_todos_filtered(status="pending")
        assert len(pending) == 1
        assert pending[0].title == "Todo 2"

        completed = todo_service.list_todos_filtered(status="completed")
        assert len(completed) == 1
        assert completed[0].title == "Todo 1"

    def test_list_filtered_by_priority(self, todo_service):
        """Test filtering todos by priority."""
        todo_service.add_todo(title="High", priority="High")
        todo_service.add_todo(title="Low", priority="Low")
        todo_service.add_todo(title="Medium", priority="Medium")

        high_priority = todo_service.list_todos_filtered(priority="High")
        assert len(high_priority) == 1
        assert high_priority[0].priority == "High"

    def test_list_sorted_by_priority(self, todo_service):
        """Test sorting todos by priority."""
        todo_service.add_todo(title="Low", priority="Low")
        todo_service.add_todo(title="High", priority="High")
        todo_service.add_todo(title="Medium", priority="Medium")

        sorted_todos = todo_service.list_todos_filtered(sort_by="priority")

        assert sorted_todos[0].priority == "High"
        assert sorted_todos[1].priority == "Medium"
        assert sorted_todos[2].priority == "Low"


class TestGetTodo:
    """Tests for getting a specific todo."""

    def test_get_existing_todo(self, todo_service):
        """Test getting an existing todo."""
        added = todo_service.add_todo(title="Test")

        retrieved = todo_service.get_todo(added.id)
        assert retrieved.title == "Test"
        assert retrieved.id == added.id

    def test_get_nonexistent_todo(self, todo_service):
        """Test that getting nonexistent todo raises NotFoundError."""
        with pytest.raises(NotFoundError):
            todo_service.get_todo("nonexistent-id")


class TestDeleteTodo:
    """Tests for deleting todos."""

    def test_delete_existing_todo(self, todo_service):
        """Test deleting an existing todo."""
        todo = todo_service.add_todo(title="Test")

        todo_service.delete_todo(todo.id)

        # Verify it's gone
        todos = todo_service.list_todos()
        assert len(todos) == 0

    def test_delete_nonexistent_todo(self, todo_service):
        """Test that deleting nonexistent todo raises NotFoundError."""
        with pytest.raises(NotFoundError):
            todo_service.delete_todo("nonexistent-id")

    def test_delete_preserves_other_todos(self, todo_service):
        """Test that deleting one todo preserves others."""
        todo1 = todo_service.add_todo(title="Todo 1")
        todo2 = todo_service.add_todo(title="Todo 2")

        todo_service.delete_todo(todo1.id)

        todos = todo_service.list_todos()
        assert len(todos) == 1
        assert todos[0].title == "Todo 2"


class TestUpdateTodo:
    """Tests for updating todos."""

    def test_update_title(self, todo_service):
        """Test updating a todo's title."""
        todo = todo_service.add_todo(title="Old Title")

        updated = todo_service.update_todo(todo.id, title="New Title")

        assert updated.title == "New Title"
        assert updated.id == todo.id

    def test_update_priority(self, todo_service):
        """Test updating a todo's priority."""
        todo = todo_service.add_todo(title="Test", priority="Low")

        updated = todo_service.update_todo(todo.id, priority="High")

        assert updated.priority == "High"

    def test_update_multiple_fields(self, todo_service):
        """Test updating multiple fields."""
        todo = todo_service.add_todo(title="Test")

        updated = todo_service.update_todo(
            todo.id,
            title="Updated",
            priority="High",
            category="Work",
        )

        assert updated.title == "Updated"
        assert updated.priority == "High"
        assert updated.category == "Work"

    def test_update_preserves_created_at(self, todo_service):
        """Test that update preserves created_at."""
        todo = todo_service.add_todo(title="Test")
        original_created = todo.created_at

        updated = todo_service.update_todo(todo.id, title="Updated")

        assert updated.created_at == original_created

    def test_update_invalid_field(self, todo_service):
        """Test that updating with invalid value fails."""
        todo = todo_service.add_todo(title="Test")

        with pytest.raises(ValidationError):
            todo_service.update_todo(todo.id, priority="Invalid")

    def test_update_nonexistent_todo(self, todo_service):
        """Test that updating nonexistent todo raises NotFoundError."""
        with pytest.raises(NotFoundError):
            todo_service.update_todo("nonexistent-id", title="New")


class TestCompleteTodo:
    """Tests for completing todos."""

    def test_complete_pending_todo(self, todo_service):
        """Test completing a pending todo."""
        todo = todo_service.add_todo(title="Test")

        completed = todo_service.complete_todo(todo.id)

        assert completed.status == "completed"
        assert completed.completed_at is not None

    def test_complete_already_completed_todo(self, todo_service):
        """Test that completing already-completed todo raises error."""
        todo = todo_service.add_todo(title="Test")
        todo_service.complete_todo(todo.id)

        with pytest.raises(ValidationError):
            todo_service.complete_todo(todo.id)

    def test_complete_updates_timestamp(self, todo_service):
        """Test that completing sets completed_at."""
        todo = todo_service.add_todo(title="Test")
        assert todo.completed_at is None

        completed = todo_service.complete_todo(todo.id)

        assert completed.completed_at is not None

    def test_complete_nonexistent_todo(self, todo_service):
        """Test that completing nonexistent todo raises NotFoundError."""
        with pytest.raises(NotFoundError):
            todo_service.complete_todo("nonexistent-id")


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
