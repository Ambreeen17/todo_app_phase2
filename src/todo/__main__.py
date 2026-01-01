"""
TODO App - Main Entry Point

Main program loop and command handlers.

This file handles:
1. Argument parsing
2. Configuration loading
3. Storage backend initialization
4. Service instantiation
5. Command dispatch to handlers
6. Error handling and exit codes

Usage:
    python -m todo add "Title" --pri High
    python -m todo list --status pending
    python -m todo help
"""

import sys
from typing import Optional

# Add src to path if running as script from src/todo/
if __name__ == "__main__":
    import os
    script_dir = os.path.dirname(os.path.abspath(__file__))
    src_dir = os.path.join(script_dir, '..', '..')
    src_dir = os.path.abspath(src_dir)
    if src_dir not in sys.path:
        sys.path.insert(0, src_dir)

from src.todo.config import AppConfig
from src.todo.storage import StorageFactory
from src.todo.core import TodoService
from src.todo.cli.command_parser import parse_args
from src.todo.cli.formatter import Formatter
from src.todo.models import (
    ValidationError,
    NotFoundError,
    StorageError,
    ConfigurationError,
)


def handler_add(args, service: TodoService, formatter: Formatter) -> int:
    """Handle 'todo add' command."""
    try:
        todo = service.add_todo(
            title=args.title,
            description=args.desc,
            category=args.cat,
            priority=args.pri,
            due_date=args.due,
        )
        print(formatter.format_success(f"Todo added with ID: {todo.id}"))
        return 0
    except ValidationError as e:
        print(formatter.format_error(str(e)))
        return 1


def handler_list(args, service: TodoService, formatter: Formatter) -> int:
    """Handle 'todo list' command."""
    try:
        todos = service.list_todos_filtered(
            status=args.status,
            category=args.cat,
            sort_by=args.sort,
        )
        print(formatter.format_todo_table(todos))
        return 0
    except ValidationError as e:
        print(formatter.format_error(str(e)))
        return 1


def handler_view(args, service: TodoService, formatter: Formatter) -> int:
    """Handle 'todo view' command."""
    try:
        todo = service.get_todo(args.id)
        print(formatter.format_todo_detail(todo))
        return 0
    except NotFoundError as e:
        print(formatter.format_error(str(e)))
        return 1


def handler_done(args, service: TodoService, formatter: Formatter) -> int:
    """Handle 'todo done' command."""
    try:
        todo = service.complete_todo(args.id)
        print(formatter.format_success(f"Todo completed: {todo.title}"))
        return 0
    except (NotFoundError, ValidationError) as e:
        print(formatter.format_error(str(e)))
        return 1


def handler_delete(args, service: TodoService, formatter: Formatter) -> int:
    """Handle 'todo delete' command."""
    try:
        # Get title before deleting (for confirmation message)
        todo = service.get_todo(args.id)
        title = todo.title
        service.delete_todo(args.id)
        print(formatter.format_success(f"Todo deleted: {title}"))
        return 0
    except NotFoundError as e:
        print(formatter.format_error(str(e)))
        return 1


def handler_edit(args, service: TodoService, formatter: Formatter) -> int:
    """Handle 'todo edit' command."""
    try:
        # Collect only provided fields
        kwargs = {}
        if args.title:
            kwargs["title"] = args.title
        if args.desc:
            kwargs["description"] = args.desc
        if args.cat:
            kwargs["category"] = args.cat
        if args.pri:
            kwargs["priority"] = args.pri
        if args.due:
            # Handle 'none' to clear due date
            if args.due.lower() == "none":
                kwargs["due_date"] = None
            else:
                kwargs["due_date"] = args.due

        if not kwargs:
            print(formatter.format_error("At least one field to update required"))
            return 2

        todo = service.update_todo(args.id, **kwargs)
        print(formatter.format_success(f"Todo updated: {todo.title}"))
        return 0
    except (NotFoundError, ValidationError) as e:
        print(formatter.format_error(str(e)))
        return 1


def handler_categories(args, service: TodoService, formatter: Formatter) -> int:
    """Handle 'todo categories' command."""
    # Note: CategoryService will be implemented in Phase 2
    # For now, just show placeholder
    print("Categories management - Coming in Phase 2")
    return 0


def handler_config(args, config: AppConfig, formatter: Formatter) -> int:
    """Handle 'todo config' command."""
    if args.config_command == "show":
        print(formatter.format_config(config.config_data))
        return 0
    elif args.config_command == "set-storage":
        # Note: Storage migration will be implemented in Phase 3
        print(f"Setting storage backend to '{args.backend}'... (coming in Phase 3)")
        return 0
    else:
        print(formatter.format_error("Unknown config subcommand"))
        return 2


def handler_help(args) -> int:
    """Handle 'todo help' command."""
    if hasattr(args, 'topic') and args.topic:
        print(f"Help for '{args.topic}' - Coming soon")
    else:
        print("""
TODO App - Personal Task Management

Commands:
  add           Add a new todo
  list          List todos with filtering
  view <id>     View todo details
  done <id>     Mark todo as completed
  delete <id>   Delete a todo
  edit <id>     Edit a todo
  categories    Manage categories
  config        Manage configuration
  help          Show this help
  version       Show version

Examples:
  todo add "Buy milk" --pri High --due 2025-01-15
  todo list --status pending --sort priority
  todo done <id>
  todo help add

Run 'todo help <command>' for more details.
        """)
    return 0


def handler_version(args) -> int:
    """Handle 'todo version' command."""
    print("TODO App version 0.1.0")
    return 0


def main(args=None) -> int:
    """
    Main program entry point.

    Args:
        args: Command-line arguments (for testing). Defaults to sys.argv[1:].

    Returns:
        int: Exit code (0=success, 1=error, 2=syntax error)
    """
    try:
        # Parse arguments
        parsed_args = parse_args(args)

        # Create formatter
        formatter = Formatter()

        # If no command specified, show help
        if not parsed_args.command:
            handler_help(parsed_args)
            return 0

        # Handle version early (doesn't need config/storage)
        if parsed_args.command == "version":
            return handler_version(parsed_args)

        # Handle help early (doesn't need config/storage)
        if parsed_args.command == "help":
            return handler_help(parsed_args)

        # Load configuration (creates on first run)
        config = AppConfig()

        # Create storage backend
        storage = StorageFactory.create(config.get_storage_backend())
        storage.initialize()

        # Create service
        service = TodoService(storage)

        # Handle config separately (needs config object)
        if parsed_args.command == "config":
            return handler_config(parsed_args, config, formatter)

        # Dispatch to command handlers
        if parsed_args.command == "add":
            return handler_add(parsed_args, service, formatter)
        elif parsed_args.command == "list":
            return handler_list(parsed_args, service, formatter)
        elif parsed_args.command == "view":
            return handler_view(parsed_args, service, formatter)
        elif parsed_args.command == "done":
            return handler_done(parsed_args, service, formatter)
        elif parsed_args.command == "delete":
            return handler_delete(parsed_args, service, formatter)
        elif parsed_args.command == "edit":
            return handler_edit(parsed_args, service, formatter)
        elif parsed_args.command == "categories":
            return handler_categories(parsed_args, service, formatter)
        else:
            print(formatter.format_error(f"Unknown command: {parsed_args.command}"))
            return 2

    except ConfigurationError as e:
        print(f"Configuration error: {e}")
        return 1
    except StorageError as e:
        print(f"Storage error: {e}")
        return 1
    except Exception as e:
        print(f"Unexpected error: {e}")
        return 1


if __name__ == "__main__":
    # Run main and exit with returned code
    sys.exit(main())


# Example usage:
"""
Examples of running the program:

Command line:
    python -m todo add "Buy milk"
    python -m todo list
    python -m todo view <id>
    python -m todo done <id>
    python -m todo delete <id>
    python -m todo help

Testing:
    from src.todo.__main__ import main

    exit_code = main(["add", "Buy milk", "--pri", "High"])
    assert exit_code == 0

    exit_code = main(["version"])
    assert exit_code == 0

    exit_code = main(["help"])
    assert exit_code == 0
"""
