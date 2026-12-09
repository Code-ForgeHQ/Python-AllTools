"""Discover third-party integration entry points."""

from __future__ import annotations

from importlib.metadata import EntryPoint, entry_points

INTEGRATION_GROUP = "python_alltools.integrations"


def discover_integrations() -> tuple[EntryPoint, ...]:
    """List installed integration entry points without importing targets."""
    found = entry_points().select(group=INTEGRATION_GROUP)
    return tuple(sorted(found, key=lambda item: item.name))
