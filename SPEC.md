# TODO App - Spec-Kit Plus Format

## Overview

**Product**: TODO App - Personal Task Management Console Application

**Purpose**: CLI-based task management system for individual users who prefer command-line workflows

**Scope**:
- Single-user task management (personal use)
- Flexible storage backends (JSON, SQLite)
- Dual interface modes (command-based, interactive REPL)
- Task organization via categories and priorities
- Due date tracking with overdue detection

**Out of Scope**: Multi-user collaboration, cloud sync, mobile app, recurring todos, email notifications

---

## 1. Data Models

### 1.1 Todo

**Definition**: Core task entity

**Fields**:
```
id: UUID (v4, auto-generated)
  - Type: string
  - Format: UUID v4
  - Immutable: yes
  - Unique: yes

title: string (required)
  - Min length: 1
  - Max length: 500
  - Validation: Non-empty, no leading/trailing whitespace
  - Example: "Buy groceries"

description: string (optional)
  - Min length: 0
  - Max length: 2000
  - Default: ""
  - Example: "Get milk, eggs, cheese from Whole Foods"

category: string
  - Min length: 1
  - Max length: 50
  - Default: "General"
  - Validation: Must match existing category name
  - Example: "Personal", "Work", "Shopping"

priority: enum [High, Medium, Low]
  - Default: "Medium"
  - Validation: One of exactly: High, Medium, Low (case-sensitive)
  - Example: "High"

status: enum [pending, completed]
  - Default: "pending"
  - Validation: One of: pending, completed
  - State transitions: pending → completed (via complete_todo)
  - Example: "pending"

due_date: date (optional)
  - Format: ISO 8601 (YYYY-MM-DD)
  - Constraint: due_date >= today (if set, cannot be past date)
  - Default: null
  - Example: "2025-01-15"

created_at: ISO 8601 timestamp
  - Format: YYYY-MM-DDTHH:MM:SSZ
  - Immutable: yes
  - Set by: System (current UTC time)
  - Example: "2025-01-10T09:30:00Z"

completed_at: ISO 8601 timestamp (optional)
  - Format: YYYY-MM-DDTHH:MM:SSZ
  - Default: null
  - Set by: System when status changes to completed
  - Example: "2025-01-12T14:45:00Z"

updated_at: ISO 8601 timestamp
  - Format: YYYY-MM-DDTHH:MM:SSZ
  - Updated: Every modification
  - Set by: System (current UTC time)
  - Example: "2025-01-12T14:45:00Z"
```

**State Machine**:
```
[pending] --complete_todo--> [completed]
         --update_todo--> [pending]
         --delete_todo--> [deleted]
```

**Serialization**:
```json
{
  "id": "550e8400-e29b-41d4-a716-446655440000",
  "title": "Buy groceries",
  "description": "Get milk, eggs, cheese",
  "category": "Shopping",
  "priority": "High",
  "status": "pending",
  "due_date": "2025-01-15",
  "created_at": "2025-01-10T09:30:00Z",
  "completed_at": null,
  "updated_at": "2025-01-10T09:30:00Z"
}
```

### 1.2 Category

**Definition**: User-defined grouping for todos

**Fields**:
```
name: string (required)
  - Min length: 1
  - Max length: 50
  - Validation: Non-empty, unique across all categories
  - Format: Alphanumeric + spaces allowed
  - Example: "Work", "Personal", "Shopping"

color: string (optional)
  - Format: Hex color code (#RRGGBB) or color name
  - Default: null
  - Example: "#FF5733" or "red"

description: string (optional)
  - Min length: 0
  - Max length: 200
  - Default: ""
  - Example: "All work-related tasks"
```

**Default Categories** (auto-created on first run):
- General
- Work
- Personal
- Shopping
- Health

**Serialization**:
```json
{
  "name": "Work",
  "color": "#0066CC",
  "description": "Work-related tasks"
}
```

---

## 2. CLI Endpoints (Commands)

### 2.1 todo add

**Syntax**:
```bash
todo add <title> [--desc <description>] [--cat <category>] [--pri <priority>] [--due <date>]
```

**Parameters**:
- `title` (positional, required): Task title (1-500 chars)
- `--desc` (optional): Task description (0-2000 chars)
- `--cat` (optional): Category name (must exist; default: "General")
- `--pri` (optional): Priority [High|Medium|Low] (default: "Medium")
- `--due` (optional): Due date in YYYY-MM-DD format (>= today)

**Validation**:
- title: Required, non-empty, <= 500 chars
- description: Optional, <= 2000 chars
- category: Optional, must exist in categories list
- priority: Optional, must be High/Medium/Low
- due_date: Optional, must be YYYY-MM-DD format and >= today

**Returns**:
- Exit code: 0 (success)
- Output: Confirmation message with todo ID
- Format: Plain text with success indicator (✓)

**Example**:
```bash
$ todo add "Buy groceries" --desc "Milk, eggs, cheese" --cat Shopping --pri High --due 2025-01-15

✓ Todo added with ID: 550e8400-e29b-41d4-a716-446655440000
```

**Error Cases**:
- Missing title: Exit 2, message: "error: title is required"
- Invalid priority: Exit 1, message: "error: priority must be High, Medium, or Low"
- Invalid date format: Exit 1, message: "error: due date must be YYYY-MM-DD"
- Date in past: Exit 1, message: "error: due date cannot be in the past"
- Category not found: Exit 1, message: "error: category 'Unknown' not found"

---

### 2.2 todo list

**Syntax**:
```bash
todo list [--status <status>] [--cat <category>] [--sort <field>]
```

**Parameters**:
- `--status` (optional): Filter by status [all|pending|completed] (default: "all")
- `--cat` (optional): Filter by category name
- `--sort` (optional): Sort by [due|priority|created|category] (default: "due")

**Validation**:
- status: Must be all, pending, or completed
- category: If provided, must exist
- sort: Must be due, priority, created, or category

**Returns**:
- Exit code: 0 (success)
- Output: Formatted table of todos
- Columns: ID | Status | Title | Category | Priority | Due Date

**Example Output**:
```
ID                                 Status     Title            Category    Priority   Due Date
─────────────────────────────────  ────────   ────────────────  ──────────  ────────   ──────────
550e8400-e29b-41d4-a716-446655440  pending    Buy groceries    Shopping    High       2025-01-15
6ba7b810-9dad-11d1-80b4-00c04fd430  completed  Call dentist     Health      Medium     2025-01-10
```

**With Filters**:
```bash
$ todo list --status pending --cat Work --sort priority

ID                                 Status     Title              Category    Priority   Due Date
─────────────────────────────────  ────────   ─────────────────  ──────────  ────────   ──────────
550e8400-e29b-41d4-a716-446655440  pending    Finish report      Work        High       2025-01-15
6ba7b810-9dad-11d1-80b4-00c04fd430  pending    Send email         Work        Medium     2025-01-20
```

**Error Cases**:
- Invalid status: Exit 2, message: "error: status must be all, pending, or completed"
- Category not found: Exit 1, message: "error: category 'Unknown' not found"
- No todos: Exit 0, output: "(no todos)"

---

### 2.3 todo view

**Syntax**:
```bash
todo view <id>
```

**Parameters**:
- `id` (positional, required): Todo UUID

**Validation**:
- id: Must be valid UUID v4 format

**Returns**:
- Exit code: 0 (success)
- Output: Detailed todo information, key-value format

**Example Output**:
```
ID:           550e8400-e29b-41d4-a716-446655440000
Title:        Buy groceries
Description:  Get milk, eggs, cheese from Whole Foods
Category:     Shopping
Priority:     High
Status:       pending
Due Date:     2025-01-15 (5 days remaining)
Created At:   2025-01-10T09:30:00Z
Updated At:   2025-01-10T09:30:00Z
```

**Error Cases**:
- Invalid UUID format: Exit 2, message: "error: invalid UUID format"
- Todo not found: Exit 1, message: "error: todo with ID '...' not found"

---

### 2.4 todo done

**Syntax**:
```bash
todo done <id>
```

**Parameters**:
- `id` (positional, required): Todo UUID

**Effect**:
- Mark todo status as "completed"
- Set completed_at timestamp to current UTC time
- Update updated_at to current UTC time

**Returns**:
- Exit code: 0 (success)
- Output: Confirmation message

**Example**:
```bash
$ todo done 550e8400-e29b-41d4-a716-446655440000

✓ Todo completed: Buy groceries
```

**Error Cases**:
- Todo not found: Exit 1, message: "error: todo not found"
- Already completed: Exit 1, message: "error: todo is already completed"

---

### 2.5 todo delete

**Syntax**:
```bash
todo delete <id>
```

**Parameters**:
- `id` (positional, required): Todo UUID

**Effect**:
- Remove todo from storage permanently
- Cannot be undone (no undo functionality in MVP)

**Returns**:
- Exit code: 0 (success)
- Output: Confirmation message

**Example**:
```bash
$ todo delete 550e8400-e29b-41d4-a716-446655440000

✓ Todo deleted: Buy groceries
```

**Error Cases**:
- Todo not found: Exit 1, message: "error: todo not found"

---

### 2.6 todo edit

**Syntax**:
```bash
todo edit <id> [--title <title>] [--desc <description>] [--cat <category>] [--pri <priority>] [--due <date>]
```

**Parameters**:
- `id` (positional, required): Todo UUID
- `--title` (optional): New title (1-500 chars)
- `--desc` (optional): New description (0-2000 chars, or empty string to clear)
- `--cat` (optional): New category (must exist)
- `--pri` (optional): New priority [High|Medium|Low]
- `--due` (optional): New due date YYYY-MM-DD (or "none" to clear)

**Effect**:
- Update specified fields only
- Preserve created_at
- Update updated_at to current time
- Preserve status and completed_at

**Returns**:
- Exit code: 0 (success)
- Output: Confirmation with updated fields

**Example**:
```bash
$ todo edit 550e8400-e29b-41d4-a716-446655440000 --pri High --due 2025-01-20

✓ Todo updated: Buy groceries
  Priority: Medium → High
  Due Date: 2025-01-15 → 2025-01-20
```

**Error Cases**:
- No fields provided: Exit 2, message: "error: at least one field to update required"
- Invalid field value: Exit 1, message: "error: invalid <field> value"
- Todo not found: Exit 1, message: "error: todo not found"

---

### 2.7 todo categories

**Syntax**:
```bash
todo categories list
todo categories add <name> [--color <color>] [--desc <description>]
todo categories remove <name>
```

**Subcommand: list**
- Lists all categories with count of todos in each
- Format: Table with Name | Color | Description | Count

**Subcommand: add**
- Parameters:
  - `name` (required): Category name (1-50 chars, unique)
  - `--color` (optional): Hex color code
  - `--desc` (optional): Description (0-200 chars)

**Subcommand: remove**
- Parameters:
  - `name` (required): Category name to remove
- Effect: Remove category, reassign all todos to "General"
- Cannot remove "General" category

**Examples**:
```bash
$ todo categories list

Name        Color     Description              Count
──────────  ────────  ────────────────────────  ──────
General               All tasks                 5
Work        #0066CC   Work-related tasks        12
Personal    #FF5733   Personal tasks            8
Shopping    #00CC00   Shopping list             3

$ todo categories add "Finance" --color "#FFD700" --desc "Financial planning tasks"

✓ Category added: Finance

$ todo categories remove "Finance"

✓ Category removed: Finance (3 todos reassigned to General)
```

---

### 2.8 todo config

**Syntax**:
```bash
todo config show
todo config set-storage <backend>
```

**Subcommand: show**
- Displays current configuration
- Shows: storage backend, data directory, default values

**Subcommand: set-storage**
- Parameters:
  - `backend` (required): "json" or "sqlite"
- Effect: Migrate all data to new backend, save config

**Example**:
```bash
$ todo config show

Configuration
──────────────────────────────────
Storage Backend:  json
Data Directory:   /Users/user/.todo-app
Default Priority: Medium
Default Category: General
UI Theme:         auto

$ todo config set-storage sqlite

Migrating data from JSON to SQLite...
✓ Migration complete (25 todos migrated)
✓ Config updated: storage backend is now sqlite
```

---

### 2.9 todo help

**Syntax**:
```bash
todo help [command]
```

**Parameters**:
- `command` (optional): Specific command to get help for

**Returns**:
- Exit code: 0
- Output: Help text for command or all commands

**Example**:
```bash
$ todo help add

Usage: todo add <title> [options]

Add a new todo task.

Options:
  --desc <text>         Task description (optional, max 2000 chars)
  --cat <category>      Category name (optional, default: General)
  --pri <priority>      Priority level (optional, default: Medium)
                        Values: High, Medium, Low
  --due <date>          Due date in YYYY-MM-DD format (optional)

Examples:
  todo add "Buy milk"
  todo add "Finish report" --cat Work --pri High --due 2025-01-20
```

---

### 2.10 todo version

**Syntax**:
```bash
todo version
```

**Returns**:
- Exit code: 0
- Output: Version number

**Example**:
```bash
$ todo version

TODO App version 0.1.0
```

---

## 3. Interactive Mode (REPL)

### 3.1 Entry Point

**Invocation**:
```bash
python -m todo        # Interactive mode (default)
python -m todo add    # Command mode
```

**First Run**: Displays configuration wizard
- Asks user to choose storage backend (JSON or SQLite)
- Creates configuration file
- Initializes storage

### 3.2 Main Menu

**Display**:
```
╔════════════════════════════════════╗
║        TODO App - Main Menu        ║
╠════════════════════════════════════╣
║  1. View All Todos                 ║
║  2. Add New Todo                   ║
║  3. Complete Todo                  ║
║  4. Edit Todo                      ║
║  5. Delete Todo                    ║
║  6. View by Category               ║
║  7. View Overdue Todos             ║
║  8. Manage Categories              ║
║  9. Settings                       ║
║  10. Exit                          ║
╚════════════════════════════════════╝

Select option (1-10):
```

### 3.3 Option Flows

**Option 1: View All Todos**
```
Prompt: Show todos with status filter? (All/Pending/Completed) [All]:
  → Displays formatted table
  → "Select todo ID to view details (or press Enter to skip): "
  → Shows selected todo details
```

**Option 2: Add New Todo**
```
Prompt: Todo title (required): Buy groceries
Prompt: Description (optional, press Enter to skip): Get milk and eggs
Prompt: Category (show list with option to add new) [General]: Shopping
Prompt: Priority (1=High, 2=Medium, 3=Low) [2]: 1
Prompt: Due date (YYYY-MM-DD, optional, press Enter to skip): 2025-01-20
Confirmation: ✓ Todo added with ID: 550e8400-...
```

**Option 3: Complete Todo**
```
Displays: Pending todos only
Prompt: Select todo ID to complete (or Enter to skip): 550e8400-...
Confirmation: ✓ Todo completed: Buy groceries
```

**Option 4: Edit Todo**
```
Displays: All todos with numbers
Prompt: Select todo ID to edit (or Enter to skip): 550e8400-...
Shows: [1] Title  [2] Description  [3] Category  [4] Priority  [5] Due Date
Prompt: Which field to edit? [1-5]: 1
Prompt: New title: Updated title
Confirmation: ✓ Todo updated
```

**Option 5: Delete Todo**
```
Displays: All todos
Prompt: Select todo ID to delete (or Enter to skip): 550e8400-...
Prompt: Confirm deletion? (Y/n) [n]: Y
Confirmation: ✓ Todo deleted
```

**Option 6: View by Category**
```
Displays: List of categories with counts
Prompt: Select category (or press Enter to skip): Work
Displays: Todos in that category as table
```

**Option 7: View Overdue Todos**
```
Displays: All todos with due_date < today and status=pending
Format: Table with emphasis on due dates (colored red for overdue)
```

**Option 8: Manage Categories**
```
Submenu:
  [1] List Categories
  [2] Add Category
  [3] Remove Category
  [0] Back to Main Menu

Select option:
```

**Option 9: Settings**
```
Submenu:
  [1] View Configuration
  [2] Switch Storage Backend
  [3] View Statistics
  [0] Back to Main Menu

Select option:
```

**Option 10: Exit**
```
Confirmation: Exiting TODO App
  → Save state (if needed)
  → Exit cleanly with code 0
```

---

## 4. Internal Functions (Business Logic)

### 4.1 TodoService

**Class**: `TodoService(storage: StorageBackend)`

#### 4.1.1 add_todo()

**Signature**:
```python
def add_todo(
    title: str,
    description: str = "",
    category: str = "General",
    priority: str = "Medium",
    due_date: Optional[str] = None
) -> Todo
```

**Parameters**:
- `title`: 1-500 characters, required
- `description`: 0-2000 characters, optional
- `category`: 1-50 characters, must exist, default "General"
- `priority`: Must be "High", "Medium", or "Low", default "Medium"
- `due_date`: YYYY-MM-DD format, must be >= today, optional

**Validation**:
- Validates all inputs before creation
- Raises `ValidationError` if any constraint violated

**Process**:
1. Validate all inputs
2. Generate UUID v4 for id
3. Set created_at = current UTC time
4. Set updated_at = current UTC time
5. Set status = "pending"
6. Set completed_at = null
7. Create Todo object
8. Save to storage
9. Return created Todo

**Returns**: `Todo` object

**Raises**:
- `ValidationError` - if any input invalid
- `StorageError` - if save fails

**Example**:
```python
service = TodoService(storage)
todo = service.add_todo(
    title="Buy groceries",
    description="Milk, eggs, cheese",
    category="Shopping",
    priority="High",
    due_date="2025-01-15"
)
# Returns: Todo(id="550e8400-...", title="Buy groceries", ...)
```

---

#### 4.1.2 list_todos()

**Signature**:
```python
def list_todos() -> List[Todo]
```

**Process**:
1. Load all todos from storage
2. Return in creation order (created_at ascending)

**Returns**: `List[Todo]` (empty list if none exist)

**Raises**: `StorageError` if load fails

**Example**:
```python
todos = service.list_todos()
# Returns: [Todo(...), Todo(...), ...]
```

---

#### 4.1.3 list_todos_filtered()

**Signature**:
```python
def list_todos_filtered(
    status: Optional[str] = None,
    category: Optional[str] = None,
    priority: Optional[str] = None,
    overdue_only: bool = False,
    sort_by: Optional[str] = None
) -> List[Todo]
```

**Parameters**:
- `status`: "pending", "completed", or None (all)
- `category`: Category name or None (all)
- `priority`: "High", "Medium", "Low", or None (all)
- `overdue_only`: If True, return only todos with due_date < today and status=pending
- `sort_by`: "due", "priority", "created", "category", or None (default: "due")

**Process**:
1. Load all todos
2. Apply filters in sequence
3. Apply sort order
4. Return filtered/sorted list

**Returns**: `List[Todo]`

**Example**:
```python
pending = service.list_todos_filtered(status="pending", sort_by="due")
overdue = service.list_todos_filtered(overdue_only=True)
```

---

#### 4.1.4 get_todo()

**Signature**:
```python
def get_todo(id: str) -> Todo
```

**Parameters**:
- `id`: UUID string

**Process**:
1. Load all todos
2. Find by id
3. Return if found

**Returns**: `Todo` object

**Raises**:
- `NotFoundError` - if todo not found
- `ValidationError` - if id not valid UUID

---

#### 4.1.5 update_todo()

**Signature**:
```python
def update_todo(id: str, **kwargs) -> Todo
```

**Parameters** (at least one required):
- `title`: str (1-500 chars)
- `description`: str (0-2000 chars)
- `category`: str (must exist)
- `priority`: str (High/Medium/Low)
- `due_date`: str (YYYY-MM-DD format, or None to clear)

**Process**:
1. Get existing todo
2. Validate new values
3. Update fields
4. Preserve created_at
5. Set updated_at = current UTC time
6. Preserve status and completed_at
7. Save
8. Return updated Todo

**Returns**: `Todo` object

**Raises**:
- `NotFoundError` - if todo not found
- `ValidationError` - if new values invalid

**Example**:
```python
updated = service.update_todo(
    "550e8400-...",
    title="Updated title",
    priority="High"
)
```

---

#### 4.1.6 complete_todo()

**Signature**:
```python
def complete_todo(id: str) -> Todo
```

**Parameters**:
- `id`: UUID string

**Process**:
1. Get todo
2. Verify status is "pending"
3. Set status = "completed"
4. Set completed_at = current UTC time
5. Set updated_at = current UTC time
6. Save
7. Return updated Todo

**Returns**: `Todo` object

**Raises**:
- `NotFoundError` - if todo not found
- `ValidationError` - if todo already completed

---

#### 4.1.7 delete_todo()

**Signature**:
```python
def delete_todo(id: str) -> None
```

**Process**:
1. Get todo (verify exists)
2. Remove from storage
3. Return None

**Raises**: `NotFoundError` if todo not found

---

### 4.2 CategoryService

**Class**: `CategoryService(storage: StorageBackend)`

#### 4.2.1 list_categories()

**Signature**:
```python
def list_categories() -> List[Category]
```

**Returns**: `List[Category]`

---

#### 4.2.2 add_category()

**Signature**:
```python
def add_category(
    name: str,
    color: Optional[str] = None,
    description: str = ""
) -> Category
```

**Validation**:
- name: 1-50 chars, non-empty, unique
- color: Valid hex code or color name (optional)
- description: 0-200 chars

**Raises**: `ValidationError` if name not unique or invalid

---

#### 4.2.3 remove_category()

**Signature**:
```python
def remove_category(name: str) -> None
```

**Process**:
1. Verify category exists
2. Verify not "General" (cannot remove)
3. Find all todos with this category
4. Update their category to "General"
5. Delete category
6. Save

**Raises**:
- `NotFoundError` - if category not found
- `ValidationError` - if attempting to remove "General"

---

### 4.3 FilterManager

**Class**: Static utility class

#### 4.3.1 filter_by_status()

**Signature**:
```python
@staticmethod
def filter_by_status(todos: List[Todo], status: str) -> List[Todo]
```

**Parameters**:
- `status`: "pending", "completed", or "all"

**Returns**: Filtered list

---

#### 4.3.2 sort_by_due_date()

**Signature**:
```python
@staticmethod
def sort_by_due_date(todos: List[Todo]) -> List[Todo]
```

**Order**: Todos with no due date appear last; others ascending by date

**Example**:
```
Input:  [due: 2025-01-20, due: null, due: 2025-01-10]
Output: [due: 2025-01-10, due: 2025-01-20, due: null]
```

---

### 4.4 Validator

**Class**: Static utility class

#### 4.4.1 validate_title()

**Signature**:
```python
@staticmethod
def validate_title(title: str) -> None
```

**Validation**:
- Non-empty
- Max 500 characters
- Strip leading/trailing whitespace

**Raises**: `ValidationError` with message if invalid

---

#### 4.4.2 validate_priority()

**Signature**:
```python
@staticmethod
def validate_priority(priority: str) -> None
```

**Validation**: Must be exactly "High", "Medium", or "Low"

**Raises**: `ValidationError` if invalid

---

#### 4.4.3 validate_due_date()

**Signature**:
```python
@staticmethod
def validate_due_date(due_date: str) -> None
```

**Validation**:
- Format: YYYY-MM-DD
- Date must be >= today (no past dates)

**Raises**: `ValidationError` if invalid or in past

---

## 5. Storage Interface

### 5.1 StorageBackend (Abstract)

**Methods**:
```python
class StorageBackend(ABC):
    @abstractmethod
    def initialize(self) -> None:
        """Initialize storage (create directories/tables)."""

    @abstractmethod
    def load_todos(self) -> List[Todo]:
        """Load all todos from storage."""

    @abstractmethod
    def save_todos(self, todos: List[Todo]) -> None:
        """Save all todos to storage (full overwrite)."""

    @abstractmethod
    def load_categories(self) -> List[Category]:
        """Load all categories from storage."""

    @abstractmethod
    def save_categories(self, categories: List[Category]) -> None:
        """Save all categories to storage."""
```

### 5.2 JSON Storage

**Location**: `~/.todo-app/`

**Files**:
- `config.json` - App configuration
- `todos.json` - All todos (array)
- `categories.json` - All categories (array)

**Format**: Pretty-printed JSON

**Atomic Writes**: Write to temp file, rename to prevent corruption

### 5.3 SQLite Storage

**Location**: `~/.todo-app/todo.db`

**Schema**:
```sql
CREATE TABLE todos (
  id TEXT PRIMARY KEY,
  title TEXT NOT NULL,
  description TEXT,
  category TEXT NOT NULL DEFAULT 'General',
  priority TEXT NOT NULL DEFAULT 'Medium',
  status TEXT NOT NULL DEFAULT 'pending',
  due_date TEXT,
  created_at TEXT NOT NULL,
  completed_at TEXT,
  updated_at TEXT NOT NULL
);

CREATE INDEX idx_status ON todos(status);
CREATE INDEX idx_category ON todos(category);
CREATE INDEX idx_priority ON todos(priority);
CREATE INDEX idx_due_date ON todos(due_date);

CREATE TABLE categories (
  name TEXT PRIMARY KEY,
  color TEXT,
  description TEXT
);
```

---

## 6. Error Handling

### 6.1 Exception Hierarchy

```
TodoAppException (base)
├── ValidationError
│   └── Invalid input (title, priority, date format, etc.)
├── NotFoundError
│   └── Resource doesn't exist (todo, category)
├── StorageError
│   └── Persistence operation failed
└── ConfigurationError
    └── Setup or configuration issue
```

### 6.2 Error Messages

**Exit Codes**:
- 0: Success
- 1: Application error (business logic)
- 2: Argument/syntax error

**Message Format**:
```
error: <specific description>
```

**Examples**:
```
error: title is required
error: priority must be High, Medium, or Low
error: due date must be YYYY-MM-DD
error: due date cannot be in the past
error: category 'Unknown' not found
error: todo with ID '...' not found
```

---

## 7. Performance Requirements (SLO)

**Operation Targets**:
- Add todo: < 100ms
- List todos (100 items): < 100ms
- List with filter/sort: < 100ms
- Complete todo: < 100ms
- Delete todo: < 100ms
- Startup time: < 100ms
- **Total operation time: < 2 seconds**

**Scalability**:
- JSON backend: Up to 1000 todos (reasonable limit)
- SQLite backend: 10,000+ todos with similar performance

---

## 8. Configuration

### 8.1 Config File Location

`~/.todo-app/config.json`

### 8.2 Config Structure

```json
{
  "version": "1.0",
  "storage_backend": "json",
  "data_dir": "~/.todo-app",
  "default_priority": "Medium",
  "default_category": "General",
  "ui_theme": "auto"
}
```

### 8.3 First Run

1. Check if config exists
2. If not: Show wizard
3. Wizard:
   - Greet user
   - Ask for storage backend (JSON or SQLite)
   - Create config file
   - Initialize storage
   - Create default categories

---

## 9. Input Validation Matrix

| Field | Type | Required | Min | Max | Format | Special Rules |
|-------|------|----------|-----|-----|--------|---------------|
| title | string | yes | 1 | 500 | UTF-8 | No leading/trailing spaces |
| description | string | no | 0 | 2000 | UTF-8 | None |
| category | string | no | 1 | 50 | UTF-8 | Must exist |
| priority | enum | no | - | - | High/Medium/Low | Case-sensitive |
| status | enum | no | - | - | pending/completed | Read-only (set via operations) |
| due_date | date | no | - | - | YYYY-MM-DD | Must be >= today |
| id | UUID | no | - | - | UUID v4 | Auto-generated |

---

## 10. Example Workflows

### 10.1 Add and Complete Todo

**Command Mode**:
```bash
$ todo add "Buy groceries" --cat Shopping --pri High --due 2025-01-15
✓ Todo added with ID: 550e8400-e29b-41d4-a716-446655440000

$ todo list --status pending
ID                                 Status     Title            Category    Priority   Due Date
──────────────────────────────────  ────────   ──────────────── ──────────  ────────   ──────────
550e8400-e29b-41d4-a716-446655440  pending    Buy groceries    Shopping    High       2025-01-15

$ todo done 550e8400-e29b-41d4-a716-446655440000
✓ Todo completed: Buy groceries

$ todo list --status completed
ID                                 Status     Title            Category    Priority   Due Date
──────────────────────────────────  ────────   ──────────────── ──────────  ────────   ──────────
550e8400-e29b-41d4-a716-446655440  completed  Buy groceries    Shopping    High       2025-01-15
```

### 10.2 Interactive Mode Flow

```bash
$ python -m todo

╔════════════════════════════════════╗
║        TODO App - Main Menu        ║
╠════════════════════════════════════╣
║  1. View All Todos                 ║
║  2. Add New Todo                   ║
│ ... etc ...
╚════════════════════════════════════╝

Select option (1-10): 2

Todo title (required): Buy milk
Description (optional, press Enter to skip): Need 1 gallon
Category [General]: Shopping
Priority (1=High, 2=Medium, 3=Low) [2]: 3
Due date (YYYY-MM-DD, optional, press Enter to skip): 2025-01-12

✓ Todo added with ID: 6ba7b810-9dad-11d1-80b4-00c04fd430

Select option (1-10): 1
... displays todos ...

Select option (1-10): 10
Exiting TODO App
```

### 10.3 Storage Migration

```bash
$ todo config show
Storage Backend:  json

$ todo config set-storage sqlite
Migrating data from JSON to SQLite...
  → Loading 25 todos from JSON
  → Creating SQLite database
  → Inserting todos
  → Migrating categories
  → Verifying integrity
✓ Migration complete (25 todos migrated)
✓ Config updated: storage backend is now sqlite

$ todo config show
Storage Backend:  sqlite
```

---

## 11. Acceptance Criteria

### Functional
- [x] Add, list, view, complete, delete, edit todos
- [x] Filter by status, category, priority
- [x] Sort by due date, priority, created date, category
- [x] Manage categories (add, list, remove)
- [x] Both command and interactive modes functional
- [x] Both JSON and SQLite backends working
- [x] Configuration wizard on first run
- [x] Help system for all commands

### Non-Functional
- [x] All operations complete in < 2 seconds
- [x] Cross-platform (Windows, macOS, Linux)
- [x] 85%+ test coverage
- [x] Clean, consistent CLI output
- [x] Helpful error messages
- [x] Proper exit codes

### Data Integrity
- [x] No data loss during operations
- [x] Atomic writes prevent corruption
- [x] Storage migration preserves all data
- [x] Timestamps accurate (UTC)
- [x] UUID collision impossible

---

## 12. Future Enhancements

- Undo/redo functionality
- Bulk operations
- Import/export (CSV)
- Search/fuzzy find
- Statistics dashboard
- Recurring todos
- Tags in addition to categories
- Custom color themes
- Shell completion (bash/zsh)
