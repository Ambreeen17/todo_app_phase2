# TODO App - Requirements Specification

## 1. Product Overview

**Name:** TODO App (Personal Task Management Console Application)

**Purpose:** A command-line todo management application that helps users organize, prioritize, and track personal tasks with flexible categorization and due date management.

**Target Users:** Individual users who prefer CLI-based task management and want lightweight, fast task tracking.

**Success Metrics:**
- Users can add, list, complete, and delete todos in < 2 seconds per operation
- Data persists across sessions reliably
- All core features accessible via both interactive and command modes

---

## 2. Core Features

### 2.1 Todo Management

| Feature | Description | Priority |
|---------|-------------|----------|
| **Add Todo** | Create new todo with optional title, description, category, priority, due date | P0 |
| **List Todos** | Display all todos with filtering/sorting options | P0 |
| **View Todo** | Show detailed info for a specific todo | P0 |
| **Mark Complete** | Toggle todo status (pending → completed) | P0 |
| **Delete Todo** | Remove todo permanently | P0 |
| **Edit Todo** | Modify title, description, category, priority, due date | P0 |

### 2.2 Organization

| Feature | Description | Priority |
|---------|-------------|----------|
| **Categories/Projects** | Assign todos to user-defined categories | P0 |
| **Priority Levels** | Assign priority: High, Medium, Low | P0 |
| **Due Dates** | Set and track due dates; show overdue todos | P0 |
| **Status Filtering** | Filter by: All, Completed, Pending, Overdue | P0 |
| **Category Filtering** | View todos by specific category | P1 |
| **Sort Options** | Sort by: Due date, Priority, Created date, Category | P1 |

### 2.3 Data Persistence

| Feature | Description | Priority |
|---------|-------------|----------|
| **JSON Storage** | Store todos in JSON file format | P0 |
| **SQLite Storage** | Store todos in SQLite database | P0 |
| **Storage Selection** | User can choose storage backend on first run | P0 |
| **Auto-save** | Changes saved automatically after each operation | P0 |

### 2.4 Interface Modes

| Feature | Description | Priority |
|---------|-------------|----------|
| **Command Mode** | Execute single commands: `todo add`, `todo list`, etc. | P0 |
| **Interactive Mode** | Persistent REPL menu with numbered options | P0 |
| **Help System** | Display available commands and usage examples | P0 |

---

## 3. Data Model

### Todo Object

```
{
  "id": "unique-identifier",
  "title": "string (required)",
  "description": "string (optional)",
  "category": "string (default: 'General')",
  "priority": "High|Medium|Low (default: 'Medium')",
  "status": "pending|completed (default: 'pending')",
  "due_date": "YYYY-MM-DD (optional, null if not set)",
  "created_at": "ISO 8601 timestamp",
  "completed_at": "ISO 8601 timestamp (null if pending)",
  "updated_at": "ISO 8601 timestamp"
}
```

### Category Object (Metadata)

```
{
  "name": "string",
  "color": "optional color code",
  "description": "optional category description"
}
```

---

## 4. Interaction Flows

### 4.1 Command Mode Flow

```
Entry Point: python -m todo <command> [arguments]

Commands:
├── add <title> [--desc <description>] [--cat <category>] [--pri <priority>] [--due <YYYY-MM-DD>]
│   └── Creates new todo, displays confirmation with ID
├── list [--status pending|completed|all] [--cat <category>] [--sort due|priority|created]
│   └── Displays filtered/sorted list of todos
├── view <id>
│   └── Shows detailed view of specific todo
├── done <id>
│   └── Marks todo as completed
├── delete <id>
│   └── Removes todo (with confirmation prompt)
├── edit <id> [--title] [--desc] [--cat] [--pri] [--due]
│   └── Updates todo properties
├── categories [list|add|remove]
│   └── Manage categories
├── help [command]
│   └── Display help information
└── config [show|set-storage]
    └── View/change app configuration
```

### 4.2 Interactive Mode Flow

```
Entry Point: python -m todo (no arguments)

Menu:
1. View All Todos
   ├── Display todos (with status/category filter options)
   └── Select todo to view details
2. Add New Todo
   ├── Prompt for title (required)
   ├── Prompt for description (optional)
   ├── Prompt for category (list existing + add new option)
   ├── Prompt for priority (High/Medium/Low)
   └── Prompt for due date (optional)
3. Complete Todo
   ├── Show pending todos
   └── Select todo to mark complete
4. Edit Todo
   ├── Show all todos
   ├── Select todo
   └── Choose field to edit
5. Delete Todo
   ├── Show all todos
   ├── Select todo (with confirmation)
   └── Confirm deletion
6. View by Category
   ├── List all categories
   └── Show todos in selected category
7. View Overdue Todos
   └── Display todos past due date
8. Manage Categories
   ├── List all categories
   ├── Add new category
   └── Remove category
9. Settings
   ├── View current storage backend
   ├── Switch storage backend
   └── View app statistics
10. Exit
```

### 4.3 Add Todo Flow (Interactive)

```
User selects "Add New Todo"
↓
Prompt: "Todo title:" (required)
↓
Prompt: "Description:" (optional, press Enter to skip)
↓
Prompt: "Category:" (show existing, option to create new)
↓
Prompt: "Priority:" (show: 1=High, 2=Medium, 3=Low)
↓
Prompt: "Due date (YYYY-MM-DD):" (optional, press Enter to skip)
↓
Confirm and save
↓
Display: "✓ Todo added with ID: <id>"
↓
Return to main menu
```

### 4.4 List/Filter Flow

```
User requests list (command or menu)
↓
Show todos with columns: [ID] [Status] [Title] [Category] [Priority] [Due Date]
↓
Optional: Apply filters
  - Status: pending/completed/all
  - Category: specific category
  - Priority: High/Medium/Low
↓
Optional: Apply sort
  - Due date (nearest first)
  - Priority (High→Low)
  - Created date (newest first)
  - Category (alphabetical)
↓
Display filtered/sorted results
```

### 4.5 Complete Todo Flow

```
User initiates completion
↓
System marks todo.status = 'completed'
System sets completed_at = current timestamp
↓
Save to storage
↓
Display confirmation: "✓ Todo completed: <title>"
↓
Return to previous context
```

---

## 5. Acceptance Criteria

### Core Functionality
- [x] User can add todos with title, optional description, category, priority, due date
- [x] User can view all todos in a formatted list
- [x] User can filter todos by status (pending/completed/all)
- [x] User can filter todos by category
- [x] User can sort todos by due date, priority, created date, category
- [x] User can mark todos as complete
- [x] User can delete todos
- [x] User can edit todo properties
- [x] User can manage categories (add/remove/list)

### Data Persistence
- [x] Todos persist to JSON file (default) or SQLite (optional)
- [x] User can select storage backend on first run
- [x] Data is automatically saved after modifications
- [x] All todos load correctly on app restart

### Interface
- [x] Command-based interface works with single commands
- [x] Interactive REPL menu works with numbered selections
- [x] Help system explains all commands and options
- [x] Error handling for invalid inputs with helpful messages

### Non-Functional
- [x] All operations complete in < 2 seconds
- [x] Clean, readable CLI output with proper formatting
- [x] Graceful error handling for edge cases
- [x] Proper handling of invalid dates, missing data

---

## 6. Out of Scope

- Multi-user/collaboration features
- Cloud sync or remote storage
- Mobile app or GUI
- Recurring/recurring todos
- Email reminders or notifications
- Third-party integrations
- Time tracking
- Subtasks/nested todos

---

## 7. Technical Constraints

- **Language:** Python 3.8+
- **Storage:** JSON files or SQLite, no external database services
- **CLI Framework:** Use argparse (stdlib) or Click for command parsing
- **No External Dependencies:** Prefer stdlib where possible; minimal external libs
- **Platform:** Cross-platform (Windows, macOS, Linux)
- **Performance:** All operations should complete in < 2 seconds

---

## 8. Future Enhancements (Post-MVP)

- Undo/redo functionality
- Bulk operations (mark multiple complete, delete batch)
- Import/export todos (CSV, other formats)
- Search/fuzzy find
- Statistics (completion rate, overdue count)
- Recurring todos
- Tags in addition to categories
- Dark/light color themes
- Configuration file for defaults
