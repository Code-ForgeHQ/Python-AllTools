"""Shared pytest fixtures."""

import pytest

from python_alltools.core.events import EventBus
from python_alltools.core.registry import ToolRegistry


@pytest.fixture
def registry() -> ToolRegistry:
    return ToolRegistry()


@pytest.fixture
def event_bus() -> EventBus:
    return EventBus()
