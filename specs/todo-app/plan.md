# TODO App - Implementation Plan

## 1. Executive Summary

The TODO App is a command-line task management system targeting individual users who prefer CLI-based workflows. The application supports both command-based (single-shot) and interactive (REPL) modes with flexible data storage backends (JSON or SQLite). This plan outlines the architecture, technology choices, development phases, and critical dependencies for successful implementation.

**Key Success Metrics:**
- All operations complete in < 2 seconds
- Data reliably persists across sessions
- Both CLI and interactive modes fully functional
- Cross-platform compatibility (Windows, macOS, Linux)

---

## 2. System Architecture Overview

### 2.1 Layered Architecture

```
┌─────────────────────────────────────────────┐
│         CLI Interface Layer                  │
│  ┌──────────────────────────────────────┐  │
│  │  Command Mode (argparse/Click)       │  │
│  │  - Argument parsing                  │  │
│  │  - Single command execution          │  │
│  └──────────────────────────────────────┘  │
│  ┌──────────────────────────────────────┐  │
│  │  Interactive Mode (REPL)             │  │
│  │  - Menu system                       │  │
│  │  - User prompts                      │  │
│  └──────────────────────────────────────┘  │
├─────────────────────────────────────────────┤
│         Business Logic Layer                 │
│  ┌──────────────────────────────────────┐  │
│  │  Todo Service                        │  │
│  │  - Add/Edit/Delete/List/Complete    │  │
│  │  - Filtering & Sorting               │  │
│  │  - Validation                        │  │
│  └──────────────────────────────────────┘  │
│  ┌──────────────────────────────────────┐  │
│  │  Category Service                    │  │
│  │  - Manage categories                 │  │
│  │  - Default categories                │  │
│  └──────────────────────────────────────┘  │
├─────────────────────────────────────────────┤
│         Data Access Layer                    │
│  ┌──────────────────────────────────────┐  │
│  │  Storage Interface (Abstract)        │  │
│  │  - load_todos()                      │  │
│  │  - save_todos()                      │  │
│  │  - load_categories()                 │  │
│  │  - save_categories()                 │  │
│  └──────────────────────────────────────┘  │
│  ┌──────────────────────────────────────┐  │
│  │  JSON Storage Backend                │  │
│  │  - File I/O operations               │  │
│  │  - JSON serialization                │  │
│  └──────────────────────────────────────┘  │
│  ┌──────────────────────────────────────┐  │
│  │  SQLite Storage Backend              │  │
│  │  - Database operations               │  │
│  │  - Schema management                 │  │
│  └──────────────────────────────────────┘  │
├─────────────────────────────────────────────┤
│         Utility Layer                        │
│  ┌──────────────────────────────────────┐  │
│  │  Configuration Management            │  │
│  │  Output Formatting                   │  │
│  │  Date/Time Utilities                 │  │
│  │  Validation Utilities                │  │
│  └──────────────────────────────────────┘  │
└─────────────────────────────────────────────┘
```

### 2.2 Core Components

1. **CLI Interface Module** (`cli/`)
   - Command mode handler (argparse-based)
   - Interactive REPL menu system
   - Help system generator
   - Output formatter

2. **Business Logic Module** (`core/`)
   - TodoService: CRUD operations
   - CategoryService: Category management
   - FilterManager: Filter and sort logic
   - Validator: Input validation

3. **Storage Module** (`storage/`)
   - Abstract StorageBackend interface
   - JSONStorage implementation
   - SQLiteStorage implementation
   - StorageFactory for backend selection

4. **Models Module** (`models/`)
   - Todo data class
   - Category data class
   - Exception classes

5. **Configuration Module** (`config/`)
   - AppConfig: Configuration management
   - Storage backend detection
   - Default paths and settings

6. **Utilities Module** (`utils/`)
   - DateTimeUtils: Date parsing and validation
   - FormatterUtils: Output formatting and tables
   - ValidationUtils: Input validation helpers

---

## 3. Technology Choices and Rationale

### 3.1 Language and Runtime
- **Python 3.8+**: Modern stdlib, excellent text processing
- **Rationale**: Spec requirement; excellent for CLI tools

### 3.2 Command-Line Framework
- **Primary: argparse (stdlib)**
- **Rationale**: Built-in, no external dependencies, sufficient for moderate complexity
- **Alternative: Click**: Consider if UX requires advanced features (decorators, groups)

### 3.3 Data Persistence
- **JSON Storage (Default)**
  - File: `~/.todo-app/todos.json` and `~/.todo-app/categories.json`
  - **Rationale**: Human-readable, portable, no setup required
  - **Format**: List of todo objects, category metadata

- **SQLite Storage (Optional)**
  - File: `~/.todo-app/todo.db`
  - **Rationale**: Faster queries on large datasets, transactional consistency
  - **Schema**: `todos` table, `categories` table, with proper indices

### 3.4 Output Formatting
- **Built-in: str.format() / f-strings**
- **Consider: tabulate (optional, external)** for advanced table formatting
- **Rationale**: Keep dependencies minimal; use ANSI codes for colors/styling manually

### 3.5 Testing Framework
- **pytest**: De facto standard for Python testing
- **Rationale**: Powerful, extensible, excellent for CLI app testing

### 3.6 External Dependencies (Minimal)
- `click` (optional): Advanced CLI if needed
- `tabulate` (optional): Rich table formatting
- **Development**: `pytest`, `pytest-cov` for testing
- **Constraint**: Prefer stdlib (datetime, json, sqlite3, argparse, uuid)

---

## 4. File Structure and Module Organization

```
todo-app/
├── src/
│   └── todo/
│       ├── __init__.py                # Package initialization
│       ├── __main__.py                # Entry point (python -m todo)
│       │
│       ├── cli/
│       │   ├── __init__.py
│       │   ├── command_parser.py      # Argument parsing logic
│       │   ├── interactive.py         # REPL menu system
│       │   ├── formatter.py           # Output formatting
│       │   └── commands/
│       │       ├── __init__.py
│       │       ├── add.py             # 'add' command handler
│       │       ├── list.py            # 'list' command handler
│       │       ├── view.py            # 'view' command handler
│       │       ├── done.py            # 'done' command handler
│       │       ├── delete.py          # 'delete' command handler
│       │       ├── edit.py            # 'edit' command handler
│       │       ├── categories.py      # 'categories' command handler
│       │       ├── config.py          # 'config' command handler
│       │       └── help.py            # 'help' command handler
│       │
│       ├── core/
│       │   ├── __init__.py
│       │   ├── todo_service.py        # Todo CRUD operations
│       │   ├── category_service.py    # Category management
│       │   ├── filter_manager.py      # Filtering & sorting
│       │   └── validator.py           # Input validation
│       │
│       ├── storage/
│       │   ├── __init__.py
│       │   ├── base.py                # Abstract StorageBackend
│       │   ├── json_storage.py        # JSON implementation
│       │   ├── sqlite_storage.py      # SQLite implementation
│       │   └── factory.py             # Storage backend factory
│       │
│       ├── models/
│       │   ├── __init__.py
│       │   ├── todo.py                # Todo data model
│       │   ├── category.py            # Category data model
│       │   └── exceptions.py          # Custom exceptions
│       │
│       ├── config/
│       │   ├── __init__.py
│       │   └── app_config.py          # Configuration management
│       │
│       └── utils/
│           ├── __init__.py
│           ├── date_utils.py          # Date parsing & validation
│           ├── format_utils.py        # Output formatting
│           └── validation.py          # Input validation helpers
│
├── tests/
│   ├── __init__.py
│   ├── conftest.py                    # pytest fixtures
│   ├── unit/
│   │   ├── test_todo_service.py
│   │   ├── test_category_service.py
│   │   ├── test_filter_manager.py
│   │   ├── test_validator.py
│   │   ├── test_json_storage.py
│   │   ├── test_sqlite_storage.py
│   │   └── test_models.py
│   ├── integration/
│   │   ├── test_cli_command_mode.py
│   │   ├── test_cli_interactive_mode.py
│   │   ├── test_storage_backends.py
│   │   └── test_end_to_end.py
│   └── fixtures/
│       ├── sample_todos.json
│       └── sample_categories.json
│
├── docs/
│   ├── ARCHITECTURE.md                # Design decisions
│   ├── API.md                         # Internal API reference
│   ├── STORAGE.md                     # Storage backend details
│   └── CLI.md                         # CLI command reference
│
├── .gitignore
├── pyproject.toml                     # Project metadata & dependencies
├── setup.py                           # Installation script (if needed)
├── README.md                          # User documentation
└── CHANGELOG.md
```

---

## 5. Key Design Decisions

### 5.1 Storage Backend Strategy
**Decision**: Abstract storage layer with pluggable backends

**Rationale**:
- Users can choose JSON (simple, portable) or SQLite (fast, queryable) on first run
- Backend switch supported without data loss (via migration)
- Abstraction enables future backends (CSV, YAML, etc.)

**Implementation**:
- `StorageBackend` abstract class with load/save methods
- Factory pattern for backend instantiation
- Config file tracks selected backend
- No tight coupling between business logic and storage

### 5.2 Data Model Approach
**Decision**: Use dataclasses for models (Python 3.7+)

**Rationale**:
- Minimal boilerplate vs. manual classes
- Built-in `__repr__`, `__eq__`, `__hash__` support
- Easy serialization to/from JSON
- Type hints for IDE support

**Models**:
```python
@dataclass
class Todo:
    id: str
    title: str
    description: str = ""
    category: str = "General"
    priority: str = "Medium"  # High, Medium, Low
    status: str = "pending"   # pending, completed
    due_date: Optional[str] = None  # YYYY-MM-DD
    created_at: str = field(default_factory=datetime_iso)
    completed_at: Optional[str] = None
    updated_at: str = field(default_factory=datetime_iso)

@dataclass
class Category:
    name: str
    color: Optional[str] = None
    description: str = ""
```

### 5.3 CLI Architecture
**Decision**: Dual-mode CLI with shared command handlers

**Rationale**:
- Command mode: Single-shot execution via argparse
- Interactive mode: REPL menu with persistent state
- Shared business logic prevents duplication
- Clear separation: parser/prompts vs. business logic

**Implementation**:
- Entry point (`__main__.py`) dispatches to command or interactive mode
- Command handlers are pure functions taking arguments
- Interactive mode calls same handlers, gathering args via prompts
- Formatter handles both modes' output

### 5.4 Filtering and Sorting Strategy
**Decision**: Centralized FilterManager with composable filters

**Rationale**:
- Filters are applied client-side (not backend-specific)
- Works identically across JSON and SQLite
- Easy to add new filters without backend changes
- Testable in isolation

**Filters Supported**:
- Status: pending, completed, all
- Category: specific category name
- Priority: High, Medium, Low
- Overdue: todos past due date

**Sort Orders**:
- due_date: nearest first
- priority: High > Medium > Low
- created_at: newest first
- category: alphabetical

### 5.5 Error Handling and Validation
**Decision**: Layered validation with specific exceptions

**Rationale**:
- Validate early (at CLI entry point)
- Specific exceptions enable graceful error messages
- Prevent invalid data from reaching storage layer

**Validation Points**:
1. CLI argument validation (type, format, range)
2. Business logic validation (unique constraints, dependencies)
3. Storage validation (before persistence)

**Exception Hierarchy**:
```
TodoAppException (base)
├── ValidationError (input validation)
├── NotFoundError (resource not found)
├── StorageError (persistence issues)
└── ConfigurationError (setup/config issues)
```

### 5.6 Configuration Management
**Decision**: Single config file with lazy initialization

**Rationale**:
- First-run wizard sets up storage backend
- Config stored in `~/.todo-app/config.json`
- Minimal dependencies (uses json stdlib)
- Supports both JSON and SQLite backends

**Config Contents**:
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

### 5.7 ID Generation Strategy
**Decision**: UUID v4 for todo IDs

**Rationale**:
- Globally unique, no collision risk
- Sortable (time-based UUID v1 alternative)
- Human-readable vs. sequential (user doesn't care about format)
- Works with both JSON and SQLite

**Alternative Considered**: Sequential IDs (simpler, but requires state management)

### 5.8 Date Handling Strategy
**Decision**: ISO 8601 format (YYYY-MM-DD) for user input; ISO 8601 with timezone for internal storage

**Rationale**:
- ISO 8601 is unambiguous and widely supported
- User input: date only (YYYY-MM-DD)
- Internal: full ISO timestamp with UTC timezone
- Consistent across backends

**Implementation**:
- DateUtils with parse_date() and format_date()
- Validation: date must be >= today for due_date
- Overdue check: due_date < today and status == pending

---

## 6. Data Persistence Layer Design

### 6.1 JSON Storage Implementation

**File Structure**:
```
~/.todo-app/
├── config.json        # App configuration
├── todos.json         # List of todo objects
└── categories.json    # List of category objects
```

**Key Considerations**:
- Atomic writes with temp file + rename to prevent corruption
- Pretty-printed JSON for human readability
- Version field for future migrations
- Locking mechanism (optional) for multi-process safety

**Performance**: O(1) load, O(n) save (n = todo count)

### 6.2 SQLite Storage Implementation

**Schema**:
```sql
-- Todos table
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

-- Indices for common queries
CREATE INDEX idx_status ON todos(status);
CREATE INDEX idx_category ON todos(category);
CREATE INDEX idx_priority ON todos(priority);
CREATE INDEX idx_due_date ON todos(due_date);

-- Categories table
CREATE TABLE categories (
  name TEXT PRIMARY KEY,
  color TEXT,
  description TEXT
);
```

**Key Considerations**:
- Transactions for multi-step operations
- Prepared statements for all queries (prevent SQL injection)
- Lazy initialization of database
- Migration support for schema changes

**Performance**: O(1) load (fetch count), O(log n) filtered queries via indices

### 6.3 Storage Interface

```python
class StorageBackend(ABC):
    @abstractmethod
    def load_todos(self) -> List[Todo]:
        """Load all todos from storage."""
        pass

    @abstractmethod
    def save_todos(self, todos: List[Todo]) -> None:
        """Save todos to storage (full overwrite)."""
        pass

    @abstractmethod
    def load_categories(self) -> List[Category]:
        """Load all categories from storage."""
        pass

    @abstractmethod
    def save_categories(self, categories: List[Category]) -> None:
        """Save categories to storage."""
        pass

    @abstractmethod
    def initialize(self) -> None:
        """Initialize storage (create files/tables if needed)."""
        pass
```

**Note**: Synchronous API sufficient for MVP; async may be needed for future scaling.

### 6.4 Data Integrity and Recovery

**Considerations**:
- Backup of todos.json before save (JSON backend)
- Transaction rollback on error (SQLite)
- Validation before save (schema, required fields)
- Corruption detection and warnings
- Migration path for storage backend switch

---

## 7. CLI Interface Architecture

### 7.1 Command Mode Architecture

**Flow**:
```
1. __main__.py parses sys.argv
2. ArgumentParser builds command tree
3. Command handler executes business logic
4. Output formatter renders results
5. Exit with appropriate code
```

**Command Structure** (argparse):
```
todo/
├── add       (title, --desc, --cat, --pri, --due)
├── list      (--status, --cat, --sort)
├── view      (id)
├── done      (id)
├── delete    (id)
├── edit      (id, --title, --desc, --cat, --pri, --due)
├── categories (list | add | remove)
├── config    (show | set-storage)
├── help      ([command])
└── version
```

**Error Handling**:
- Argument validation errors → exit(2) with usage message
- Business logic errors → exit(1) with error message
- Success → exit(0) with output

### 7.2 Interactive Mode Architecture

**Main Menu Loop**:
```python
def interactive_loop():
    while True:
        display_menu()
        choice = get_user_input()

        if choice == 1:
            # View All Todos
            todos = service.list_todos()
            display_table(todos)
            if selected_id := prompt_select_todo():
                display_todo_details(service.get_todo(selected_id))
        elif choice == 2:
            # Add New Todo
            title = prompt("Todo title:")
            desc = prompt("Description (optional):")
            # ... gather more fields
            service.add_todo(...)
        # ... other menu options
        elif choice == 10:
            break  # Exit
```

**Prompt Patterns**:
- Required input: loop until non-empty
- Optional input: allow empty string (skip)
- Selection: validate against options
- Confirmation: Y/n prompt with clear indication

**Output Patterns**:
- Tables for lists (formatted with ANSI colors)
- Detailed view for individual todos
- Confirmation messages with checkmarks (✓)
- Error messages with red color/prefix

### 7.3 Output Formatting

**Table Format** (for todo lists):
```
ID                          Status     Title            Category    Priority   Due Date
────────────────────────    ────────   ────────────     ────────    ────────   ──────────
550e8400-e29b-41d4-a716     pending    Buy groceries    Personal    High       2025-01-15
...
```

**Todo Details Format**:
```
ID:           550e8400-e29b-41d4-a716
Title:        Buy groceries
Description:  Get milk, eggs, cheese
Category:     Personal
Priority:     High
Status:       pending
Due Date:     2025-01-15 (3 days remaining)
Created At:   2025-01-10 09:30:00 UTC
Updated At:   2025-01-10 09:30:00 UTC
```

**Considerations**:
- ANSI color codes for status (green=completed, yellow=overdue, default=pending)
- Truncate long titles in tables (indicate with "...")
- Show relative due dates (e.g., "3 days remaining", "overdue")
- Responsive width (detect terminal width, adjust columns)

---

## 8. Testing Strategy

### 8.1 Unit Testing

**Coverage Targets**: > 80% code coverage

**Test Areas**:
1. **Models** (data validation)
   - TodoValidator: title required, valid priority, valid status, date format
   - CategoryValidator: name required, unique names

2. **Core Services**
   - TodoService: add, list, get, update, delete, complete
   - CategoryService: add, list, remove, default categories
   - FilterManager: all filter combinations, sort orders
   - Validator: input validation with edge cases

3. **Storage Backends**
   - JSONStorage: load, save, file I/O, error handling
   - SQLiteStorage: migrations, transactions, query correctness
   - Both: handle missing files, corrupted data, concurrent access

4. **CLI Components**
   - CommandParser: argument parsing, validation, error messages
   - Formatter: table output, detail view, color codes
   - Interactive: menu navigation, prompt handling

### 8.2 Integration Testing

**Test Scenarios**:
1. **End-to-End Workflows**
   - Add todo → List → Mark complete → Delete
   - Add todo with all fields → Edit subset → View details
   - Filter by status → Sort by due date

2. **Storage Backend Switching**
   - Create todos with JSON backend
   - Switch to SQLite
   - Verify data integrity
   - Switch back to JSON

3. **CLI Modes**
   - Command mode: all commands work correctly
   - Interactive mode: menu navigation, prompts, confirmations
   - Help system: all commands documented

4. **Edge Cases**
   - Overdue todos display correctly
   - Todos with missing optional fields
   - Todos with long descriptions/titles
   - Large todo lists (1000+ items)

### 8.3 Test Fixtures and Utilities

**Sample Data**:
- `tests/fixtures/sample_todos.json`: Pre-populated todo data
- `tests/fixtures/sample_categories.json`: Category data
- pytest fixtures: temporary directories, mock storage, sample todos

**Mock Objects**:
- MockStorage for testing business logic without I/O
- MockFormatter for testing CLI output
- Parameterized tests for filter/sort combinations

### 8.4 Performance Testing

**Acceptance Criteria**:
- Add todo: < 100ms
- List todos (100 items): < 100ms
- Filter/sort (100 items): < 50ms
- Total operation time: < 2 seconds (as per spec)

**Tools**: Use pytest-benchmark for automated performance regression testing

---

## 9. Development Phases

### Phase 1: Foundation (Week 1)
**Objective**: Core models, storage, and basic CLI

**Tasks**:
1. Set up project structure, pyproject.toml, tests
2. Implement Todo and Category models
3. Implement AppConfig and configuration management
4. Implement JSONStorage backend (load/save)
5. Implement TodoService (add, list, get, delete)
6. Implement basic CLI argument parser
7. Write unit tests for models and storage
8. Verify all operations < 2 seconds

**Deliverables**:
- Working JSON storage with todo CRUD
- Basic command-line interface (add, list, delete)
- 70%+ test coverage

### Phase 2: Business Logic (Week 2)
**Objective**: Advanced features (filtering, sorting, categories)

**Tasks**:
1. Implement FilterManager (status, category, priority filters)
2. Implement sorting (due_date, priority, created_at, category)
3. Implement CategoryService
4. Implement edit and mark-complete operations
5. Implement validator with comprehensive input validation
6. Add error handling and custom exceptions
7. Write integration tests for service layer
8. Improve CLI output formatting

**Deliverables**:
- Filtering and sorting working correctly
- Category management complete
- 80%+ test coverage
- Command mode feature-complete

### Phase 3: SQLite and Configuration (Week 3)
**Objective**: SQLite backend, configuration wizard, help system

**Tasks**:
1. Implement SQLiteStorage backend
2. Implement StorageFactory and backend selection
3. Implement first-run configuration wizard
4. Implement help system
5. Implement config command (show/set-storage)
6. Implement storage backend migration
7. Write integration tests for SQLite
8. Write E2E tests for both backends

**Deliverables**:
- SQLite backend fully functional
- Configuration wizard on first run
- Backend switch without data loss
- Help system covers all commands
- 85%+ test coverage

### Phase 4: Interactive Mode (Week 4)
**Objective**: Complete REPL menu system

**Tasks**:
1. Implement main interactive menu loop
2. Implement all menu options (1-10)
3. Implement prompt helpers and validators
4. Implement todo selection from lists
5. Implement confirmation prompts
6. Implement table output with colors
7. Write integration tests for interactive mode
8. Handle edge cases (empty lists, invalid selections)

**Deliverables**:
- Interactive mode fully functional with all 10 menu options
- Smooth UX with clear prompts and confirmations
- Color-coded output
- 85%+ test coverage

### Phase 5: Polish and Optimization (Week 5)
**Objective**: Performance, error handling, documentation

**Tasks**:
1. Performance profiling and optimization
2. Comprehensive error handling and recovery
3. Improve output formatting and colors
4. Write user-facing documentation (README)
5. Write API documentation (ARCHITECTURE.md)
6. Add docstrings to all functions
7. Final test pass and bug fixes
8. Performance testing (benchmark against < 2s requirement)

**Deliverables**:
- All operations confirmed < 2 seconds
- Comprehensive error messages
- Full documentation
- 85%+ test coverage
- Release-ready code

---

## 10. Critical Dependencies and Risks

### 10.1 External Dependencies

**Mandatory (stdlib)**:
- `argparse`: CLI argument parsing
- `json`: JSON serialization
- `sqlite3`: Database operations
- `dataclasses`: Data models
- `uuid`: ID generation
- `datetime`: Date/time handling
- `pathlib`: File path operations
- `tempfile`: Atomic file writes

**Optional (external)**:
- `click`: Advanced CLI features (alternative to argparse)
- `tabulate`: Rich table formatting (optional enhancement)
- `colorama`: Cross-platform ANSI colors (optional)

**Development**:
- `pytest`: Testing framework
- `pytest-cov`: Coverage reporting

### 10.2 Key Risks and Mitigations

| Risk | Impact | Likelihood | Mitigation |
|------|--------|------------|-----------:|
| Data corruption on storage switch | High | Low | Implement automated backup before migration; test thoroughly in Phase 3 |
| Performance degradation with large datasets (1000+ todos) | Medium | Medium | Use SQLite for large datasets; add indices; benchmark in Phase 5 |
| Cross-platform CLI issues (Windows/Mac/Linux differences) | Medium | Medium | Test on all platforms early; use pathlib for paths; handle ANSI colors |
| User confusion between command and interactive modes | Medium | Low | Clear help system, prominent mode indication, user testing |
| Concurrent access (user runs app multiple times) | Low | Low | Add file locking for JSON backend; SQLite handles this natively |
| Date validation complexity (timezones, future dates) | Low | Medium | Thorough validator tests; use UTC internally; clear documentation |

### 10.3 Dependency Isolation

**Strategy**: Minimize external dependencies for robustness

- Use stdlib exclusively for core features
- External deps are optional enhancements
- Fallback implementations if external lib unavailable (e.g., manual table formatting if tabulate missing)

---

## 11. Implementation Sequence and Ordering

**Critical Path**:
1. Models & Storage (Phase 1) → enables testing of everything else
2. TodoService (Phase 1) → core business logic
3. CLI basics (Phase 1) → user can interact
4. Filtering/Sorting (Phase 2) → completes command mode
5. SQLite (Phase 3) → backend flexibility
6. Interactive Mode (Phase 4) → complete UX
7. Polish (Phase 5) → quality

**Rationale**: Early phases establish stable foundations; later phases add features without disrupting core.

---

## 12. Success Criteria and Acceptance Tests

### Must-Have (MVP)
- All P0 features working (add, list, view, complete, delete, edit, categories)
- Both command and interactive modes functional
- Both JSON and SQLite backends working
- All operations complete in < 2 seconds
- 80%+ test coverage
- Error handling with helpful messages

### Should-Have (Phase 2)
- Advanced filtering and sorting
- Configuration wizard
- Help system
- 85%+ test coverage

### Nice-to-Have (Future)
- Search/fuzzy find
- Undo/redo
- Bulk operations
- Statistics dashboard
- Tags/labels
- Custom themes

---

## 13. Notes on Implementation Approach

### 13.1 Philosophy
- **Small, testable functions**: Each function does one thing
- **Layers of abstraction**: CLI, business logic, storage clearly separated
- **Data-driven design**: Models define structure; storage/logic operate on them
- **Fail-fast validation**: Catch errors early, with clear messages

### 13.2 Development Flow
1. Write failing tests first (TDD)
2. Implement minimal code to pass tests
3. Refactor for clarity without changing behavior
4. Verify no performance regressions

### 13.3 Code Style
- Type hints on all functions (Python 3.8+)
- Docstrings for all public functions
- Clear variable names (no cryptic abbreviations)
- Consistent error handling patterns

### 13.4 Performance Targets
- Startup time: < 100ms
- Add todo: < 100ms
- List todos (100 items): < 100ms
- Filter/sort: < 50ms
- Storage save: < 100ms

---

## 14. Architectural Decision Records (ADRs)

The following architectural decisions warrant documentation:

1. **ADR-001**: Use abstract storage layer with pluggable backends (JSON/SQLite)
2. **ADR-002**: Dataclasses for models instead of manual classes
3. **ADR-003**: Client-side filtering instead of backend-specific queries
4. **ADR-004**: UUID v4 for todo IDs instead of sequential
5. **ADR-005**: Dual CLI modes (command + interactive) with shared handlers

---

## 15. Critical Files for Implementation

1. **src/todo/models/todo.py** - Core data model; defines Todo and Category dataclasses that all components depend on
2. **src/todo/storage/base.py** - Abstract storage interface; critical for backend independence and testing
3. **src/todo/core/todo_service.py** - Business logic engine; implements all CRUD and filtering operations
4. **src/todo/__main__.py** - Entry point dispatcher; routes to command or interactive mode
5. **src/todo/cli/command_parser.py** - CLI argument parsing; translates user input to service calls

---

This comprehensive plan provides a detailed roadmap for implementing the TODO App with clear architecture, technology choices, development phases, and risk mitigation strategies. The layered design ensures maintainability, testability, and extensibility throughout the implementation lifecycle.
