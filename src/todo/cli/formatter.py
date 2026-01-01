"""
TODO App - Output Formatting

Formatter class for consistent CLI output.

Handles:
- Todo table formatting
- Detailed todo display
- Success/error messages
- Category listing
- ANSI color codes for terminal

Design:
- Static methods (no instance state)
- Returns strings (caller decides what to do with output)
- Uses ANSI color codes (no external color library)
- Responsive to content length
"""

from typing import List
from datetime import date

from src.todo.models import Todo, Category


class Formatter:
    """
    Static utility class for formatting output.

    All methods are static and return strings.
    """

    # ANSI color codes
    COLOR_RESET = "\033[0m"
    COLOR_GREEN = "\033[32m"
    COLOR_YELLOW = "\033[33m"
    COLOR_BLUE = "\033[34m"
    COLOR_RED = "\033[31m"
    COLOR_BOLD = "\033[1m"

    @staticmethod
    def format_todo_table(todos: List[Todo]) -> str:
        """
        Format todos as a table.

        Columns: ID | Status | Title | Category | Priority | Due Date

        Args:
            todos: List of Todo objects to format

        Returns:
            str: Formatted table (can be printed directly)
        """
        if not todos:
            return "(no todos)"

        # Column widths
        id_width = 35
        status_width = 10
        title_width = 30
        cat_width = 12
        pri_width = 10
        due_width = 12

        # Header
        header = (
            f"{'ID':<{id_width}} "
            f"{'Status':<{status_width}} "
            f"{'Title':<{title_width}} "
            f"{'Category':<{cat_width}} "
            f"{'Priority':<{pri_width}} "
            f"{'Due Date':<{due_width}}"
        )

        # Separator
        separator = "-" * (
            id_width + status_width + title_width + cat_width + pri_width + due_width + 4
        )

        # Rows
        rows = []
        for todo in todos:
            # Truncate title if too long
            title = todo.title
            if len(title) > title_width - 1:
                title = title[: title_width - 4] + "..."

            # Format due date or leave blank
            due = todo.due_date if todo.due_date else ""

            # Color based on status
            if todo.status == "completed":
                status_colored = f"{Formatter.COLOR_GREEN}{todo.status}{Formatter.COLOR_RESET}"
            elif todo.due_date and date.fromisoformat(todo.due_date) < date.today():
                status_colored = f"{Formatter.COLOR_YELLOW}overdue{Formatter.COLOR_RESET}"
            else:
                status_colored = todo.status

            row = (
                f"{todo.id:<{id_width}} "
                f"{status_colored:<{len(status_colored)}}"
                f"{' ' * (status_width - len(todo.status))} "
                f"{title:<{title_width}} "
                f"{todo.category:<{cat_width}} "
                f"{todo.priority:<{pri_width}} "
                f"{due:<{due_width}}"
            )
            rows.append(row)

        # Combine header, separator, and rows
        return f"{header}\n{separator}\n" + "\n".join(rows)

    @staticmethod
    def format_todo_detail(todo: Todo) -> str:
        """
        Format todo as detailed view.

        Shows all fields in key-value format with relative dates.

        Args:
            todo: Todo object to format

        Returns:
            str: Formatted detail view
        """
        # Calculate relative due date
        due_info = ""
        if todo.due_date:
            due_date_obj = date.fromisoformat(todo.due_date)
            today = date.today()
            delta = (due_date_obj - today).days

            if delta < 0:
                due_info = f"{todo.due_date} ({abs(delta)} days overdue)"
            elif delta == 0:
                due_info = f"{todo.due_date} (today)"
            elif delta == 1:
                due_info = f"{todo.due_date} (tomorrow)"
            else:
                due_info = f"{todo.due_date} ({delta} days remaining)"
        else:
            due_info = "(no due date)"

        lines = [
            f"ID:           {todo.id}",
            f"Title:        {todo.title}",
            f"Description:  {todo.description}",
            f"Category:     {todo.category}",
            f"Priority:     {todo.priority}",
            f"Status:       {todo.status}",
            f"Due Date:     {due_info}",
            f"Created At:   {todo.created_at}",
            f"Updated At:   {todo.updated_at}",
        ]

        if todo.completed_at:
            lines.append(f"Completed At: {todo.completed_at}")

        return "\n".join(lines)

    @staticmethod
    def format_success(message: str) -> str:
        """
        Format a success message.

        Args:
            message: Message text

        Returns:
            str: Formatted success message with checkmark
        """
        return f"{Formatter.COLOR_GREEN}[OK]{Formatter.COLOR_RESET} {message}"

    @staticmethod
    def format_error(message: str) -> str:
        """
        Format an error message.

        Args:
            message: Message text

        Returns:
            str: Formatted error message
        """
        return f"{Formatter.COLOR_RED}error:{Formatter.COLOR_RESET} {message}"

    @staticmethod
    def format_categories(categories: List[Category]) -> str:
        """
        Format categories as a table.

        Args:
            categories: List of Category objects

        Returns:
            str: Formatted table
        """
        if not categories:
            return "(no categories)"

        # Column widths
        name_width = 15
        color_width = 10
        desc_width = 30

        # Header
        header = (
            f"{'Name':<{name_width}} "
            f"{'Color':<{color_width}} "
            f"{'Description':<{desc_width}}"
        )

        # Separator
        separator = "-" * (name_width + color_width + desc_width + 2)

        # Rows
        rows = []
        for cat in categories:
            color = cat.color if cat.color else ""
            desc = cat.description if cat.description else ""

            # Truncate description if too long
            if len(desc) > desc_width - 1:
                desc = desc[: desc_width - 4] + "..."

            row = (
                f"{cat.name:<{name_width}} "
                f"{color:<{color_width}} "
                f"{desc:<{desc_width}}"
            )
            rows.append(row)

        return f"{header}\n{separator}\n" + "\n".join(rows)

    @staticmethod
    def format_config(config_data: dict) -> str:
        """
        Format configuration for display.

        Args:
            config_data: Configuration dictionary

        Returns:
            str: Formatted configuration
        """
        lines = ["Configuration"]
        lines.append("-" * 40)

        for key, value in config_data.items():
            # Format key: convert snake_case to Title Case
            key_display = key.replace("_", " ").title()
            lines.append(f"{key_display}: {value}")

        return "\n".join(lines)


# Example usage:
"""
Example:
    from src.todo.cli.formatter import Formatter
    from src.todo.models import Todo

    todo = Todo(title="Buy milk", priority="High")

    # Table format
    table = Formatter.format_todo_table([todo])
    print(table)

    # Detail format
    detail = Formatter.format_todo_detail(todo)
    print(detail)

    # Success message
    msg = Formatter.format_success("Todo added with ID: 550e8400-...")
    print(msg)  # ✓ Todo added with ID: 550e8400-...

    # Error message
    msg = Formatter.format_error("Title is required")
    print(msg)  # error: Title is required
"""
