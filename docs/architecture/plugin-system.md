# Plugin system

## Contract

A plugin is an installed Python object or class exposing a stable name attribute and a callable
register(registry) method. The registry accepts namespaced ToolSpec instances.

## Packaging

Declare an entry point in the plugin distribution's pyproject.toml:

~~~toml
[project.entry-points."python_alltools.plugins"]
word-count = "my_plugin:WordCountPlugin"
~~~

The target can be a plugin class (instantiated by the manager) or a plugin object. Its register
method receives the platform registry.

## Discovery and loading

PluginManager.discover() lists installed entry points without importing their targets.
load_entry_point() imports and registers one plugin. load_all() can restrict discovery through
an allowlist.

The default SDK does not auto-load plugins. Pass load_plugins=True only when installed plugins
are trusted and their code execution is expected.

## Trust model

Plugins run with the permissions of the host process. The plugin manager does not sandbox,
isolate, or audit plugin code. Use operating-system or container isolation for untrusted code.
