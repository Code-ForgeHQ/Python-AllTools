"""Validated prompt templates for model-provider integrations."""

from __future__ import annotations

import re
from dataclasses import dataclass
from string import Formatter


@dataclass(frozen=True, slots=True)
class PromptTemplate:
    """A format template restricted to simple named placeholders."""

    template: str

    def __post_init__(self) -> None:
        for _, field_name, format_spec, conversion in Formatter().parse(self.template):
            if field_name is None:
                continue
            if not re.fullmatch(r"[A-Za-z_][A-Za-z0-9_]*", field_name):
                raise ValueError(f"Unsupported template field: {field_name!r}")
            if format_spec or conversion:
                raise ValueError("Format specifications and conversions are not supported")

    @property
    def variables(self) -> tuple[str, ...]:
        """Return unique placeholder names in first-seen order."""
        return tuple(
            dict.fromkeys(
                name for _, name, _, _ in Formatter().parse(self.template) if name is not None
            )
        )

    def render(self, **values: object) -> str:
        """Render after verifying that all required placeholders are present."""
        missing = set(self.variables) - set(values)
        if missing:
            raise ValueError(f"Missing template values: {', '.join(sorted(missing))}")
        return self.template.format_map(values)
