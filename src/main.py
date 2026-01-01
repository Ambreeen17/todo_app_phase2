"""
Todo API Service - Main Application Entry Point

FastAPI application providing RESTful endpoints for todo management.
Follows Spec-Driven Development with in-memory storage.
"""

from typing import Dict
from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel, Field, field_validator


# ============================================================================
# Pydantic Models
# ============================================================================

class Task(BaseModel):
    """
    Represents a single todo item.

    Attributes:
        id: Unique identifier for the task (auto-assigned by system)
        title: User-provided task description (trimmed of whitespace)
        completed: Indicates if the task is done (defaults to False)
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

    tasks: list[Task] = Field(..., description="Array of all tasks")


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


# ============================================================================
# In-Memory Storage
# ============================================================================

# Global in-memory storage
tasks: Dict[int, Task] = {}

# Global ID counter for auto-incrementing task IDs
next_id: int = 1


def get_task_by_id(task_id: int) -> Task | None:
    """
    Retrieve a task by its ID.

    Args:
        task_id: The unique identifier of the task to retrieve

    Returns:
        The Task object if found, None otherwise
    """
    return tasks.get(task_id)


def task_exists(task_id: int) -> bool:
    """
    Check if a task with the given ID exists.

    Args:
        task_id: The unique identifier to check

    Returns:
        True if task exists, False otherwise
    """
    return task_id in tasks


def get_all_tasks() -> Dict[int, Task]:
    """
    Retrieve all tasks from storage.

    Returns:
        Dictionary of all tasks (ID to Task mapping)
    """
    return tasks.copy()


def clear_all_tasks() -> None:
    """
    Clear all tasks from storage and reset ID counter.

    This is primarily used for testing purposes.
    """
    global tasks, next_id
    tasks.clear()
    next_id = 1


# ============================================================================
# FastAPI Application
# ============================================================================

# Create FastAPI application instance
app = FastAPI(
    title="Todo API Service",
    description="RESTful API for Todo management with in-memory storage",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc",
    openapi_url="/openapi.json",
)


@app.get(
    "/",
    summary="Health check endpoint",
    description="Returns a simple health check response to verify the API is running",
    tags=["Health"],
)
def health_check():
    """
    Health check endpoint to verify the API is running.

    Returns:
        Dictionary with a welcome message and status
    """
    return {
        "message": "Todo API Service is running",
        "status": "healthy",
        "version": "1.0.0",
    }


@app.post(
    "/tasks",
    response_model=CreateTaskResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Add a new task",
    description="Create a new task with a non-empty title. The task will be assigned a unique ID and completion status defaults to False.",
    responses={
        201: {"description": "Task created successfully"},
        422: {"description": "Validation error (empty or whitespace-only title)"},
    },
    tags=["Tasks"],
)
def create_task(request: CreateTaskRequest):
    """
    Create a new task.

    Args:
        request: CreateTaskRequest with title (must not be empty or whitespace-only)

    Returns:
        CreateTaskResponse with success=True and the assigned task_id

    Raises:
        HTTPException: 422 if title is empty or whitespace-only (handled by Pydantic)
    """
    global next_id

    # Create new task with auto-generated ID and default completed=False
    task = Task(
        id=next_id,
        title=request.title,
        completed=False,
    )

    # Store task and increment ID counter
    tasks[next_id] = task
    task_id = next_id
    next_id += 1

    return CreateTaskResponse(success=True, task_id=task_id)


@app.get(
    "/tasks",
    response_model=TaskListResponse,
    status_code=status.HTTP_200_OK,
    summary="List all tasks",
    description="Retrieve all tasks with their IDs, titles, and completion status",
    responses={
        200: {"description": "Successfully retrieved all tasks"},
    },
    tags=["Tasks"],
)
def list_tasks():
    """
    Retrieve all tasks from storage.

    Returns:
        TaskListResponse containing a list of all tasks
    """
    task_list = list(get_all_tasks().values())
    return TaskListResponse(tasks=task_list)


@app.put(
    "/tasks/{task_id}",
    response_model=SuccessResponse,
    status_code=status.HTTP_200_OK,
    summary="Update task title",
    description="Update the title of an existing task. The task ID remains unchanged.",
    responses={
        200: {"description": "Task title updated successfully"},
        404: {"description": "Task not found"},
        422: {"description": "Validation error (empty or whitespace-only title)"},
    },
    tags=["Tasks"],
)
def update_task_title(task_id: int, request: UpdateTaskRequest):
    """
    Update the title of an existing task.

    Args:
        task_id: Unique identifier of the task to update
        request: UpdateTaskRequest with new title (must not be empty or whitespace-only)

    Returns:
        SuccessResponse with success=True

    Raises:
        HTTPException: 404 if task_id does not exist
        HTTPException: 422 if title is empty or whitespace-only (handled by Pydantic)
    """
    if not task_exists(task_id):
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Task with ID {task_id} not found",
        )

    # Update task title
    tasks[task_id].title = request.title

    return SuccessResponse(success=True)


@app.patch(
    "/tasks/{task_id}/toggle",
    response_model=ToggleTaskResponse,
    status_code=status.HTTP_200_OK,
    summary="Toggle task completion",
    description="Switch the completion status of a task between True and False",
    responses={
        200: {"description": "Task completion status toggled successfully"},
        404: {"description": "Task not found"},
    },
    tags=["Tasks"],
)
def toggle_task_completion(task_id: int):
    """
    Toggle the completion status of a task.

    Args:
        task_id: Unique identifier of the task to toggle

    Returns:
        ToggleTaskResponse with the new completion status

    Raises:
        HTTPException: 404 if task_id does not exist
    """
    if not task_exists(task_id):
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Task with ID {task_id} not found",
        )

    # Toggle completion status
    tasks[task_id].completed = not tasks[task_id].completed

    return ToggleTaskResponse(completed=tasks[task_id].completed)


@app.delete(
    "/tasks/{task_id}",
    response_model=SuccessResponse,
    status_code=status.HTTP_200_OK,
    summary="Delete a task",
    description="Remove a task from the task list",
    responses={
        200: {"description": "Task deleted successfully"},
        404: {"description": "Task not found"},
    },
    tags=["Tasks"],
)
def delete_task(task_id: int):
    """
    Delete a task from storage.

    Args:
        task_id: Unique identifier of the task to delete

    Returns:
        SuccessResponse with success=True

    Raises:
        HTTPException: 404 if task_id does not exist
    """
    if not task_exists(task_id):
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Task with ID {task_id} not found",
        )

    # Delete task from storage
    del tasks[task_id]

    return SuccessResponse(success=True)


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="0.0.0.0", port=8000)
