"""
API endpoints for Todo API Service.
"""

from .tasks import router as tasks_router

__all__ = ["tasks_router"]
