# Todo API Service

A RESTful API for Todo management built with FastAPI, following Spec-Driven Development methodology with in-memory storage.

## Features

- Create tasks with validation
- List all tasks
- Update task titles
- Toggle task completion status
- Delete tasks
- In-memory data storage (no database required)
- Auto-generated API documentation

## Prerequisites

- Python 3.9 or higher
- pip (Python package manager)

## Installation

1. Clone the repository (if applicable)

2. Navigate to the project directory:
   ```bash
   cd C:\TODO-APP
   ```

3. Install dependencies:
   ```bash
   pip install -e ".[dev]"
   ```

This will install:
- `fastapi` - Web framework for building APIs
- `uvicorn` - ASGI server for running FastAPI apps
- `pytest` - Testing framework
- `httpx` - HTTP client for testing

## Running the API

### Development Mode

Start the API server with auto-reload:

```bash
uvicorn src.main:app --reload --host 0.0.0.0 --port 8000
```

Or alternatively:

```bash
python -m uvicorn src.main:app --reload --host 0.0.0.0 --port 8000
```

### Production Mode

Run without auto-reload:

```bash
uvicorn src.main:app --host 0.0.0.0 --port 8000
```

### Accessing the API

Once the server is running:

- API endpoint: `http://localhost:8000`
- Interactive documentation (Swagger UI): `http://localhost:8000/docs`
- Alternative documentation (ReDoc): `http://localhost:8000/redoc`
- OpenAPI JSON schema: `http://localhost:8000/openapi.json`

## API Endpoints

### 1. Health Check

**Endpoint:** `GET /`

Check if the API is running.

**Response:**
```json
{
  "message": "Todo API Service is running",
  "status": "healthy",
  "version": "1.0.0"
}
```

### 2. Create a Task

**Endpoint:** `POST /tasks`

Create a new task with a title.

**Request Body:**
```json
{
  "title": "Buy groceries"
}
```

**Response (201 Created):**
```json
{
  "success": true,
  "task_id": 1
}
```

**Validation:**
- Title must not be empty
- Title must not be whitespace-only
- Title is automatically trimmed of leading/trailing whitespace

**Error (422 Unprocessable Entity):**
```json
{
  "detail": "Title cannot be empty or whitespace-only"
}
```

### 3. List All Tasks

**Endpoint:** `GET /tasks`

Retrieve all tasks with their IDs, titles, and completion status.

**Response (200 OK):**
```json
{
  "tasks": [
    {
      "id": 1,
      "title": "Buy groceries",
      "completed": false
    },
    {
      "id": 2,
      "title": "Call mom",
      "completed": true
    }
  ]
}
```

### 4. Update Task Title

**Endpoint:** `PUT /tasks/{id}`

Update the title of an existing task.

**Parameters:**
- `id` (path): Task ID to update

**Request Body:**
```json
{
  "title": "Buy groceries and milk"
}
```

**Response (200 OK):**
```json
{
  "success": true
}
```

**Errors:**
- 404 Not Found: Task ID does not exist
- 422 Unprocessable Entity: Title is empty or whitespace-only

### 5. Toggle Task Completion

**Endpoint:** `PATCH /tasks/{id}/toggle`

Switch the completion status of a task between true and false.

**Parameters:**
- `id` (path): Task ID to toggle

**Response (200 OK):**
```json
{
  "completed": true
}
```

**Error (404 Not Found):**
```json
{
  "detail": "Task with ID 999 not found"
}
```

### 6. Delete a Task

**Endpoint:** `DELETE /tasks/{id}`

Remove a task from the task list.

**Parameters:**
- `id` (path): Task ID to delete

**Response (200 OK):**
```json
{
  "success": true
}
```

**Error (404 Not Found):**
```json
{
  "detail": "Task with ID 999 not found"
}
```

## Example Requests

### Using curl

#### Create a task
```bash
curl -X POST http://localhost:8000/tasks \
  -H "Content-Type: application/json" \
  -d "{\"title\": \"Buy groceries\"}"
```

#### List all tasks
```bash
curl -X GET http://localhost:8000/tasks
```

#### Update a task title
```bash
curl -X PUT http://localhost:8000/tasks/1 \
  -H "Content-Type: application/json" \
  -d "{\"title\": \"Buy groceries and milk\"}"
```

#### Toggle task completion
```bash
curl -X PATCH http://localhost:8000/tasks/1/toggle
```

#### Delete a task
```bash
curl -X DELETE http://localhost:8000/tasks/1
```

### Using HTTPie (easier to read)

#### Create a task
```bash
http POST localhost:8000/tasks title="Buy groceries"
```

#### List all tasks
```bash
http GET localhost:8000/tasks
```

#### Update a task title
```bash
http PUT localhost:8000/tasks/1 title="Buy groceries and milk"
```

#### Toggle task completion
```bash
http PATCH localhost:8000/tasks/1/toggle
```

#### Delete a task
```bash
http DELETE localhost:8000/tasks/1
```

### Using Python requests

```python
import requests

# Create a task
response = requests.post(
    "http://localhost:8000/tasks",
    json={"title": "Buy groceries"}
)
print(response.json())  # {'success': True, 'task_id': 1}

# List all tasks
response = requests.get("http://localhost:8000/tasks")
print(response.json())  # {'tasks': [...]}

# Update a task
response = requests.put(
    "http://localhost:8000/tasks/1",
    json={"title": "Buy groceries and milk"}
)
print(response.json())  # {'success': True}

# Toggle completion
response = requests.patch("http://localhost:8000/tasks/1/toggle")
print(response.json())  # {'completed': True}

# Delete a task
response = requests.delete("http://localhost:8000/tasks/1")
print(response.json())  # {'success': True}
```

## Testing

Run all tests with pytest:

```bash
python -m pytest tests/test_tasks.py -v
```

Run tests with coverage:

```bash
python -m pytest tests/test_tasks.py --cov=src --cov-report=html
```

Run a specific test class:

```bash
python -m pytest tests/test_tasks.py::TestCreateTask -v
```

Run a specific test:

```bash
python -m pytest tests/test_tasks.py::TestCreateTask::test_create_task_success -v
```

## Project Structure

```
C:\TODO-APP\
├── src/
│   ├── main.py                 # FastAPI application with all endpoints
│   ├── models/
│   │   ├── __init__.py
│   │   └── task.py           # Pydantic models (Task, Request/Response schemas)
│   └── api/
│       ├── __init__.py
│       └── dependencies.py    # In-memory storage and helper functions
├── tests/
│   ├── __init__.py
│   ├── conftest.py           # Test fixtures
│   └── test_tasks.py        # Comprehensive endpoint tests
├── specs/
│   └── 1-todo-api-service/  # Feature specification and design documents
├── pyproject.toml           # Project dependencies and configuration
└── README.md               # This file
```

## Architecture

### Three-Layer Architecture

1. **Models Layer** (`src/models/task.py`)
   - Pydantic schemas for request/response validation
   - Data models with field validators
   - Type definitions for all inputs/outputs

2. **API Layer** (`src/main.py`)
   - FastAPI endpoint definitions
   - Business logic implementation
   - Request/response handling
   - Error management

3. **Storage Layer** (in `src/main.py`)
   - In-memory task storage using Python dictionaries
   - Helper functions for data access
   - ID auto-incrementing mechanism

### In-Memory Storage

Tasks are stored in memory using:
- `tasks: Dict[int, Task]` - Dictionary mapping task IDs to Task objects
- `next_id: int` - Auto-incrementing counter for unique IDs

**Important:** All data is lost when the application restarts. This is intentional per the project's in-memory simplicity principle.

## Validation Rules

### Title Validation
- Must not be empty string (`""`)
- Must not be whitespace-only (`"   "`)
- Automatically trimmed of leading/trailing whitespace
- Applied to both creation and update operations

### Task ID Validation
- Must be a positive integer
- Must exist in storage (for update/toggle/delete operations)
- Returns 404 for non-existent IDs

## HTTP Status Codes

| Status Code | Description | Usage |
|------------|-------------|---------|
| 200 | OK | Successful GET, PUT, PATCH, DELETE operations |
| 201 | Created | Successful POST (task creation) |
| 404 | Not Found | Task ID does not exist |
| 422 | Unprocessable Entity | Validation error (empty/whitespace title) |

## Error Responses

All error responses follow the format:

```json
{
  "detail": "Descriptive error message"
}
```

Example error messages:
- `"Task with ID 999 not found"`
- `"Title cannot be empty or whitespace-only"`

## Development Notes

### Adding New Endpoints

1. Define Pydantic request/response models in `src/models/task.py`
2. Implement the endpoint in `src/main.py`
3. Add comprehensive tests in `tests/test_tasks.py`
4. Run tests to verify functionality
5. Update this README with the new endpoint

### Running in Different Environments

#### Development (with auto-reload):
```bash
uvicorn src.main:app --reload
```

#### Production (without auto-reload):
```bash
uvicorn src.main:app --workers 4
```

#### Custom host and port:
```bash
uvicorn src.main:app --host 0.0.0.0 --port 8080
```

### Testing the API

1. Start the server in one terminal
2. Use curl, HTTPie, or Postman in another terminal
3. Or use the interactive Swagger UI at `http://localhost:8000/docs`

## Success Criteria

- All 5 endpoints implemented and functional (GET, POST, PUT, PATCH, DELETE)
- Input validation for non-empty titles works correctly
- 404 errors returned for non-existent task IDs
- All 27 tests pass
- API documentation accessible at `/docs`
- Clean, maintainable code following constitutional principles

## Troubleshooting

### Port Already in Use

If you see `OSError: [Errno 48] Address already in use`, run:

```bash
# Windows
netstat -ano | findstr :8000
taskkill /PID <PID> /F

# Linux/Mac
lsof -ti:8000 | xargs kill -9
```

### Import Errors

Ensure you're in the project directory and dependencies are installed:

```bash
cd C:\TODO-APP
pip install -e ".[dev]"
```

### Tests Not Found

Make sure you're running pytest from the project root:

```bash
cd C:\TODO-APP
python -m pytest tests/test_tasks.py -v
```

## License

MIT License

## Support

For issues or questions, please refer to the project's issue tracker or documentation.

## Related Documentation

- [Feature Specification](specs/1-todo-api-service/spec.md) - Complete feature requirements
- [Implementation Plan](specs/1-todo-api-service/plan.md) - Architecture decisions
- [Data Model](specs/1-todo-api-service/data-model.md) - Entity definitions
- [API Contracts](specs/1-todo-api-service/contracts/) - OpenAPI specification
- [Constitution](.specify/memory/constitution.md) - Project principles and standards
