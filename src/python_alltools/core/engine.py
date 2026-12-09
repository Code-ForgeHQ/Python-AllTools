"""Central synchronous execution engine."""

from __future__ import annotations

import logging
from time import perf_counter
from typing import Any

from python_alltools.core.events import EventBus
from python_alltools.core.registry import ToolRegistry
from python_alltools.result import ToolResult


class ExecutionEngine:
    """Execute registered tools and publish lifecycle events."""

    def __init__(
        self,
        registry: ToolRegistry,
        events: EventBus | None = None,
        logger: logging.Logger | None = None,
    ) -> None:
        self.registry = registry
        self.events = events or EventBus()
        self.logger = logger or logging.getLogger("python_alltools.engine")

    def run(self, tool_name: str, **kwargs: Any) -> ToolResult:
        """Run a tool and convert ordinary exceptions into a structured failure result."""
        started = perf_counter()
        self.events.emit("tool.started", tool=tool_name, arguments=tuple(sorted(kwargs)))
        try:
            spec = self.registry.get(tool_name)
            spec.validate_arguments(kwargs)
            output = spec.function(**kwargs)
            duration = (perf_counter() - started) * 1000
            result = ToolResult.success(
                tool_name, output, duration,
                metadata={"category": spec.category, "tags": list(spec.tags)},
            )
            self.events.emit("tool.succeeded", tool=tool_name, duration_ms=duration)
            return result
        except Exception as exc:
            duration = (perf_counter() - started) * 1000
            self.logger.exception("Tool execution failed: %s", tool_name)
            result = ToolResult.failure(tool_name, f"{type(exc).__name__}: {exc}", duration)
            self.events.emit(
                "tool.failed", tool=tool_name, duration_ms=duration, error=result.error
            )
            return result
