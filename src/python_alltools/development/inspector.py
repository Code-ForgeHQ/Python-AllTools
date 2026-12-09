"""Static Python source inspection based on the standard-library AST module."""

from __future__ import annotations

import ast
from dataclasses import asdict, dataclass
from pathlib import Path


@dataclass(frozen=True, slots=True)
class SourceReport:
    """Machine-readable summary of one Python source file."""

    path: str | None
    lines: int
    characters: int
    functions: tuple[str, ...]
    classes: tuple[str, ...]
    imports: tuple[str, ...]
    todo_comments: tuple[str, ...]
    syntax_valid: bool
    syntax_error: str | None = None

    def to_dict(self) -> dict[str, object]:
        """Return a JSON-friendly report."""
        return asdict(self)


def inspect_source(source: str, *, path: str | None = None) -> SourceReport:
    """Parse source and report symbols, imports, and TODO/FIXME markers.

    The inspected source is never evaluated or imported.
    """
    lines = source.splitlines()
    todos = tuple(
        f"{number}:{line.strip()}"
        for number, line in enumerate(lines, start=1)
        if "TODO" in line or "FIXME" in line
    )
    try:
        tree = ast.parse(source, filename=path or "<source>")
    except SyntaxError as exc:
        return SourceReport(
            path, len(lines), len(source), (), (), (), todos, False,
            f"line {exc.lineno}: {exc.msg}",
        )

    functions: set[str] = set()
    classes: set[str] = set()
    imports: set[str] = set()
    for node in ast.walk(tree):
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            functions.add(node.name)
        elif isinstance(node, ast.ClassDef):
            classes.add(node.name)
        elif isinstance(node, ast.Import):
            imports.update(alias.name for alias in node.names)
        elif isinstance(node, ast.ImportFrom) and node.module:
            imports.add(node.module)

    return SourceReport(
        path, len(lines), len(source), tuple(sorted(functions)), tuple(sorted(classes)),
        tuple(sorted(imports)), todos, True,
    )


def inspect_file(path: str | Path) -> SourceReport:
    """Read and statically inspect a Python source file."""
    source_path = Path(path).expanduser()
    return inspect_source(source_path.read_text(encoding="utf-8"), path=str(source_path))
