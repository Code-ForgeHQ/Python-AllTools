"""Create renderer-neutral chart specifications."""

from __future__ import annotations

from collections.abc import Sequence
from typing import Any


def _build(
    chart_type: str, labels: Sequence[str], values: Sequence[float], title: str
) -> dict[str, Any]:
    if len(labels) != len(values):
        raise ValueError("labels and values must have equal lengths")
    if not labels:
        raise ValueError("A chart requires at least one data point")
    return {
        "chart_type": chart_type,
        "title": title,
        "data": [
            {"label": label, "value": float(value)}
            for label, value in zip(labels, values, strict=True)
        ],
    }


def bar_chart(
    labels: Sequence[str], values: Sequence[float], *, title: str = ""
) -> dict[str, Any]:
    """Build a JSON-friendly bar chart specification."""
    return _build("bar", labels, values, title)


def line_chart(
    labels: Sequence[str], values: Sequence[float], *, title: str = ""
) -> dict[str, Any]:
    """Build a JSON-friendly line chart specification."""
    return _build("line", labels, values, title)
