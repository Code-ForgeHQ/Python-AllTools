# Contributing to Python AllTools

## Ground rules

1. Contributions must solve a concrete problem. Empty modules and placeholder functions are not
   accepted as completed features.
2. Keep the core dependency-light. Heavy integrations belong in optional extras or plugins.
3. Public APIs need type annotations, docstrings, tests, and documentation.
4. Avoid breaking public APIs without migration notes and versioning discussion.
5. Security-sensitive behavior must use conservative defaults and explain its limits.

## Setup

~~~bash
git clone https://github.com/Code-ForgeHQ/Python-AllTools.git
cd Python-AllTools
python -m venv .venv
source .venv/bin/activate
python -m pip install -e ".[dev]"
~~~

On Windows, activate with .venv\Scripts\Activate.ps1.

## Validation

~~~bash
python -m pytest
python -m compileall -q src tests
ruff check .
ruff format --check .
mypy
~~~

## Pull request checklist

- [ ] The feature has a clear API and narrow responsibility.
- [ ] Input validation and error behavior are intentional.
- [ ] No secrets or personal data are committed.
- [ ] Runtime dependencies are justified and documented.
- [ ] Unit and integration tests cover success and failure paths.
- [ ] Docs, examples, and changelog are updated where needed.

Use focused branches and descriptive commit titles. Explain the problem, implementation,
compatibility impact, test commands, and known limitations.
