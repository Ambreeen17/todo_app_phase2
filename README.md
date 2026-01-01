# Todo API Service - Phase 2

A production-ready RESTful API for Todo management built with FastAPI and Spec-Driven Development (SDD).

## Table of Contents

- [Overview](#overview)
- [Features](#features)
- [Tech Stack](#tech-stack)
- [Quick Start](#quick-start)
- [Installation](#installation)
- [Running the API](#running-the-api)
- [API Documentation](#api-documentation)
- [Endpoint Reference](#endpoint-reference)
- [Testing](#testing)
- [Project Structure](#project-structure)
- [Spec-Driven Methodology](#spec-driven-methodology)
- [Constitutional Compliance](#constitutional-compliance)
- [Development](#development)

## Overview

The Todo API Service provides a complete REST API for managing todo items with in-memory storage. Built using Spec-Driven Development principles, this implementation focuses on simplicity, clean architecture, and comprehensive testing.

### Phase 2 Scope

- **5 RESTful endpoints** for complete CRUD operations
- **In-memory storage** with auto-incrementing task IDs
- **Input validation** using Pydantic models
- **Auto-generated documentation** via FastAPI
- **Comprehensive test suite** with 27 test cases and 100% pass rate
- **Production-ready** with proper error handling and status codes

## Features

### Core Functionality

- Create new tasks with unique, auto-generated IDs
- Retrieve all tasks or specific tasks by ID
- Update task titles with validation
- Toggle task completion status
- Delete tasks from the system
- Automatic title trimming (removes leading/trailing whitespace)

### Validation & Error Handling

- Non-empty title validation (rejects empty strings and whitespace-only titles)
- 404 errors for non-existent task IDs
- 422 validation errors for invalid input
- Descriptive error messages
- Proper HTTP status codes (200, 201, 404, 422)

### Developer Experience

- Interactive API documentation at `/docs` (Swagger UI)
- Alternative documentation at `/redoc` (ReDoc)
- OpenAPI specification at `/openapi.json`
- Comprehensive test coverage
- Clean, well-documented code

## Tech Stack

### Core Dependencies

- **Python 3.9+** - Programming language
- **FastAPI 0.95.0+** - Modern, fast web framework
- **Pydantic 2.0+** - Data validation and settings management
- **Uvicorn 0.22.0+** - ASGI server for FastAPI

### Development Dependencies

- **pytest 7.0+** - Testing framework
- **pytest-cov 3.0+** - Code coverage reporting
- **httpx 0.24.0+ (<0.28.0)** - Async HTTP client for testing

## Quick Start

### Prerequisites

- Python 3.9 or higher installed
- pip (Python package manager)

### Installation

1. **Clone or navigate to the project directory**

```bash
cd C:\TODO-APP
```

2. **Install dependencies**

```bash
pip install fastapi uvicorn[standard] pytest pytest-cov httpx
```

Or install from pyproject.toml:

```bash
pip install -e ".[dev]"
```

3. **Verify installation**

```bash
python --version
pip show fastapi
```

### Running the API

Start the API server using Uvicorn:

```bash
uvicorn src.main:app --reload --host 0.0.0.0 --port 8000
```

**Options:**
- `--reload` - Enable auto-reload on code changes (development mode)
- `--host 0.0.0.0` - Listen on all network interfaces
- `--port 8000` - Run on port 8000 (default)

**Alternative (using Python module):**

```bash
python -m uvicorn src.main:app --reload
```

**Verify the API is running:**

```bash
curl http://localhost:8000/
```

Expected response:
```json
{
  "message": "Todo API Service is running",
  "status": "healthy",
  "version": "1.0.0"
}
```

### Accessing Documentation

Once the server is running, access the interactive documentation:

- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc
- **OpenAPI JSON**: http://localhost:8000/openapi.json

## API Documentation

### Base URL

```
http://localhost:8000
```

### Authentication

No authentication required (in-memory storage for demonstration purposes).

## Endpoint Reference

### 1. Health Check

Check API health and version.

**Endpoint:** `GET /`

**Response:** 200 OK

```json
{
  "message": "Todo API Service is running",
  "status": "healthy",
  "version": "1.0.0"
}
```

**Example:**

```bash
curl http://localhost:8000/
```

### 2. Create Task

Add a new task to the system.

**Endpoint:** `POST /tasks`

**Request Body:**

```json
{
  "title": "Buy groceries"
}
```

**Response:** 201 Created

```json
{
  "success": true,
  "task_id": 1
}
```

**Examples:**

**cURL:**
```bash
curl -X POST http://localhost:8000/tasks \
  -H "Content-Type: application/json" \
  -d "{\"title\": \"Buy groceries\"}"
```

**Python (requests):**
```python
import requests

response = requests.post(
    "http://localhost:8000/tasks",
    json={"title": "Buy groceries"}
)
print(response.json())
```

**HTTPie:**
```bash
http POST http://localhost:8000/tasks title="Buy groceries"
```

**Error Responses:**

- **422 Unprocessable Entity** - Empty or whitespace-only title

```json
{
  "detail": [
    {
      "loc": ["body", "title"],
      "msg": "Title cannot be empty or whitespace-only",
      "type": "value_error"
    }
  ]
}
```

### 3. List All Tasks

Retrieve all tasks in the system.

**Endpoint:** `GET /tasks`

**Response:** 200 OK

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
      "title": "Write documentation",
      "completed": true
    }
  ]
}
```

**Examples:**

**cURL:**
```bash
curl http://localhost:8000/tasks
```

**Python (requests):**
```python
import requests

response = requests.get("http://localhost:8000/tasks")
print(response.json())
```

**Note:** Returns an empty list (`{"tasks": []}`) when no tasks exist.

### 4. Update Task Title

Update the title of an existing task.

**Endpoint:** `PUT /tasks/{task_id}`

**Path Parameters:**
- `task_id` (integer) - The ID of the task to update

**Request Body:**

```json
{
  "title": "Buy groceries and milk"
}
```

**Response:** 200 OK

```json
{
  "success": true
}
```

**Examples:**

**cURL:**
```bash
curl -X PUT http://localhost:8000/tasks/1 \
  -H "Content-Type: application/json" \
  -d "{\"title\": \"Buy groceries and milk\"}"
```

**Python (requests):**
```python
import requests

response = requests.put(
    "http://localhost:8000/tasks/1",
    json={"title": "Buy groceries and milk"}
)
print(response.json())
```

**Error Responses:**

- **404 Not Found** - Task ID does not exist

```json
{
  "detail": "Task with ID 999 not found"
}
```

- **422 Unprocessable Entity** - Empty or whitespace-only title

```json
{
  "detail": [
    {
      "loc": ["body", "title"],
      "msg": "Title cannot be empty or whitespace-only",
      "type": "value_error"
    }
  ]
}
```

### 5. Toggle Task Completion

Toggle the completion status of a task (switch between True and False).

**Endpoint:** `PATCH /tasks/{task_id}/toggle`

**Path Parameters:**
- `task_id` (integer) - The ID of the task to toggle

**Response:** 200 OK

```json
{
  "completed": true
}
```

**Examples:**

**cURL:**
```bash
curl -X PATCH http://localhost:8000/tasks/1/toggle
```

**Python (requests):**
```python
import requests

response = requests.patch("http://localhost:8000/tasks/1/toggle")
print(response.json())
```

**Error Responses:**

- **404 Not Found** - Task ID does not exist

```json
{
  "detail": "Task with ID 999 not found"
}
```

### 6. Delete Task

Remove a task from the system.

**Endpoint:** `DELETE /tasks/{task_id}`

**Path Parameters:**
- `task_id` (integer) - The ID of the task to delete

**Response:** 200 OK

```json
{
  "success": true
}
```

**Examples:**

**cURL:**
```bash
curl -X DELETE http://localhost:8000/tasks/1
```

**Python (requests):**
```python
import requests

response = requests.delete("http://localhost:8000/tasks/1")
print(response.json())
```

**Error Responses:**

- **404 Not Found** - Task ID does not exist

```json
{
  "detail": "Task with ID 999 not found"
}
```

## Testing

### Running Tests

Run the complete test suite using pytest:

```bash
pytest tests/test_tasks.py -v
```

**Output:**
```
============================== test session starts =============================
platform win32 -- Python 3.14.0
collected 27 items

tests/test_tasks.py::TestCreateTask::test_create_task_success PASSED     [  3%]
tests/test_tasks.py::TestCreateTask::test_create_task_with_whitespace_title PASSED [  7%]
...
======================== 27 passed, 112 warnings in 4.71s =======================
```

### Test Coverage

Run tests with coverage report:

```bash
pytest --cov=src --cov-report=html tests/test_tasks.py
```

View the coverage report:
```bash
# HTML report
open htmlcov/index.html  # macOS
start htmlcov/index.html # Windows
```

### Test Structure

The test suite is organized into classes based on user stories:

- **TestCreateTask** - Tests for task creation (6 tests)
- **TestListTasks** - Tests for listing tasks (3 tests)
- **TestUpdateTaskTitle** - Tests for updating task titles (5 tests)
- **TestToggleTaskCompletion** - Tests for toggling completion (5 tests)
- **TestDeleteTask** - Tests for deleting tasks (5 tests)
- **TestIntegration** - Full workflow integration tests (2 tests)
- **TestHealthCheck** - Health check endpoint test (1 test)

Total: **27 test cases** covering all endpoints, happy paths, and error cases.

### Running Specific Tests

Run a specific test class:
```bash
pytest tests/test_tasks.py::TestCreateTask -v
```

Run a specific test:
```bash
pytest tests/test_tasks.py::TestCreateTask::test_create_task_success -v
```

Run with verbose output and short traceback:
```bash
pytest -v --tb=short tests/test_tasks.py
```

## Project Structure

```
C:\TODO-APP\
├── src/
│   ├── main.py                    # FastAPI application with all endpoints
│   ├── models/
│   │   ├── __init__.py            # Model exports
│   │   └── task.py               # Pydantic models with validators
│   └── api/
│       ├── __init__.py            # API exports
│       └── dependencies.py       # In-memory storage helpers
│
├── tests/
│   ├── __init__.py                # Test package
│   ├── conftest.py                # Pytest configuration and fixtures
│   └── test_tasks.py             # 27 comprehensive test cases
│
├── specs/
│   └── 1-todo-api-service/
│       └── spec.md               # Feature specification
│
├── history/
│   └── prompts/
│       └── 1-todo-api-service/   # Prompt history records
│
├── pyproject.toml                # Project configuration and dependencies
├── .gitignore                    # Git ignore rules
└── README.md                     # This file
```

### Key Files

- **src/main.py** - Main FastAPI application with all endpoints, models, and storage
- **src/models/task.py** - Pydantic data models with validation logic
- **tests/test_tasks.py** - Comprehensive test suite
- **pyproject.toml** - Project dependencies and configuration
- **specs/1-todo-api-service/spec.md** - Feature specification document

## Spec-Driven Methodology

This project follows **Spec-Driven Development (SDD)** principles:

### What is Spec-Driven Development?

Spec-Driven Development is a methodology where:
1. **Specification First** - Features are defined in detail before implementation
2. **Testable Requirements** - All requirements are expressed as testable scenarios
3. **Implementation Guidance** - Developers implement directly from specs
4. **Traceability** - Every line of code can be traced back to a requirement

### How This Project Uses SDD

1. **Feature Specification** (`specs/1-todo-api-service/spec.md`)
   - User stories with acceptance criteria
   - Functional requirements (FR-001 to FR-015)
   - Success criteria and measurable outcomes

2. **Implementation from Spec**
   - All 5 endpoints derived from user stories
   - Validation rules from functional requirements
   - Error handling from edge cases

3. **Test Coverage**
   - 27 tests map directly to acceptance scenarios
   - Each user story has corresponding test cases
   - Integration tests validate complete workflows

### Spec Files Reference

- **Feature Spec**: `specs/1-todo-api-service/spec.md`
  - User stories and priorities
  - Functional requirements
  - Success criteria
  - Edge cases

### Contributing Using SDD

When contributing to this project:

1. **Read the Spec** - Understand the requirements in `specs/1-todo-api-service/spec.md`
2. **Write Tests** - Create tests before implementation (TDD)
3. **Implement** - Write code to pass tests and satisfy spec requirements
4. **Verify** - Run all tests and ensure 100% pass rate

## Constitutional Compliance

This implementation adheres to the project constitution principles:

### I. Spec-Driven Development

All implementation is guided by the specification at `specs/1-todo-api-service/spec.md`:
- User stories fully implemented (Stories 1-4)
- Functional requirements satisfied (FR-001 to FR-015)
- Success criteria met (SC-001 to SC-006)

### II. Test-Driven Implementation

- Tests written before implementation (Red-Green-Refactor cycle)
- 27 comprehensive test cases
- 100% test pass rate
- Tests serve as living documentation

### III. Simple Architecture

Three-layer separation with clear responsibilities:
- **Models Layer** (`src/models/task.py`) - Data validation and schemas
- **API Layer** (`src/main.py`) - Endpoints and business logic
- **Storage Layer** (`src/main.py` - in-memory) - Data persistence

No unnecessary abstractions or over-engineering.

### IV. In-Memory Simplicity

- Pure in-memory storage using Python dictionaries
- No database, files, or external services
- All data lost on restart (intentional for simplicity)
- Fast, simple, and self-contained

### V. Clean API Design

- RESTful endpoints with proper HTTP methods
- Appropriate status codes (200, 201, 404, 422)
- Descriptive error messages
- Clear input/output contracts
- Auto-generated documentation

## Development

### Code Style

- Follow PEP 8 style guidelines
- Use type hints for all function signatures
- Write descriptive docstrings
- Keep functions focused and single-purpose

### Adding New Features

1. **Update Spec** - Add requirements to `specs/1-todo-api-service/spec.md`
2. **Write Tests** - Create test cases in `tests/test_tasks.py`
3. **Implement** - Add code to `src/main.py` or create new modules
4. **Verify** - Run tests and check documentation

### Common Commands

```bash
# Run tests
pytest tests/test_tasks.py -v

# Run tests with coverage
pytest --cov=src --cov-report=html tests/test_tasks.py

# Start API server
uvicorn src.main:app --reload --host 0.0.0.0 --port 8000

# Start API server (production)
uvicorn src.main:app --host 0.0.0.0 --port 8000 --workers 4

# Check Python version
python --version

# Install dependencies
pip install -e ".[dev]"
```

### Troubleshooting

**Port already in use:**
```bash
# Use a different port
uvicorn src.main:app --reload --port 8001
```

**Module not found errors:**
```bash
# Ensure you're in the project root
cd C:\TODO-APP
pip install -e ".[dev]"
```

**Test failures:**
```bash
# Run with verbose output to see details
pytest tests/test_tasks.py -v --tb=long
```

### Performance Considerations

- All operations are O(1) or O(n) where n = number of tasks
- In-memory storage is fast but not scalable
- No persistence across restarts (intentional)
- Suitable for demonstration and development purposes

### Known Limitations

1. **No Authentication** - All endpoints are publicly accessible
2. **No Persistence** - Data is lost when the server restarts
3. **No Database** - In-memory storage only
4. **No Pagination** - All tasks returned in a single response
5. **No Rate Limiting** - No protection against abuse
6. **No CORS Configuration** - Cross-origin requests not configured

These limitations are intentional based on the Phase 2 scope and spec requirements.

## License

This project is open source and available under the MIT License.

## Support

For questions or issues:

1. Check the API documentation at http://localhost:8000/docs
2. Review the test suite in `tests/test_tasks.py` for examples
3. Read the feature specification at `specs/1-todo-api-service/spec.md`
4. Refer to the implementation summary at `IMPLEMENTATION_SUMMARY_API.md`

## Changelog

### Phase 2 (Current) - 2026-01-01

- Implemented 5 RESTful endpoints (POST, GET, PUT, PATCH, DELETE)
- Added comprehensive input validation with Pydantic
- Created 27 test cases with 100% pass rate
- Auto-generated API documentation via FastAPI
- In-memory storage with auto-incrementing IDs
- Production-ready error handling and status codes

---

**Built with Spec-Driven Development and Test-Driven Implementation.**
