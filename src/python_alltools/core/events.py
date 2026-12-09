"""Thread-safe synchronous publish/subscribe event bus."""

from __future__ import annotations

import threading
from collections import defaultdict
from collections.abc import Callable
from dataclasses import dataclass, field
from typing import Any

EventHandler = Callable[["Event"], None]


@dataclass(frozen=True, slots=True)
class Event:
    """Immutable event envelope."""

    name: str
    payload: dict[str, Any] = field(default_factory=dict)


class EventBus:
    """Support exact-name and wildcard listeners."""

    def __init__(self) -> None:
        self._handlers: dict[str, list[EventHandler]] = defaultdict(list)
        self._lock = threading.RLock()

    def subscribe(self, event_name: str, handler: EventHandler) -> Callable[[], None]:
        """Subscribe a callback and return an idempotent unsubscribe function."""
        if not event_name:
            raise ValueError("event_name cannot be empty")
        with self._lock:
            self._handlers[event_name].append(handler)

        def unsubscribe() -> None:
            with self._lock:
                handlers = self._handlers.get(event_name, [])
                if handler in handlers:
                    handlers.remove(handler)
                if not handlers:
                    self._handlers.pop(event_name, None)

        return unsubscribe

    def emit(self, event_name: str, **payload: Any) -> Event:
        """Dispatch to a snapshot of exact and wildcard listeners."""
        event = Event(event_name, dict(payload))
        with self._lock:
            handlers = tuple(self._handlers.get(event_name, ())) + tuple(
                self._handlers.get("*", ())
            )
        for handler in handlers:
            handler(event)
        return event

    def listener_count(self, event_name: str | None = None) -> int:
        """Return the number of registered listeners."""
        with self._lock:
            if event_name is not None:
                return len(self._handlers.get(event_name, ()))
            return sum(len(handlers) for handlers in self._handlers.values())
