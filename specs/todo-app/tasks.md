# Tasks: TODO App

**Input**: Design documents from `/specs/todo-app/` (plan.md, spec.md)
**Prerequisites**: plan.md (required), spec.md (required for context)
**Organization**: Tasks grouped by development phase with clear dependencies and parallel opportunities

**Task ID Format**: `[Phase][ID] [Priority] [P if parallel] Description`
- **Priority**: P0 (must-have), P1 (should-have), P2 (nice-to-have)
- **[P]**: Can run in parallel (different files, no inter-task dependencies)
- Includes exact file paths as per plan.md structure

---

## Phase 1: Foundation (Week 1)

**Objective**: Core models, storage, and basic CLI setup
**Blocking**: All later phases depend on this completing

### 1.1 Project Setup and Infrastructure

- **[1.1] P0 [P]** Set up project structure per plan.md file tree
  - Create `src/todo/` package with all subdirectories: `cli/`, `core/`, `storage/`, `models/`, `config/`, `utils/`
  - Create test structure: `tests/unit/`, `tests/integration/`, `tests/fixtures/`
  - Files: `src/todo/__init__.py`, `src/todo/__main__.py` (entry point stub)
  - Acceptance: All directories exist, `__init__.py` files created

- **[1.2] P0 [P]** Initialize Python project with pyproject.toml and dependencies
  - File: `pyproject.toml`
  - Include: name="todo-app", version="0.1.0", python requires=">=3.8"
  - Dependencies: pytest, pytest-cov (dev only)
  - Acceptance: `pyproject.toml` valid, can install with pip

- **[1.3] P0 [P]** Create .gitignore and README.md skeleton
  - Files: `.gitignore`, `README.md`
  - Ignore: `__pycache__/`, `*.pyc`, `.pytest_cache/`, `.coverage`, `.todo-app/`
  - Acceptance: Files exist with correct content

### 1.2 Core Data Models

- **[1.4] P0** Implement Todo data model
  - File: `src/todo/models/todo.py`
  - Implement: `@dataclass Todo` with fields: id (UUID), title, description, category, priority, status, due_date, created_at, completed_at, updated_at
  - Include: Field defaults (status="pending", category="General", priority="Medium")
  - Acceptance:
    - [x] Dataclass properly defined with all fields
    - [x] Defaults match spec
    - [x] Can serialize/deserialize to/from dict
  - Tests: Create `tests/unit/test_models.py` with instantiation, defaults, validation
  - Depends on: [1.1]

- **[1.5] P0** Implement Category data model
  - File: `src/todo/models/category.py`
  - Implement: `@dataclass Category` with fields: name (required), color (optional), description (optional)
  - Acceptance:
    - [x] Dataclass properly defined
    - [x] Name is required and enforced
  - Tests: Extend `tests/unit/test_models.py`
  - Depends on: [1.1]

- **[1.6] P0** Implement exception hierarchy
  - File: `src/todo/models/exceptions.py`
  - Implement:
    - `TodoAppException` (base class)
    - `ValidationError` (input validation)
    - `NotFoundError` (resource not found)
    - `StorageError` (persistence issues)
    - `ConfigurationError` (setup issues)
  - Acceptance:
    - [x] All exception classes inherit properly
    - [x] Can be raised and caught independently
  - Tests: Extend `tests/unit/test_models.py`
  - Depends on: [1.1]

- **[1.7] P0** Create models __init__.py export
  - File: `src/todo/models/__init__.py`
  - Export: Todo, Category, and all exception classes
  - Depends on: [1.4], [1.5], [1.6]

### 1.3 Configuration Management

- **[1.8] P0** Implement AppConfig class
  - File: `src/todo/config/app_config.py`
  - Implement:
    - Load/save config from `~/.todo-app/config.json`
    - Default values: storage_backend="json", data_dir=expanduser("~/.todo-app"), defaults, ui_theme="auto"
    - First-run detection and setup
  - Methods:
    - `__init__()`: Load or create default config
    - `save()`: Persist config to JSON
    - `get_storage_backend()`: Return configured backend
    - `get_data_dir()`: Return expanded path
  - Acceptance:
    - [x] First run creates config with defaults
    - [x] Subsequent loads read from file
    - [x] Paths are expanded
  - Tests: Create `tests/unit/test_config.py`
  - Depends on: [1.1]

- **[1.9] P0** Create config __init__.py export
  - File: `src/todo/config/__init__.py`
  - Export: AppConfig
  - Depends on: [1.8]

### 1.4 Storage Backend - Abstract Layer

- **[1.10] P0** Implement abstract StorageBackend interface
  - File: `src/todo/storage/base.py`
  - Implement: Abstract base class (ABC) with abstract methods
  - Methods:
    - `load_todos() -> List[Todo]`
    - `save_todos(todos: List[Todo]) -> None`
    - `load_categories() -> List[Category]`
    - `save_categories(categories: List[Category]) -> None`
    - `initialize() -> None`
  - Acceptance:
    - [x] Cannot instantiate abstract class
    - [x] All methods properly marked @abstractmethod
  - Depends on: [1.4], [1.5]

### 1.5 Storage Backend - JSON Implementation

- **[1.11] P0** Implement JSONStorage backend
  - File: `src/todo/storage/json_storage.py`
  - Implement: `JSONStorage(StorageBackend)` class
  - Key features:
    - `load_todos()`: Load from `~/.todo-app/todos.json`, return empty list if missing
    - `save_todos()`: Write to temp file, then atomic rename
    - `load_categories()`: Load from `~/.todo-app/categories.json`
    - `save_categories()`: Similar atomic write pattern
    - `initialize()`: Create directory and initial empty files
  - Error handling: Catch FileNotFoundError, JSONDecodeError; raise StorageError
  - Acceptance:
    - [x] Creates data directory on first run
    - [x] Saves/loads todos correctly in JSON format
    - [x] Handles missing files gracefully
    - [x] Atomic writes prevent data corruption
  - Tests: Create `tests/unit/test_json_storage.py`
  - Depends on: [1.10], [1.4], [1.5], [1.8]

### 1.6 Storage Factory and Configuration

- **[1.12] P0** Implement StorageFactory
  - File: `src/todo/storage/factory.py`
  - Implement: `StorageFactory.create(backend: str) -> StorageBackend`
  - Logic: Return JSONStorage for "json", raise ConfigurationError for unknown backend
  - Acceptance:
    - [x] Returns JSONStorage for "json"
    - [x] Raises ConfigurationError for unknown
  - Tests: Create `tests/unit/test_factory.py`
  - Depends on: [1.11]

- **[1.13] P0** Create storage __init__.py export
  - File: `src/todo/storage/__init__.py`
  - Export: StorageBackend, JSONStorage, StorageFactory
  - Depends on: [1.10], [1.11], [1.12]

### 1.7 Core Business Logic - TodoService

- **[1.14] P0** Implement TodoService
  - File: `src/todo/core/todo_service.py`
  - Implement: Core CRUD and service operations
  - Class: `TodoService(storage: StorageBackend)`
  - Methods:
    - `add_todo(title, description, category, priority, due_date) -> Todo`
    - `list_todos() -> List[Todo]`
    - `get_todo(id: str) -> Todo`
    - `update_todo(id: str, **kwargs) -> Todo`
    - `delete_todo(id: str) -> None`
    - `complete_todo(id: str) -> Todo`
  - Acceptance:
    - [x] All operations validate inputs
    - [x] All operations auto-save
    - [x] Timestamps handled correctly
  - Tests: Create `tests/unit/test_todo_service.py`
  - Depends on: [1.1], [1.4], [1.5], [1.10]

### 1.8 Basic CLI Interface

- **[1.15] P0** Implement argument parser
  - File: `src/todo/cli/command_parser.py`
  - Implement: Argparse-based parser for all commands
  - Commands: add, list, view, done, delete, edit, categories, help, config, version
  - Acceptance:
    - [x] Parses all command structures correctly
    - [x] Validates argument types
  - Tests: Create `tests/unit/test_command_parser.py`
  - Depends on: [1.1]

- **[1.16] P0** Implement output formatter
  - File: `src/todo/cli/formatter.py`
  - Implement: Formatting utilities for CLI output
  - Functions:
    - `format_todo_table(todos: List[Todo]) -> str`
    - `format_todo_detail(todo: Todo) -> str`
    - `format_success(message: str) -> str`
    - `format_error(message: str) -> str`
  - Acceptance:
    - [x] Formats tables correctly
    - [x] Truncates long titles
    - [x] Shows relative dates
  - Tests: Create `tests/unit/test_formatter.py`
  - Depends on: [1.4], [1.5]

### 1.9 Entry Point

- **[1.17] P0** Implement __main__.py entry point
  - File: `src/todo/__main__.py`
  - Implement: Main entry point logic
  - Logic:
    - Parse sys.argv via command_parser
    - Create AppConfig, StorageFactory, TodoService
    - Dispatch to appropriate command handler
    - Handle exceptions with correct exit codes
  - Acceptance:
    - [x] Entry point works with `python -m todo`
    - [x] Routes to argument parser
    - [x] Handles errors with correct exit codes
  - Tests: Create `tests/integration/test_cli_command_mode.py`
  - Depends on: [1.15], [1.8], [1.12]

### 1.10 Unit Testing - Models and Storage

- **[1.18] P0 [P]** Write unit tests for models
  - File: `tests/unit/test_models.py`
  - Coverage: 100% of models module
  - Run: `pytest tests/unit/test_models.py -v`
  - Depends on: [1.4], [1.5], [1.6]

- **[1.19] P0 [P]** Write unit tests for config
  - File: `tests/unit/test_config.py`
  - Coverage: 100% of config module
  - Run: `pytest tests/unit/test_config.py -v`
  - Depends on: [1.8]

- **[1.20] P0 [P]** Write unit tests for storage
  - File: `tests/unit/test_json_storage.py`
  - Coverage: 95%+ of JSON storage
  - Run: `pytest tests/unit/test_json_storage.py -v`
  - Depends on: [1.11]

### 1.11 Verification and Performance Baseline

- **[1.21] P0** Run test suite and verify coverage
  - Run: `pytest tests/unit/ -v --cov=src/todo --cov-report=term-missing`
  - Acceptance:
    - [x] All unit tests pass
    - [x] >= 70% overall coverage
  - Depends on: [1.18], [1.19], [1.20]

- **[1.22] P0** Performance baseline check
  - Measure: add_todo, list_todos operations
  - Acceptance:
    - [x] add_todo: < 100ms
    - [x] list_todos: < 100ms
  - Depends on: [1.14], [1.21]

---

## Phase 2: Business Logic (Week 2)

**Objective**: Advanced features (filtering, sorting, categories, validation)
**Depends on**: Phase 1 completion

### 2.1 Validation Layer

- **[2.1] P0** Implement comprehensive Validator
  - File: `src/todo/core/validator.py`
  - Class: `Validator` with static methods
  - Methods: validate_title, validate_priority, validate_status, validate_category, validate_due_date, validate_description
  - Acceptance:
    - [x] All validators work correctly
    - [x] Clear error messages
  - Tests: Create `tests/unit/test_validator.py`
  - Depends on: [1.1], [1.6]

- **[2.2] P0** Integrate Validator into TodoService
  - File: `src/todo/core/todo_service.py` (update)
  - Update: Call Validator.validate_* in add_todo and update_todo
  - Acceptance:
    - [x] TodoService validates all inputs
  - Tests: Extend `tests/unit/test_todo_service.py`
  - Depends on: [2.1], [1.14]

### 2.2 Filtering and Sorting

- **[2.3] P0** Implement FilterManager
  - File: `src/todo/core/filter_manager.py`
  - Class: `FilterManager` with static methods
  - Methods:
    - `filter_by_status(todos, status) -> List[Todo]`
    - `filter_by_category(todos, category) -> List[Todo]`
    - `filter_by_priority(todos, priority) -> List[Todo]`
    - `filter_overdue(todos) -> List[Todo]`
    - `sort_by_due_date()`, `sort_by_priority()`, `sort_by_created()`, `sort_by_category()`
    - `apply_filters()` - Apply multiple filters in sequence
  - Acceptance:
    - [x] All filters work correctly
    - [x] All sorts work correctly
    - [x] Handle edge cases
  - Tests: Create `tests/unit/test_filter_manager.py`
  - Depends on: [1.4], [1.5]

- **[2.4] P0** Integrate filtering/sorting into TodoService
  - File: `src/todo/core/todo_service.py` (update)
  - Add: `list_todos_filtered()` method using FilterManager
  - Acceptance:
    - [x] Filtering and sorting via TodoService
  - Tests: Extend `tests/unit/test_todo_service.py`
  - Depends on: [2.3], [1.14]

### 2.3 Category Management

- **[2.5] P0** Implement CategoryService
  - File: `src/todo/core/category_service.py`
  - Class: `CategoryService(storage: StorageBackend)`
  - Methods:
    - `list_categories() -> List[Category]`
    - `add_category(name, color, description) -> Category`
    - `get_category(name) -> Category`
    - `remove_category(name) -> None`
    - `get_default_categories() -> List[Category]`
  - Acceptance:
    - [x] Add creates category
    - [x] Remove deletes and reassigns todos
    - [x] Validate name uniqueness
  - Tests: Create `tests/unit/test_category_service.py`
  - Depends on: [1.1], [1.4], [1.5], [1.10]

### 2.4 Command Handlers

- **[2.6] P0 [P]** Implement command handlers
  - File: `src/todo/cli/commands/` (create directory with `__init__.py`)
  - Handlers (one per file):
    - `add.py`: Handle `todo add <title> [--desc] [--cat] [--pri] [--due]`
    - `list.py`: Handle `todo list [--status] [--cat] [--sort]`
    - `view.py`: Handle `todo view <id>`
    - `done.py`: Handle `todo done <id>`
    - `delete.py`: Handle `todo delete <id>`
    - `edit.py`: Handle `todo edit <id> [fields]`
    - `categories.py`: Handle `todo categories [list|add|remove]`
    - `help.py`: Handle `todo help [command]`
    - `config.py`: Handle `todo config [show|set-storage]`
  - Acceptance:
    - [x] All command handlers implemented
    - [x] Correct exit codes
  - Tests: Create `tests/integration/test_cli_command_mode.py`
  - Depends on: [1.15], [1.16], [2.3], [2.4], [2.5]

- **[2.7] P0** Update __main__.py to dispatch commands
  - File: `src/todo/__main__.py` (update)
  - Update: Route parsed args to command handlers
  - Acceptance:
    - [x] Commands execute correctly
  - Depends on: [2.6], [1.17]

### 2.5 Enhanced Output Formatting

- **[2.8] P0** Improve formatter with colors and relative dates
  - File: `src/todo/cli/formatter.py` (update)
  - Add:
    - Color for status: Green (completed), Yellow (overdue), Default (pending)
    - Relative due dates: "2 days remaining", "overdue", etc.
    - Terminal width detection
  - Acceptance:
    - [x] Colors display correctly
    - [x] Relative dates calculated correctly
  - Tests: Extend `tests/unit/test_formatter.py`
  - Depends on: [1.16]

### 2.6 Integration Testing

- **[2.9] P0 [P]** Write integration tests for TodoService
  - File: `tests/integration/test_todo_service_integration.py`
  - Coverage: Full workflows, filtering, sorting, edge cases
  - Depends on: [1.14], [2.1], [2.3], [2.4], [2.5]

- **[2.10] P0 [P]** Write integration tests for CLI commands
  - File: `tests/integration/test_cli_command_mode.py`
  - Coverage: All command paths
  - Depends on: [2.6], [2.7]

### 2.7 Testing Coverage and Performance

- **[2.11] P0** Run full test suite and verify >= 80% coverage
  - Run: `pytest tests/ -v --cov=src/todo --cov-report=term-missing --cov-report=html`
  - Acceptance:
    - [x] >= 80% coverage
    - [x] All tests pass
  - Depends on: [2.9], [2.10]

- **[2.12] P0** Performance testing for Phase 2
  - Test: add_todo, list with filters, sort, 100-item list
  - Acceptance:
    - [x] All operations < 100ms
  - Depends on: [2.3], [2.4]

---

## Phase 3: SQLite and Configuration (Week 3)

**Objective**: SQLite backend, configuration wizard, help system
**Depends on**: Phase 1, Phase 2 completion

### 3.1 SQLite Storage Backend

- **[3.1] P0** Implement SQLiteStorage backend
  - File: `src/todo/storage/sqlite_storage.py`
  - Implement: `SQLiteStorage(StorageBackend)` class
  - Schema: todos table, categories table, indices on status, category, priority, due_date
  - Methods: initialize(), load_todos(), save_todos(), load_categories(), save_categories()
  - Transactions: Use for all writes
  - Prepared statements: All queries
  - Acceptance:
    - [x] Schema created correctly
    - [x] Indices created
    - [x] Transactions work
    - [x] Can handle 1000+ todos
  - Tests: Create `tests/unit/test_sqlite_storage.py`
  - Depends on: [1.10], [1.4], [1.5]

- **[3.2] P0** Update StorageFactory to support SQLite
  - File: `src/todo/storage/factory.py` (update)
  - Update: Return SQLiteStorage for "sqlite"
  - Acceptance:
    - [x] create("sqlite") returns SQLiteStorage
  - Tests: Extend `tests/unit/test_factory.py`
  - Depends on: [3.1], [1.12]

- **[3.3] P0** Update storage __init__.py
  - File: `src/todo/storage/__init__.py` (update)
  - Export: SQLiteStorage
  - Depends on: [3.1]

### 3.2 Configuration Wizard

- **[3.4] P0** Implement first-run wizard
  - File: `src/todo/cli/wizard.py` (new)
  - Implement: `ConfigWizard` class
  - Flow: Welcome → Choose backend (JSON/SQLite) → Save config → Initialize storage
  - Acceptance:
    - [x] Runs on first execution
    - [x] Prompts for backend choice
    - [x] Saves config
    - [x] Initializes storage
  - Tests: Create `tests/integration/test_wizard.py`
  - Depends on: [1.8], [1.9], [3.2]

- **[3.5] P0** Update AppConfig to support wizard
  - File: `src/todo/config/app_config.py` (update)
  - Add: is_first_run(), run_wizard()
  - Acceptance:
    - [x] First run detected correctly
    - [x] Wizard integration works
  - Tests: Extend `tests/unit/test_config.py`
  - Depends on: [3.4], [1.8]

- **[3.6] P0** Update __main__.py to run wizard
  - File: `src/todo/__main__.py` (update)
  - Logic: Call config.run_wizard() on first run
  - Acceptance:
    - [x] Wizard runs on first invocation
  - Depends on: [3.5], [1.17]

### 3.3 Storage Migration

- **[3.7] P0** Implement storage migration utilities
  - File: `src/todo/storage/migration.py` (new)
  - Implement: `StorageMigrator` class
  - Methods: migrate(), verify_migration()
  - Acceptance:
    - [x] Migrates todos correctly
    - [x] No data loss
    - [x] Creates backup
  - Tests: Create `tests/integration/test_storage_migration.py`
  - Depends on: [1.11], [3.1]

- **[3.8] P0** Add migrate command to CLI
  - File: `src/todo/cli/commands/config.py` (update)
  - Add: `config set-storage <backend>` subcommand
  - Acceptance:
    - [x] Command works for switching backends
    - [x] Migrates data
  - Tests: Extend `tests/integration/test_cli_command_mode.py`
  - Depends on: [3.7], [2.6]

### 3.4 Help System

- **[3.9] P0** Implement comprehensive help system
  - File: `src/todo/cli/help.py` (new)
  - Implement: `HelpSystem` class
  - Methods: get_command_help(), get_all_help(), get_usage()
  - Acceptance:
    - [x] Help available for all commands
    - [x] Help text accurate and helpful
  - Tests: Create `tests/unit/test_help.py`
  - Depends on: [1.1]

- **[3.10] P0** Update help command handler
  - File: `src/todo/cli/commands/help.py` (update)
  - Update: Use HelpSystem for help output
  - Acceptance:
    - [x] `todo help` shows all commands
    - [x] `todo help <command>` shows command help
  - Tests: Extend `tests/integration/test_cli_command_mode.py`
  - Depends on: [3.9], [2.6]

### 3.5 Integration Testing

- **[3.11] P0 [P]** Write integration tests for SQLite
  - File: `tests/integration/test_sqlite_storage_integration.py`
  - Coverage: Full CRUD workflow, large dataset
  - Depends on: [3.1]

- **[3.12] P0 [P]** Write E2E tests for both backends
  - File: `tests/integration/test_end_to_end.py`
  - Coverage: Complete workflow with both backends
  - Depends on: [3.5], [3.6], [3.7], [3.8]

### 3.6 Testing Coverage

- **[3.13] P0** Run full test suite and verify >= 85% coverage
  - Run: `pytest tests/ -v --cov=src/todo --cov-report=term-missing --cov-report=html`
  - Acceptance:
    - [x] >= 85% coverage
    - [x] All tests pass
  - Depends on: [3.11], [3.12]

- **[3.14] P0** Performance testing with SQLite
  - Test: Both backends performance, large dataset (1000 items)
  - Acceptance:
    - [x] All operations < 100ms
    - [x] SQLite >= JSON performance
  - Depends on: [3.1], [3.2]

---

## Phase 4: Interactive Mode (Week 4)

**Objective**: Complete REPL menu system
**Depends on**: Phases 1-3 completion

### 4.1 Interactive Mode Infrastructure

- **[4.1] P0** Implement interactive menu system
  - File: `src/todo/cli/interactive.py` (new)
  - Implement: `InteractiveMode` class
  - Menu options (1-10): View todos, Add, Complete, Edit, Delete, View by category, Overdue, Manage categories, Settings, Exit
  - Acceptance:
    - [x] Menu displays correctly
    - [x] Options 1-10 work
    - [x] Exit works
  - Tests: Create `tests/integration/test_cli_interactive_mode.py`
  - Depends on: [1.1], [1.14], [2.5]

### 4.2 Interactive Prompt Helpers

- **[4.2] P0** Implement prompt utilities
  - File: `src/todo/cli/prompts.py` (new)
  - Implement: `Prompter` class
  - Methods: prompt_required(), prompt_optional(), prompt_choice(), prompt_yesno(), prompt_date(), prompt_priority(), prompt_todo_fields()
  - Acceptance:
    - [x] All prompt types work
    - [x] Input validation
    - [x] Clear error messages
  - Tests: Create `tests/unit/test_prompts.py`
  - Depends on: [1.1]

### 4.3 Menu Option Implementations

- **[4.3] P0 [P]** Implement option 1: View All Todos
  - File: `src/todo/cli/interactive.py` (extend)
  - Flow: List todos → Display table → Select → Show details
  - Depends on: [4.1], [1.16], [2.8]

- **[4.4] P0 [P]** Implement option 2: Add New Todo
  - File: `src/todo/cli/interactive.py` (extend)
  - Flow: Prompt all fields → Create → Confirm
  - Depends on: [4.1], [4.2], [1.14]

- **[4.5] P0 [P]** Implement option 3: Complete Todo
  - File: `src/todo/cli/interactive.py` (extend)
  - Flow: Show pending → Select → Mark complete
  - Depends on: [4.1], [4.2], [1.14]

- **[4.6] P0 [P]** Implement option 4: Edit Todo
  - File: `src/todo/cli/interactive.py` (extend)
  - Flow: Show todos → Select → Choose field → Update
  - Depends on: [4.1], [4.2], [1.14]

- **[4.7] P0 [P]** Implement option 5: Delete Todo
  - File: `src/todo/cli/interactive.py` (extend)
  - Flow: Show todos → Select → Confirm → Delete
  - Depends on: [4.1], [4.2], [1.14]

- **[4.8] P0 [P]** Implement option 6: View by Category
  - File: `src/todo/cli/interactive.py` (extend)
  - Flow: List categories → Select → Show todos
  - Depends on: [4.1], [4.2], [2.5]

- **[4.9] P0 [P]** Implement option 7: View Overdue Todos
  - File: `src/todo/cli/interactive.py` (extend)
  - Flow: Filter overdue → Display → Options
  - Depends on: [4.1], [2.3], [2.4]

- **[4.10] P0 [P]** Implement option 8: Manage Categories
  - File: `src/todo/cli/interactive.py` (extend)
  - Flow: Submenu → List/Add/Remove categories
  - Depends on: [4.1], [4.2], [2.5]

- **[4.11] P0 [P]** Implement option 9: Settings
  - File: `src/todo/cli/interactive.py` (extend)
  - Flow: Submenu → View config/Switch backend/View stats
  - Depends on: [4.1], [1.8], [3.7], [3.8]

### 4.4 Output Formatting for Interactive Mode

- **[4.12] P0** Enhance formatter for interactive output
  - File: `src/todo/cli/formatter.py` (update)
  - Add: format_todos_with_numbering(), format_menu(), format_category_list(), format_statistics()
  - Acceptance:
    - [x] All formats look good
    - [x] Numbers correct for selection
  - Tests: Extend `tests/unit/test_formatter.py`
  - Depends on: [1.16], [2.8]

### 4.5 Interactive Mode Integration

- **[4.13] P0** Update __main__.py to support interactive mode
  - File: `src/todo/__main__.py` (update)
  - Logic: If no arguments → interactive; If arguments → command mode
  - Acceptance:
    - [x] `python -m todo` → interactive
    - [x] `python -m todo <command>` → command mode
  - Depends on: [4.1], [1.17]

### 4.6 Testing - Interactive Mode

- **[4.14] P0 [P]** Write integration tests for interactive mode
  - File: `tests/integration/test_cli_interactive_mode.py`
  - Coverage: All menu options, input validation, edge cases
  - Depends on: [4.3] through [4.11]

- **[4.15] P0 [P]** Write unit tests for prompts
  - File: `tests/unit/test_prompts.py`
  - Coverage: All prompt types
  - Depends on: [4.2]

### 4.7 Testing Coverage and Performance

- **[4.16] P0** Run full test suite and verify >= 85% coverage
  - Run: `pytest tests/ -v --cov=src/todo --cov-report=term-missing`
  - Acceptance:
    - [x] >= 85% coverage
    - [x] All tests pass
  - Depends on: [4.14], [4.15]

- **[4.17] P0** Performance testing for interactive mode
  - Test: Menu display, option handling, overall performance
  - Acceptance:
    - [x] All operations < 100ms
    - [x] Total operation time < 2 seconds
  - Depends on: [4.16]

---

## Phase 5: Polish and Optimization (Week 5)

**Objective**: Performance, error handling, documentation, release readiness
**Depends on**: All previous phases complete

### 5.1 Performance Profiling and Optimization

- **[5.1] P0** Profile application for bottlenecks
  - Tool: cProfile or py-spy
  - Measure: Startup time, add_todo, list_todos, large dataset (1000+ items)
  - Report: `docs/PERFORMANCE.md`
  - Acceptance:
    - [x] Profiling complete
    - [x] Bottlenecks identified

- **[5.2] P0 [P]** Optimize hot paths
  - Areas: Storage load/save, filter/sort, formatter output
  - Acceptance:
    - [x] Startup: < 100ms
    - [x] add_todo: < 100ms
    - [x] list_todos (100 items): < 100ms
    - [x] filter/sort: < 50ms
  - Depends on: [5.1]

- **[5.3] P0** Verify performance with large dataset
  - Create test with 1000+ todos
  - Acceptance:
    - [x] All operations < 2 seconds
    - [x] SQLite scales better than JSON
  - Depends on: [5.2]

### 5.2 Error Handling and Recovery

- **[5.4] P0** Comprehensive error handling review
  - Ensure: All validation errors have clear messages, recovery suggestions provided
  - Acceptance:
    - [x] All error cases handled gracefully
  - Depends on: All implementation phases

- **[5.5] P0** Graceful degradation and recovery
  - Scenarios: Corrupted JSON, locked SQLite, missing dir, invalid config
  - Acceptance:
    - [x] App handles all gracefully
    - [x] Helpful error messages
  - Depends on: [5.4]

### 5.3 Documentation

- **[5.6] P0** Write README.md
  - Sections: Overview, Installation, Usage, Features, Contributing
  - Acceptance:
    - [x] Clear and complete
    - [x] Examples provided
  - Tests: Follow guide end-to-end

- **[5.7] P0** Write ARCHITECTURE.md
  - File: `docs/ARCHITECTURE.md`
  - Content: System architecture, components, modules, design decisions, data models
  - Acceptance:
    - [x] Comprehensive
    - [x] Matches implementation

- **[5.8] P0** Write API.md
  - File: `docs/API.md`
  - Content: All public APIs, exceptions, storage interface
  - Acceptance:
    - [x] All public APIs documented
    - [x] Examples provided

- **[5.9] P0** Write STORAGE.md
  - File: `docs/STORAGE.md`
  - Content: JSON/SQLite details, switching process, recovery
  - Acceptance:
    - [x] Complete and accurate

- **[5.10] P0** Write CLI.md
  - File: `docs/CLI.md`
  - Content: All commands with syntax, examples, interactive guide
  - Acceptance:
    - [x] All commands documented
    - [x] Examples clear

- **[5.11] P0** Add docstrings to all functions
  - Files: All in `src/todo/`
  - Format: Google-style docstrings
  - Acceptance:
    - [x] All public functions documented
  - Tools: Use pydoc to verify

- **[5.12] P0** Create CHANGELOG.md
  - File: `CHANGELOG.md`
  - Version: 0.1.0 (initial release)
  - Acceptance:
    - [x] Clear and organized

### 5.4 Code Quality and Cleanup

- **[5.13] P0 [P]** Code formatting and linting
  - Tools: black, flake8 (optional)
  - Run: `black src/ tests/` then `flake8 src/ tests/`
  - Acceptance:
    - [x] All code formatted consistently

- **[5.14] P0 [P]** Remove debug code and dead imports
  - Review: All modules for debug prints, commented code
  - Acceptance:
    - [x] No debug code left
    - [x] Clean imports

- **[5.15] P0** Final unit test pass
  - Run: `pytest tests/unit/ -v --cov=src/todo`
  - Acceptance:
    - [x] All tests pass
    - [x] >= 85% coverage

- **[5.16] P0** Final integration test pass
  - Run: `pytest tests/integration/ -v`
  - Acceptance:
    - [x] All tests pass
    - [x] No regressions

### 5.5 Release Validation

- **[5.17] P0** Create release validation checklist
  - File: `docs/RELEASE_CHECKLIST.md`
  - Items: All tests pass, coverage >= 85%, performance targets met, all features working, documentation complete
  - Acceptance:
    - [x] All items checkable

- **[5.18] P0** Cross-platform testing
  - Platforms: Windows, macOS, Linux
  - Tests: All commands work, output correct, paths expanded, no errors
  - Acceptance:
    - [x] App works on all platforms

- **[5.19] P0** Manual E2E walkthrough
  - Scenarios: Fresh install, storage switch, large dataset, interactive mode, command mode
  - Acceptance:
    - [x] All scenarios complete without errors

### 5.6 Final Testing and Metrics

- **[5.20] P0** Generate coverage report
  - Run: `pytest tests/ --cov=src/todo --cov-report=html --cov-report=term-missing`
  - Acceptance:
    - [x] >= 85% coverage
    - [x] HTML report generated

- **[5.21] P0** Performance benchmark report
  - File: `docs/PERFORMANCE_BENCHMARK.md`
  - Content: Startup time, operation timings, large dataset results, JSON vs SQLite
  - Acceptance:
    - [x] All operations < 2 seconds
    - [x] Report comprehensive

- **[5.22] P0** Create quick-start guide
  - File: `docs/QUICKSTART.md`
  - Content: 5-minute setup, first todo, list/complete, filtering
  - Acceptance:
    - [x] Clear and easy to follow

### 5.7 Release Preparation

- **[5.23] P0** Version bump and changelog finalization
  - Files: `src/todo/__init__.py`, `CHANGELOG.md`
  - Version: 0.1.0
  - Acceptance:
    - [x] Version consistent
    - [x] Changelog complete

- **[5.24] P0** Create release notes
  - File: `docs/RELEASE_NOTES.md`
  - Content: Features, installation, known limitations, acknowledgments
  - Acceptance:
    - [x] Complete and polished

- **[5.25] P0** Final review and sign-off
  - Review: All acceptance criteria met, tests passing, documentation complete, performance targets met
  - Acceptance:
    - [x] Ready for release

---

## Summary

**Total Tasks**: 89 across 5 phases
**Critical Path**: All phases sequential (Phase 1 → 5)
**Parallel Opportunities**: ~30 tasks can run concurrently (within phases)
**Testing Coverage**: 85%+ overall
**Performance Target**: All operations < 2 seconds
**Release Readiness**: Phase 5 completion = MVP ready

### Critical Files for Implementation

1. **src/todo/models/todo.py** - Core data models (Todo, Category) that ALL components depend on
2. **src/todo/storage/base.py** - Abstract StorageBackend interface defining persistence contract
3. **src/todo/core/todo_service.py** - Business logic engine implementing all CRUD operations
4. **src/todo/__main__.py** - Entry point dispatcher routing to command or interactive mode
5. **src/todo/cli/command_parser.py** - CLI argument parsing translating user input to service calls
