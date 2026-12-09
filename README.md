<div align="center">

# Python AllTools
**The complete Python toolkit platform — one core, one interface, an extensible ecosystem.**

[![Python](https://img.shields.io/badge/Python-3.11%2B-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![CI](https://github.com/Code-ForgeHQ/Python-AllTools/actions/workflows/ci.yml/badge.svg)](https://github.com/Code-ForgeHQ/Python-AllTools/actions/workflows/ci.yml)

</div>

Python AllTools is an extensible platform for practical Python developer utilities. It combines a
consistent execution engine, tool registry, plugin interface, SDK, and command-line application.

> **Status: 0.1.0 foundation release.** Core runtime, plugin infrastructure, CLI, SDK, initial
> domain tools, documentation, tests, and CI are implemented. The long-term goal is broad coverage
> of the Python ecosystem; this release does not claim to bundle every Python package or tool.

## Working capabilities

| Domain | Included in this release |
|---|---|
| Core | Config, events, logging, registry, engine, plugin discovery |
| Development | Static Python AST inspection, syntax checks, symbols and imports |
| Automation | Atomic text-file writes and filtered filesystem iteration |
| AI utilities | Validated prompt templates, independent of model providers |
| Machine learning | Binary classification evaluation metrics |
| Data science | Streaming CSV profiling and numeric summaries |
| Databases | SQLite operations and nested transactions |
| Web development | HTML escaping and document assembly |
| API tools | HTTP(S) client with timeout and response-size limits |
| Networking | URL validation, normalization, DNS resolution |
| Cybersecurity | SHA-256 file integrity and HMAC verification |
| System tools | Runtime and platform metadata without exposing secrets |
| Mathematics | Descriptive statistics |
| Visualization | Renderer-neutral chart specifications |
| Testing / Performance | pytest subprocess runner and callable benchmarks |
| Integrations | Python entry-point discovery |
| Interfaces | CLI, Python SDK, application facade |

## Quick start

Requires Python 3.11 or newer.

~~~bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -e .
python -m python_alltools --help
~~~

On Windows PowerShell, activate with .venv\Scripts\Activate.ps1.

~~~bash
python -m python_alltools list
python -m python_alltools inspect src/python_alltools/core/engine.py
python -m python_alltools hash README.md
~~~

~~~python
from python_alltools import Client

with Client() as client:
    result = client.run("math.describe", values=[4, 8, 15, 16, 23, 42])
    print(result.output if result.ok else result.error)
~~~

## Architecture

~~~mermaid
flowchart TB
    CLI[CLI] --> SDK[Python SDK]
    API[Platform API] --> SDK
    SDK --> ENGINE[Execution Engine]
    ENGINE --> REGISTRY[Tool Registry]
    ENGINE --> EVENTS[Event Bus]
    REGISTRY --> BUILTINS[Built-in Modules]
    REGISTRY --> PLUGINS[Plugin Manager]
    PLUGINS --> EXT[Trusted Third-party Plugins]
~~~

The project uses a **modular monolith with plugin boundaries**. Local use remains straightforward,
while independently developed modules and external extensions share stable interfaces.

See [architecture](docs/architecture/overview.md),
[plugin lifecycle](docs/architecture/plugin-system.md), and
[module catalog](docs/modules/catalog.md).

## Design principles

- Useful by default: built-in features perform real work and have tests.
- Small runtime footprint: no third-party runtime dependency is required.
- Clear boundaries: domain modules depend on stable core interfaces.
- Safer defaults: bounded HTTP responses, parameterized SQL examples, static source inspection.
- Extensible: external packages register tools through Python entry points.
- Documented: APIs, guides, examples, tests, and contribution rules are versioned with the code.

## Development

~~~bash
python -m pip install -e ".[dev]"
python -m pytest
python -m compileall -q src tests
ruff check .
ruff format --check .
mypy
~~~

Read [CONTRIBUTING.md](CONTRIBUTING.md) before opening a pull request.

## Roadmap

The ecosystem will expand in tested vertical slices: richer project scaffolding, asynchronous
execution, more data connectors, model-provider adapters, observability exporters, task scheduling,
and optional web/API integrations. Each feature must include implementation, docs, tests, and an
explicit dependency policy.

## Security

Python AllTools is a developer toolkit, **not a sandbox**. Plugin imports execute in the host
process. Do not load untrusted plugins or run untrusted code with elevated privileges.
Read [SECURITY.md](SECURITY.md).
