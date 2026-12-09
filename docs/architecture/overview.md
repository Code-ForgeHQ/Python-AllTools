# Architecture overview

## Architectural style

Python AllTools is a **modular monolith with a plugin system**. The package ships as one
installable distribution, but domain modules have narrow responsibilities and communicate
through stable interfaces.

This keeps local installation and debugging simple. If a future deployment needs process
isolation or remote execution, the execution engine is the intended seam for that evolution.
Distributed execution is not part of this release.

## Runtime flow

1. A caller enters through the CLI, SDK, or Platform facade.
2. The runtime session creates configuration, registry, event bus, and logger services.
3. Built-in tool specifications are registered.
4. Trusted installed plugins may be discovered through Python package entry points.
5. The execution engine resolves a tool, validates keyword arguments, invokes it, and returns
   a structured ToolResult.
6. Lifecycle events are emitted for observability.

## Dependency direction

~~~text
CLI / SDK / Platform
        |
        v
Execution Engine ---- Event Bus
        |
        v
Tool Registry <---- Plugin Manager
        |
        +---- Built-in domain modules
        +---- Trusted installed plugins
~~~

## Extension points

- ToolSpec is the public registration unit.
- ToolRegistry owns tool names and metadata.
- ExecutionEngine provides consistent invocation and results.
- EventBus publishes execution lifecycle events.
- PluginManager discovers the python_alltools.plugins entry-point group.

## Failure behavior

Unknown tools, argument mismatches, and ordinary tool exceptions become failed ToolResult objects.
Event handler exceptions are not silently swallowed: subscribers are application code and should
handle their own failures.

## Current limitations

Execution is synchronous. The engine is not a sandbox, scheduler, remote worker, or dependency
injection framework. Tools should avoid long-running work on latency-sensitive caller threads.
