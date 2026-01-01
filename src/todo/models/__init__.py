"""
TODO App - Models Package

Exports all data models and exceptions for easy importing.

Usage:
    from src.todo.models import Todo, Category, ValidationError
    or
    from src.todo.models import (
        Todo,
        Category,
        ValidationError,
        NotFoundError,
        StorageError,
        ConfigurationError,
        TodoAppException,
    )
"""

from src.todo.models.todo import Todo
from src.todo.models.category import Category
from src.todo.models.exceptions import (
    TodoAppException,
    ValidationError,
    NotFoundError,
    StorageError,
    ConfigurationError,
)

__all__ = [
    "Todo",
    "Category",
    "TodoAppException",
    "ValidationError",
    "NotFoundError",
    "StorageError",
    "ConfigurationError",
]
