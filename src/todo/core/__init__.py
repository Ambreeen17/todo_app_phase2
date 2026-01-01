"""
TODO App - Core Business Logic Package

Exports service and utility classes for todo operations.

Usage:
    from src.todo.core import TodoService, Validator, FilterManager

    service = TodoService(storage)
    Validator.validate_title("My Title")
    filtered = FilterManager.filter_by_status(todos, "pending")
"""

from src.todo.core.todo_service import TodoService
from src.todo.core.validator import Validator
from src.todo.core.filter_manager import FilterManager

__all__ = [
    "TodoService",
    "Validator",
    "FilterManager",
]
