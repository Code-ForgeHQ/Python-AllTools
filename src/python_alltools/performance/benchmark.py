"""Repeatable synchronous function benchmarking."""

from __future__ import annotations

from collections.abc import Callable
from dataclasses import asdict, dataclass
from statistics import mean, median
from time import perf_counter
from typing import Any


@dataclass(frozen=True, slots=True)
class BenchmarkResult:
    """Timing distribution for a callable."""

    iterations: int
    warmups: int
    minimum_ms: float
    median_ms: float
    mean_ms: float
    maximum_ms: float

    def to_dict(self) -> dict[str, int | float]:
        """Return benchmark timings."""
        return asdict(self)


def benchmark(
    function: Callable[..., Any],
    *args: Any,
    iterations: int = 20,
    warmups: int = 2,
    **kwargs: Any,
) -> BenchmarkResult:
    """Run warmups and measure repeated synchronous invocations."""
    if iterations < 1 or warmups < 0:
        raise ValueError("iterations must be positive and warmups cannot be negative")
    for _ in range(warmups):
        function(*args, **kwargs)
    samples = []
    for _ in range(iterations):
        started = perf_counter()
        function(*args, **kwargs)
        samples.append((perf_counter() - started) * 1000)
    return BenchmarkResult(
        iterations, warmups, min(samples), median(samples), mean(samples), max(samples)
    )
