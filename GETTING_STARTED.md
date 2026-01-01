# TODO App - Getting Started Guide

Welcome to the TODO App! This guide will help you get up and running.

---

## Installation

### 1. Install Dependencies

```bash
# Navigate to the project directory
cd C:\TODO-APP

# Install the package in development mode with test dependencies
pip install -e ".[dev]"
```

This installs:
- `todo-app` package in editable mode
- `pytest` for testing
- `pytest-cov` for code coverage

### 2. Verify Installation

```bash
# Check version
python -m todo version

# Show help
python -m todo help
```

Expected output:
```
TODO App version 0.1.0
```

---

## Basic Usage

### Add a Todo

```bash
# Simple
python -m todo add "Buy milk"

# With priority and due date
python -m todo add "Finish report" --pri High --due 2025-01-20

# With all options
python -m todo add "Learn Python" \
  --desc "Complete Python tutorial" \
  --cat "Personal" \
  --pri High \
  --due 2025-02-15
```

Output:
```
✓ Todo added with ID: 550e8400-e29b-41d4-a716-446655440000
```

### List Todos

```bash
# Show all todos
python -m todo list

# Filter by status
python -m todo list --status pending
python -m todo list --status completed

# Filter by category
python -m todo list --cat Work

# Sort by priority
python -m todo list --sort priority

# Combine filters
python -m todo list --status pending --sort priority
```

Output:
```
ID                                 Status     Title            Category    Priority   Due Date
─────────────────────────────────  ────────   ────────────────  ──────────  ────────   ──────────
550e8400-e29b-41d4-a716-446655440  pending    Buy milk         Shopping    High       2025-01-20
```

### View Todo Details

```bash
# Replace <id> with actual todo ID
python -m todo view 550e8400-e29b-41d4-a716-446655440000
```

Output:
```
ID:           550e8400-e29b-41d4-a716-446655440000
Title:        Buy milk
Description:
Category:     Shopping
Priority:     High
Status:       pending
Due Date:     2025-01-20 (5 days remaining)
Created At:   2025-01-10T09:30:00Z
Updated At:   2025-01-10T09:30:00Z
```

### Mark Todo as Done

```bash
python -m todo done 550e8400-e29b-41d4-a716-446655440000
```

Output:
```
✓ Todo completed: Buy milk
```

### Edit a Todo

```bash
# Change title
python -m todo edit 550e8400-e29b-41d4-a716-446655440000 --title "Get milk from store"

# Change priority
python -m todo edit 550e8400-e29b-41d4-a716-446655440000 --pri Medium

# Multiple changes
python -m todo edit 550e8400-e29b-41d4-a716-446655440000 \
  --title "Updated" \
  --cat Work \
  --pri High
```

### Delete a Todo

```bash
python -m todo delete 550e8400-e29b-41d4-a716-446655440000
```

Output:
```
✓ Todo deleted: Buy milk
```

---

## Data Storage

### Where Is Data Stored?

Todos are stored in your home directory:

```
~/.todo-app/
├── config.json          (App configuration)
├── todos.json           (Your todos)
└── categories.json      (Categories)
```

### Example todos.json

```json
[
  {
    "id": "550e8400-e29b-41d4-a716-446655440000",
    "title": "Buy milk",
    "description": "",
    "category": "Shopping",
    "priority": "High",
    "status": "pending",
    "due_date": "2025-01-20",
    "created_at": "2025-01-10T09:30:00Z",
    "completed_at": null,
    "updated_at": "2025-01-10T09:30:00Z"
  }
]
```

---

## Running Tests

### Run All Tests

```bash
pytest tests/ -v
```

### Run Specific Test File

```bash
pytest tests/unit/test_models.py -v
pytest tests/unit/test_validator.py -v
pytest tests/unit/test_json_storage.py -v
pytest tests/unit/test_todo_service.py -v
```

### Run with Coverage Report

```bash
pytest tests/ --cov=src/todo --cov-report=html
```

Then open `htmlcov/index.html` in your browser to view coverage.

### Run Specific Test

```bash
pytest tests/unit/test_models.py::TestTodoModel::test_create_minimal_todo -v
```

---

## Common Tasks

### Delete All Todos

Unfortunately, there's no bulk delete yet. You can:

1. **Delete one by one**:
   ```bash
   python -m todo delete <id>
   ```

2. **Edit the JSON file directly**:
   ```bash
   # Edit ~/.todo-app/todos.json and replace with:
   []
   ```

### View All Pending Todos

```bash
python -m todo list --status pending
```

### View All Completed Todos

```bash
python -m todo list --status completed
```

### View Todos by Category

```bash
python -m todo list --cat Work
python -m todo list --cat Personal
```

### Sort by Different Fields

```bash
# By priority (High > Medium > Low)
python -m todo list --sort priority

# By creation date (newest first)
python -m todo list --sort created

# By category (alphabetical)
python -m todo list --sort category

# By due date (nearest first)
python -m todo list --sort due
```

---

## Tips and Tricks

### Use a Short Alias

```bash
# Add to your .bashrc or .zshrc
alias todo="python -m todo"

# Now use:
todo add "Buy milk"
todo list
todo done <id>
```

### View Current Configuration

```bash
# Coming in Phase 3
python -m todo config show
```

### Get Help

```bash
# General help
python -m todo help

# Help for specific command
python -m todo help add
python -m todo help list
```

---

## Troubleshooting

### "command not found: python"

Try:
```bash
python3 -m todo list
# or
py -m todo list  # On Windows
```

### "ModuleNotFoundError: No module named 'src'"

Make sure you installed the package:
```bash
pip install -e ".[dev]"
```

### Permission Denied for ~/.todo-app

The app tries to create `~/.todo-app/` automatically. If you get a permission error:

1. Check that your home directory is writable
2. Try creating the directory manually:
   ```bash
   mkdir -p ~/.todo-app
   ```

### Test Failures

Try running a single test to debug:
```bash
pytest tests/unit/test_models.py::TestTodoModel::test_create_minimal_todo -v -s
```

The `-s` flag shows print statements which can help debug.

---

## Project Structure

```
C:\TODO-APP\
├── src/todo/                 # Main application code
│   ├── models/               # Data models (Todo, Category)
│   ├── core/                 # Business logic (Service, Validator, Filter)
│   ├── storage/              # Storage backends (JSON)
│   ├── cli/                  # Command-line interface
│   ├── config/               # Configuration management
│   └── utils/                # Utility functions
│
├── tests/                    # Test suite
│   ├── unit/                 # Unit tests (fast, isolated)
│   ├── integration/          # Integration tests (full workflows)
│   └── conftest.py           # pytest configuration
│
├── docs/                     # Documentation
├── SPEC.md                   # Full specification
├── IMPLEMENTATION_TASKS.md   # Task breakdown
├── PHASE1_IMPLEMENTATION.md  # This phase summary
└── pyproject.toml            # Project configuration
```

---

## Next Steps

### Learn More

1. Read `SPEC.md` for complete specification
2. Read `IMPLEMENTATION_TASKS.md` for detailed task breakdown
3. Look at test files in `tests/unit/` to understand expected behavior

### Contribute

1. Write a test for your change
2. Make the change
3. Run tests to verify
4. Create a git commit

### Report Issues

If you find bugs or have suggestions:
1. Check if it's already reported
2. Create a detailed bug report with:
   - Steps to reproduce
   - Expected behavior
   - Actual behavior
   - Your environment (OS, Python version)

---

## Coming Soon - Phase 2+

- **Phase 2**: Advanced filtering, category management, sorting
- **Phase 3**: SQLite backend, configuration wizard, help system
- **Phase 4**: Interactive REPL menu system
- **Phase 5**: Performance optimization, polish, release

---

## Support

For questions or issues:
1. Check this guide (GETTING_STARTED.md)
2. Check the spec (SPEC.md)
3. Look at test examples in `tests/`
4. Review docstrings in source code

---

**Happy task management!** 📝

Questions? See `SPEC.md` for detailed documentation.
