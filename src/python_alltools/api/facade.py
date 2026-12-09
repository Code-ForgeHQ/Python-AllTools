"""Application-facing facade for managing and executing tools."""

from __future__ import annotations

from typing import Any

from python_alltools.core.registry import ToolSpec
from python_alltools.result import ToolResult
from python_alltools.runtime.session import RuntimeSession


class Platform:
    """Expose the runtime through a small, stable programmatic interface."""

    def __init__(self, *, load_plugins: bool = False) -> None:
        self.session = RuntimeSession(load_plugins=load_plugins)

    def register(self, spec: ToolSpec, *, replace: bool = False) -> None:
        """Register an application-specific tool."""
        self.session.registry.register(spec, replace=replace)

    def execute(self, name: str, **kwargs: Any) -> ToolResult:
        """Execute a named tool."""
        return self.session.engine.run(name, **kwargs)

    def tools(self) -> tuple[ToolSpec, ...]:
        """Return the tool catalog."""
        return self.session.registry.list_tools()

    def close(self) -> None:
        """Close the runtime session."""
        self.session.close()

    def __enter__(self) -> Platform:
        return self

    def __exit__(self, exc_type: object, exc: object, traceback: object) -> None:
        self.close()
