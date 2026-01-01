"""
TODO App - Todo Service

Core service for todo CRUD operations.

TodoService is the business logic layer that:
1. Validates all input data (using Validator)
2. Manages todo creation, retrieval, update, deletion
3. Handles todo completion
4. Uses storage backend to persist data (abstracted away)
5. Uses FilterManager for filtering/sorting

Design Pattern: Service Pattern
- TodoService is the domain service
- Uses dependency injection (storage backend passed in)
- Returns domain objects (Todo)
- Raises domain exceptions (ValidationError, NotFoundError, etc.)
"""

from typing import List, Optional

from src.todo.models import Todo
from src.todo.models.exceptions import ValidationError, NotFoundError
from src.todo.core.validator import Validator
from src.todo.core.filter_manager import FilterManager
from src.todo.storage.base import StorageBackend


class TodoService:
    """
    Service for todo operations.

    Handles all business logic for creating, reading, updating, and deleting todos.
    Uses injected storage backend for persistence (any backend works).

    Attributes:
        storage: Storage backend instance for persistence
    """

    def __init__(self, storage: StorageBackend):
        """
        Initialize TodoService with a storage backend.

        Args:
            storage: StorageBackend instance (JSONStorage, SQLiteStorage, etc.)
        """
        self.storage = storage

    def add_todo(
        self,
        title: str,
        description: str = "",
        category: str = "General",
        priority: str = "Medium",
        due_date: Optional[str] = None,
    ) -> Todo:
        """
        Create a new todo.

        Validates all inputs before creating. Automatically:
        - Generates UUID v4 id
        - Sets created_at to current UTC time
        - Sets updated_at to current UTC time
        - Sets status to "pending"

        Args:
            title: Todo title (required, 1-500 chars)
            description: Detailed description (optional, 0-2000 chars)
            category: Category name (optional, default: "General")
            priority: Priority level (optional, default: "Medium")
            due_date: Due date in YYYY-MM-DD format (optional)

        Returns:
            Todo: Created todo object

        Raises:
            ValidationError: If any input is invalid
        """
        # Validate all inputs
        Validator.validate_title(title)
        Validator.validate_description(description)
        Validator.validate_category(category)
        Validator.validate_priority(priority)

        if due_date:
            Validator.validate_due_date(due_date)

        # Create todo (dataclass auto-generates id and timestamps)
        todo = Todo(
            title=title.strip(),
            description=description,
            category=category,
            priority=priority,
            due_date=due_date,
            status="pending",
        )

        # Persist to storage
        todos = self.storage.load_todos()
        todos.append(todo)
        self.storage.save_todos(todos)

        return todo

    def list_todos(self) -> List[Todo]:
        """
        Get all todos.

        Returns:
            List[Todo]: All todos in creation order
        """
        return self.storage.load_todos()

    def list_todos_filtered(
        self,
        status: Optional[str] = None,
        category: Optional[str] = None,
        priority: Optional[str] = None,
        overdue_only: bool = False,
        sort_by: Optional[str] = None,
    ) -> List[Todo]:
        """
        Get todos with filtering and sorting.

        Applies filters and sorting using FilterManager.

        Args:
            status: "pending", "completed", "all", or None (all)
            category: Category name or None (all)
            priority: "High", "Medium", "Low", or None (all)
            overdue_only: If True, filter to overdue only
            sort_by: "due", "priority", "created", "category", or None

        Returns:
            List[Todo]: Filtered and sorted todos
        """
        todos = self.storage.load_todos()
        return FilterManager.apply_filters(
            todos,
            status=status,
            category=category,
            priority=priority,
            overdue_only=overdue_only,
            sort_by=sort_by,
        )

    def get_todo(self, id: str) -> Todo:
        """
        Get a specific todo by ID.

        Args:
            id: Todo ID (UUID)

        Returns:
            Todo: Found todo object

        Raises:
            NotFoundError: If todo doesn't exist
        """
        todos = self.storage.load_todos()

        for todo in todos:
            if todo.id == id:
                return todo

        # Not found
        raise NotFoundError(f"Todo with ID '{id}' not found")

    def delete_todo(self, id: str) -> None:
        """
        Delete a todo by ID.

        Args:
            id: Todo ID (UUID)

        Raises:
            NotFoundError: If todo doesn't exist
        """
        todos = self.storage.load_todos()

        # Find and remove todo
        original_count = len(todos)
        todos = [t for t in todos if t.id != id]

        if len(todos) == original_count:
            # Todo wasn't found
            raise NotFoundError(f"Todo with ID '{id}' not found")

        # Save updated list
        self.storage.save_todos(todos)

    def update_todo(self, id: str, **kwargs) -> Todo:
        """
        Update specific fields of a todo.

        Only provided fields are updated. Other fields preserve their values.
        Automatically updates updated_at timestamp.
        Does NOT change created_at or completed_at.

        Args:
            id: Todo ID (UUID)
            **kwargs: Fields to update (title, description, category, priority, due_date)

        Returns:
            Todo: Updated todo object

        Raises:
            NotFoundError: If todo doesn't exist
            ValidationError: If any new value is invalid
        """
        # Get existing todo
        todo = self.get_todo(id)

        # Validate new values if provided
        if "title" in kwargs:
            Validator.validate_title(kwargs["title"])

        if "description" in kwargs:
            Validator.validate_description(kwargs["description"])

        if "category" in kwargs:
            Validator.validate_category(kwargs["category"])

        if "priority" in kwargs:
            Validator.validate_priority(kwargs["priority"])

        if "due_date" in kwargs and kwargs["due_date"]:
            Validator.validate_due_date(kwargs["due_date"])

        # Update fields
        for key, value in kwargs.items():
            if hasattr(todo, key):
                if key == "title" and value:
                    setattr(todo, key, value.strip())
                else:
                    setattr(todo, key, value)

        # Update timestamp
        from datetime import datetime, timezone
        todo.updated_at = datetime.now(timezone.utc).isoformat(
            timespec='seconds'
        ).replace('+00:00', 'Z')

        # Save updated list
        todos = self.storage.load_todos()
        todos = [t if t.id != id else todo for t in todos]
        self.storage.save_todos(todos)

        return todo

    def complete_todo(self, id: str) -> Todo:
        """
        Mark a todo as completed.

        Sets status to "completed" and sets completed_at timestamp.
        Updates updated_at timestamp.

        Args:
            id: Todo ID (UUID)

        Returns:
            Todo: Updated todo object

        Raises:
            NotFoundError: If todo doesn't exist
            ValidationError: If todo is already completed
        """
        todo = self.get_todo(id)

        if todo.status == "completed":
            raise ValidationError(
                f"Todo '{todo.title}' is already completed"
            )

        # Update status and timestamps
        from datetime import datetime, timezone
        now = datetime.now(timezone.utc).isoformat(
            timespec='seconds'
        ).replace('+00:00', 'Z')

        todo.status = "completed"
        todo.completed_at = now
        todo.updated_at = now

        # Save updated list
        todos = self.storage.load_todos()
        todos = [t if t.id != id else todo for t in todos]
        self.storage.save_todos(todos)

        return todo


# Example usage:
"""
Example:
    from src.todo.storage.json_storage import JSONStorage
    from src.todo.core.todo_service import TodoService

    # Create service
    storage = JSONStorage()
    storage.initialize()
    service = TodoService(storage)

    # Add todo
    todo = service.add_todo(
        title="Buy milk",
        priority="High",
        due_date="2025-01-15"
    )
    print(f"Created: {todo.title}")

    # List todos
    todos = service.list_todos()
    print(f"Total: {len(todos)}")

    # Complete todo
    completed = service.complete_todo(todo.id)
    print(f"Status: {completed.status}")

    # Filter todos
    pending = service.list_todos_filtered(status="pending")
    print(f"Pending: {len(pending)}")
"""
