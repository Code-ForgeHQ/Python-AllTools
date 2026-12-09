"""Shared exception types for Python AllTools."""


class PythonAllToolsError(Exception):
    """Base class for expected platform errors."""


class ConfigurationError(PythonAllToolsError):
    """Raised when platform configuration is invalid."""


class DuplicateToolError(PythonAllToolsError):
    """Raised when a tool name is already registered."""


class ToolNotFoundError(PythonAllToolsError):
    """Raised when the requested tool does not exist."""


class ToolExecutionError(PythonAllToolsError):
    """Raised when a registered tool cannot be executed."""


class PluginLoadError(PythonAllToolsError):
    """Raised when a plugin fails to load or register."""
