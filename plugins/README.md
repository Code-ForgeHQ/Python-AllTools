# Plugin development

Plugins are installed Python distributions that expose entry points in the
python_alltools.plugins group.

A plugin must provide an object or class with a name attribute and a register(registry) method.
Registration should be deterministic and should not perform network access or expensive work as
an import-time side effect.

See the [plugin guide](../docs/guides/create-plugin.md) and
[example implementation](examples/word_count_plugin.py).

**Trust boundary:** plugin imports execute Python code in the host process. Plugins are not
sandboxed. Install only trusted packages.
