"""Descriptive statistics with explicit population or sample variance."""

from __future__ import annotations

import math
from collections.abc import Iterable
from statistics import median as _median


def _values(values: Iterable[float]) -> list[float]:
    result = [float(value) for value in values]
    if not result:
        raise ValueError("At least one numeric value is required")
    if not all(math.isfinite(value) for value in result):
        raise ValueError("All values must be finite numbers")
    return result


def mean(values: Iterable[float]) -> float:
    """Calculate the arithmetic mean."""
    numbers = _values(values)
    return math.fsum(numbers) / len(numbers)


def median(values: Iterable[float]) -> float:
    """Calculate the median."""
    return float(_median(_values(values)))


def variance(values: Iterable[float], *, sample: bool = False) -> float:
    """Calculate population variance, or sample variance when sample=True."""
    numbers = _values(values)
    if sample and len(numbers) < 2:
        raise ValueError("Sample variance requires at least two values")
    center = math.fsum(numbers) / len(numbers)
    denominator = len(numbers) - 1 if sample else len(numbers)
    return math.fsum((value - center) ** 2 for value in numbers) / denominator


def describe(values: Iterable[float]) -> dict[str, float | int]:
    """Return count, minimum, maximum, mean, median, variance, and population stddev."""
    numbers = _values(values)
    average = math.fsum(numbers) / len(numbers)
    var = math.fsum((value - average) ** 2 for value in numbers) / len(numbers)
    return {
        "count": len(numbers), "minimum": min(numbers), "maximum": max(numbers),
        "mean": average, "median": float(_median(numbers)), "variance": var,
        "standard_deviation": math.sqrt(var),
    }
