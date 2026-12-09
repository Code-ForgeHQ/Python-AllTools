"""Manual micro-benchmark for the built-in statistics tool."""

from python_alltools.mathematics.statistics import describe
from python_alltools.performance import benchmark


def main() -> None:
    result = benchmark(describe, list(range(10_000)), iterations=30, warmups=3)
    print(result.to_dict())


if __name__ == "__main__":
    main()
