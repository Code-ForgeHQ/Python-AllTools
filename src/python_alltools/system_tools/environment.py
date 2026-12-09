"""Portable runtime environment information."""

from __future__ import annotations

import os
import platform
import sys


def environment_info() -> dict[str, str | int | None]:
    """Return non-secret metadata; environment variable values are never exposed."""
    return {
        "python_version": platform.python_version(),
        "python_implementation": platform.python_implementation(),
        "executable": sys.executable,
        "platform": platform.platform(),
        "system": platform.system(),
        "machine": platform.machine(),
        "processor": platform.processor() or None,
        "cpu_count": os.cpu_count(),
        "default_encoding": sys.getdefaultencoding(),
    }
