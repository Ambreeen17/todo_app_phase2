# TODO App - Implementation Tasks with Acceptance Criteria

**Document**: Detailed breakdown of Phase 1 implementation tasks
**Date**: 2025-12-30
**Target Phase**: Phase 1 - Foundation
**Total Tasks**: 47 specific implementation tasks

---

## Task Breakdown Conventions

**Format**: `[Phase.Section.Task] Priority Task Name`
- **Priority**: P0 (blocking), P1 (required), P2 (enhancement)
- **Dependencies**: Listed explicitly
- **Acceptance Criteria**: All items must be checkable

---

## Section 1: Project Structure & Initialization

### [1.1.1] P0 - Create Root Directory Structure

**Description**: Set up the complete project directory tree as specified in plan.md

**Acceptance Criteria**:
- [ ] Directory `src/todo/` exists
- [ ] Directory `src/todo/cli/` exists with `commands/` subdirectory
- [ ] Directory `src/todo/core/` exists
- [ ] Directory `src/todo/storage/` exists
- [ ] Directory `src/todo/models/` exists
- [ ] Directory `src/todo/config/` exists
- [ ] Directory `src/todo/utils/` exists
- [ ] Directory `tests/unit/` exists
- [ ] Directory `tests/integration/` exists
- [ ] Directory `tests/fixtures/` exists
- [ ] Directory `docs/` exists
- [ ] Directory `.specify/` exists (for project standards)

**Files to Create**:
```
src/
  todo/
    __init__.py
    __main__.py
    cli/
      __init__.py
      commands/
        __init__.py
    core/
      __init__.py
    storage/
      __init__.py
    models/
      __init__.py
    config/
      __init__.py
    utils/
      __init__.py
tests/
  __init__.py
  unit/
  integration/
  fixtures/
docs/
.specify/
```

**Deliverable**: All directories and `__init__.py` files exist

---

### [1.1.2] P0 - Create pyproject.toml

**Description**: Configure Python project with dependencies and metadata

**File**: `pyproject.toml`

**Acceptance Criteria**:
- [ ] File contains `[project]` section with:
  - [ ] name = "todo-app"
  - [ ] version = "0.1.0"
  - [ ] description = "Personal task management CLI"
  - [ ] requires-python = ">=3.8"
  - [ ] authors list with at least one entry
  - [ ] license = "MIT"
- [ ] File contains `[project.optional-dependencies]` with:
  - [ ] dev = ["pytest", "pytest-cov"]
- [ ] File contains `[build-system]` section
- [ ] File is valid TOML (can be parsed without errors)
- [ ] Running `pip install -e .` succeeds
- [ ] Running `pip install -e ".[dev]"` installs pytest and pytest-cov

**Example Content**:
```toml
[project]
name = "todo-app"
version = "0.1.0"
description = "Personal task management CLI"
requires-python = ">=3.8"
authors = [{name = "Developer", email = "dev@example.com"}]
license = {text = "MIT"}

[project.optional-dependencies]
dev = ["pytest>=7.0", "pytest-cov>=4.0"]

[build-system]
requires = ["setuptools>=45", "wheel"]
build-backend = "setuptools.build_meta"
```

**Deliverable**: Valid pyproject.toml in repository root

---

### [1.1.3] P0 - Create .gitignore

**Description**: Configure git to ignore generated files and dependencies

**File**: `.gitignore`

**Acceptance Criteria**:
- [ ] Contains `__pycache__/`
- [ ] Contains `*.pyc`
- [ ] Contains `.pytest_cache/`
- [ ] Contains `.coverage`
- [ ] Contains `htmlcov/`
- [ ] Contains `.todo-app/` (user data directory)
- [ ] Contains `*.egg-info/`
- [ ] Contains `dist/`
- [ ] Contains `build/`
- [ ] Contains `.venv/` and `venv/`
- [ ] Contains `.idea/` (IDE)
- [ ] Contains `.vscode/` (IDE)
- [ ] File is complete and tested (verify nothing accidentally ignored)

**Deliverable**: Complete .gitignore in repository root

---

### [1.1.4] P0 - Create README.md Skeleton

**Description**: Create initial project README with basic structure

**File**: `README.md`

**Acceptance Criteria**:
- [ ] Contains project title: "TODO App"
- [ ] Contains one-line description
- [ ] Contains "Installation" section with pip install instructions
- [ ] Contains "Quick Start" section with basic usage examples
- [ ] Contains "Features" section listing main features
- [ ] Contains "Architecture" section with link to docs/ARCHITECTURE.md
- [ ] Contains "Testing" section with pytest instructions
- [ ] Contains "Contributing" section (placeholder OK)
- [ ] Contains "License" section stating MIT
- [ ] File is valid Markdown (renders correctly)

**Deliverable**: Initial README.md in repository root

---

## Section 2: Data Models

### [1.2.1] P0 - Implement Todo Model (Dataclass)

**Description**: Create Todo dataclass with all required fields and validation

**File**: `src/todo/models/todo.py`

**Acceptance Criteria**:
- [ ] File imports `dataclasses`, `uuid`, `datetime`, `typing`
- [ ] Class `Todo` defined with `@dataclass` decorator
- [ ] Field `id: str` with default_factory=uuid.uuid4()
- [ ] Field `title: str` (no default, required)
- [ ] Field `description: str` with default=""
- [ ] Field `category: str` with default="General"
- [ ] Field `priority: str` with default="Medium"
- [ ] Field `status: str` with default="pending"
- [ ] Field `due_date: Optional[str]` with default=None
- [ ] Field `created_at: str` with auto-generated UTC timestamp
- [ ] Field `completed_at: Optional[str]` with default=None
- [ ] Field `updated_at: str` with auto-generated UTC timestamp
- [ ] Can instantiate: `todo = Todo(title="Test")`
- [ ] Can serialize to dict: `todo_dict = asdict(todo)`
- [ ] Can create from dict: `todo = Todo(**todo_dict)`
- [ ] String representation is readable: `str(todo)` works
- [ ] Equality comparison works: `todo1 == todo2`

**Test Code** (should pass):
```python
from src.todo.models.todo import Todo
from dataclasses import asdict

# Test creation
todo = Todo(title="Buy milk")
assert todo.title == "Buy milk"
assert todo.category == "General"
assert todo.priority == "Medium"
assert todo.status == "pending"
assert todo.id is not None
assert todo.created_at is not None

# Test serialization
todo_dict = asdict(todo)
assert isinstance(todo_dict, dict)
assert todo_dict["title"] == "Buy milk"

# Test deserialization
todo2 = Todo(**todo_dict)
assert todo2.title == todo.title
```

**Deliverable**: `src/todo/models/todo.py` with working Todo dataclass

---

### [1.2.2] P0 - Implement Category Model (Dataclass)

**Description**: Create Category dataclass for grouping todos

**File**: `src/todo/models/category.py`

**Acceptance Criteria**:
- [ ] File imports `dataclasses`
- [ ] Class `Category` defined with `@dataclass` decorator
- [ ] Field `name: str` (required, no default)
- [ ] Field `color: Optional[str]` with default=None
- [ ] Field `description: str` with default=""
- [ ] Can instantiate: `cat = Category(name="Work")`
- [ ] Can serialize/deserialize to/from dict
- [ ] String representation works
- [ ] Equality comparison works
- [ ] Name field validation possible (max 50 chars - validation in service)

**Test Code** (should pass):
```python
from src.todo.models.category import Category
from dataclasses import asdict

# Test creation
cat = Category(name="Work", color="#0066CC")
assert cat.name == "Work"
assert cat.color == "#0066CC"
assert cat.description == ""

# Test serialization
cat_dict = asdict(cat)
assert cat_dict["name"] == "Work"
```

**Deliverable**: `src/todo/models/category.py` with working Category dataclass

---

### [1.2.3] P0 - Implement Exception Hierarchy

**Description**: Create custom exception classes for error handling

**File**: `src/todo/models/exceptions.py`

**Acceptance Criteria**:
- [ ] Base class `TodoAppException(Exception)` exists
- [ ] Class `ValidationError(TodoAppException)` exists
- [ ] Class `NotFoundError(TodoAppException)` exists
- [ ] Class `StorageError(TodoAppException)` exists
- [ ] Class `ConfigurationError(TodoAppException)` exists
- [ ] All exceptions can be raised independently
- [ ] All exceptions can be caught individually
- [ ] Exception hierarchy is correct (all inherit from TodoAppException)
- [ ] Exceptions accept error message in constructor
- [ ] Exception messages are preserved when raised/caught

**Test Code** (should pass):
```python
from src.todo.models.exceptions import *

# Test raising
try:
    raise ValidationError("Title is required")
except ValidationError as e:
    assert str(e) == "Title is required"

# Test hierarchy
try:
    raise NotFoundError("Todo not found")
except TodoAppException:
    pass  # Should catch
```

**Deliverable**: `src/todo/models/exceptions.py` with exception hierarchy

---

### [1.2.4] P0 - Create Models __init__.py Exports

**Description**: Export all models and exceptions from models package

**File**: `src/todo/models/__init__.py`

**Acceptance Criteria**:
- [ ] Imports and exports `Todo`
- [ ] Imports and exports `Category`
- [ ] Imports and exports `TodoAppException`
- [ ] Imports and exports `ValidationError`
- [ ] Imports and exports `NotFoundError`
- [ ] Imports and exports `StorageError`
- [ ] Imports and exports `ConfigurationError`
- [ ] Can import all from models: `from src.todo.models import Todo, Category, ...`
- [ ] `__all__` variable is defined with all exports

**Test Code** (should pass):
```python
from src.todo.models import (
    Todo,
    Category,
    ValidationError,
    NotFoundError,
    StorageError,
    ConfigurationError,
)

# All should be available
assert Todo is not None
assert Category is not None
```

**Deliverable**: `src/todo/models/__init__.py`

---

## Section 3: Configuration Management

### [1.3.1] P0 - Implement AppConfig Class

**Description**: Create configuration management with file I/O

**File**: `src/todo/config/app_config.py`

**Acceptance Criteria**:
- [ ] Class `AppConfig` exists with constructor `__init__()`
- [ ] Constructor parameters: none (loads from file or creates default)
- [ ] Method `save()` exists and writes config to `~/.todo-app/config.json`
- [ ] Method `get_storage_backend()` returns current backend string
- [ ] Method `get_data_dir()` returns expanded path
- [ ] Method `is_first_run()` returns True if config doesn't exist
- [ ] First run creates `~/.todo-app/` directory
- [ ] First run creates default config with:
  - [ ] version = "1.0"
  - [ ] storage_backend = "json"
  - [ ] data_dir = "~/.todo-app"
  - [ ] default_priority = "Medium"
  - [ ] default_category = "General"
  - [ ] ui_theme = "auto"
- [ ] Subsequent loads read from existing file
- [ ] Paths are expanded (~ becomes actual home directory)
- [ ] Config can be updated: `config.storage_backend = "sqlite"`
- [ ] Updated config persists after `save()` call

**Test Code** (should pass):
```python
import tempfile
import json
from pathlib import Path
from src.todo.config.app_config import AppConfig

# Test with temp directory
with tempfile.TemporaryDirectory() as tmpdir:
    config_path = Path(tmpdir) / "config.json"

    # Simulate first run
    config = AppConfig()
    assert config.is_first_run()

    # Save and reload
    config.save()
    config2 = AppConfig()
    assert config2.get_storage_backend() == "json"
```

**Deliverable**: `src/todo/config/app_config.py` with AppConfig class

---

### [1.3.2] P0 - Create Config __init__.py Export

**Description**: Export AppConfig from config package

**File**: `src/todo/config/__init__.py`

**Acceptance Criteria**:
- [ ] Imports and exports `AppConfig`
- [ ] Can import: `from src.todo.config import AppConfig`

**Deliverable**: `src/todo/config/__init__.py`

---

## Section 4: Storage Layer - Abstract Interface

### [1.4.1] P0 - Implement StorageBackend Abstract Class

**Description**: Create abstract interface for storage implementations

**File**: `src/todo/storage/base.py`

**Acceptance Criteria**:
- [ ] File imports `ABC`, `abstractmethod`, `List` from typing
- [ ] Class `StorageBackend(ABC)` exists
- [ ] Method `initialize() -> None` marked with @abstractmethod
- [ ] Method `load_todos() -> List[Todo]` marked with @abstractmethod
- [ ] Method `save_todos(todos: List[Todo]) -> None` marked with @abstractmethod
- [ ] Method `load_categories() -> List[Category]` marked with @abstractmethod
- [ ] Method `save_categories(categories: List[Category]) -> None` marked with @abstractmethod
- [ ] Cannot instantiate: `backend = StorageBackend()` raises TypeError
- [ ] Can create concrete subclass that implements all methods
- [ ] All methods have docstrings explaining purpose
- [ ] Type hints are correct for all parameters and returns

**Test Code** (should pass):
```python
from src.todo.storage.base import StorageBackend

# Cannot instantiate abstract class
try:
    backend = StorageBackend()
    assert False, "Should raise TypeError"
except TypeError:
    pass

# Can create concrete subclass
class ConcreteStorage(StorageBackend):
    def initialize(self): pass
    def load_todos(self): return []
    def save_todos(self, todos): pass
    def load_categories(self): return []
    def save_categories(self, categories): pass

backend = ConcreteStorage()
assert backend is not None
```

**Deliverable**: `src/todo/storage/base.py` with StorageBackend ABC

---

## Section 5: Storage Layer - JSON Implementation

### [1.5.1] P0 - Implement JSONStorage Backend

**Description**: Create file-based JSON storage implementation

**File**: `src/todo/storage/json_storage.py`

**Acceptance Criteria**:
- [ ] Class `JSONStorage(StorageBackend)` exists
- [ ] Constructor `__init__(data_dir: Optional[str] = None)` accepts data directory
- [ ] Method `initialize()` creates `~/.todo-app/` directory if missing
- [ ] Method `initialize()` creates empty `todos.json` if missing
- [ ] Method `initialize()` creates empty `categories.json` if missing
- [ ] Method `load_todos()` returns empty list if file doesn't exist
- [ ] Method `load_todos()` reads and parses todos.json
- [ ] Method `load_todos()` converts dict to Todo objects
- [ ] Method `load_todos()` raises `StorageError` on corrupted JSON
- [ ] Method `save_todos()` writes to temp file first (atomic write)
- [ ] Method `save_todos()` renames temp to actual file
- [ ] Method `save_todos()` writes pretty-printed JSON (indented)
- [ ] Method `load_categories()` returns empty list if file missing
- [ ] Method `load_categories()` reads and parses categories.json
- [ ] Method `load_categories()` converts dicts to Category objects
- [ ] Method `save_categories()` writes to temp then rename (atomic)
- [ ] All file paths use pathlib.Path
- [ ] Handles FileNotFoundError gracefully
- [ ] Handles JSONDecodeError and raises StorageError

**Test Code** (should pass):
```python
import tempfile
from pathlib import Path
from src.todo.storage.json_storage import JSONStorage
from src.todo.models import Todo, Category

with tempfile.TemporaryDirectory() as tmpdir:
    storage = JSONStorage(tmpdir)
    storage.initialize()

    # Test empty load
    todos = storage.load_todos()
    assert todos == []

    # Test save
    todo = Todo(title="Test")
    storage.save_todos([todo])

    # Test load
    loaded = storage.load_todos()
    assert len(loaded) == 1
    assert loaded[0].title == "Test"
```

**Deliverable**: `src/todo/storage/json_storage.py` with JSONStorage class

---

### [1.5.2] P0 - Implement StorageFactory

**Description**: Create factory for instantiating storage backends

**File**: `src/todo/storage/factory.py`

**Acceptance Criteria**:
- [ ] Class `StorageFactory` exists
- [ ] Method `create(backend: str) -> StorageBackend` is static
- [ ] `create("json")` returns JSONStorage instance
- [ ] `create("json")` raises ConfigurationError for unknown backend
- [ ] Raises `ConfigurationError` with clear message for unknown backend
- [ ] Method accepts optional data_dir parameter
- [ ] Returns properly initialized backend

**Test Code** (should pass):
```python
from src.todo.storage.factory import StorageFactory
from src.todo.storage.json_storage import JSONStorage
from src.todo.models.exceptions import ConfigurationError

# Test JSON backend
backend = StorageFactory.create("json")
assert isinstance(backend, JSONStorage)

# Test unknown backend
try:
    StorageFactory.create("unknown")
    assert False, "Should raise ConfigurationError"
except ConfigurationError:
    pass
```

**Deliverable**: `src/todo/storage/factory.py` with StorageFactory

---

### [1.5.3] P0 - Create Storage __init__.py Export

**Description**: Export storage classes from storage package

**File**: `src/todo/storage/__init__.py`

**Acceptance Criteria**:
- [ ] Imports and exports `StorageBackend`
- [ ] Imports and exports `JSONStorage`
- [ ] Imports and exports `StorageFactory`
- [ ] Can import: `from src.todo.storage import StorageBackend, JSONStorage, StorageFactory`

**Deliverable**: `src/todo/storage/__init__.py`

---

## Section 6: Core Business Logic - TodoService

### [1.6.1] P0 - Implement TodoService Class

**Description**: Core service for todo CRUD operations

**File**: `src/todo/core/todo_service.py`

**Acceptance Criteria**:
- [ ] Class `TodoService` exists with constructor `__init__(storage: StorageBackend)`
- [ ] Instance variable `storage` stores the backend
- [ ] Method `add_todo(title, description="", category="General", priority="Medium", due_date=None) -> Todo`
- [ ] `add_todo()` validates title (non-empty, max 500 chars)
- [ ] `add_todo()` validates priority (High/Medium/Low)
- [ ] `add_todo()` raises ValidationError for invalid inputs
- [ ] `add_todo()` generates UUID v4 for id
- [ ] `add_todo()` sets created_at to current UTC time
- [ ] `add_todo()` sets updated_at to current UTC time
- [ ] `add_todo()` sets status to "pending"
- [ ] `add_todo()` calls storage.save_todos()
- [ ] `add_todo()` returns created Todo object
- [ ] Method `list_todos() -> List[Todo]` loads and returns all todos
- [ ] Method `get_todo(id: str) -> Todo` finds todo by UUID
- [ ] `get_todo()` raises NotFoundError if not found
- [ ] Method `delete_todo(id: str) -> None` removes todo
- [ ] `delete_todo()` raises NotFoundError if not found
- [ ] Method `update_todo(id: str, **kwargs) -> Todo` updates fields
- [ ] `update_todo()` validates all new values
- [ ] `update_todo()` preserves created_at
- [ ] `update_todo()` updates updated_at
- [ ] `update_todo()` saves changes
- [ ] Method `complete_todo(id: str) -> Todo` marks todo complete
- [ ] `complete_todo()` sets status = "completed"
- [ ] `complete_todo()` sets completed_at timestamp
- [ ] `complete_todo()` raises ValidationError if already complete

**Test Code** (should pass):
```python
import tempfile
from src.todo.storage.json_storage import JSONStorage
from src.todo.core.todo_service import TodoService
from src.todo.models.exceptions import ValidationError, NotFoundError

with tempfile.TemporaryDirectory() as tmpdir:
    storage = JSONStorage(tmpdir)
    storage.initialize()
    service = TodoService(storage)

    # Test add
    todo = service.add_todo(title="Buy milk")
    assert todo.title == "Buy milk"
    assert todo.status == "pending"
    assert todo.id is not None

    # Test list
    todos = service.list_todos()
    assert len(todos) == 1

    # Test get
    retrieved = service.get_todo(todo.id)
    assert retrieved.title == "Buy milk"

    # Test complete
    completed = service.complete_todo(todo.id)
    assert completed.status == "completed"

    # Test not found
    try:
        service.get_todo("invalid-id")
        assert False
    except NotFoundError:
        pass
```

**Deliverable**: `src/todo/core/todo_service.py` with TodoService

---

## Section 7: Core Business Logic - Validator

### [1.7.1] P0 - Implement Validator Class

**Description**: Input validation utilities

**File**: `src/todo/core/validator.py`

**Acceptance Criteria**:
- [ ] Class `Validator` with static methods only
- [ ] Method `validate_title(title: str) -> None` validates title
- [ ] `validate_title()` raises ValidationError if empty
- [ ] `validate_title()` raises ValidationError if > 500 chars
- [ ] `validate_title()` strips whitespace before validation
- [ ] Method `validate_priority(priority: str) -> None` validates priority
- [ ] `validate_priority()` raises ValidationError if not in [High, Medium, Low]
- [ ] `validate_priority()` is case-sensitive
- [ ] Method `validate_status(status: str) -> None` validates status
- [ ] `validate_status()` raises ValidationError if not in [pending, completed]
- [ ] Method `validate_category(category: str) -> None` validates category
- [ ] `validate_category()` raises ValidationError if empty
- [ ] `validate_category()` raises ValidationError if > 50 chars
- [ ] Method `validate_due_date(due_date: str) -> None` validates due_date
- [ ] `validate_due_date()` raises ValidationError for invalid format
- [ ] `validate_due_date()` raises ValidationError if in past
- [ ] `validate_due_date()` accepts YYYY-MM-DD format
- [ ] Method `validate_description(description: str) -> None` validates description
- [ ] `validate_description()` raises ValidationError if > 2000 chars
- [ ] Error messages are descriptive and helpful

**Test Code** (should pass):
```python
from datetime import date, timedelta
from src.todo.core.validator import Validator
from src.todo.models.exceptions import ValidationError

# Test title validation
try:
    Validator.validate_title("")
    assert False
except ValidationError:
    pass

try:
    Validator.validate_title("x" * 501)
    assert False
except ValidationError:
    pass

# Test priority validation
Validator.validate_priority("High")
try:
    Validator.validate_priority("Invalid")
    assert False
except ValidationError:
    pass

# Test due date validation
future_date = (date.today() + timedelta(days=1)).isoformat()
Validator.validate_due_date(future_date)

try:
    Validator.validate_due_date("2020-01-01")  # Past
    assert False
except ValidationError:
    pass
```

**Deliverable**: `src/todo/core/validator.py` with Validator class

---

## Section 8: Core Business Logic - FilterManager

### [1.8.1] P0 - Implement FilterManager Class

**Description**: Filtering and sorting utilities

**File**: `src/todo/core/filter_manager.py`

**Acceptance Criteria**:
- [ ] Class `FilterManager` with static methods only
- [ ] Method `filter_by_status(todos: List[Todo], status: str) -> List[Todo]`
- [ ] `filter_by_status("pending")` returns only pending todos
- [ ] `filter_by_status("completed")` returns only completed todos
- [ ] `filter_by_status("all")` returns all todos
- [ ] Method `filter_by_category(todos: List[Todo], category: str) -> List[Todo]`
- [ ] Method `filter_by_priority(todos: List[Todo], priority: str) -> List[Todo]`
- [ ] Method `filter_overdue(todos: List[Todo]) -> List[Todo]`
- [ ] `filter_overdue()` returns todos with due_date < today and status=pending
- [ ] Method `sort_by_due_date(todos: List[Todo]) -> List[Todo]`
- [ ] `sort_by_due_date()` puts todos without due_date at end
- [ ] `sort_by_due_date()` sorts others by date ascending
- [ ] Method `sort_by_priority(todos: List[Todo]) -> List[Todo]`
- [ ] `sort_by_priority()` orders High > Medium > Low
- [ ] Method `sort_by_created(todos: List[Todo]) -> List[Todo]`
- [ ] `sort_by_created()` sorts by created_at descending (newest first)
- [ ] Method `sort_by_category(todos: List[Todo]) -> List[Todo]`
- [ ] `sort_by_category()` sorts alphabetically
- [ ] Method `apply_filters()` takes multiple filter params
- [ ] `apply_filters()` applies all filters in sequence

**Test Code** (should pass):
```python
from datetime import date, timedelta
from src.todo.core.filter_manager import FilterManager
from src.todo.models import Todo

# Create test todos
todo1 = Todo(title="Buy milk", status="pending", priority="High")
todo2 = Todo(title="Call mom", status="completed", priority="Low")
todo3 = Todo(title="Work", status="pending", priority="Medium")

todos = [todo1, todo2, todo3]

# Test filters
pending = FilterManager.filter_by_status(todos, "pending")
assert len(pending) == 2
assert all(t.status == "pending" for t in pending)

# Test sorting
sorted_todos = FilterManager.sort_by_priority(todos)
assert sorted_todos[0].priority == "High"
```

**Deliverable**: `src/todo/core/filter_manager.py` with FilterManager

---

### [1.8.2] P0 - Create Core __init__.py Export

**Description**: Export core services from core package

**File**: `src/todo/core/__init__.py`

**Acceptance Criteria**:
- [ ] Imports and exports `TodoService`
- [ ] Imports and exports `Validator`
- [ ] Imports and exports `FilterManager`
- [ ] Can import: `from src.todo.core import TodoService, Validator, FilterManager`

**Deliverable**: `src/todo/core/__init__.py`

---

## Section 9: CLI - Argument Parsing

### [1.9.1] P0 - Implement Command Parser

**Description**: Create argparse-based command parser

**File**: `src/todo/cli/command_parser.py`

**Acceptance Criteria**:
- [ ] File imports `argparse`
- [ ] Function `create_parser() -> argparse.ArgumentParser` exists
- [ ] Parser has subparsers for all 10 commands:
  - [ ] "add" - positional title, optional flags
  - [ ] "list" - optional filter/sort flags
  - [ ] "view" - positional id
  - [ ] "done" - positional id
  - [ ] "delete" - positional id
  - [ ] "edit" - positional id, optional update flags
  - [ ] "categories" - subcommands (list, add, remove)
  - [ ] "config" - subcommands (show, set-storage)
  - [ ] "help" - optional command
  - [ ] "version" - no args
- [ ] "add" command has:
  - [ ] Required positional argument: title
  - [ ] Optional --desc flag
  - [ ] Optional --cat flag
  - [ ] Optional --pri flag
  - [ ] Optional --due flag
- [ ] "list" command has:
  - [ ] Optional --status flag
  - [ ] Optional --cat flag
  - [ ] Optional --sort flag
- [ ] "edit" command has:
  - [ ] Required positional: id
  - [ ] Optional --title, --desc, --cat, --pri, --due flags
- [ ] "categories" subcommand:
  - [ ] "list" subcommand
  - [ ] "add" subcommand with name and optional --color, --desc
  - [ ] "remove" subcommand with name
- [ ] "config" subcommand:
  - [ ] "show" subcommand
  - [ ] "set-storage" subcommand with backend argument
- [ ] Parser can parse valid command: `parse_args(["add", "Title"])` succeeds
- [ ] Parser raises SystemExit on invalid syntax
- [ ] Help message is readable: `parse_args(["--help"])` works

**Test Code** (should pass):
```python
from src.todo.cli.command_parser import create_parser

parser = create_parser()

# Test add command
args = parser.parse_args(["add", "Buy milk"])
assert args.command == "add"
assert args.title == "Buy milk"

# Test with flags
args = parser.parse_args(["add", "Buy milk", "--pri", "High"])
assert args.pri == "High"

# Test list command
args = parser.parse_args(["list", "--status", "pending"])
assert args.status == "pending"

# Test version
args = parser.parse_args(["version"])
assert args.command == "version"
```

**Deliverable**: `src/todo/cli/command_parser.py` with create_parser()

---

## Section 10: CLI - Output Formatter

### [1.10.1] P0 - Implement Output Formatter

**Description**: Create formatted output for tables and messages

**File**: `src/todo/cli/formatter.py`

**Acceptance Criteria**:
- [ ] Class `Formatter` with static methods
- [ ] Method `format_todo_table(todos: List[Todo]) -> str`
- [ ] Table has columns: ID | Status | Title | Category | Priority | Due Date
- [ ] Table rows are aligned and readable
- [ ] Long titles truncated to ~30 chars with "..."
- [ ] Method `format_todo_detail(todo: Todo) -> str`
- [ ] Detail view shows all fields in key-value format
- [ ] Due dates show relative time: "5 days remaining", "overdue", etc.
- [ ] Method `format_success(message: str) -> str`
- [ ] Success messages start with "✓"
- [ ] Method `format_error(message: str) -> str`
- [ ] Error messages start with "error:"
- [ ] Method `format_categories(categories: List[Category]) -> str`
- [ ] Categories table shows: Name | Color | Description | Count
- [ ] ANSI color codes used (no external libraries)
- [ ] Status colors: green=completed, yellow=overdue, default=pending
- [ ] Output is readable on terminal

**Test Code** (should pass):
```python
from src.todo.cli.formatter import Formatter
from src.todo.models import Todo
from datetime import date, timedelta

# Test table formatting
todo = Todo(title="Buy milk", status="pending")
table = Formatter.format_todo_table([todo])
assert "Buy milk" in table
assert "pending" in table

# Test success message
msg = Formatter.format_success("Todo added")
assert "✓" in msg

# Test error message
msg = Formatter.format_error("Not found")
assert "error:" in msg
```

**Deliverable**: `src/todo/cli/formatter.py` with Formatter class

---

## Section 11: Main Entry Point

### [1.11.1] P0 - Implement __main__.py Entry Point

**Description**: Create main program entry point

**File**: `src/todo/__main__.py`

**Acceptance Criteria**:
- [ ] File has `if __name__ == "__main__":` block
- [ ] Function `main(args=None) -> int` exists
- [ ] Function returns exit code (0 for success, 1 for error, 2 for syntax)
- [ ] Main steps:
  - [ ] Parse arguments using command_parser
  - [ ] Create AppConfig instance
  - [ ] Check if first run (show wizard if so)
  - [ ] Create StorageFactory and get backend
  - [ ] Call backend.initialize()
  - [ ] Create TodoService
  - [ ] Dispatch to command handler based on args.command
- [ ] Command dispatch:
  - [ ] "add" → handler_add()
  - [ ] "list" → handler_list()
  - [ ] "view" → handler_view()
  - [ ] "done" → handler_done()
  - [ ] "delete" → handler_delete()
  - [ ] "edit" → handler_edit()
  - [ ] "categories" → handler_categories()
  - [ ] "config" → handler_config()
  - [ ] "help" → handler_help()
  - [ ] "version" → handler_version()
- [ ] Error handling:
  - [ ] Catches ValidationError, raises SystemExit(1)
  - [ ] Catches NotFoundError, raises SystemExit(1)
  - [ ] Catches StorageError, raises SystemExit(1)
  - [ ] Prints error message before exit
- [ ] Can be run: `python -m todo add "Title"` works
- [ ] Can be run: `python -m todo list` works
- [ ] Can be run: `python -m todo help` works
- [ ] Exit codes correct for all paths

**Test Code** (should pass):
```python
import sys
from src.todo.__main__ import main

# Test version command
exit_code = main(["version"])
assert exit_code == 0

# Test help command
exit_code = main(["help"])
assert exit_code == 0
```

**Deliverable**: `src/todo/__main__.py` with main() and handlers

---

## Section 12: Command Handlers

### [1.12.1] P0 - Implement Command Handler: add

**Description**: Handle `todo add` command

**Location**: `src/todo/cli/commands/add.py` OR in `__main__.py` as `handler_add()`

**Acceptance Criteria**:
- [ ] Function `handler_add(args, service: TodoService, formatter: Formatter) -> int`
- [ ] Gets title from args.title
- [ ] Gets description from args.desc if provided
- [ ] Gets category from args.cat if provided (default: General)
- [ ] Gets priority from args.pri if provided (default: Medium)
- [ ] Gets due_date from args.due if provided
- [ ] Calls service.add_todo() with all parameters
- [ ] Catches ValidationError and prints error message
- [ ] Prints success message with todo ID
- [ ] Returns 0 on success, 1 on error
- [ ] Output: `✓ Todo added with ID: {id}`

**Example**:
```bash
$ python -m todo add "Buy milk" --pri High --due 2025-01-20
✓ Todo added with ID: 550e8400-...
```

**Deliverable**: Add handler function in `__main__.py` or `commands/add.py`

---

### [1.12.2] P0 - Implement Command Handler: list

**Description**: Handle `todo list` command

**Acceptance Criteria**:
- [ ] Function `handler_list(args, service: TodoService, formatter: Formatter) -> int`
- [ ] Gets status filter from args.status (default: "all")
- [ ] Gets category filter from args.cat if provided
- [ ] Gets sort from args.sort if provided (default: "due")
- [ ] Calls service.list_todos_filtered() with all filters
- [ ] Passes todos to formatter.format_todo_table()
- [ ] Prints formatted table
- [ ] Returns 0 on success
- [ ] If no todos, prints "(no todos)"

**Deliverable**: List handler in `__main__.py` or `commands/list.py`

---

### [1.12.3] P0 - Implement Command Handler: view

**Description**: Handle `todo view` command

**Acceptance Criteria**:
- [ ] Function `handler_view(args, service: TodoService, formatter: Formatter) -> int`
- [ ] Gets id from args.id
- [ ] Calls service.get_todo(id)
- [ ] Catches NotFoundError and prints error
- [ ] Passes todo to formatter.format_todo_detail()
- [ ] Prints detailed view
- [ ] Returns 0 on success, 1 on error

**Deliverable**: View handler in `__main__.py` or `commands/view.py`

---

### [1.12.4] P0 - Implement Command Handler: done

**Description**: Handle `todo done` command

**Acceptance Criteria**:
- [ ] Function `handler_done(args, service: TodoService, formatter: Formatter) -> int`
- [ ] Gets id from args.id
- [ ] Calls service.complete_todo(id)
- [ ] Catches NotFoundError and ValidationError
- [ ] Prints: `✓ Todo completed: {title}`
- [ ] Returns 0 on success, 1 on error

**Deliverable**: Done handler in `__main__.py` or `commands/done.py`

---

### [1.12.5] P0 - Implement Command Handler: delete

**Description**: Handle `todo delete` command

**Acceptance Criteria**:
- [ ] Function `handler_delete(args, service: TodoService, formatter: Formatter) -> int`
- [ ] Gets id from args.id
- [ ] Calls service.delete_todo(id)
- [ ] Catches NotFoundError
- [ ] Prints: `✓ Todo deleted: {title}`
- [ ] Returns 0 on success, 1 on error

**Deliverable**: Delete handler in `__main__.py` or `commands/delete.py`

---

### [1.12.6] P0 - Implement Command Handler: edit

**Description**: Handle `todo edit` command

**Acceptance Criteria**:
- [ ] Function `handler_edit(args, service: TodoService, formatter: Formatter) -> int`
- [ ] Gets id from args.id
- [ ] Collects all optional fields: title, desc, cat, pri, due
- [ ] Only includes provided fields in kwargs
- [ ] Raises error if no fields provided
- [ ] Calls service.update_todo(id, **kwargs)
- [ ] Prints confirmation: `✓ Todo updated: {title}`
- [ ] Returns 0 on success, 1 on error

**Deliverable**: Edit handler in `__main__.py` or `commands/edit.py`

---

### [1.12.7] P0 - Implement Command Handler: help

**Description**: Handle `todo help` command

**Acceptance Criteria**:
- [ ] Function `handler_help(args) -> int`
- [ ] If no command specified, print all commands with brief help
- [ ] If command specified, print detailed help for that command
- [ ] Include usage examples
- [ ] Returns 0

**Deliverable**: Help handler in `__main__.py` or `commands/help.py`

---

### [1.12.8] P0 - Implement Command Handler: version

**Description**: Handle `todo version` command

**Acceptance Criteria**:
- [ ] Function `handler_version(args) -> int`
- [ ] Prints: `TODO App version 0.1.0`
- [ ] Returns 0

**Deliverable**: Version handler in `__main__.py` or `commands/version.py`

---

## Section 13: Testing Infrastructure

### [1.13.1] P0 - Create pytest Configuration

**Description**: Set up pytest with fixtures and configuration

**File**: `tests/conftest.py`

**Acceptance Criteria**:
- [ ] File imports pytest, tempfile, Path
- [ ] Fixture `temp_storage_dir` provides temporary directory
- [ ] Fixture `temp_storage_dir` cleans up after test
- [ ] Fixture `storage_instance` provides JSONStorage with temp dir
- [ ] Fixture `todo_service` provides TodoService with temp storage
- [ ] Fixture `sample_todo` provides a valid Todo object
- [ ] Fixture `sample_category` provides a valid Category object
- [ ] All fixtures have proper scope (session/function/module)
- [ ] Fixtures can be imported and used in tests

**Test Code** (should pass):
```python
# In a test file
def test_with_storage(storage_instance):
    todos = storage_instance.load_todos()
    assert todos == []
```

**Deliverable**: `tests/conftest.py` with pytest fixtures

---

### [1.13.2] P0 - Create Unit Tests: Models

**Description**: Test all model classes

**File**: `tests/unit/test_models.py`

**Acceptance Criteria**:
- [ ] Tests for Todo dataclass:
  - [ ] Can create with just title
  - [ ] Fields have correct defaults
  - [ ] Can serialize to dict
  - [ ] Can deserialize from dict
  - [ ] Equality works
  - [ ] String representation works
- [ ] Tests for Category dataclass:
  - [ ] Can create with just name
  - [ ] Fields have correct defaults
  - [ ] Can serialize/deserialize
- [ ] Tests for Exception hierarchy:
  - [ ] All exceptions inherit from TodoAppException
  - [ ] Can be raised and caught
  - [ ] Error messages preserved
- [ ] At least 15 test functions
- [ ] All tests pass with `pytest tests/unit/test_models.py`
- [ ] Coverage > 90%

**Deliverable**: `tests/unit/test_models.py` with complete test coverage

---

### [1.13.3] P0 - Create Unit Tests: Validator

**Description**: Test all validator methods

**File**: `tests/unit/test_validator.py`

**Acceptance Criteria**:
- [ ] Tests for validate_title():
  - [ ] Accepts valid titles
  - [ ] Rejects empty strings
  - [ ] Rejects strings > 500 chars
  - [ ] Strips whitespace
- [ ] Tests for validate_priority():
  - [ ] Accepts High, Medium, Low
  - [ ] Rejects invalid values
  - [ ] Case-sensitive
- [ ] Tests for validate_due_date():
  - [ ] Accepts future dates
  - [ ] Rejects past dates
  - [ ] Rejects invalid formats
- [ ] Tests for validate_description():
  - [ ] Accepts descriptions <= 2000 chars
  - [ ] Rejects > 2000 chars
- [ ] At least 20 test functions
- [ ] All tests pass
- [ ] Coverage > 95%

**Deliverable**: `tests/unit/test_validator.py`

---

### [1.13.4] P0 - Create Unit Tests: Storage

**Description**: Test storage implementations

**File**: `tests/unit/test_json_storage.py`

**Acceptance Criteria**:
- [ ] Tests for JSONStorage:
  - [ ] initialize() creates directory
  - [ ] load_todos() returns empty list initially
  - [ ] save_todos() saves and loads correctly
  - [ ] load_categories() returns empty list initially
  - [ ] save_categories() works
  - [ ] Handles missing files gracefully
  - [ ] Handles corrupted JSON with StorageError
  - [ ] Atomic writes work
- [ ] Tests for StorageFactory:
  - [ ] create("json") returns JSONStorage
  - [ ] create("unknown") raises ConfigurationError
- [ ] At least 15 test functions
- [ ] All tests pass
- [ ] Coverage > 90%

**Deliverable**: `tests/unit/test_json_storage.py`

---

### [1.13.5] P0 - Create Unit Tests: TodoService

**Description**: Test TodoService class

**File**: `tests/unit/test_todo_service.py`

**Acceptance Criteria**:
- [ ] Tests for add_todo():
  - [ ] Creates todo with all fields
  - [ ] Validates inputs
  - [ ] Sets timestamps correctly
  - [ ] Persists to storage
- [ ] Tests for list_todos():
  - [ ] Returns empty list initially
  - [ ] Returns all added todos
- [ ] Tests for get_todo():
  - [ ] Finds existing todo
  - [ ] Raises NotFoundError for missing
- [ ] Tests for delete_todo():
  - [ ] Removes todo
  - [ ] Raises NotFoundError for missing
- [ ] Tests for update_todo():
  - [ ] Updates fields
  - [ ] Preserves created_at
  - [ ] Updates updated_at
- [ ] Tests for complete_todo():
  - [ ] Sets status to completed
  - [ ] Sets completed_at timestamp
  - [ ] Raises error if already complete
- [ ] At least 30 test functions
- [ ] All tests pass
- [ ] Coverage > 95%

**Deliverable**: `tests/unit/test_todo_service.py`

---

## Section 14: Integration Tests

### [1.14.1] P1 - Create Integration Tests: Full Workflow

**Description**: Test complete workflows end-to-end

**File**: `tests/integration/test_end_to_end.py`

**Acceptance Criteria**:
- [ ] Test workflow: Add → List → Complete → Delete
  - [ ] Add todo
  - [ ] List shows added todo
  - [ ] Complete todo
  - [ ] List shows as completed
  - [ ] Delete todo
  - [ ] List no longer shows deleted
- [ ] Test filtering and sorting
  - [ ] Add multiple todos with different status/priority
  - [ ] Filter by status works
  - [ ] Sort by priority works
  - [ ] Filter and sort together work
- [ ] Test error cases
  - [ ] Invalid inputs caught and reported
  - [ ] Missing resources handled gracefully
- [ ] At least 5 test functions
- [ ] All tests pass
- [ ] Coverage of integration paths > 80%

**Deliverable**: `tests/integration/test_end_to_end.py`

---

## Section 15: Documentation

### [1.15.1] P1 - Create API Documentation

**Description**: Document all public classes and methods

**File**: `docs/API.md`

**Acceptance Criteria**:
- [ ] Documents TodoService class and all methods
- [ ] Documents CategoryService class and methods
- [ ] Documents Validator class and methods
- [ ] Documents FilterManager class and methods
- [ ] Includes function signatures
- [ ] Includes parameter descriptions
- [ ] Includes return type descriptions
- [ ] Includes exception information
- [ ] Includes usage examples for each major class
- [ ] Links to spec.md for detailed specifications

**Deliverable**: `docs/API.md`

---

### [1.15.2] P1 - Create Architecture Documentation

**Description**: Explain system design and component interactions

**File**: `docs/ARCHITECTURE.md`

**Acceptance Criteria**:
- [ ] Explains layered architecture
- [ ] Describes each component (CLI, Business Logic, Storage)
- [ ] Explains data flow through system
- [ ] Includes architecture diagram (ASCII or text description)
- [ ] Explains design decisions
- [ ] Lists dependencies between modules
- [ ] Explains how to extend (add new command, storage backend)

**Deliverable**: `docs/ARCHITECTURE.md`

---

## Section 16: Verification & Quality

### [1.16.1] P0 - Run All Tests and Verify Coverage

**Description**: Ensure tests pass and coverage meets targets

**Acceptance Criteria**:
- [ ] Run: `pytest tests/unit/ -v`
  - [ ] All unit tests pass
  - [ ] No test failures
- [ ] Run: `pytest tests/integration/ -v`
  - [ ] All integration tests pass
- [ ] Run: `pytest tests/ --cov=src/todo --cov-report=term-missing`
  - [ ] Overall coverage >= 70%
  - [ ] Coverage report generated
  - [ ] No critical gaps identified
- [ ] Run: `python -m pytest tests/ -v --tb=short`
  - [ ] All tests pass
  - [ ] Output readable and clear

**Deliverable**: All tests passing, coverage report generated

---

### [1.16.2] P0 - Performance Baseline Testing

**Description**: Verify operations meet performance targets

**Acceptance Criteria**:
- [ ] Test add_todo() performance
  - [ ] < 100ms per operation
- [ ] Test list_todos() performance
  - [ ] < 100ms for 100 items
- [ ] Test storage operations
  - [ ] save_todos() < 100ms
  - [ ] load_todos() < 100ms
- [ ] Create performance baseline log
- [ ] Document any performance concerns
- [ ] Identify optimization opportunities if needed

**Deliverable**: Performance baseline measured and documented

---

### [1.16.3] P0 - Manual Testing Checklist

**Description**: Verify core functionality works manually

**Acceptance Criteria**:
- [ ] Can run: `python -m todo version`
  - [ ] Output: TODO App version 0.1.0
- [ ] Can run: `python -m todo help`
  - [ ] Shows help text
- [ ] Can run: `python -m todo add "Test todo"`
  - [ ] Success message with ID
  - [ ] Data file created at ~/.todo-app/todos.json
- [ ] Can run: `python -m todo list`
  - [ ] Shows added todo in table
- [ ] Can run: `python -m todo view {id}`
  - [ ] Shows detailed todo information
- [ ] Can run: `python -m todo done {id}`
  - [ ] Todo marked completed
- [ ] Can run: `python -m todo delete {id}`
  - [ ] Todo removed from list
- [ ] All commands work as expected
- [ ] Error handling works (try invalid inputs)

**Deliverable**: Manual test checklist completed and passed

---

## Phase 1 Summary

### Total Tasks: 47

**By Category**:
- Project Structure: 4 tasks
- Data Models: 4 tasks
- Configuration: 2 tasks
- Storage - Abstract: 1 task
- Storage - JSON: 2 tasks
- Business Logic: 4 tasks
- CLI - Parser: 1 task
- CLI - Formatter: 1 task
- Main Entry Point: 1 task
- Command Handlers: 8 tasks
- Testing Infrastructure: 5 tasks
- Integration Tests: 1 task
- Documentation: 2 tasks
- Verification: 3 tasks

### Success Criteria - Phase 1 Complete When:

✅ **All 47 tasks completed**:
- [ ] All files created per specification
- [ ] All classes implemented with all methods
- [ ] All acceptance criteria for each task checked off
- [ ] All unit tests passing (> 70% coverage)
- [ ] All integration tests passing
- [ ] Manual testing checklist completed
- [ ] Performance baseline established
- [ ] Documentation complete

✅ **Code Quality**:
- [ ] No linting errors (if using linter)
- [ ] Type hints present
- [ ] Docstrings present on public methods
- [ ] Error handling implemented
- [ ] No unhandled exceptions

✅ **Functionality**:
- [ ] Add, list, view, complete, delete todos work
- [ ] Both JSON storage and factory pattern work
- [ ] CLI argument parsing works
- [ ] Help system functional
- [ ] All error messages clear and helpful
- [ ] Exit codes correct for all paths

---

## Implementation Notes

### Command Handler Structure Options

**Option A - Single File**: All handlers in `src/todo/__main__.py`
- Pros: Simple, easy to understand, no imports needed
- Cons: File gets large

**Option B - Separate Files**: Each handler in `src/todo/cli/commands/{handler}.py`
- Pros: Modular, scalable, organized
- Cons: More files, import boilerplate

**Recommendation for Phase 1**: Use Option A (handlers in `__main__.py`) for simplicity. Refactor to Option B in Phase 2 if needed.

---

### Testing Strategy

**Unit Tests** (70%+ coverage):
- Test each class/function independently
- Use fixtures for common objects
- Mock storage for TodoService tests
- Test error cases explicitly

**Integration Tests** (80%+ of workflows):
- Test complete workflows
- Use real (temporary) storage
- Test command handlers work with services
- Test data persistence

**Manual Testing**:
- Test CLI commands
- Test error handling
- Test file creation
- Verify output formatting

---

### File Organization Summary

```
src/todo/
├── __init__.py                    # Package init
├── __main__.py                    # Entry point + handlers
├── models/
│   ├── __init__.py
│   ├── todo.py                    # Todo dataclass
│   ├── category.py                # Category dataclass
│   └── exceptions.py              # Exception classes
├── config/
│   ├── __init__.py
│   └── app_config.py              # Configuration management
├── storage/
│   ├── __init__.py
│   ├── base.py                    # StorageBackend ABC
│   ├── json_storage.py            # JSONStorage impl
│   └── factory.py                 # StorageFactory
├── core/
│   ├── __init__.py
│   ├── todo_service.py            # TodoService CRUD
│   ├── validator.py               # Input validation
│   └── filter_manager.py          # Filtering & sorting
├── cli/
│   ├── __init__.py
│   ├── command_parser.py          # Argument parsing
│   ├── formatter.py               # Output formatting
│   └── commands/
│       └── __init__.py
└── utils/
    └── __init__.py                # Empty for now
```

---

## Next Steps After Phase 1

- Phase 2: Advanced features (advanced filtering, categories, sorting)
- Phase 3: SQLite backend, configuration wizard
- Phase 4: Interactive mode (REPL menu system)
- Phase 5: Polish, optimization, documentation
