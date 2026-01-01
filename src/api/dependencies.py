"""
In-memory task storage and shared dependencies for Todo API Service.

This module provides a simple in-memory storage implementation using Python dictionaries.
All data is lost when the application restarts, which is intentional per the constitution.
"""

from typing import Dict
from models.task import Task


# Global in-memory storage
# Dictionary mapping task IDs to Task objects
tasks: Dict[int, Task] = {}

# Global ID counter for auto-incrementing task IDs
next_id: int = 1


def get_task_by_id(task_id: int) -> Task | None:
    """
    Retrieve a task by its ID.

    Args:
        task_id: The unique identifier of the task to retrieve

    Returns:
        The Task object if found, None otherwise
    """
    return tasks.get(task_id)


def task_exists(task_id: int) -> bool:
    """
    Check if a task with the given ID exists.

    Args:
        task_id: The unique identifier to check

    Returns:
        True if task exists, False otherwise
    """
    return task_id in tasks


def get_all_tasks() -> Dict[int, Task]:
    """
    Retrieve all tasks from storage.

    Returns:
        Dictionary of all tasks (ID to Task mapping)
    """
    return tasks.copy()


def clear_all_tasks() -> None:
    """
    Clear all tasks from storage and reset ID counter.

    This is primarily used for testing purposes.
    """
    global tasks, next_id
    tasks.clear()
    next_id = 1
