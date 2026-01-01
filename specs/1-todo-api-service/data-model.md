# Data Model: Todo API Service

**Feature**: 1-todo-api-service
**Date**: 2026-01-01
**Related Requirements**: FR-001 to FR-004, FR-012

---

## Task Entity

### Purpose

Represents a single todo item that users can create, read, update, and delete. Tasks have a unique identifier, title, and completion status.

### Fields

| Field | Type | Description | Constraints | Default |
|-------|-------|-------------|-------------|
| id | integer | Unique identifier for the task | Auto-assigned (starts at 1, increments) |
| title | string | User-provided task description | Required |
| completed | boolean | Indicates if task is done | false |

### Validation Rules

1. **ID Assignment**:
   - Automatically assigned by system on creation
   - Monotonically increasing: 1, 2, 3, ...
   - Never reused (even after deletion)
   - Type: positive integer

2. **Title Validation**:
   - MUST NOT be empty string
   - MUST NOT be whitespace-only (e.g., "   ", "\t\n")
   - MUST be non-null
   - Trimmed for storage (leading/trailing whitespace removed)

3. **Completion Status**:
   - Defaults to `false` on creation
   - Boolean values only: `true` or `false`
   - Can be toggled: `false` ↔ `true`

### State Transitions

```
[Creation] ──────────────────────> (id: new, completed: false)
                                         │
                                         │ toggle()
                                         ↓
(id: existing, completed: true) ──────────────> [Deleted]
```

**Transitions**:
1. **Create**: New task with `completed = false`
2. **Toggle**: Switch `completed` between `false` and `true`
3. **Update**: Change `title` (id and completed remain unchanged)
4. **Delete**: Remove task entirely from storage

### In-Memory Storage

**Storage Structure**:
```python
# Global task store
tasks: Dict[int, Task] = {}

# Global ID counter
next_id: int = 1
```

**Operations**:

| Operation | Description | Complexity |
|-----------|-------------|-------------|
| Create task | `tasks[next_id] = Task(...); next_id += 1` | O(1) |
| Get task by ID | `return tasks[id]` | O(1) |
| List all tasks | `return list(tasks.values())` | O(n) |
| Update task | `tasks[id].title = new_title` | O(1) |
| Toggle completion | `tasks[id].completed = not tasks[id].completed` | O(1) |
| Delete task | `del tasks[id]` | O(1) |

### Serialization

**JSON Representation**:
```json
{
  "id": 1,
  "title": "Buy groceries",
  "completed": false
}
```

**Array Representation** (for /tasks GET response):
```json
{
  "tasks": [
    {"id": 1, "title": "Buy groceries", "completed": false},
    {"id": 2, "title": "Call mom", "completed": true}
  ]
}
```

### Relationship to API Endpoints

| Endpoint | Operation | Fields Affected |
|----------|------------|-----------------|
| POST /tasks | Create | id, title, completed |
| GET /tasks | Read all | All fields (all tasks) |
| PUT /tasks/{id} | Update title | title only |
| PATCH /tasks/{id}/toggle | Toggle status | completed only |
| DELETE /tasks/{id} | Delete | All fields (removes task) |

---

## Error Conditions

### Invalid Task ID

- **Condition**: Request references `id` not in `tasks` dict
- **Response**: HTTP 404 Not Found
- **Example**: Attempting to PUT `/tasks/999` when only tasks 1-5 exist

### Empty Title

- **Condition**: Title is empty string or whitespace-only
- **Response**: HTTP 422 Unprocessable Entity
- **Occurs on**: POST (create) or PUT (update title)
- **Validation**: Performed by Pydantic model

---

## Related Requirements

- **FR-001**: Allow users to create a new task
- **FR-002**: Validate that task titles are not empty or whitespace-only
- **FR-003**: Assign a unique integer identifier to each created task
- **FR-004**: Allow users to retrieve a list of all tasks
- **FR-005**: Allow users to update title of an existing task
- **FR-006**: Validate updated task titles are not empty or whitespace-only
- **FR-012**: Maintain task data only in memory during application lifecycle
