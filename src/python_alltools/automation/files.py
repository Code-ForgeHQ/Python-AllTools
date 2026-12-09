"""Reliable filesystem helpers."""

from __future__ import annotations

import fnmatch
import os
import tempfile
from collections.abc import Iterator, Sequence
from pathlib import Path


def atomic_write_text(
    path: str | Path,
    content: str,
    *,
    encoding: str = "utf-8",
    create_parents: bool = False,
) -> Path:
    """Atomically replace a text file using a temporary file in the same directory."""
    target = Path(path).expanduser()
    if create_parents:
        target.parent.mkdir(parents=True, exist_ok=True)
    if not target.parent.exists():
        raise FileNotFoundError(target.parent)
    descriptor, temporary_name = tempfile.mkstemp(
        prefix=f".{target.name}.", suffix=".tmp", dir=target.parent
    )
    temporary = Path(temporary_name)
    try:
        with os.fdopen(descriptor, "w", encoding=encoding, newline="") as stream:
            stream.write(content)
            stream.flush()
            os.fsync(stream.fileno())
        temporary.replace(target)
    except Exception:
        temporary.unlink(missing_ok=True)
        raise
    return target


def iter_files(
    root: str | Path,
    *,
    patterns: Sequence[str] = ("*",),
    exclude: Sequence[str] = (),
) -> Iterator[Path]:
    """Yield files below root in deterministic order with simple glob filters."""
    base = Path(root).expanduser()
    if not base.is_dir():
        raise NotADirectoryError(base)
    for candidate in sorted(item for item in base.rglob("*") if item.is_file()):
        relative = candidate.relative_to(base).as_posix()
        if any(fnmatch.fnmatch(relative, pattern) for pattern in exclude):
            continue
        if any(fnmatch.fnmatch(relative, pattern) for pattern in patterns):
            yield candidate
