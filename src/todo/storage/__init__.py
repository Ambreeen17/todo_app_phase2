"""
TODO App - Storage Package

Exports storage backends and factory.

Usage:
    from src.todo.storage import StorageBackend, JSONStorage, StorageFactory

    storage = StorageFactory.create("json")
    storage.initialize()
"""

from src.todo.storage.base import StorageBackend
from src.todo.storage.json_storage import JSONStorage
from src.todo.storage.factory import StorageFactory

__all__ = [
    "StorageBackend",
    "JSONStorage",
    "StorageFactory",
]
