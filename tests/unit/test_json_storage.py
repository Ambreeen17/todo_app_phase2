"""
TODO App - Unit Tests for JSON Storage

Tests for JSONStorage backend.

Coverage:
    - Initialization (directory and file creation)
    - Loading/saving todos
    - Loading/saving categories
    - Handling missing files
    - Handling corrupted JSON
    - Atomic writes
"""

import pytest
import json
from pathlib import Path

from src.todo.storage import JSONStorage
from src.todo.models import Todo, Category
from src.todo.models.exceptions import StorageError


class TestJSONStorageInitialization:
    """Tests for storage initialization."""

    def test_initialize_creates_directory(self, temp_storage_dir):
        """Test that initialize creates data directory."""
        storage = JSONStorage(temp_storage_dir)
        storage.initialize()

        assert Path(temp_storage_dir).exists()
        assert Path(temp_storage_dir).is_dir()

    def test_initialize_creates_todos_file(self, temp_storage_dir):
        """Test that initialize creates todos.json."""
        storage = JSONStorage(temp_storage_dir)
        storage.initialize()

        todos_file = Path(temp_storage_dir) / "todos.json"
        assert todos_file.exists()

    def test_initialize_creates_categories_file(self, temp_storage_dir):
        """Test that initialize creates categories.json."""
        storage = JSONStorage(temp_storage_dir)
        storage.initialize()

        categories_file = Path(temp_storage_dir) / "categories.json"
        assert categories_file.exists()

    def test_initialize_with_existing_files(self, temp_storage_dir):
        """Test that initialize doesn't overwrite existing files."""
        storage = JSONStorage(temp_storage_dir)
        storage.initialize()

        # Add a todo
        todo = Todo(title="Test")
        storage.save_todos([todo])

        # Initialize again
        storage.initialize()

        # Todo should still be there
        todos = storage.load_todos()
        assert len(todos) == 1


class TestTodoLoadSave:
    """Tests for loading and saving todos."""

    def test_load_empty_todos(self, storage_instance):
        """Test loading todos when file doesn't exist."""
        todos = storage_instance.load_todos()
        assert todos == []

    def test_save_and_load_single_todo(self, storage_instance):
        """Test saving and loading a single todo."""
        todo = Todo(title="Test Todo", priority="High")

        # Save
        storage_instance.save_todos([todo])

        # Load
        loaded = storage_instance.load_todos()
        assert len(loaded) == 1
        assert loaded[0].title == "Test Todo"
        assert loaded[0].priority == "High"
        assert loaded[0].id == todo.id

    def test_save_and_load_multiple_todos(self, storage_instance):
        """Test saving and loading multiple todos."""
        todos = [
            Todo(title="Todo 1", priority="High"),
            Todo(title="Todo 2", priority="Medium"),
            Todo(title="Todo 3", priority="Low"),
        ]

        # Save
        storage_instance.save_todos(todos)

        # Load
        loaded = storage_instance.load_todos()
        assert len(loaded) == 3
        assert loaded[0].title == "Todo 1"
        assert loaded[1].title == "Todo 2"
        assert loaded[2].title == "Todo 3"

    def test_save_overwrites_existing(self, storage_instance):
        """Test that save overwrites previous todos."""
        # Save first set
        todos1 = [Todo(title="First")]
        storage_instance.save_todos(todos1)

        # Save second set
        todos2 = [Todo(title="Second")]
        storage_instance.save_todos(todos2)

        # Load should have second set only
        loaded = storage_instance.load_todos()
        assert len(loaded) == 1
        assert loaded[0].title == "Second"

    def test_save_empty_list(self, storage_instance):
        """Test saving empty todo list."""
        storage_instance.save_todos([])

        loaded = storage_instance.load_todos()
        assert loaded == []


class TestCategoryLoadSave:
    """Tests for loading and saving categories."""

    def test_load_empty_categories(self, storage_instance):
        """Test loading categories when file doesn't exist."""
        categories = storage_instance.load_categories()
        assert categories == []

    def test_save_and_load_category(self, storage_instance):
        """Test saving and loading a category."""
        cat = Category(name="Work", color="#0066CC", description="Work tasks")

        # Save
        storage_instance.save_categories([cat])

        # Load
        loaded = storage_instance.load_categories()
        assert len(loaded) == 1
        assert loaded[0].name == "Work"
        assert loaded[0].color == "#0066CC"

    def test_save_multiple_categories(self, storage_instance):
        """Test saving and loading multiple categories."""
        categories = [
            Category(name="Work"),
            Category(name="Personal"),
            Category(name="Shopping"),
        ]

        storage_instance.save_categories(categories)

        loaded = storage_instance.load_categories()
        assert len(loaded) == 3
        assert [c.name for c in loaded] == ["Work", "Personal", "Shopping"]


class TestErrorHandling:
    """Tests for error handling."""

    def test_corrupted_todos_json(self, temp_storage_dir):
        """Test that corrupted todos.json raises StorageError."""
        storage = JSONStorage(temp_storage_dir)
        storage.initialize()

        # Corrupt the file
        todos_file = Path(temp_storage_dir) / "todos.json"
        todos_file.write_text("{invalid json content")

        # Load should raise StorageError
        with pytest.raises(StorageError):
            storage.load_todos()

    def test_corrupted_categories_json(self, temp_storage_dir):
        """Test that corrupted categories.json raises StorageError."""
        storage = JSONStorage(temp_storage_dir)
        storage.initialize()

        # Corrupt the file
        categories_file = Path(temp_storage_dir) / "categories.json"
        categories_file.write_text("{invalid json")

        # Load should raise StorageError
        with pytest.raises(StorageError):
            storage.load_categories()


class TestFileFormatting:
    """Tests for file format and structure."""

    def test_saved_json_is_pretty_printed(self, storage_instance):
        """Test that saved JSON is formatted nicely."""
        todo = Todo(title="Test")
        storage_instance.save_todos([todo])

        todos_file = storage_instance.todos_file
        content = todos_file.read_text()

        # Should contain newlines and indentation
        assert "\n" in content
        assert "  " in content  # Indentation

    def test_saved_json_is_valid(self, storage_instance):
        """Test that saved JSON can be parsed."""
        todos = [Todo(title="Test 1"), Todo(title="Test 2")]
        storage_instance.save_todos(todos)

        todos_file = storage_instance.todos_file
        content = todos_file.read_text()

        # Should be valid JSON
        parsed = json.loads(content)
        assert len(parsed) == 2


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
