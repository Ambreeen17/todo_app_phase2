# Deployment Guide - Todo API Service

This guide provides step-by-step instructions for deploying the Todo API Service in development and production environments.

## Table of Contents

1. [Prerequisites](#prerequisites)
2. [Installation](#installation)
3. [Configuration](#configuration)
4. [Starting the API](#starting-the-api)
5. [API Endpoints Summary](#api-endpoints-summary)
6. [Testing the API](#testing-the-api)
7. [Troubleshooting](#troubleshooting)
8. [Production Considerations](#production-considerations)
9. [Limitations](#limitations)
10. [Next Steps](#next-steps)

---

## Prerequisites

Before deploying the Todo API Service, ensure you have the following installed:

### Required Software

- **Python 3.9 or higher**
  - Verify installation: `python --version`
  - Download: https://www.python.org/downloads/

- **pip (Python Package Manager)**
  - Usually included with Python
  - Verify installation: `pip --version`
  - Update pip: `pip install --upgrade pip`

### Optional Software

- **Git** (if cloning from repository)
  - Download: https://git-scm.com/downloads
  - Verify installation: `git --version`

- **Virtual Environment** (recommended for isolation)
  - Built into Python 3.3+
  - Create: `python -m venv venv`

### System Requirements

- **RAM**: Minimum 512 MB, Recommended 1 GB
- **Disk Space**: Minimum 100 MB for dependencies and runtime
- **Network**: Port 8000 must be available (configurable)

---

## Installation

### Step 1: Clone or Navigate to Project Directory

If you have a Git repository:

```bash
git clone <repository-url>
cd TODO-APP
```

If you already have the codebase:

```bash
cd C:\TODO-APP
```

### Step 2: Create Virtual Environment (Recommended)

Creating a virtual environment isolates your project dependencies:

```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate
```

You should see `(venv)` in your command prompt after activation.

### Step 3: Install Dependencies

Install the required packages:

**Option 1: Install from pyproject.toml (Recommended)**

```bash
pip install -e ".[dev]"
```

**Option 2: Install dependencies individually**

```bash
pip install fastapi uvicorn[standard] pytest pytest-cov httpx
```

### Step 4: Verify Installation

Verify all dependencies are installed correctly:

```bash
# Check Python version
python --version

# Verify FastAPI installation
pip show fastapi

# Verify Uvicorn installation
pip show uvicorn

# List all installed packages
pip list
```

Expected output includes:
- fastapi (version >= 0.95.0)
- uvicorn (version >= 0.22.0)
- pydantic (version >= 2.0)
- pytest (version >= 7.0)
- httpx (version >= 0.24.0, < 0.28.0)

### Step 5: Run Tests

Verify the installation by running the test suite:

```bash
pytest tests/test_tasks.py -v
```

Expected output:
```
============================== test session starts =============================
platform win32 -- Python 3.x.x
collected 27 items

tests/test_tasks.py::TestCreateTask::test_create_task_success PASSED     [  3%]
tests/test_tasks.py::TestCreateTask::test_create_task_with_whitespace_title PASSED [  7%]
...
======================== 27 passed, 112 warnings in 4.71s =======================
```

All 27 tests should pass.

---

## Configuration

The Todo API Service uses minimal configuration with sensible defaults.

### Environment Variables

Currently, no environment variables are required. The API operates with default settings:
- Host: 0.0.0.0 (all interfaces)
- Port: 8000
- Storage: In-memory only

### Port Configuration

Change the port using the `--port` flag when starting the server:

```bash
# Use port 8080 instead of default 8000
uvicorn src.main:app --port 8080
```

### Host Binding

By default, the API binds to `0.0.0.0`, making it accessible from:
- Localhost: http://localhost:8000
- Local network: http://<your-ip>:8000
- Public internet: http://<public-ip>:8000 (if configured)

To bind only to localhost (local access only):

```bash
uvicorn src.main:app --host 127.0.0.1
```

### Worker Configuration

Number of worker processes for handling concurrent requests:

```bash
# 4 workers (recommended for production)
uvicorn src.main:app --workers 4

# Adjust based on CPU cores
uvicorn src.main:app --workers $(( $(nproc) * 2 + 1 ))
```

---

## Starting the API

### Development Server

For development with auto-reload on code changes:

```bash
uvicorn src.main:app --reload --host 0.0.0.0 --port 8000
```

**Options:**
- `--reload`: Enable auto-reload when code changes
- `--host 0.0.0.0`: Listen on all network interfaces
- `--port 8000`: Run on port 8000 (default)

**Expected output:**
```
INFO:     Started server process [1234]
INFO:     Waiting for application startup.
INFO:     Application startup complete.
INFO:     Uvicorn running on http://0.0.0.0:8000 (Press CTRL+C to quit)
```

### Production Server

For production deployment with multiple workers:

```bash
uvicorn src.main:app --host 0.0.0.0 --port 8000 --workers 4
```

**Important:**
- **Do NOT use `--reload`** in production (adds overhead)
- Use `--workers` for better performance and reliability
- Set appropriate `--workers` (typically 2-4 per CPU core)

### Background Execution

Run the server in the background (detached mode):

**Linux/macOS:**
```bash
nohup uvicorn src.main:app --host 0.0.0.0 --port 8000 --workers 4 > server.log 2>&1 &

# Save process ID
echo $! > server.pid

# Stop server later
kill $(cat server.pid)
```

**Windows:**
```bash
# Run in separate window
start cmd /k uvicorn src.main:app --host 0.0.0.0 --port 8000 --workers 4

# Or run as background process
start /B uvicorn src.main:app --host 0.0.0.0 --port 8000 --workers 4 > server.log 2>&1
```

### Health Check

Verify the API is running correctly:

**Method 1: cURL**
```bash
curl http://localhost:8000/
```

**Method 2: Browser**
Visit http://localhost:8000/ in your web browser

**Expected Response:**
```json
{
  "message": "Todo API Service is running",
  "status": "healthy",
  "version": "1.0.0"
}
```

### Accessing API Documentation

Once the server is running, access the interactive documentation:

- **Swagger UI (Interactive)**: http://localhost:8000/docs
- **ReDoc (Alternative)**: http://localhost:8000/redoc
- **OpenAPI JSON**: http://localhost:8000/openapi.json

These pages provide:
- Full API reference
- Request/response schemas
- Try-it-out functionality
- Example requests

---

## API Endpoints Summary

The Todo API Service provides 6 endpoints for complete task management:

### 1. Health Check

**Endpoint**: `GET /`

**Description**: Verify API is running

**Response**: 200 OK
```json
{
  "message": "Todo API Service is running",
  "status": "healthy",
  "version": "1.0.0"
}
```

### 2. List All Tasks

**Endpoint**: `GET /tasks`

**Description**: Retrieve all tasks in the system

**Response**: 200 OK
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

### 3. Create Task

**Endpoint**: `POST /tasks`

**Description**: Add a new task with a unique ID

**Request Body**:
```json
{
  "title": "Buy groceries"
}
```

**Response**: 201 Created
```json
{
  "success": true,
  "task_id": 1
}
```

**Error**: 422 Unprocessable Entity (empty or whitespace-only title)

### 4. Update Task Title

**Endpoint**: `PUT /tasks/{task_id}`

**Description**: Update the title of an existing task

**Path Parameters**:
- `task_id` (integer): Unique identifier of the task

**Request Body**:
```json
{
  "title": "Buy groceries and milk"
}
```

**Response**: 200 OK
```json
{
  "success": true
}
```

**Errors**:
- 404 Not Found (task does not exist)
- 422 Unprocessable Entity (empty or whitespace-only title)

### 5. Toggle Task Completion

**Endpoint**: `PATCH /tasks/{task_id}/toggle`

**Description**: Switch task completion status between True and False

**Path Parameters**:
- `task_id` (integer): Unique identifier of the task

**Response**: 200 OK
```json
{
  "completed": true
}
```

**Error**: 404 Not Found (task does not exist)

### 6. Delete Task

**Endpoint**: `DELETE /tasks/{task_id}`

**Description**: Remove a task from the system

**Path Parameters**:
- `task_id` (integer): Unique identifier of the task

**Response**: 200 OK
```json
{
  "success": true
}
```

**Error**: 404 Not Found (task does not exist)

---

## Testing the API

### Automated Testing

Run the complete test suite:

```bash
# Run all tests with verbose output
pytest tests/test_tasks.py -v

# Run tests with coverage report
pytest --cov=src --cov-report=html tests/test_tasks.py

# Run specific test class
pytest tests/test_tasks.py::TestCreateTask -v

# Run specific test
pytest tests/test_tasks.py::TestCreateTask::test_create_task_success -v
```

### Manual Testing via Swagger UI

1. Start the API server: `uvicorn src.main:app --reload`
2. Open http://localhost:8000/docs in your browser
3. Click on any endpoint to expand details
4. Click "Try it out"
5. Fill in required parameters
6. Click "Execute" to send the request
7. View the response below

### Manual Testing via cURL

**Create a task:**
```bash
curl -X POST http://localhost:8000/tasks \
  -H "Content-Type: application/json" \
  -d "{\"title\": \"Buy groceries\"}"
```

**List all tasks:**
```bash
curl http://localhost:8000/tasks
```

**Update task title:**
```bash
curl -X PUT http://localhost:8000/tasks/1 \
  -H "Content-Type: application/json" \
  -d "{\"title\": \"Buy groceries and milk\"}"
```

**Toggle task completion:**
```bash
curl -X PATCH http://localhost:8000/tasks/1/toggle
```

**Delete task:**
```bash
curl -X DELETE http://localhost:8000/tasks/1
```

### Manual Testing via Python

```python
import requests

# Health check
response = requests.get("http://localhost:8000/")
print(response.json())

# Create task
response = requests.post(
    "http://localhost:8000/tasks",
    json={"title": "Buy groceries"}
)
print(f"Created task ID: {response.json()['task_id']}")

# List tasks
response = requests.get("http://localhost:8000/tasks")
print(f"All tasks: {response.json()}")

# Update task
response = requests.put(
    "http://localhost:8000/tasks/1",
    json={"title": "Buy groceries and milk"}
)
print(response.json())

# Toggle completion
response = requests.patch("http://localhost:8000/tasks/1/toggle")
print(f"New completion status: {response.json()['completed']}")

# Delete task
response = requests.delete("http://localhost:8000/tasks/1")
print(response.json())
```

### Manual Testing via HTTPie

```bash
# Health check
http GET http://localhost:8000/

# Create task
http POST http://localhost:8000/tasks title="Buy groceries"

# List tasks
http GET http://localhost:8000/tasks

# Update task
http PUT http://localhost:8000/tasks/1 title="Buy groceries and milk"

# Toggle completion
http PATCH http://localhost:8000/tasks/1/toggle

# Delete task
http DELETE http://localhost:8000/tasks/1
```

---

## Troubleshooting

### Issue: Port Already in Use

**Symptom:**
```
OSError: [Errno 48] Address already in use
```

**Solutions:**

1. Use a different port:
```bash
uvicorn src.main:app --port 8001
```

2. Find and kill the process using the port:

**Linux/macOS:**
```bash
# Find process using port 8000
lsof -i :8000

# Kill the process
kill -9 <PID>
```

**Windows:**
```bash
# Find process using port 8000
netstat -ano | findstr :8000

# Kill the process (replace <PID> with actual PID)
taskkill /PID <PID> /F
```

### Issue: Module Not Found Errors

**Symptom:**
```
ModuleNotFoundError: No module named 'fastapi'
ModuleNotFoundError: No module named 'uvicorn'
```

**Solutions:**

1. Activate virtual environment:
```bash
# Windows
venv\Scripts\activate

# macOS/Linux
source venv/bin/activate
```

2. Reinstall dependencies:
```bash
pip install -e ".[dev]"
```

3. Ensure you're in the project root:
```bash
cd C:\TODO-APP
```

4. Check Python path:
```bash
python -c "import sys; print(sys.path)"
```

### Issue: Import Errors

**Symptom:**
```
ImportError: cannot import name 'field_validator' from 'pydantic'
```

**Solution:**
Ensure Pydantic version is 2.0+:
```bash
pip install "pydantic>=2.0"
```

### Issue: Server Won't Start

**Symptom:**
```
INFO:     Started server process [1234]
INFO:     Waiting for application startup.
INFO:     Application startup complete.
# Then immediately exits
```

**Solutions:**

1. Check for Python errors in full stack trace
2. Verify all dependencies are installed:
```bash
pip list
```

3. Check file permissions on src/main.py
4. Run with verbose output:
```bash
uvicorn src.main:app --log-level debug
```

### Issue: 404 Not Found on Endpoints

**Symptom:**
```json
{
  "detail": "Not Found"
}
```

**Solutions:**

1. Verify correct URL (include port if not default):
```bash
curl http://localhost:8000/tasks
```

2. Check server is running:
```bash
curl http://localhost:8000/
```

3. Verify task ID exists before updating/deleting:
```bash
curl http://localhost:8000/tasks
```

### Issue: 422 Validation Error

**Symptom:**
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

**Solution:**
Ensure task title is not empty or whitespace-only:
```bash
# Correct
curl -X POST http://localhost:8000/tasks -H "Content-Type: application/json" -d "{\"title\": \"Buy groceries\"}"

# Incorrect (will fail)
curl -X POST http://localhost:8000/tasks -H "Content-Type: application/json" -d "{\"title\": \"   \"}"
```

### Issue: Tests Fail

**Symptom:**
```
FAILED tests/test_tasks.py::TestCreateTask::test_create_task_success
```

**Solutions:**

1. Run with verbose output to see details:
```bash
pytest tests/test_tasks.py -v --tb=long
```

2. Check if API server is running on port 8000 (should be stopped for tests)
3. Reinstall dependencies:
```bash
pip install --force-reinstall httpx
```

4. Verify Python version:
```bash
python --version
# Should be 3.9 or higher
```

---

## Production Considerations

### Worker Configuration

For production deployments, use multiple worker processes:

```bash
# Recommended: 4 workers
uvicorn src.main:app --workers 4

# Scale based on CPU cores (2-4 workers per CPU core)
uvicorn src.main:app --workers $(($(nproc) * 2 + 1))
```

**Benefits:**
- Better CPU utilization
- Ability to handle more concurrent requests
- Improved reliability (if one worker crashes, others continue)

### Remove Development Features

**Do NOT use in production:**
- `--reload` flag (adds overhead and stability issues)
- `--log-level debug` (excessive logging)

**Recommended production command:**
```bash
uvicorn src.main:app \
  --host 0.0.0.0 \
  --port 8000 \
  --workers 4 \
  --log-level info
```

### Reverse Proxy Setup

For production, use a reverse proxy (nginx or Apache) for:
- SSL/TLS termination
- Static file serving
- Load balancing
- Security headers

**Example nginx configuration:**

```nginx
server {
    listen 80;
    server_name api.example.com;

    location / {
        proxy_pass http://127.0.0.1:8000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }
}
```

### Process Manager

Use a process manager to ensure the service stays running:

**systemd (Linux):**

Create `/etc/systemd/system/todo-api.service`:

```ini
[Unit]
Description=Todo API Service
After=network.target

[Service]
User=www-data
WorkingDirectory=/path/to/TODO-APP
ExecStart=/path/to/venv/bin/uvicorn src.main:app --host 0.0.0.0 --port 8000 --workers 4
Restart=always

[Install]
WantedBy=multi-user.target
```

Enable and start:
```bash
sudo systemctl enable todo-api
sudo systemctl start todo-api
sudo systemctl status todo-api
```

**supervisor (Cross-platform):**

Create `/etc/supervisor/conf.d/todo-api.conf`:

```ini
[program:todo-api]
directory=/path/to/TODO-APP
command=/path/to/venv/bin/uvicorn src.main:app --host 0.0.0.0 --port 8000 --workers 4
autostart=true
autorestart=true
stderr_logfile=/var/log/todo-api.err.log
stdout_logfile=/var/log/todo-api.out.log
user=www-data
```

### Logging and Monitoring

**Enable structured logging:**

```bash
uvicorn src.main:app --log-level info --access-log
```

**Monitor logs:**

```bash
# systemd
journalctl -u todo-api -f

# supervisor
tail -f /var/log/todo-api.out.log
```

**Monitor metrics:**
- Response time
- Request rate
- Error rate
- Worker health

### Security Considerations

1. **Use HTTPS**: Configure SSL/TLS with reverse proxy
2. **Firewall**: Restrict port 8000 to internal network
3. **Rate Limiting**: Implement rate limiting at reverse proxy level
4. **Input Validation**: Already handled by Pydantic
5. **CORS**: Configure CORS if needed for web clients

### Health Checks and Load Balancing

Configure health check endpoint for load balancers:

```bash
curl http://localhost:8000/
# Returns 200 OK when healthy
```

Load balancer health check configuration:
- Endpoint: `GET /`
- Healthy response: HTTP 200
- Interval: 30 seconds
- Timeout: 5 seconds
- Unhealthy threshold: 3 failures

### Backup and Recovery

**Important:** This implementation uses in-memory storage only. Data is lost on restart.

**To preserve data:**
1. Implement persistent storage (database, file-based)
2. Add periodic data export
3. Consider adding data persistence in future phases

---

## Limitations

### Current Scope Limitations

The Phase 2 implementation has intentional limitations:

1. **In-Memory Storage Only**
   - Data is lost when the server restarts
   - No persistence across sessions
   - Not suitable for production applications requiring data retention

2. **No Authentication/Authorization**
   - All endpoints are publicly accessible
   - No user accounts or permissions
   - Suitable only for demonstration and development

3. **Single-User Demonstration Scope**
   - Designed for single-user scenarios
   - No multi-tenancy or data isolation
   - All tasks are shared across all users

4. **No Pagination**
   - All tasks returned in a single response
   - Performance concerns with large task lists (1,000+ tasks)
   - No filtering or sorting options

5. **No Rate Limiting**
   - No protection against API abuse
   - Vulnerable to denial-of-service attacks
   - No request throttling

6. **No CORS Configuration**
   - Cross-origin requests may be blocked
   - Requires additional configuration for web frontend access

7. **No Audit Logging**
   - No tracking of who made changes
   - No history of task modifications
   - Compliance concerns for regulated industries

### Technical Limitations

- **Maximum Task IDs**: Limited by Python's integer size (2^31 - 1)
- **Concurrent Updates**: No locking mechanism for concurrent updates to the same task
- **Memory Usage**: Task list stored entirely in memory (no disk-backed caching)
- **Scalability**: Single-process limitation without workers; even with workers, no distributed storage

### Known Issues

- Task IDs are not reused after deletion
- No data validation beyond Pydantic models
- No automatic data cleanup or garbage collection
- No request timeout handling
- No graceful shutdown on SIGTERM/SIGINT

### Mitigation Strategies

For production use, consider:
- Adding database persistence (PostgreSQL, MongoDB)
- Implementing authentication (OAuth2, JWT)
- Adding pagination and filtering
- Configuring rate limiting (nginx, middleware)
- Setting up CORS properly
- Adding audit logging
- Implementing proper error handling and recovery

---

## Next Steps

### Immediate Actions

1. **Access Swagger UI**
   - Open http://localhost:8000/docs
   - Explore all available endpoints
   - Try out the interactive documentation

2. **Review Full Documentation**
   - Read `README.md` for comprehensive API reference
   - Review `specs/1-todo-api-service/spec.md` for feature specification
   - Check implementation details in `src/main.py`

3. **Run Tests**
   - Execute test suite: `pytest tests/test_tasks.py -v`
   - Verify all 27 tests pass
   - Review test coverage: `pytest --cov=src --cov-report=html`

4. **Test All Endpoints**
   - Create tasks via POST /tasks
   - List tasks via GET /tasks
   - Update task titles via PUT /tasks/{id}
   - Toggle completion via PATCH /tasks/{id}/toggle
   - Delete tasks via DELETE /tasks/{id}

### Future Enhancements

Consider implementing in future phases:

- **Data Persistence**: Add database storage (SQLite, PostgreSQL, MongoDB)
- **Authentication**: Implement user accounts and API keys
- **Pagination**: Add pagination, filtering, and sorting to task lists
- **Search**: Add full-text search functionality
- **Categories/Tags**: Organize tasks into categories
- **Due Dates**: Add due dates and reminders
- **Priority Levels**: Add high/medium/low priority to tasks
- **Bulk Operations**: Support batch creation, update, and delete
- **WebSocket Support**: Real-time task updates
- **Export/Import**: Support CSV/JSON export and import

### Monitoring and Maintenance

- Set up monitoring (Prometheus, Grafana)
- Configure alerts for errors and performance issues
- Regular security updates: `pip install --upgrade`
- Keep dependencies up to date: `pip list --outdated`
- Review logs regularly for anomalies

### Community and Support

- **Documentation**: All available in project files
- **Tests**: Comprehensive test suite in `tests/test_tasks.py`
- **Specification**: Feature specification in `specs/1-todo-api-service/spec.md`
- **Implementation**: Clean code in `src/main.py`

---

## Quick Reference

### Essential Commands

```bash
# Install dependencies
pip install -e ".[dev]"

# Start development server
uvicorn src.main:app --reload

# Start production server
uvicorn src.main:app --host 0.0.0.0 --port 8000 --workers 4

# Run tests
pytest tests/test_tasks.py -v

# Run tests with coverage
pytest --cov=src --cov-report=html tests/test_tasks.py

# Health check
curl http://localhost:8000/
```

### API URLs

- Base URL: http://localhost:8000
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc
- OpenAPI: http://localhost:8000/openapi.json

### Endpoints Summary

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | / | Health check |
| GET | /tasks | List all tasks |
| POST | /tasks | Create new task |
| PUT | /tasks/{id} | Update task title |
| PATCH | /tasks/{id}/toggle | Toggle completion |
| DELETE | /tasks/{id} | Delete task |

---

## Support

For issues, questions, or contributions:

1. **Check the logs**: Review server logs for errors
2. **Review documentation**: Check README.md and this DEPLOYMENT.md
3. **Run tests**: Verify all tests pass
4. **Check dependencies**: Ensure all required packages are installed

---

**Deployment Guide Version**: 1.0.0
**Last Updated**: 2026-01-01
**For Todo API Service - Phase 2**
