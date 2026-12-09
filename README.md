<div align="center">

<img src="assets/banner.svg" alt="Python AllTools — The complete Python toolkit platform" width="100%">

<br>

[![Python 3.11+](https://img.shields.io/badge/Python-3.11%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![MIT License](https://img.shields.io/badge/License-MIT-16A34A?style=for-the-badge)](LICENSE)
[![CI](https://img.shields.io/github/actions/workflow/status/Code-ForgeHQ/Python-AllTools/ci.yml?branch=main&style=for-the-badge&label=CI&logo=githubactions)](https://github.com/Code-ForgeHQ/Python-AllTools/actions/workflows/ci.yml)
[![Release](https://img.shields.io/badge/Release-0.1.0-64748B?style=for-the-badge)](CHANGELOG.md)
[![Architecture](https://img.shields.io/badge/Architecture-Modular%20Monolith-0EA5E9?style=for-the-badge)](docs/architecture/overview.md)

**One platform. A growing collection of practical Python tools.**

[Getting Started](#-getting-started) · [Capabilities](#-capability-map) · [Architecture](#-architecture) · [Documentation](#-documentation) · [Contributing](CONTRIBUTING.md)

</div>

---

## What is Python AllTools?

**Python AllTools** is an extensible Python toolkit platform that brings developer utilities and domain-specific tools behind one consistent runtime.

Instead of collecting unrelated scripts, the project provides a shared execution engine, tool registry, event system, plugin interface, command-line application, and Python SDK. Built-in capabilities live in focused modules; trusted third-party extensions can integrate through Python entry points.

> [!IMPORTANT]
> **Current release: 0.1.0 — foundation stage.** The runtime, initial toolset, CLI, SDK, tests, documentation, and CI are implemented. The project is designed to grow toward broad Python ecosystem coverage; it does not claim to contain every Python package or replace specialized frameworks.

## ✨ Capability map

The table below describes what is implemented in the current codebase, not just planned ideas.

| Area | Current capabilities | Package |
|---|---|---|
| <img src="https://img.shields.io/badge/CORE-111827?style=flat-square" alt="Core"> | Configuration, events, logging, registry, execution engine, plugin discovery | <code>core/</code> |
| <img src="https://img.shields.io/badge/DEV-2563EB?style=flat-square" alt="Development"> | Static AST inspection, syntax diagnostics, imports and symbol discovery | <code>development/</code> |
| <img src="https://img.shields.io/badge/AUTO-0D9488?style=flat-square" alt="Automation"> | Atomic text writes and filtered filesystem traversal | <code>automation/</code> |
| <img src="https://img.shields.io/badge/AI-7C3AED?style=flat-square" alt="AI utilities"> | Validated prompt templates without provider lock-in | <code>artificial_intelligence/</code> |
| <img src="https://img.shields.io/badge/ML-7C3AED?style=flat-square" alt="Machine learning"> | Binary classification evaluation metrics | <code>machine_learning/</code> |
| <img src="https://img.shields.io/badge/DATA-0284C7?style=flat-square" alt="Data science"> | Streaming CSV profiling and numeric summaries | <code>data_science/</code> |
| <img src="https://img.shields.io/badge/DB-475569?style=flat-square" alt="Databases"> | SQLite helpers and nested transactions | <code>databases/</code> |
| <img src="https://img.shields.io/badge/WEB-0284C7?style=flat-square" alt="Web development"> | HTML escaping and document assembly | <code>web_development/</code> |
| <img src="https://img.shields.io/badge/API-0369A1?style=flat-square" alt="API tools"> | HTTP(S) requests with timeout and response-size bounds | <code>api_tools/</code> |
| <img src="https://img.shields.io/badge/NET-0F766E?style=flat-square" alt="Networking"> | URL inspection and DNS resolution | <code>networking/</code> |
| <img src="https://img.shields.io/badge/SECURITY-B91C1C?style=flat-square" alt="Cybersecurity"> | SHA-256 file digests and HMAC integrity verification | <code>cybersecurity/</code> |
| <img src="https://img.shields.io/badge/SYSTEM-334155?style=flat-square" alt="System tools"> | Runtime and platform metadata | <code>system_tools/</code> |
| <img src="https://img.shields.io/badge/MATH-0F766E?style=flat-square" alt="Mathematics"> | Descriptive statistics | <code>mathematics/</code> |
| <img src="https://img.shields.io/badge/VIZ-9333EA?style=flat-square" alt="Visualization"> | Renderer-neutral chart specifications | <code>visualization/</code> |
| <img src="https://img.shields.io/badge/QUALITY-16A34A?style=flat-square" alt="Quality"> | pytest subprocess runner and callable benchmarks | <code>testing/</code>, <code>performance/</code> |
| <img src="https://img.shields.io/badge/EXT-64748B?style=flat-square" alt="Integrations"> | Python entry-point discovery, CLI, SDK and application facade | <code>integrations/</code>, <code>cli/</code>, <code>sdk/</code>, <code>api/</code> |

See the [module catalog](docs/modules/catalog.md) for exact APIs and implementation boundaries.

## 🚀 Getting started

**Requirements:** Python 3.11+

### Install from source

~~~bash
git clone https://github.com/Code-ForgeHQ/Python-AllTools.git
cd Python-AllTools
python -m venv .venv
# Linux / macOS
source .venv/bin/activate
# Windows PowerShell: .venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -e .
~~~

### Explore the command line

~~~bash
python -m python_alltools --help
python -m python_alltools list
python -m python_alltools inspect src/python_alltools/core/engine.py
python -m python_alltools hash README.md
python -m python_alltools csv-summary path/to/data.csv
~~~

### Use the Python SDK

~~~python
from python_alltools import Client

with Client() as client:
    print("Available tools:", client.list_tools())
    result = client.run("math.describe", values=[4, 8, 15, 16, 23, 42])
    if result.ok:
        print(result.output)
    else:
        print("Tool failed:", result.error)
~~~

### Use a focused module directly

~~~python
from python_alltools.data_science import profile_csv
from python_alltools.cybersecurity import sha256_file

profile = profile_csv("records.csv")
print(profile.to_dict())
print("SHA-256:", sha256_file("records.csv"))
~~~

## 🧩 Architecture

Python AllTools follows a **modular monolith** architecture. The package remains straightforward to install and operate while its internal domains and plugin boundary stay independently understandable.

~~~mermaid
flowchart TB
    USER[Developer / Application] --> CLI[CLI]
    USER --> SDK[Python SDK]
    USER --> FACADE[Platform Facade]
    CLI --> ENGINE[Execution Engine]
    SDK --> ENGINE
    FACADE --> ENGINE
    ENGINE --> REGISTRY[Tool Registry]
    ENGINE <--> EVENTS[Event Bus]
    REGISTRY --> BUILTINS[Built-in Domain Modules]
    REGISTRY --> MANAGER[Plugin Manager]
    MANAGER --> EXT[Trusted Installed Plugins]
    CONFIG[Configuration] --> ENGINE
~~~

**Execution lifecycle**

1. The runtime initializes configuration, logging, events, and the registry.
2. Built-in tool specifications are registered.
3. The caller selects a tool through the CLI, SDK, or facade.
4. The engine resolves and invokes the tool, returning a structured <code>ToolResult</code>.
5. Lifecycle events are emitted for observability.

Explore the [architecture overview](docs/architecture/overview.md) and [plugin system](docs/architecture/plugin-system.md).

## 🔌 Extending the platform

Tools are registered through <code>ToolSpec</code> and <code>ToolRegistry</code>. External distributions can expose plugins through the <code>python_alltools.plugins</code> entry-point group.

~~~toml
[project.entry-points."python_alltools.plugins"]
my-plugin = "my_plugin:Plugin"
~~~

~~~python
from python_alltools import Client

with Client(load_plugins=True) as client:
    print(client.list_tools())
~~~

> [!WARNING]
> Plugins execute Python code inside the host process and inherit its permissions. The plugin manager is **not a sandbox**. Load only trusted packages.

Read the [plugin authoring guide](docs/guides/create-plugin.md).

## 🛠️ Development

~~~bash
python -m pip install -e ".[dev]"
python -m pytest
python -m compileall -q src tests
ruff check .
ruff format --check .
mypy
~~~

GitHub Actions runs the test suite, bytecode compilation, and package metadata checks on pushes and pull requests.

## 🗺️ Roadmap

The roadmap is capability-driven. Each new area must ship with working code, tests, documentation, and a clear dependency policy.

- [ ] Broader developer productivity and project-inspection tools
- [ ] Async execution and cancellation contracts
- [ ] More data formats, database adapters, and API integrations
- [ ] Optional AI provider adapters and local model integrations
- [ ] Structured observability and exportable execution traces
- [ ] Scheduling and workflow composition
- [ ] Expanded platform-specific system utilities

## 📚 Documentation

| Guide | What you'll find |
|---|---|
| [Quickstart](docs/guides/quickstart.md) | Install, first commands, and first SDK call |
| [Architecture](docs/architecture/overview.md) | Runtime design, dependencies, and failure behavior |
| [Plugin system](docs/architecture/plugin-system.md) | Discovery, loading, packaging, and trust boundaries |
| [Module catalog](docs/modules/catalog.md) | Implemented features and their public APIs |
| [Public API](docs/api/public-api.md) | SDK, registry, facade, and result contracts |
| [Configuration](docs/guides/configuration.md) | TOML configuration and environment overrides |
| [Create a plugin](docs/guides/create-plugin.md) | Build and package an extension |
| [Contributing](CONTRIBUTING.md) | Development workflow and contribution expectations |
| [Security](SECURITY.md) | Security reporting and safe-use boundaries |
| [Changelog](CHANGELOG.md) | Release history |

## 🤝 Contributing

Ideas, bug reports, tests, documentation improvements, and focused tool modules are welcome. Please read [CONTRIBUTING.md](CONTRIBUTING.md) and use the issue templates when opening a proposal.

## 📄 License

Python AllTools is released under the [MIT License](LICENSE).

<div align="center">

**Python AllTools** · *A growing toolkit for the Python ecosystem.*

<sub>Built for developers who prefer one coherent toolbox over scattered scripts.</sub>

</div>
