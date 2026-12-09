"""Register the platform's built-in tools."""

from __future__ import annotations

from python_alltools.core.registry import ToolRegistry, ToolSpec
from python_alltools.cybersecurity.hashing import sha256_file
from python_alltools.data_science.csv_tools import profile_csv
from python_alltools.development.inspector import inspect_file
from python_alltools.mathematics.statistics import describe


def register_builtins(registry: ToolRegistry) -> ToolRegistry:
    """Register built-in tools and return the registry."""
    specs = (
        ToolSpec("development.inspect", inspect_file, "Inspect Python source without executing it.", "development", ("ast", "quality")),
        ToolSpec("security.sha256", sha256_file, "Calculate a streaming SHA-256 file digest.", "cybersecurity", ("hash", "integrity")),
        ToolSpec("data.csv_profile", profile_csv, "Profile a CSV file and summarize numeric columns.", "data_science", ("csv", "statistics")),
        ToolSpec("math.describe", describe, "Calculate descriptive statistics for numeric values.", "mathematics", ("statistics",)),
    )
    for spec in specs:
        registry.register(spec)
    return registry
