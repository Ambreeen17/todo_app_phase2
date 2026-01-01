"""
TODO App - Storage Backend Factory

Factory for creating storage backend instances.

Design Pattern: Factory Pattern
- Creates appropriate storage backend based on backend name
- Encapsulates backend selection logic
- Allows adding new backends without changing caller code

Supported Backends:
    - "json": File-based JSON storage (default)
    - "sqlite": (Will be added in Phase 3)
"""

from src.todo.models.exceptions import ConfigurationError
from src.todo.storage.base import StorageBackend
from src.todo.storage.json_storage import JSONStorage


class StorageFactory:
    """
    Factory for creating storage backend instances.

    Use this factory instead of directly instantiating storage classes
    to allow easy switching between backends.
    """

    # Supported backend implementations
    BACKENDS = {
        "json": JSONStorage,
        # "sqlite": SQLiteStorage,  # To be added in Phase 3
    }

    @staticmethod
    def create(backend: str, data_dir: str = None) -> StorageBackend:
        """
        Create a storage backend instance.

        Args:
            backend: Backend name ("json", "sqlite", etc.)
            data_dir: Optional directory for storing data.
                     Defaults to ~/.todo-app/ if None.

        Returns:
            StorageBackend: Instance of the requested backend

        Raises:
            ConfigurationError: If backend is unknown or unavailable

        Example:
            storage = StorageFactory.create("json")
            storage.initialize()
        """
        # Normalize backend name
        backend_lower = backend.lower().strip()

        # Check if backend is supported
        if backend_lower not in StorageFactory.BACKENDS:
            available = ", ".join(StorageFactory.BACKENDS.keys())
            raise ConfigurationError(
                f"Unknown storage backend '{backend}'. "
                f"Available backends: {available}"
            )

        # Get the backend class
        backend_class = StorageFactory.BACKENDS[backend_lower]

        # Create and return instance
        if data_dir:
            return backend_class(data_dir=data_dir)
        else:
            return backend_class()

    @staticmethod
    def get_available_backends() -> list:
        """
        Get list of available backend names.

        Returns:
            list: List of available backend names
        """
        return list(StorageFactory.BACKENDS.keys())


# Example usage:
"""
Example:
    from src.todo.storage.factory import StorageFactory

    # Create JSON storage
    storage = StorageFactory.create("json")
    storage.initialize()
    todos = storage.load_todos()

    # Try invalid backend
    try:
        storage = StorageFactory.create("mongodb")
    except ConfigurationError as e:
        print(f"Error: {e}")
        # Error: Unknown storage backend 'mongodb'.
        # Available backends: json

    # Get available backends
    backends = StorageFactory.get_available_backends()
    print(backends)  # ['json']
"""
