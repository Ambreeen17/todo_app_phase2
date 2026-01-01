"""
TODO App - JSON Storage Backend

Implements file-based JSON storage for todos and categories.

Storage Location: ~/.todo-app/
Files:
    - todos.json: Array of todo objects
    - categories.json: Array of category objects
    - config.json: Configuration file (managed by AppConfig)

Design Notes:
- Uses atomic writes (write to temp file, then rename) to prevent corruption
- JSON is pretty-printed for human readability
- Handles missing files gracefully (returns empty list)
- Raises StorageError on corrupted JSON
"""

import json
import tempfile
from dataclasses import asdict
from pathlib import Path
from typing import List, Optional

from src.todo.models import Todo, Category
from src.todo.models.exceptions import StorageError
from src.todo.storage.base import StorageBackend


class JSONStorage(StorageBackend):
    """
    File-based JSON storage backend.

    Stores todos and categories as JSON arrays in separate files.
    Uses atomic writes to prevent data corruption.

    Attributes:
        data_dir: Directory where todos.json and categories.json are stored
        todos_file: Path to todos.json
        categories_file: Path to categories.json
    """

    def __init__(self, data_dir: Optional[str] = None):
        """
        Initialize JSON storage backend.

        Args:
            data_dir: Directory for storing JSON files.
                     Defaults to ~/.todo-app/ if None.
        """
        if data_dir is None:
            # Default to ~/.todo-app/
            self.data_dir = Path.home() / ".todo-app"
        else:
            # Use provided directory
            self.data_dir = Path(data_dir).expanduser()

        # File paths
        self.todos_file = self.data_dir / "todos.json"
        self.categories_file = self.data_dir / "categories.json"

    def initialize(self) -> None:
        """
        Initialize JSON storage.

        Creates:
        1. ~/.todo-app/ directory if it doesn't exist
        2. todos.json if it doesn't exist
        3. categories.json if it doesn't exist

        Raises:
            StorageError: If directory creation or file creation fails
        """
        try:
            # Create directory if needed
            self.data_dir.mkdir(parents=True, exist_ok=True)

            # Create empty todos.json if needed
            if not self.todos_file.exists():
                self._write_json_file(self.todos_file, [])

            # Create empty categories.json if needed
            if not self.categories_file.exists():
                self._write_json_file(self.categories_file, [])
        except Exception as e:
            raise StorageError(f"Failed to initialize storage: {e}")

    def load_todos(self) -> List[Todo]:
        """
        Load all todos from todos.json.

        Returns:
            List[Todo]: List of Todo objects, empty list if file doesn't exist

        Raises:
            StorageError: If todos.json is corrupted
        """
        try:
            if not self.todos_file.exists():
                return []

            with open(self.todos_file, "r") as f:
                data = json.load(f)

            # Convert dict list to Todo objects
            todos = [Todo(**todo_dict) for todo_dict in data]
            return todos
        except json.JSONDecodeError as e:
            raise StorageError(f"Corrupted todos.json: {e}")
        except Exception as e:
            raise StorageError(f"Failed to load todos: {e}")

    def save_todos(self, todos: List[Todo]) -> None:
        """
        Save all todos to todos.json.

        Uses atomic write (temp file + rename) to prevent corruption.

        Args:
            todos: List of Todo objects to save

        Raises:
            StorageError: If save fails
        """
        try:
            # Convert Todo objects to dictionaries
            todos_data = [asdict(todo) for todo in todos]

            # Write to file atomically
            self._write_json_file(self.todos_file, todos_data)
        except Exception as e:
            raise StorageError(f"Failed to save todos: {e}")

    def load_categories(self) -> List[Category]:
        """
        Load all categories from categories.json.

        Returns:
            List[Category]: List of Category objects, empty list if file doesn't exist

        Raises:
            StorageError: If categories.json is corrupted
        """
        try:
            if not self.categories_file.exists():
                return []

            with open(self.categories_file, "r") as f:
                data = json.load(f)

            # Convert dict list to Category objects
            categories = [Category(**cat_dict) for cat_dict in data]
            return categories
        except json.JSONDecodeError as e:
            raise StorageError(f"Corrupted categories.json: {e}")
        except Exception as e:
            raise StorageError(f"Failed to load categories: {e}")

    def save_categories(self, categories: List[Category]) -> None:
        """
        Save all categories to categories.json.

        Uses atomic write to prevent corruption.

        Args:
            categories: List of Category objects to save

        Raises:
            StorageError: If save fails
        """
        try:
            # Convert Category objects to dictionaries
            categories_data = [asdict(cat) for cat in categories]

            # Write to file atomically
            self._write_json_file(self.categories_file, categories_data)
        except Exception as e:
            raise StorageError(f"Failed to save categories: {e}")

    def _write_json_file(self, filepath: Path, data: list) -> None:
        """
        Write data to JSON file atomically.

        Writes to a temporary file first, then renames it to the target path.
        This prevents data corruption if the write fails mid-stream.

        Args:
            filepath: Target file path
            data: Data to write (list or dict)

        Raises:
            Exception: If write fails
        """
        # Ensure parent directory exists
        filepath.parent.mkdir(parents=True, exist_ok=True)

        # Write to temporary file in same directory (for atomic rename)
        with tempfile.NamedTemporaryFile(
            mode="w",
            dir=filepath.parent,
            delete=False,
            suffix=".tmp",
        ) as tmp:
            json.dump(data, tmp, indent=2)
            tmp_path = tmp.name

        # Atomic rename (atomic on POSIX systems)
        try:
            Path(tmp_path).replace(filepath)
        except Exception as e:
            # Clean up temp file on error
            Path(tmp_path).unlink(missing_ok=True)
            raise e


# Example usage:
"""
Example:
    storage = JSONStorage()
    storage.initialize()

    # Load todos
    todos = storage.load_todos()  # Returns []

    # Create and save todos
    from src.todo.models import Todo
    todo = Todo(title="Buy milk")
    storage.save_todos([todo])

    # Load again
    loaded = storage.load_todos()  # Returns [todo]
    assert loaded[0].title == "Buy milk"
"""
