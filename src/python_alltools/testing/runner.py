"""Subprocess wrapper for running pytest."""

from __future__ import annotations

import subprocess
import sys
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True, slots=True)
class TestRun:
    """Summary of a pytest subprocess."""

    command: tuple[str, ...]
    return_code: int
    stdout: str
    stderr: str
    timed_out: bool

    @property
    def passed(self) -> bool:
        """Whether pytest completed successfully."""
        return self.return_code == 0 and not self.timed_out


def run_pytest(
    target: str | Path = "tests",
    *,
    cwd: str | Path | None = None,
    timeout: float = 120.0,
) -> TestRun:
    """Run pytest without a shell and capture output."""
    if timeout <= 0:
        raise ValueError("timeout must be greater than zero")
    command = (sys.executable, "-m", "pytest", str(target))
    try:
        completed = subprocess.run(
            command, cwd=cwd, capture_output=True, text=True, timeout=timeout, check=False
        )
        return TestRun(
            command, completed.returncode, completed.stdout, completed.stderr, False
        )
    except subprocess.TimeoutExpired as exc:
        stdout = exc.stdout.decode(errors="replace") if isinstance(exc.stdout, bytes) else (exc.stdout or "")
        stderr = exc.stderr.decode(errors="replace") if isinstance(exc.stderr, bytes) else (exc.stderr or "")
        return TestRun(command, 124, stdout, stderr, True)
