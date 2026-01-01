# Task Entity Contract

**Version**: 1.0.0
**Related Files**: [data-model.md](../data-model.md), [openapi.yaml](./openapi.yaml)

---

## Purpose

Defines the contract for the Task entity, including input/output schemas, validation rules, and error conditions. This contract is the source of truth for task data structure across the API.

---

## Entity Definition

### Task

**Purpose**: Represents a single todo item

**Fields**:

| Field | Type | Required | Description | Example |
|-------|-------|----------|-------------|
| id | integer | Yes | Unique identifier (auto-assigned) | 1 |
| title | string | Yes | Task title | "Buy groceries" |
| completed | boolean | Yes | Completion status | false |

---

## Input Schemas

### Create Task (POST /tasks)

**Request Body**:
```json
{
  "title": "Buy groceries"
}
```

**Validation**:
- `title` is required
- `title` MUST NOT be empty string
- `title` MUST NOT be whitespace-only

**Response** (201 Created):
```json
{
  "success": true,
  "task_id": 1
}
```

**Error Response** (422 Unprocessable Entity):
```json
{
  "detail": "Title cannot be empty or whitespace-only"
}
```

---

### Update Task Title (PUT /tasks/{id})

**Request Body**:
```json
{
  "title": "Buy groceries and milk"
}
```

**Validation**:
- `title` is required
- `title` MUST NOT be empty string
- `title` MUST NOT be whitespace-only

**Response** (200 OK):
```json
{
  "success": true
}
```

**Error Responses**:
- 404 Not Found:
  ```json
  {
    "detail": "Task with ID 999 not found"
  }
  ```
- 422 Unprocessable Entity:
  ```json
  {
    "detail": "Title cannot be empty or whitespace-only"
  }
  ```

---

### Toggle Task Completion (PATCH /tasks/{id})

**Request Body**: None (empty)

**Response** (200 OK):
```json
{
  "completed": true
}
```

**Error Response** (404 Not Found):
```json
{
  "detail": "Task with ID 999 not found"
}
```

---

### Delete Task (DELETE /tasks/{id})

**Request Body**: None (empty)

**Response** (200 OK):
```json
{
  "success": true
}
```

**Error Response** (404 Not Found):
```json
{
  "detail": "Task with ID 999 not found"
}
```

---

## Output Schemas

### Task List (GET /tasks)

**Response** (200 OK):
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

---

## Validation Rules

### Title Validation

**Valid**:
- "Buy groceries"
- "  Call mom  " (trimmed to "Call mom")
- "Task #1"
- "学习中文" (Unicode supported)

**Invalid** (422 error):
- "" (empty string)
- "   " (whitespace-only)
- "\t\n" (whitespace characters only)
- null (missing field)

### Task ID Validation

**Valid**:
- 1, 2, 3, ... (positive integers)
- Existing task IDs

**Invalid** (404 error):
- 0 (not valid)
- -1 (negative)
- 999 (non-existent task ID)

---

## Error Taxonomy

| Status Code | Condition | Error Message |
|-------------|-----------|---------------|
| 200 | Successful GET, PUT, DELETE, PATCH | N/A (returns operation result) |
| 201 | Successful POST (task created) | N/A (returns task_id) |
| 404 | Task ID not found | "Task with ID {id} not found" |
| 422 | Validation failure | "Title cannot be empty or whitespace-only" |

---

## Related Requirements

- **FR-001**: Create a new task
- **FR-002**: Validate task titles
- **FR-003**: Assign unique ID
- **FR-004**: Retrieve all tasks
- **FR-005**: Update task title
- **FR-006**: Validate updated task titles
- **FR-007**: 404 for update non-existent task
- **FR-008**: Toggle task completion
- **FR-009**: 404 for toggle non-existent task
- **FR-010**: Delete task
- **FR-011**: 404 for delete non-existent task
- **FR-014**: Appropriate HTTP status codes
- **FR-015**: Descriptive error messages
