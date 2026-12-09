from python_alltools.core.engine import ExecutionEngine
from python_alltools.core.registry import ToolRegistry, ToolSpec


def test_engine_success_publishes_events():
    registry = ToolRegistry()
    registry.register(ToolSpec("math.add", lambda a, b: a + b, category="math"))
    engine = ExecutionEngine(registry)
    events = []
    engine.events.subscribe("*", events.append)
    result = engine.run("math.add", a=2, b=5)
    assert result.ok is True
    assert result.output == 7
    assert result.duration_ms >= 0
    assert [event.name for event in events] == ["tool.started", "tool.succeeded"]


def test_engine_returns_structured_error():
    registry = ToolRegistry()
    registry.register(ToolSpec("test.fail", lambda: 1 / 0))
    result = ExecutionEngine(registry).run("test.fail")
    assert result.ok is False
    assert result.error.startswith("ZeroDivisionError:")
