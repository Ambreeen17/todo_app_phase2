"""
TODO App - Input Validation

Validator class with static methods for validating all input data.

Validation is separated from models and services to:
1. Keep models simple (just data structures)
2. Keep services focused on business logic
3. Provide clear error messages to users
4. Enable reuse across CLI and other interfaces

All validation methods raise ValidationError with descriptive messages.
"""

from datetime import date
from src.todo.models.exceptions import ValidationError


class Validator:
    """
    Static utility class for input validation.

    All methods are static (no instance state needed).
    Each method validates a single field and raises ValidationError
    with a descriptive message if validation fails.
    """

    @staticmethod
    def validate_title(title: str) -> None:
        """
        Validate todo title.

        Rules:
        - Must be non-empty (after stripping whitespace)
        - Must be <= 500 characters

        Args:
            title: Title string to validate

        Raises:
            ValidationError: If validation fails
        """
        if not title or not title.strip():
            raise ValidationError("Title is required and cannot be empty")

        if len(title) > 500:
            raise ValidationError(f"Title must be <= 500 characters (got {len(title)})")

    @staticmethod
    def validate_priority(priority: str) -> None:
        """
        Validate todo priority.

        Rules:
        - Must be exactly one of: "High", "Medium", "Low"
        - Case-sensitive

        Args:
            priority: Priority string to validate

        Raises:
            ValidationError: If not valid priority
        """
        valid_priorities = {"High", "Medium", "Low"}

        if priority not in valid_priorities:
            raise ValidationError(
                f"Priority must be one of: High, Medium, Low (got '{priority}')"
            )

    @staticmethod
    def validate_status(status: str) -> None:
        """
        Validate todo status.

        Rules:
        - Must be exactly one of: "pending", "completed"
        - Case-sensitive

        Args:
            status: Status string to validate

        Raises:
            ValidationError: If not valid status
        """
        valid_statuses = {"pending", "completed"}

        if status not in valid_statuses:
            raise ValidationError(
                f"Status must be one of: pending, completed (got '{status}')"
            )

    @staticmethod
    def validate_category(category: str) -> None:
        """
        Validate category name.

        Rules:
        - Must be non-empty (after stripping whitespace)
        - Must be <= 50 characters

        Args:
            category: Category name to validate

        Raises:
            ValidationError: If validation fails
        """
        if not category or not category.strip():
            raise ValidationError("Category name is required and cannot be empty")

        if len(category) > 50:
            raise ValidationError(
                f"Category name must be <= 50 characters (got {len(category)})"
            )

    @staticmethod
    def validate_due_date(due_date: str) -> None:
        """
        Validate due date.

        Rules:
        - Format must be YYYY-MM-DD
        - Date cannot be in the past (must be >= today)

        Args:
            due_date: Date string in YYYY-MM-DD format

        Raises:
            ValidationError: If format is invalid or date is in past
        """
        # Validate format
        try:
            due_date_obj = date.fromisoformat(due_date)
        except ValueError:
            raise ValidationError(
                f"Due date must be in YYYY-MM-DD format (got '{due_date}')"
            )

        # Validate not in past
        today = date.today()
        if due_date_obj < today:
            raise ValidationError(
                f"Due date cannot be in the past (got '{due_date}', today is '{today}')"
            )

    @staticmethod
    def validate_description(description: str) -> None:
        """
        Validate todo description.

        Rules:
        - Optional (can be empty)
        - Must be <= 2000 characters if provided

        Args:
            description: Description string to validate

        Raises:
            ValidationError: If validation fails
        """
        if len(description) > 2000:
            raise ValidationError(
                f"Description must be <= 2000 characters (got {len(description)})"
            )


# Example usage:
"""
Example:
    try:
        Validator.validate_title("")
    except ValidationError as e:
        print(f"Error: {e}")
        # Error: Title is required and cannot be empty

    try:
        Validator.validate_priority("Urgent")
    except ValidationError as e:
        print(f"Error: {e}")
        # Error: Priority must be one of: High, Medium, Low (got 'Urgent')

    try:
        Validator.validate_due_date("2020-01-01")
    except ValidationError as e:
        print(f"Error: {e}")
        # Error: Due date cannot be in the past (got '2020-01-01', today is '2025-01-10')
"""
