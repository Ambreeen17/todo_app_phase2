"""
TODO App - Configuration Management

Handles application configuration including:
- Loading/saving config to file
- Detecting first run
- Providing default values
- Managing storage backend selection

Config File Location: ~/.todo-app/config.json

Default Config:
{
    "version": "1.0",
    "storage_backend": "json",
    "data_dir": "~/.todo-app",
    "default_priority": "Medium",
    "default_category": "General",
    "ui_theme": "auto"
}
"""

import json
from pathlib import Path
from typing import Optional, Dict, Any


class AppConfig:
    """
    Manages application configuration.

    On first run, creates ~/.todo-app/config.json with default values.
    On subsequent runs, loads configuration from file.

    Attributes:
        config_path: Path to config.json file
        config_data: Dictionary containing all config values
    """

    # Default configuration values
    DEFAULT_CONFIG = {
        "version": "1.0",
        "storage_backend": "json",  # Can be "json" or "sqlite"
        "data_dir": "~/.todo-app",
        "default_priority": "Medium",  # Default priority for new todos
        "default_category": "General",  # Default category for new todos
        "ui_theme": "auto",  # UI theme: "auto", "light", "dark"
    }

    def __init__(self):
        """
        Initialize configuration.

        On first run:
        1. Creates ~/.todo-app/ directory if it doesn't exist
        2. Creates config.json with default values
        3. Initializes config_data from defaults

        On subsequent runs:
        1. Loads config from existing config.json
        2. Initializes config_data from file
        """
        # Resolve config file path
        self.config_path = self._get_config_path()

        # Load or create configuration
        if self.config_path.exists():
            # Load existing config
            self.config_data = self._load_config()
        else:
            # First run: create directory and config file
            self.config_path.parent.mkdir(parents=True, exist_ok=True)
            self.config_data = self.DEFAULT_CONFIG.copy()
            self.save()

    @staticmethod
    def _get_config_path() -> Path:
        """
        Get the path to the config file.

        Returns:
            Path: ~/.todo-app/config.json with ~ expanded to home directory
        """
        home = Path.home()
        return home / ".todo-app" / "config.json"

    def _load_config(self) -> Dict[str, Any]:
        """
        Load configuration from file.

        Returns:
            Dict: Configuration dictionary

        Raises:
            json.JSONDecodeError: If config file is corrupted
            IOError: If config file cannot be read
        """
        try:
            with open(self.config_path, "r") as f:
                return json.load(f)
        except json.JSONDecodeError as e:
            raise ValueError(f"Config file is corrupted: {e}")
        except IOError as e:
            raise IOError(f"Cannot read config file: {e}")

    def save(self) -> None:
        """
        Save configuration to file.

        Ensures ~/.todo-app/ directory exists before writing.

        Raises:
            IOError: If config file cannot be written
        """
        try:
            # Ensure directory exists
            self.config_path.parent.mkdir(parents=True, exist_ok=True)

            # Write config file with pretty formatting
            with open(self.config_path, "w") as f:
                json.dump(self.config_data, f, indent=2)
        except IOError as e:
            raise IOError(f"Cannot save config file: {e}")

    def is_first_run(self) -> bool:
        """
        Check if this is the first run of the application.

        Returns:
            bool: True if config file doesn't exist (first run), False otherwise
        """
        return not self.config_path.exists()

    def get_storage_backend(self) -> str:
        """
        Get the currently configured storage backend.

        Returns:
            str: Storage backend name ("json" or "sqlite")
        """
        return self.config_data.get("storage_backend", "json")

    def set_storage_backend(self, backend: str) -> None:
        """
        Set the storage backend.

        Args:
            backend: "json" or "sqlite"
        """
        self.config_data["storage_backend"] = backend
        self.save()

    def get_data_dir(self) -> Path:
        """
        Get the data directory path with ~ expanded.

        Returns:
            Path: Expanded path to data directory
        """
        data_dir = self.config_data.get("data_dir", "~/.todo-app")
        # Expand ~ to home directory
        return Path(data_dir).expanduser()

    def get_default_priority(self) -> str:
        """
        Get the default priority for new todos.

        Returns:
            str: Default priority (High, Medium, or Low)
        """
        return self.config_data.get("default_priority", "Medium")

    def get_default_category(self) -> str:
        """
        Get the default category for new todos.

        Returns:
            str: Default category name
        """
        return self.config_data.get("default_category", "General")

    def get_ui_theme(self) -> str:
        """
        Get the UI theme setting.

        Returns:
            str: UI theme (auto, light, or dark)
        """
        return self.config_data.get("ui_theme", "auto")


# Example usage:
"""
Example:
    # Load or create config
    config = AppConfig()

    # Check if first run
    if config.is_first_run():
        print("First run - config created")

    # Get settings
    backend = config.get_storage_backend()
    data_dir = config.get_data_dir()
    priority = config.get_default_priority()

    # Change settings
    config.set_storage_backend("sqlite")
    config.save()
"""
