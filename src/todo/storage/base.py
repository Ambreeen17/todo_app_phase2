"""
TODO App - Abstract Storage Backend

Defines the abstract interface that all storage backends must implement.

This allows the application to work with different storage implementations
(JSON files, SQLite, etc.) interchangeably through the same interface.

Design Pattern: Strategy Pattern
- StorageBackend is the strategy interface
- JSONStorage and SQLiteStorage are concrete implementations
- TodoService uses StorageBackend but doesn't care which implementation
"""

from abc import ABC, abstractmethod
from typing import List

from src.todo.models import Todo, Category


class StorageBackend(ABC):
    """
    Abstract base class for storage backends.

    All storage implementations must inherit from this class and implement
    all abstract methods. This ensures consistent behavior across different
    storage types (JSON, SQLite, etc.).

    Methods:
        initialize(): Set up storage (create files/directories/tables)
        load_todos(): Load all todos from storage
        save_todos(): Save all todos to storage
        load_categories(): Load all categories from storage
        save_categories(): Save all categories to storage
    """

    @abstractmethod
    def initialize(self) -> None:
        """
        Initialize storage for first use.

        Creates any necessary files, directories, or database tables.

        Raises:
            StorageError: If initialization fails
        """
        pass

    @abstractmethod
    def load_todos(self) -> List[Todo]:
        """
        Load all todos from storage.

        Returns:
            List[Todo]: List of all todos (empty list if none exist)

        Raises:
            StorageError: If load fails (e.g., corrupted file)
        """
        pass

    @abstractmethod
    def save_todos(self, todos: List[Todo]) -> None:
        """
        Save all todos to storage (full overwrite).

        Replaces all existing todos with the provided list.

        Args:
            todos: List of Todo objects to save

        Raises:
            StorageError: If save fails
        """
        pass

    @abstractmethod
    def load_categories(self) -> List[Category]:
        """
        Load all categories from storage.

        Returns:
            List[Category]: List of all categories (empty list if none exist)

        Raises:
            StorageError: If load fails
        """
        pass

    @abstractmethod
    def save_categories(self, categories: List[Category]) -> None:
        """
        Save all categories to storage (full overwrite).

        Replaces all existing categories with the provided list.

        Args:
            categories: List of Category objects to save

        Raises:
            StorageError: If save fails
        """
        pass


# Example usage:
"""
Example:
    Create a concrete storage implementation:

    class JSONStorage(StorageBackend):
        def initialize(self):
            # Create ~/todo-app/ directory
            # Create todos.json if missing
            pass

        def load_todos(self):
            # Read todos.json, parse JSON, return list of Todo objects
            pass

        def save_todos(self, todos):
            # Write todos to JSON file atomically
            pass

        # ... etc for categories

    Then use it:

    storage = JSONStorage()
    storage.initialize()
    todos = storage.load_todos()
    # ... modify todos ...
    storage.save_todos(todos)
"""
