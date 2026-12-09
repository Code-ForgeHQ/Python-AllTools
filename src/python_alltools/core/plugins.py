"""Third-party plugin discovery and registration."""

from __future__ import annotations

from dataclasses import dataclass
from importlib.metadata import EntryPoint, entry_points
from typing import Protocol

from python_alltools.core.registry import ToolRegistry
from python_alltools.exceptions import PluginLoadError

PLUGIN_GROUP = "python_alltools.plugins"


class Plugin(Protocol):
    """Structural plugin interface."""

    name: str

    def register(self, registry: ToolRegistry) -> None:
        """Register plugin tools into the supplied registry."""


@dataclass(frozen=True, slots=True)
class PluginInfo:
    """Metadata about a successfully loaded plugin."""

    name: str
    version: str | None = None
    source: str = "entry-point"


class PluginManager:
    """Discover trusted installed plugins through Python package entry points.

    Loading a plugin imports and executes Python code in-process. This is not a security boundary.
    """

    def __init__(self, registry: ToolRegistry) -> None:
        self.registry = registry
        self._loaded: dict[str, PluginInfo] = {}

    def discover(self) -> tuple[EntryPoint, ...]:
        """Return available entry points in deterministic order."""
        found = entry_points().select(group=PLUGIN_GROUP)
        return tuple(sorted(found, key=lambda item: item.name))

    def load_entry_point(self, entry_point: EntryPoint) -> PluginInfo:
        """Load and register one entry point, accepting a plugin class or object."""
        if entry_point.name in self._loaded:
            return self._loaded[entry_point.name]
        try:
            candidate = entry_point.load()
            plugin = candidate() if isinstance(candidate, type) else candidate
            plugin_name = getattr(plugin, "name", entry_point.name)
            register = getattr(plugin, "register", None)
            if not callable(register):
                raise TypeError("Plugin must expose register(registry)")
            register(self.registry)
            distribution = getattr(entry_point, "dist", None)
            info = PluginInfo(str(plugin_name), getattr(distribution, "version", None))
            self._loaded[entry_point.name] = info
            return info
        except Exception as exc:
            raise PluginLoadError(f"Could not load plugin {entry_point.name!r}: {exc}") from exc

    def load_all(self, *, allowlist: set[str] | None = None) -> tuple[PluginInfo, ...]:
        """Load discovered plugins, optionally restricted to names in allowlist."""
        loaded = []
        for entry_point in self.discover():
            if allowlist is not None and entry_point.name not in allowlist:
                continue
            loaded.append(self.load_entry_point(entry_point))
        return tuple(loaded)

    @property
    def loaded(self) -> tuple[PluginInfo, ...]:
        """Return loaded plugin metadata."""
        return tuple(self._loaded.values())
