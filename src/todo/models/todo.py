"""
TODO App - Todo Data Model

This module defines the Todo dataclass which represents a single task/todo item.
All todos have a unique UUID, title, and various metadata fields.

Design Note: Using dataclasses (Python 3.7+) for:
  - Automatic __init__, __repr__, __eq__ generation
  - Easy serialization to/from dictionaries
  - Type hints for IDE support
  - Minimal boilerplate code
"""

from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Optional
from uuid import uuid4


def _default_utc_time() -> str:
    """Generate current UTC time in ISO 8601 format."""
    return datetime.now(timezone.utc).isoformat(timespec='seconds').replace('+00:00', 'Z')


@dataclass
class Todo:
    """
    Represents a single todo/task item.

    All timestamps are in ISO 8601 format with UTC timezone.
    Status can only be 'pending' or 'completed'.
    Priority can only be 'High', 'Medium', or 'Low'.

    Attributes:
        id: Unique identifier (auto-generated UUID v4)
        title: Task title/name (required, 1-500 chars)
        description: Detailed description (optional, 0-2000 chars)
        category: Category name for grouping (default: "General")
        priority: Task importance level (default: "Medium")
        status: Current status - 'pending' or 'completed' (default: "pending")
        due_date: Due date in YYYY-MM-DD format (optional)
        created_at: Creation timestamp (auto-set, immutable)
        completed_at: Completion timestamp (set when status='completed')
        updated_at: Last update timestamp (auto-updated on modification)
    """

    # Required field
    title: str

    # Auto-generated fields (with defaults)
    id: str = field(default_factory=lambda: str(uuid4()))

    # Optional fields with sensible defaults
    description: str = ""
    category: str = "General"
    priority: str = "Medium"  # High, Medium, Low
    status: str = "pending"  # pending, completed
    due_date: Optional[str] = None  # YYYY-MM-DD format

    # Timestamp fields
    created_at: str = field(default_factory=_default_utc_time)
    completed_at: Optional[str] = None
    updated_at: str = field(default_factory=_default_utc_time)

    def __post_init__(self):
        """Validate fields after initialization (optional, can be extended)."""
        # Note: Full validation happens in Validator class, not here.
        # This keeps the model simple and validation concerns separate.
        pass


# Example usage in docstring:
"""
Example:
    Create a simple todo:
    >>> todo = Todo(title="Buy milk")
    >>> print(todo.title)
    "Buy milk"

    Create with full details:
    >>> todo = Todo(
    ...     title="Finish report",
    ...     description="Q4 financial report",
    ...     category="Work",
    ...     priority="High",
    ...     due_date="2025-01-15"
    ... )

    Serialize to dictionary (for JSON/storage):
    >>> from dataclasses import asdict
    >>> todo_dict = asdict(todo)

    Deserialize from dictionary:
    >>> todo2 = Todo(**todo_dict)
"""
