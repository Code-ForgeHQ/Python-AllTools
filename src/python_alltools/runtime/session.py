"""High-level runtime session and lifecycle management."""

from __future__ import annotations

from python_alltools.core.builtins import register_builtins
from python_alltools.core.config import AppConfig, load_config
from python_alltools.core.context import RuntimeContext
from python_alltools.core.engine import ExecutionEngine
from python_alltools.core.events import EventBus
from python_alltools.core.logging import get_logger
from python_alltools.core.plugins import PluginManager
from python_alltools.core.registry import ToolRegistry


class RuntimeSession:
    """Own services needed by one application session."""

    def __init__(self, config: AppConfig | None = None, *, load_plugins: bool = False) -> None:
        self.config = config or load_config()
        self.registry = register_builtins(ToolRegistry())
        self.events = EventBus()
        self.logger = get_logger(level=self.config.log_level)
        self.context = RuntimeContext(self.config, self.registry, self.events, self.logger)
        self.engine = ExecutionEngine(self.registry, self.events, self.logger)
        self.plugins = PluginManager(self.registry)
        if load_plugins and self.config.plugin_autoload:
            self.plugins.load_all()
        self._closed = False

    def close(self) -> None:
        """Mark this session as closed and emit a lifecycle event."""
        if not self._closed:
            self.events.emit("runtime.closed")
            self._closed = True

    def __enter__(self) -> RuntimeSession:
        if self._closed:
            raise RuntimeError("Runtime session is already closed")
        return self

    def __exit__(self, exc_type: object, exc: object, traceback: object) -> None:
        self.close()
