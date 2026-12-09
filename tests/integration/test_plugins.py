from python_alltools.core.plugins import PluginManager
from python_alltools.core.registry import ToolRegistry, ToolSpec


class SamplePlugin:
    name = "sample"

    def register(self, registry):
        registry.register(ToolSpec("sample.echo", lambda value: value, category="sample"))


def test_plugin_registration_contract():
    registry = ToolRegistry()
    SamplePlugin().register(registry)
    assert registry.get("sample.echo").function(value="hello") == "hello"
    assert PluginManager(registry).loaded == ()
