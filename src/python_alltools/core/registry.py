"""Thread-safe registry of named tools."""

from __future__ import annotations

import inspect
import threading
from collections.abc import Callable
from dataclasses import dataclass, field
from typing import Any

from python_alltools.exceptions import DuplicateToolError, ToolNotFoundError

ToolCallable = Callable[..., Any]


@dataclass(frozen=True, slots=True)
class ToolSpec:
    """Metadata and callable for a registered tool."""

    name: str
    function: ToolCallable
    description: str = ""
    category: str = "general"
    tags: tuple[str, ...] = field(default_factory=tuple)

    def __post_init__(self) -> None:
        if not self.name or "." not in self.name:
            raise ValueError("Tool names must be namespaced, e.g. math.describe")
        if not callable(self.function):
            raise TypeError("ToolSpec.function must be callable")

    def validate_arguments(self, kwargs: dict[str, Any]) -> None:
        """Validate keyword arguments against the callable signature."""
        try:
            inspect.signature(self.function).bind(**kwargs)
        except TypeError as exc:
            raise TypeError(f"Invalid arguments for tool {self.name!r}: {exc}") from exc


class ToolRegistry:
    """Concurrency-safe mapping of tool names to their specifications."""

    def __init__(self) -> None:
        self._tools: dict[str, ToolSpec] = {}
        self._lock = threading.RLock()

    def register(self, spec: ToolSpec, *, replace: bool = False) -> ToolSpec:
        """Register a tool. Duplicates are rejected unless replace=True."""
        with self._lock:
            if spec.name in self._tools and not replace:
                raise DuplicateToolError(f"Tool already registered: {spec.name}")
            self._tools[spec.name] = spec
        return spec

    def unregister(self, name: str) -> ToolSpec:
        """Remove and return a registered tool."""
        with self._lock:
            try:
                return self._tools.pop(name)
            except KeyError as exc:
                raise ToolNotFoundError(name) from exc

    def get(self, name: str) -> ToolSpec:
        """Retrieve a tool by its fully qualified name."""
        with self._lock:
            try:
                return self._tools[name]
            except KeyError as exc:
                raise ToolNotFoundError(f"Unknown tool: {name}") from exc

    def list_tools(self, *, category: str | None = None) -> tuple[ToolSpec, ...]:
        """Return a sorted snapshot of registered tools."""
        with self._lock:
            specs = tuple(self._tools.values())
        if category is not None:
            specs = tuple(spec for spec in specs if spec.category == category)
        return tuple(sorted(specs, key=lambda spec: spec.name))

    def __len__(self) -> int:
        with self._lock:
            return len(self._tools)
