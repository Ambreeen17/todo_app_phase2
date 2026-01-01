"""
TODO App - Unit Tests for Models

Tests for Todo and Category dataclasses.

Coverage:
    - Todo creation and field defaults
    - Category creation
    - Exception hierarchy
    - Serialization to/from dictionaries
"""

import pytest
from dataclasses import asdict

from src.todo.models import (
    Todo,
    Category,
    ValidationError,
    NotFoundError,
    StorageError,
    ConfigurationError,
    TodoAppException,
)


class TestTodoModel:
    """Tests for Todo dataclass."""

    def test_create_minimal_todo(self):
        """Test creating a todo with only required field."""
        todo = Todo(title="Test")
        assert todo.title == "Test"
        assert todo.id is not None
        assert todo.status == "pending"
        assert todo.priority == "Medium"
        assert todo.category == "General"
        assert todo.created_at is not None
        assert todo.updated_at is not None
        assert todo.completed_at is None

    def test_create_full_todo(self):
        """Test creating a todo with all fields."""
        todo = Todo(
            title="Buy milk",
            description="Whole milk",
            category="Shopping",
            priority="High",
            due_date="2025-01-15",
        )
        assert todo.title == "Buy milk"
        assert todo.description == "Whole milk"
        assert todo.category == "Shopping"
        assert todo.priority == "High"
        assert todo.due_date == "2025-01-15"

    def test_todo_serialization(self):
        """Test converting todo to dictionary."""
        todo = Todo(title="Test")
        todo_dict = asdict(todo)

        assert isinstance(todo_dict, dict)
        assert todo_dict["title"] == "Test"
        assert todo_dict["id"] == todo.id

    def test_todo_deserialization(self):
        """Test creating todo from dictionary."""
        todo1 = Todo(title="Test", priority="High")
        todo_dict = asdict(todo1)

        todo2 = Todo(**todo_dict)
        assert todo2.title == todo1.title
        assert todo2.priority == todo1.priority
        assert todo2.id == todo1.id

    def test_todo_equality(self):
        """Test comparing todos."""
        todo1 = Todo(title="Test")
        todo_dict = asdict(todo1)
        todo2 = Todo(**todo_dict)

        # Same fields = equal
        assert todo1 == todo2

    def test_todo_string_representation(self):
        """Test string representation."""
        todo = Todo(title="Test")
        str_repr = str(todo)
        assert "Test" in str_repr
        assert "pending" in str_repr


class TestCategoryModel:
    """Tests for Category dataclass."""

    def test_create_minimal_category(self):
        """Test creating a category with only required field."""
        cat = Category(name="Work")
        assert cat.name == "Work"
        assert cat.color is None
        assert cat.description == ""

    def test_create_full_category(self):
        """Test creating a category with all fields."""
        cat = Category(
            name="Work",
            color="#0066CC",
            description="Work tasks",
        )
        assert cat.name == "Work"
        assert cat.color == "#0066CC"
        assert cat.description == "Work tasks"

    def test_category_serialization(self):
        """Test converting category to dictionary."""
        cat = Category(name="Work", color="#0066CC")
        cat_dict = asdict(cat)

        assert isinstance(cat_dict, dict)
        assert cat_dict["name"] == "Work"
        assert cat_dict["color"] == "#0066CC"

    def test_category_deserialization(self):
        """Test creating category from dictionary."""
        cat1 = Category(name="Work", color="#0066CC")
        cat_dict = asdict(cat1)

        cat2 = Category(**cat_dict)
        assert cat2.name == cat1.name
        assert cat2.color == cat1.color


class TestExceptionHierarchy:
    """Tests for exception hierarchy."""

    def test_validation_error_is_todo_exception(self):
        """Test that ValidationError is a TodoAppException."""
        exc = ValidationError("Test")
        assert isinstance(exc, TodoAppException)

    def test_not_found_error_is_todo_exception(self):
        """Test that NotFoundError is a TodoAppException."""
        exc = NotFoundError("Test")
        assert isinstance(exc, TodoAppException)

    def test_storage_error_is_todo_exception(self):
        """Test that StorageError is a TodoAppException."""
        exc = StorageError("Test")
        assert isinstance(exc, TodoAppException)

    def test_configuration_error_is_todo_exception(self):
        """Test that ConfigurationError is a TodoAppException."""
        exc = ConfigurationError("Test")
        assert isinstance(exc, TodoAppException)

    def test_can_catch_all_errors(self):
        """Test that all errors can be caught as TodoAppException."""
        errors = [
            ValidationError("Test"),
            NotFoundError("Test"),
            StorageError("Test"),
            ConfigurationError("Test"),
        ]

        for error in errors:
            try:
                raise error
            except TodoAppException:
                pass  # Should catch
            except Exception:
                assert False, f"Failed to catch {type(error)}"

    def test_can_catch_specific_errors(self):
        """Test that specific errors can be caught individually."""
        try:
            raise ValidationError("Invalid input")
        except ValidationError:
            pass
        except Exception:
            assert False

        try:
            raise NotFoundError("Not found")
        except NotFoundError:
            pass
        except Exception:
            assert False

    def test_error_messages_preserved(self):
        """Test that error messages are preserved."""
        msg = "This is an error message"
        error = ValidationError(msg)

        assert str(error) == msg
        assert error.args[0] == msg


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
