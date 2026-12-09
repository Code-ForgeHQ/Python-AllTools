"""Streaming CSV profiling using only the Python standard library."""

from __future__ import annotations

import csv
from dataclasses import asdict, dataclass
from pathlib import Path


@dataclass(frozen=True, slots=True)
class NumericColumn:
    """Summary of numeric values observed in one CSV column."""

    count: int
    minimum: float
    maximum: float
    mean: float


@dataclass(frozen=True, slots=True)
class CSVProfile:
    """Summary of a CSV file."""

    path: str
    row_count: int
    columns: tuple[str, ...]
    empty_cells: int
    numeric_columns: dict[str, NumericColumn]
    sample: tuple[dict[str, str], ...]

    def to_dict(self) -> dict[str, object]:
        """Return a nested dictionary suitable for JSON serialization."""
        return asdict(self)


def profile_csv(
    path: str | Path, *, sample_size: int = 5, encoding: str = "utf-8-sig"
) -> CSVProfile:
    """Read a CSV once and calculate row, empty-cell, sample, and numeric summaries."""
    if sample_size < 0:
        raise ValueError("sample_size cannot be negative")
    source = Path(path).expanduser()
    numeric: dict[str, dict[str, float | int]] = {}
    empty_cells = 0
    row_count = 0
    sample: list[dict[str, str]] = []

    with source.open("r", encoding=encoding, newline="") as stream:
        reader = csv.DictReader(stream)
        if reader.fieldnames is None:
            raise ValueError("CSV file must contain a header row")
        columns = tuple(reader.fieldnames)
        for row in reader:
            row_count += 1
            if len(sample) < sample_size:
                sample.append(dict(row))
            for column in columns:
                raw = row.get(column)
                if raw is None or raw.strip() == "":
                    empty_cells += 1
                    continue
                try:
                    value = float(raw)
                except (TypeError, ValueError):
                    continue
                state = numeric.setdefault(
                    column,
                    {"count": 0, "minimum": value, "maximum": value, "mean": 0.0},
                )
                count = int(state["count"]) + 1
                average = float(state["mean"]) + (value - float(state["mean"])) / count
                state.update(
                    count=count, minimum=min(float(state["minimum"]), value),
                    maximum=max(float(state["maximum"]), value), mean=average,
                )

    summaries = {
        name: NumericColumn(
            int(values["count"]), float(values["minimum"]),
            float(values["maximum"]), float(values["mean"]),
        )
        for name, values in numeric.items()
    }
    return CSVProfile(str(source), row_count, columns, empty_cells, summaries, tuple(sample))
