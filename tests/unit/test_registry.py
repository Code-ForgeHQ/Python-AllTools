import pytest

from python_alltools.core.registry import ToolSpec
from python_alltools.exceptions import DuplicateToolError, ToolNotFoundError


def test_register_get_and_list(registry):
    spec = ToolSpec("test.add", lambda left, right: left + right, "Add values", "math")
    registry.register(spec)
    assert registry.get("test.add") is spec
    assert registry.list_tools(category="math") == (spec,)


def test_duplicate_requires_explicit_replace(registry):
    first = ToolSpec("test.value", lambda: 1)
    second = ToolSpec("test.value", lambda: 2)
    registry.register(first)
    with pytest.raises(DuplicateToolError):
        registry.register(second)
    registry.register(second, replace=True)
    assert registry.get("test.value").function() == 2


def test_missing_tool_raises(registry):
    with pytest.raises(ToolNotFoundError):
        registry.get("missing.tool")


def test_tool_names_must_be_namespaced():
    with pytest.raises(ValueError):
        ToolSpec("not-namespaced", lambda: None)
