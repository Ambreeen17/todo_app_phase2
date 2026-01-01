# Research & Decisions

**Feature**: Todo API Service
**Branch**: 1-todo-api-service
**Date**: 2026-01-01

## Technology Choices

### Decision 1: Web Framework

**Chosen**: FastAPI

**Rationale**:
- Automatic OpenAPI documentation generation via /docs endpoint
- Type hints and Pydantic integration for data validation
- High performance with async support
- Minimal boilerplate required
- Matches constitutional requirement for RESTful API with auto-generated docs

**Alternatives Considered**:
- Flask: Requires manual OpenAPI generation, more boilerplate
- Django REST Framework: Overkill for simple in-memory API
- Express.js: Would require TypeScript and deviate from Python stack

**Decision 2**: ✅ FastAPI

---

### Decision 2: Data Validation

**Chosen**: Pydantic

**Rationale**:
- Native FastAPI integration
- Automatic request/response validation
- Clear error messages for validation failures
- Type safety with runtime validation
- Matches constitutional requirement for input validation

**Alternatives Considered**:
- Manual validation: More error-prone, no type safety
- Marshmallow: Requires additional dependency, less native integration
- Cerberus: Good but not native to FastAPI

**Decision**: ✅ Pydantic

---

### Decision 3: In-Memory Storage

**Chosen**: Python dictionary with simple counter for ID generation

**Rationale**:
- Matches constitutional requirement IV (In-Memory Simplicity)
- No external dependencies
- Fast access and simple implementation
- Data isolated to application lifecycle
- Thread-safe for single-user demonstration

**Alternatives Considered**:
- SQLite: Violates constitution (no database)
- File persistence: Violates constitution (in-memory only)
- Redis: External dependency, overkill for demo

**Decision**: ✅ Dictionary with counter

---

### Decision 4: HTTP Status Codes

**Chosen**: RESTful semantic status codes

**Rationale**:
- 200 OK: Successful GET, PUT, PATCH operations
- 201 Created: Successful POST for new task
- 404 Not Found: Non-existent task ID
- 422 Unprocessable Entity: Validation failures (empty title)

**Alternatives Considered**:
- Always return 200 with success flag: Non-standard, poor REST practice
- 500 for all errors: Uninformative, poor debugging

**Decision**: ✅ Semantic status codes

---

### Decision 5: Testing Framework

**Chosen**: pytest

**Rationale**:
- FastAPI recommended choice
- Clean, readable test syntax
- Built-in fixtures for setup/teardown
- Good integration with FastAPI TestClient
- Supports parametrized tests for edge cases

**Alternatives Considered**:
- unittest: More verbose, less modern
- nose2: Less actively maintained

**Decision**: ✅ pytest

---

## In-Memory Storage Patterns

### Pattern: Singleton Task Store

**Approach**:
- Global dictionary: `tasks = {}` where key = task_id, value = task object
- Global counter: `next_id = 1` incremented on each new task
- Thread-safe: Python dict operations are atomic for single-writer pattern

**Advantages**:
- Simple and explicit
- O(1) access by ID
- No serialization overhead
- Matches constitutional simplicity principle

**Considerations**:
- Data lost on application restart (by design)
- No persistence across sessions (by design)
- Single-threaded access assumed (demo scope)

**Decision**: ✅ Dictionary-based singleton

---

## RESTful API Best Practices

### Endpoint Design

**Followed Principles**:

1. **Resource-Based URLs**:
   - `/tasks` - Task collection
   - `/tasks/{id}` - Individual task
   - `/tasks/{id}/toggle` - Action on task

2. **HTTP Methods**:
   - GET: Retrieve data (list all)
   - POST: Create new resource
   - PUT: Replace entire resource (update title)
   - PATCH: Partial resource update (toggle completion)
   - DELETE: Remove resource

3. **Status Codes**:
   - 2xx: Success
   - 4xx: Client errors (404, 422)
   - 5xx: Server errors (not expected for in-memory)

4. **Input Validation**:
   - Validate before processing
   - Return 422 for validation failures
   - Descriptive error messages

**Decision**: ✅ Standard RESTful patterns applied

---

## Auto-Generated Documentation

### FastAPI /docs Endpoint

**Approach**:
- FastAPI automatically generates OpenAPI 3.0 schema from route decorators
- Accessible via `/docs` (Swagger UI) and `/redoc` (ReDoc)
- Interactive UI for testing endpoints
- No manual documentation maintenance required

**Advantages**:
- Zero configuration
- Always up-to-date with code
- Interactive testing built-in
- Matches constitutional requirement V

**Decision**: ✅ FastAPI's built-in /docs

---

## Summary

All technical decisions align with constitutional principles:
- ✅ I. Spec-Driven: All decisions reference spec requirements
- ✅ II. Test-Driven: pytest chosen for comprehensive testing
- ✅ III. Simple Architecture: Minimal dependencies, clear structure
- ✅ IV. In-Memory Simplicity: Dictionary storage, no database
- ✅ V. Clean API Design: RESTful endpoints, auto-generated docs

No clarifications needed - all technical choices made with clear rationale.
