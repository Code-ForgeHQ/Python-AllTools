"""Structured execution results."""

from __future__ import annotations

from dataclasses import asdict, dataclass, field
from typing import Any


@dataclass(frozen=True, slots=True)
class ToolResult:
    """Outcome of one tool invocation."""

    tool: str
    ok: bool
    duration_ms: float
    output: Any = None
    error: str | None = None
    metadata: dict[str, Any] = field(default_factory=dict)

    @classmethod
    def success(
        cls, tool: str, output: Any, duration_ms: float, metadata: dict[str, Any] | None = None
    ) -> ToolResult:
        """Create a successful result."""
        return cls(tool, True, duration_ms, output=output, metadata=metadata or {})

    @classmethod
    def failure(
        cls, tool: str, error: str, duration_ms: float, metadata: dict[str, Any] | None = None
    ) -> ToolResult:
        """Create a failed result."""
        return cls(tool, False, duration_ms, error=error, metadata=metadata or {})

    def to_dict(self, *, stringify_output: bool = False) -> dict[str, Any]:
        """Return a JSON-friendly representation."""
        data = asdict(self)
        if stringify_output and data["output"] is not None:
            data["output"] = str(data["output"])
        return data
