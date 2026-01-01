"""
TODO App - Filtering and Sorting

FilterManager provides static methods for filtering and sorting todos.

Design:
- All filtering/sorting is done in-memory (works with any storage backend)
- Methods are composable (can apply multiple filters sequentially)
- Sorting is separate from filtering (can combine both)

Supported Filters:
    - status: "pending", "completed", "all"
    - category: specific category name
    - priority: "High", "Medium", "Low"
    - overdue: due_date < today and status == pending

Supported Sort Orders:
    - due: By due date (nearest first, no due date last)
    - priority: By priority (High > Medium > Low)
    - created: By creation time (newest first)
    - category: Alphabetically by category
"""

from datetime import date
from typing import List, Optional

from src.todo.models import Todo


class FilterManager:
    """
    Static utility class for filtering and sorting todos.

    All methods are static. Methods accept a list of todos and return
    a filtered/sorted list. Original list is not modified.
    """

    @staticmethod
    def filter_by_status(todos: List[Todo], status: str) -> List[Todo]:
        """
        Filter todos by status.

        Args:
            todos: List of todos to filter
            status: "pending", "completed", or "all"

        Returns:
            List[Todo]: Filtered list
        """
        if status == "all":
            return list(todos)  # Return copy
        elif status == "pending":
            return [t for t in todos if t.status == "pending"]
        elif status == "completed":
            return [t for t in todos if t.status == "completed"]
        else:
            return list(todos)

    @staticmethod
    def filter_by_category(todos: List[Todo], category: str) -> List[Todo]:
        """
        Filter todos by category.

        Args:
            todos: List of todos to filter
            category: Category name to match

        Returns:
            List[Todo]: Todos in specified category
        """
        return [t for t in todos if t.category == category]

    @staticmethod
    def filter_by_priority(todos: List[Todo], priority: str) -> List[Todo]:
        """
        Filter todos by priority.

        Args:
            todos: List of todos to filter
            priority: "High", "Medium", or "Low"

        Returns:
            List[Todo]: Todos with specified priority
        """
        return [t for t in todos if t.priority == priority]

    @staticmethod
    def filter_overdue(todos: List[Todo]) -> List[Todo]:
        """
        Filter to only overdue todos.

        Overdue = due_date < today and status == pending

        Args:
            todos: List of todos to filter

        Returns:
            List[Todo]: Overdue todos only
        """
        today = date.today()
        overdue = []

        for todo in todos:
            if todo.due_date and todo.status == "pending":
                try:
                    due_date_obj = date.fromisoformat(todo.due_date)
                    if due_date_obj < today:
                        overdue.append(todo)
                except ValueError:
                    # Invalid date format, skip
                    pass

        return overdue

    @staticmethod
    def sort_by_due_date(todos: List[Todo]) -> List[Todo]:
        """
        Sort todos by due date.

        Todos without due date appear at the end.
        Todos with due date are sorted ascending (nearest first).

        Args:
            todos: List of todos to sort

        Returns:
            List[Todo]: Sorted list
        """

        def sort_key(todo):
            # Todos without due date get None, which sorts to end
            if todo.due_date is None:
                return ("Z", "")  # Sort to end
            else:
                return ("A", todo.due_date)  # Sort by date

        return sorted(todos, key=sort_key)

    @staticmethod
    def sort_by_priority(todos: List[Todo]) -> List[Todo]:
        """
        Sort todos by priority.

        Order: High > Medium > Low

        Args:
            todos: List of todos to sort

        Returns:
            List[Todo]: Sorted by priority (High first)
        """
        priority_order = {"High": 0, "Medium": 1, "Low": 2}

        def sort_key(todo):
            return priority_order.get(todo.priority, 999)

        return sorted(todos, key=sort_key)

    @staticmethod
    def sort_by_created(todos: List[Todo]) -> List[Todo]:
        """
        Sort todos by creation time.

        Newest (most recently created) first.

        Args:
            todos: List of todos to sort

        Returns:
            List[Todo]: Sorted by created_at (newest first)
        """
        return sorted(todos, key=lambda t: t.created_at, reverse=True)

    @staticmethod
    def sort_by_category(todos: List[Todo]) -> List[Todo]:
        """
        Sort todos by category name.

        Alphabetical order.

        Args:
            todos: List of todos to sort

        Returns:
            List[Todo]: Sorted alphabetically by category
        """
        return sorted(todos, key=lambda t: t.category)

    @staticmethod
    def apply_filters(
        todos: List[Todo],
        status: Optional[str] = None,
        category: Optional[str] = None,
        priority: Optional[str] = None,
        overdue_only: bool = False,
        sort_by: Optional[str] = None,
    ) -> List[Todo]:
        """
        Apply multiple filters and sorting in sequence.

        Filters are applied in order:
        1. Status filter
        2. Category filter
        3. Priority filter
        4. Overdue filter (if enabled)
        Then sorting is applied (if specified).

        Args:
            todos: List of todos to filter
            status: "pending", "completed", "all", or None (all)
            category: Category name or None (all)
            priority: "High", "Medium", "Low", or None (all)
            overdue_only: If True, filter to overdue only
            sort_by: "due", "priority", "created", "category", or None

        Returns:
            List[Todo]: Filtered and sorted list
        """
        # Start with all todos
        result = list(todos)

        # Apply filters in sequence
        if status:
            result = FilterManager.filter_by_status(result, status)

        if category:
            result = FilterManager.filter_by_category(result, category)

        if priority:
            result = FilterManager.filter_by_priority(result, priority)

        if overdue_only:
            result = FilterManager.filter_overdue(result)

        # Apply sort (default is by due date)
        if sort_by == "priority":
            result = FilterManager.sort_by_priority(result)
        elif sort_by == "created":
            result = FilterManager.sort_by_created(result)
        elif sort_by == "category":
            result = FilterManager.sort_by_category(result)
        else:  # Default to due date sort
            result = FilterManager.sort_by_due_date(result)

        return result


# Example usage:
"""
Example:
    from src.todo.models import Todo

    todos = [
        Todo(title="Buy milk", priority="High", status="pending"),
        Todo(title="Call mom", priority="Low", status="completed"),
        Todo(title="Work", priority="Medium", status="pending"),
    ]

    # Filter by status
    pending = FilterManager.filter_by_status(todos, "pending")
    # Returns: [Buy milk, Work]

    # Sort by priority
    sorted_todos = FilterManager.sort_by_priority(todos)
    # Returns: [Buy milk (High), Work (Medium), Call mom (Low)]

    # Apply multiple filters
    result = FilterManager.apply_filters(
        todos,
        status="pending",
        sort_by="priority"
    )
    # Returns: [Buy milk, Work] sorted by priority
"""
