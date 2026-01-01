"""
TODO App - Personal Task Management Console Application

A command-line task management system with support for multiple storage backends
and both command-based and interactive modes.

Version: 0.1.0
"""

__version__ = "0.1.0"
__author__ = "TODO App Development Team"
__license__ = "MIT"

# Import main classes for easy access
from src.todo.models import Todo, Category
from src.todo.core import TodoService

__all__ = [
    "Todo",
    "Category",
    "TodoService",
    "__version__",
]
