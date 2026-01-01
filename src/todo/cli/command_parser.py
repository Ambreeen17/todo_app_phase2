"""
TODO App - Command-Line Argument Parser

Creates the argument parser for command-line interface.

Supports 10 commands:
1. add - Create a new todo
2. list - Display todos with filtering/sorting
3. view - Show detailed todo information
4. done - Mark todo as completed
5. delete - Remove todo
6. edit - Update todo fields
7. categories - Manage categories
8. config - View/change configuration
9. help - Display help
10. version - Show version

Design:
- Uses argparse (stdlib) for argument parsing
- Subparsers for each command
- Optional flags for each command
- Returns parsed arguments as Namespace object
"""

import argparse
from typing import Optional, List


def create_parser() -> argparse.ArgumentParser:
    """
    Create and configure the argument parser.

    Returns:
        ArgumentParser: Configured parser for CLI arguments

    Example:
        parser = create_parser()
        args = parser.parse_args(["add", "Buy milk", "--pri", "High"])
    """
    # Main parser
    parser = argparse.ArgumentParser(
        prog="todo",
        description="Personal task management CLI",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  todo add "Buy milk" --pri High --due 2025-01-15
  todo list --status pending --sort priority
  todo done <id>
  todo help add

For more help: todo help
        """,
    )

    # Subparsers for commands
    subparsers = parser.add_subparsers(
        dest="command",
        help="Command to execute",
    )

    # ========== ADD COMMAND ==========
    add_parser = subparsers.add_parser(
        "add",
        help="Add a new todo",
        description="Create a new todo task",
    )
    add_parser.add_argument("title", help="Todo title (required)")
    add_parser.add_argument(
        "--desc",
        dest="desc",
        default="",
        help="Task description (optional)",
    )
    add_parser.add_argument(
        "--cat",
        dest="cat",
        default="General",
        help="Category name (optional, default: General)",
    )
    add_parser.add_argument(
        "--pri",
        dest="pri",
        default="Medium",
        choices=["High", "Medium", "Low"],
        help="Priority level (optional, default: Medium)",
    )
    add_parser.add_argument(
        "--due",
        dest="due",
        default=None,
        help="Due date in YYYY-MM-DD format (optional)",
    )

    # ========== LIST COMMAND ==========
    list_parser = subparsers.add_parser(
        "list",
        help="List todos",
        description="Display todos with optional filtering and sorting",
    )
    list_parser.add_argument(
        "--status",
        dest="status",
        default="all",
        choices=["all", "pending", "completed"],
        help="Filter by status (optional, default: all)",
    )
    list_parser.add_argument(
        "--cat",
        dest="cat",
        default=None,
        help="Filter by category (optional)",
    )
    list_parser.add_argument(
        "--sort",
        dest="sort",
        default="due",
        choices=["due", "priority", "created", "category"],
        help="Sort by field (optional, default: due)",
    )

    # ========== VIEW COMMAND ==========
    view_parser = subparsers.add_parser(
        "view",
        help="View todo details",
        description="Show detailed information for a specific todo",
    )
    view_parser.add_argument("id", help="Todo ID (UUID)")

    # ========== DONE COMMAND ==========
    done_parser = subparsers.add_parser(
        "done",
        help="Mark todo as completed",
        description="Mark a todo as completed",
    )
    done_parser.add_argument("id", help="Todo ID (UUID)")

    # ========== DELETE COMMAND ==========
    delete_parser = subparsers.add_parser(
        "delete",
        help="Delete a todo",
        description="Remove a todo permanently",
    )
    delete_parser.add_argument("id", help="Todo ID (UUID)")

    # ========== EDIT COMMAND ==========
    edit_parser = subparsers.add_parser(
        "edit",
        help="Edit a todo",
        description="Update todo fields",
    )
    edit_parser.add_argument("id", help="Todo ID (UUID)")
    edit_parser.add_argument(
        "--title",
        dest="title",
        default=None,
        help="New title (optional)",
    )
    edit_parser.add_argument(
        "--desc",
        dest="desc",
        default=None,
        help="New description (optional)",
    )
    edit_parser.add_argument(
        "--cat",
        dest="cat",
        default=None,
        help="New category (optional)",
    )
    edit_parser.add_argument(
        "--pri",
        dest="pri",
        default=None,
        choices=["High", "Medium", "Low", None],
        help="New priority (optional)",
    )
    edit_parser.add_argument(
        "--due",
        dest="due",
        default=None,
        help="New due date (optional, use 'none' to clear)",
    )

    # ========== CATEGORIES COMMAND ==========
    cat_parser = subparsers.add_parser(
        "categories",
        help="Manage categories",
        description="List, add, or remove categories",
    )
    cat_subparsers = cat_parser.add_subparsers(
        dest="cat_command",
        help="Category subcommand",
    )

    # categories list
    cat_subparsers.add_parser("list", help="List all categories")

    # categories add
    cat_add = cat_subparsers.add_parser("add", help="Add a new category")
    cat_add.add_argument("name", help="Category name")
    cat_add.add_argument(
        "--color",
        dest="color",
        default=None,
        help="Color code (optional)",
    )
    cat_add.add_argument(
        "--desc",
        dest="desc",
        default="",
        help="Category description (optional)",
    )

    # categories remove
    cat_remove = cat_subparsers.add_parser("remove", help="Remove a category")
    cat_remove.add_argument("name", help="Category name to remove")

    # ========== CONFIG COMMAND ==========
    config_parser = subparsers.add_parser(
        "config",
        help="Manage configuration",
        description="View or change application configuration",
    )
    config_subparsers = config_parser.add_subparsers(
        dest="config_command",
        help="Config subcommand",
    )

    # config show
    config_subparsers.add_parser("show", help="Show current configuration")

    # config set-storage
    config_storage = config_subparsers.add_parser(
        "set-storage",
        help="Change storage backend",
    )
    config_storage.add_argument(
        "backend",
        choices=["json", "sqlite"],
        help="Storage backend",
    )

    # ========== HELP COMMAND ==========
    help_parser = subparsers.add_parser(
        "help",
        help="Show help",
        description="Display help for commands",
    )
    help_parser.add_argument(
        "topic",
        nargs="?",
        default=None,
        help="Command to get help for (optional)",
    )

    # ========== VERSION COMMAND ==========
    version_parser = subparsers.add_parser(
        "version",
        help="Show version",
        description="Display application version",
    )

    return parser


def parse_args(args: Optional[List[str]] = None) -> argparse.Namespace:
    """
    Parse command-line arguments.

    Args:
        args: List of arguments to parse (defaults to sys.argv[1:])

    Returns:
        Namespace: Parsed arguments

    Raises:
        SystemExit: If arguments are invalid
    """
    parser = create_parser()
    return parser.parse_args(args)


# Example usage:
"""
Example:
    from src.todo.cli.command_parser import parse_args

    # Parse from sys.argv
    args = parse_args()

    # Or pass explicit arguments for testing
    args = parse_args(["add", "Buy milk", "--pri", "High"])
    assert args.command == "add"
    assert args.title == "Buy milk"
    assert args.pri == "High"
"""
