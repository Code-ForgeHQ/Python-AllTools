"""Public SDK for invoking built-in and plugin tools."""

from __future__ import annotations

from typing import Any

from python_alltools.core.config import AppConfig
from python_alltools.result import ToolResult
from python_alltools.runtime.session import RuntimeSession


class Client:
    """Convenient facade over a runtime session.

    Plugins are not loaded unless load_plugins=True is explicitly requested.
    """

    def __init__(
        self, config: AppConfig | None = None, *, load_plugins: bool = False
    ) -> None:
        self.session = RuntimeSession(config, load_plugins=load_plugins)

    def run(self, tool_name: str, **kwargs: Any) -> ToolResult:
        """Execute a registered tool."""
        return self.session.engine.run(tool_name, **kwargs)

    def list_tools(self) -> tuple[str, ...]:
        """List registered tool names."""
        return tuple(spec.name for spec in self.session.registry.list_tools())

    def close(self) -> None:
        """Close the runtime session."""
        self.session.close()

    def __enter__(self) -> Client:
        return self

    def __exit__(self, exc_type: object, exc: object, traceback: object) -> None:
        self.close()
