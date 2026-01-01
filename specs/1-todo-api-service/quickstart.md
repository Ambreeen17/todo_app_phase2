# Quick Start Guide

**Feature**: Todo API Service
**Branch**: 1-todo-api-service
**Last Updated**: 2026-01-01

---

## Prerequisites

- Python 3.9 or higher installed
- pip (Python package manager)
- Git (optional, for version control)

---

## Installation

### 1. Install Dependencies

```bash
pip install fastapi uvicorn pytest
```

**Dependencies**:
- `fastapi`: Web framework for building REST APIs
- `uvicorn`: ASGI server to run FastAPI applications
- `pytest`: Testing framework

### 2. Verify Installation

```bash
python --version  # Should show Python 3.9+
pip list | grep fastapi  # Should show fastapi installed
```

---

## Running the API

### Start the Development Server

```bash
# From project root
uvicorn src.main:app --reload
```

**Expected Output**:
```
INFO:     Uvicorn running on http://127.0.0.1:8000 (Press CTRL+C to quit)
INFO:     Started reloader process [12345] using StatReload
INFO:     Started server process [12346]
INFO:     Waiting for application startup.
INFO:     Application startup complete.
```

**Server Details**:
- URL: http://127.0.0.1:8000
- Auto-reload enabled (code changes trigger restart)
- Press CTRL+C to stop the server

---

## Accessing API Documentation

FastAPI automatically generates interactive API documentation:

### Swagger UI (Interactive)
- URL: http://127.0.0.1:8000/docs
- Features: Try out endpoints, view request/response schemas

### ReDoc (Alternative Documentation)
- URL: http://127.0.0.1:8000/redoc
- Features: Clean, single-page documentation view

### OpenAPI Schema (JSON)
- URL: http://127.0.0.1:8000/openapi.json
- Features: Raw OpenAPI 3.0 specification

---

## Testing the API

### Using cURL

#### 1. Create a Task (POST)

```bash
curl -X POST http://127.0.0.1:8000/tasks \
  -H "Content-Type: application/json" \
  -d '{"title": "Buy groceries"}'
```

**Expected Response** (201 Created):
```json
{
  "success": true,
  "task_id": 1
}
```

#### 2. List All Tasks (GET)

```bash
curl http://127.0.0.1:8000/tasks
```

**Expected Response** (200 OK):
```json
{
  "tasks": [
    {
      "id": 1,
      "title": "Buy groceries",
      "completed": false
    }
  ]
}
```

#### 3. Update Task Title (PUT)

```bash
curl -X PUT http://127.0.0.1:8000/tasks/1 \
  -H "Content-Type: application/json" \
  -d '{"title": "Buy groceries and milk"}'
```

**Expected Response** (200 OK):
```json
{
  "success": true
}
```

#### 4. Toggle Task Completion (PATCH)

```bash
curl -X PATCH http://127.0.0.1:8000/tasks/1/toggle
```

**Expected Response** (200 OK):
```json
{
  "completed": true
}
```

#### 5. Delete Task (DELETE)

```bash
curl -X DELETE http://127.0.0.1:8000/tasks/1
```

**Expected Response** (200 OK):
```json
{
  "success": true
}
```

### Using Python HTTP Client

```python
import requests

base_url = "http://127.0.0.1:8000"

# Create task
response = requests.post(f"{base_url}/tasks", json={"title": "Buy groceries"})
print(f"Created task {response.json()['task_id']}")

# List all tasks
response = requests.get(f"{base_url}/tasks")
print(response.json())

# Update task
requests.put(f"{base_url}/tasks/1", json={"title": "Buy groceries and milk"})

# Toggle completion
response = requests.patch(f"{base_url}/tasks/1/toggle")
print(f"Task completed: {response.json()['completed']}")

# Delete task
requests.delete(f"{base_url}/tasks/1")
```

---

## Running Tests

### Run All Tests

```bash
pytest tests/
```

**Expected Output**:
```
================ test session starts =================
collected 5 items

test_tasks.py .....
================ 5 passed in 0.12s =================
```

### Run Tests with Verbose Output

```bash
pytest tests/ -v
```

### Run Single Test File

```bash
pytest tests/test_tasks.py -v
```

### Run Specific Test

```bash
pytest tests/test_tasks.py::test_create_task -v
```

---

## Project Structure

```
.
├── src/
│   ├── models/
│   │   └── task.py          # Task data model
│   ├── api/
│   │   ├── __init__.py
│   │   ├── tasks.py          # Task endpoints
│   │   └── dependencies.py  # Shared dependencies
│   └── main.py              # FastAPI app entry point
├── tests/
│   ├── __init__.py
│   ├── test_tasks.py         # Endpoint tests
│   └── conftest.py          # Test fixtures
└── specs/
    └── 1-todo-api-service/
        ├── spec.md
        ├── plan.md
        ├── research.md
        ├── data-model.md
        ├── quickstart.md        # This file
        └── contracts/
            ├── openapi.yaml
            └── task-contract.md
```

---

## Common Issues

### Port Already in Use

**Error**: `Address already in use`

**Solution**: Change port or kill existing process:
```bash
# Use different port
uvicorn src.main:app --port 8001

# Or kill existing process (Linux/Mac)
pkill -f uvicorn

# Windows
taskkill /F /IM uvicorn
```

### Module Not Found

**Error**: `ModuleNotFoundError: No module named 'fastapi'`

**Solution**: Install dependencies:
```bash
pip install fastapi uvicorn pytest
```

### Import Errors

**Error**: `ImportError: attempted relative import beyond top-level package`

**Solution**: Run from project root (where `src/` directory exists), not from inside `src/`

---

## Next Steps

1. Review the [feature specification](spec.md) for detailed requirements
2. Explore [data model documentation](data-model.md) for entity definitions
3. Check [API contracts](contracts/openapi.yaml) for endpoint details
4. Run `/sp.tasks` to generate implementation tasks

---

## Additional Resources

- FastAPI Documentation: https://fastapi.tiangolo.com/
- Pydantic Documentation: https://docs.pydantic.dev/
- pytest Documentation: https://docs.pytest.org/
