.PHONY: install test lint format typecheck check

install:
	python -m pip install -e ".[dev]"

test:
	python -m pytest

lint:
	ruff check .

format:
	ruff format .

typecheck:
	mypy

check: lint test
	python -m compileall -q src tests
