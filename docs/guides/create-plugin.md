# Create a plugin

## 1. Implement the contract

~~~python
from python_alltools.core.registry import ToolRegistry, ToolSpec

class GreetingPlugin:
    name = "greeting"

    def register(self, registry: ToolRegistry) -> None:
        registry.register(
            ToolSpec(
                "text.greet",
                lambda name: f"Hello, {name}!",
                "Create a greeting.",
                "text",
            )
        )
~~~

## 2. Publish an entry point

In the plugin package's pyproject.toml:

~~~toml
[project.entry-points."python_alltools.plugins"]
greeting = "my_greeting_plugin:GreetingPlugin"
~~~

## 3. Install and load

~~~python
from python_alltools import Client

with Client(load_plugins=True) as client:
    result = client.run("text.greet", name="World")
    print(result.output)
~~~

Plugins execute with the permissions of the host Python process. The manager does not isolate
or sandbox plugin code.
