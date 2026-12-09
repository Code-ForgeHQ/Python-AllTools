# Public API reference

## SDK: Client

~~~python
from python_alltools import Client

with Client() as client:
    print(client.list_tools())
    result = client.run("math.describe", values=[10, 20, 30])
~~~

Client.run() returns a ToolResult with ok, output, error, duration_ms, and metadata.

## Registry

~~~python
from python_alltools.core.registry import ToolSpec
from python_alltools.sdk import Client

def greet(name: str) -> str:
    return f"Hello, {name}"

with Client() as client:
    client.session.registry.register(
        ToolSpec("example.greet", greet, "Return a greeting.", "examples")
    )
    print(client.run("example.greet", name="Taha").output)
~~~

## Platform facade

python_alltools.api.Platform provides register, execute, and tools methods and supports
context-manager lifecycle management.

## Execution result

Use result.to_dict(stringify_output=True) when output must be represented as text for logging.
For structured outputs, keep the original value and serialize it with the application's JSON
encoder.
