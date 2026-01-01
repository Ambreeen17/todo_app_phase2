"""
Task data models for Todo API Service.

This module defines Pydantic models for task validation and serialization.
"""

from typing import List
from pydantic import BaseModel, Field, field_validator


class Task(BaseModel):
    """
    Represents a single todo item.

    Attributes:
        id: Unique identifier for the task (auto-assigned by system)
        title: User-provided task description (trimmed of whitespace)
        completed: Indicates if the task is done (defaults to False)

    Validation Rules:
        - id must be a positive integer
        - title must not be empty or whitespace-only after trimming
        - completed must be a boolean value
    """

    id: int = Field(..., description="Unique identifier for the task", gt=0)
    title: str = Field(..., description="Task title (trimmed of leading/trailing whitespace)")
    completed: bool = Field(default=False, description="Indicates if the task is completed")

    @field_validator("title")
    @classmethod
    def title_must_not_be_empty_or_whitespace(cls, v: str) -> str:
        """
        Validate that title is not empty or whitespace-only.

        Args:
            v: The title value to validate

        Returns:
            The trimmed title

        Raises:
            ValueError: If title is empty or whitespace-only after trimming
        """
        title = v.strip()
        if not title:
            raise ValueError("Title cannot be empty or whitespace-only")
        return title


class CreateTaskRequest(BaseModel):
    """
    Request model for creating a new task.

    Attributes:
        title: Title for the new task (must not be empty or whitespace-only)
    """

    title: str = Field(..., description="Title for the new task (must not be empty or whitespace-only)")

    @field_validator("title")
    @classmethod
    def title_must_not_be_empty_or_whitespace(cls, v: str) -> str:
        """
        Validate that title is not empty or whitespace-only.

        Args:
            v: The title value to validate

        Returns:
            The trimmed title

        Raises:
            ValueError: If title is empty or whitespace-only after trimming
        """
        title = v.strip()
        if not title:
            raise ValueError("Title cannot be empty or whitespace-only")
        return title


class UpdateTaskRequest(BaseModel):
    """
    Request model for updating an existing task's title.

    Attributes:
        title: New title for the task (must not be empty or whitespace-only)
    """

    title: str = Field(..., description="New title for the task (must not be empty or whitespace-only)")

    @field_validator("title")
    @classmethod
    def title_must_not_be_empty_or_whitespace(cls, v: str) -> str:
        """
        Validate that title is not empty or whitespace-only.

        Args:
            v: The title value to validate

        Returns:
            The trimmed title

        Raises:
            ValueError: If title is empty or whitespace-only after trimming
        """
        title = v.strip()
        if not title:
            raise ValueError("Title cannot be empty or whitespace-only")
        return title


class TaskListResponse(BaseModel):
    """
    Response model for listing all tasks.

    Attributes:
        tasks: Array of all tasks in the system
    """

    tasks: List[Task] = Field(..., description="Array of all tasks")


class CreateTaskResponse(BaseModel):
    """
    Response model for successful task creation.

    Attributes:
        success: Always true when task is created successfully
        task_id: The assigned unique identifier for the new task
    """

    success: bool = Field(default=True, description="Indicates if task was created successfully")
    task_id: int = Field(..., description="The assigned unique identifier for the new task")


class SuccessResponse(BaseModel):
    """
    Response model for successful operations without additional data.

    Used for PUT (update) and DELETE operations.

    Attributes:
        success: Always true when operation completes successfully
    """

    success: bool = Field(default=True, description="Indicates if operation completed successfully")


class ToggleTaskResponse(BaseModel):
    """
    Response model for toggling task completion.

    Attributes:
        completed: New completion status after toggle
    """

    completed: bool = Field(..., description="New completion status after toggle")


class ErrorResponse(BaseModel):
    """
    Response model for error conditions.

    Attributes:
        detail: Descriptive error message explaining what went wrong
    """

    detail: str = Field(..., description="Descriptive error message")
