"""
TODO App - Custom Exception Hierarchy

Defines all custom exceptions used throughout the application.
This exception hierarchy allows callers to catch specific error types
and handle them appropriately.

Exception Hierarchy:
    TodoAppException (base for all custom exceptions)
    ├── ValidationError (invalid input data)
    ├── NotFoundError (resource doesn't exist)
    ├── StorageError (persistence operation failed)
    └── ConfigurationError (setup/config problem)
"""


class TodoAppException(Exception):
    """
    Base exception class for all TODO App exceptions.

    All custom exceptions inherit from this, allowing callers to:
    1. Catch all app-specific errors with: except TodoAppException
    2. Catch specific errors with: except ValidationError, NotFoundError, etc.
    """

    pass


class ValidationError(TodoAppException):
    """
    Raised when input data fails validation.

    Examples:
    - Title is empty or too long
    - Priority is not High/Medium/Low
    - Date format is invalid
    - Date is in the past
    """

    pass


class NotFoundError(TodoAppException):
    """
    Raised when a requested resource cannot be found.

    Examples:
    - Todo with given ID doesn't exist
    - Category with given name doesn't exist
    """

    pass


class StorageError(TodoAppException):
    """
    Raised when a storage operation fails.

    Examples:
    - Cannot create data directory
    - JSON file is corrupted
    - SQLite database connection fails
    - Write permission denied
    """

    pass


class ConfigurationError(TodoAppException):
    """
    Raised when configuration is invalid or setup fails.

    Examples:
    - Unknown storage backend
    - Invalid config file format
    - Data directory doesn't exist and can't be created
    """

    pass


# Example usage:
"""
Example:
    try:
        service.add_todo(title="")
    except ValidationError as e:
        print(f"Invalid input: {e}")

    try:
        service.get_todo("nonexistent-id")
    except NotFoundError as e:
        print(f"Not found: {e}")

    try:
        backend = StorageFactory.create("unknown")
    except ConfigurationError as e:
        print(f"Config error: {e}")
"""
