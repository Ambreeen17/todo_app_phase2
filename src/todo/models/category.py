"""
TODO App - Category Data Model

This module defines the Category dataclass for grouping and organizing todos.
Categories allow users to organize tasks by project, work type, etc.
"""

from dataclasses import dataclass
from typing import Optional


@dataclass
class Category:
    """
    Represents a category for grouping todos.

    Each category has a unique name and optional color/description for identification.

    Attributes:
        name: Category name (required, unique, 1-50 chars)
        color: Optional color code for UI display (hex or color name)
        description: Optional description of category purpose (0-200 chars)
    """

    # Required field
    name: str

    # Optional fields
    color: Optional[str] = None
    description: str = ""

    def __post_init__(self):
        """Validate fields after initialization."""
        # Note: Full validation happens in Validator class
        pass


# Example usage:
"""
Example:
    Create a category:
    >>> cat = Category(name="Work", color="#0066CC", description="Work tasks")
    >>> print(cat.name)
    "Work"

    Create minimal category:
    >>> cat = Category(name="Personal")

    Serialize to dictionary:
    >>> from dataclasses import asdict
    >>> cat_dict = asdict(cat)
"""
