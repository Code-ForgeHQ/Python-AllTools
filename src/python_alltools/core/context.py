"""Dependency container shared by platform components."""

from __future__ import annotations

import logging
from dataclasses import dataclass, field
from typing import Any

from python_alltools.core.config import AppConfig
from python_alltools.core.events import EventBus
from python_alltools.core.registry import ToolRegistry


@dataclass(slots=True)
class RuntimeContext:
    """Services available to tools and platform components."""

    config: AppConfig
    registry: ToolRegistry
    events: EventBus
    logger: logging.Logger
    metadata: dict[str, Any] = field(default_factory=dict)
