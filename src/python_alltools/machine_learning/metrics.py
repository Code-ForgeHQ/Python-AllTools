"""Dependency-free binary classification metrics."""

from __future__ import annotations

from dataclasses import asdict, dataclass
from typing import Hashable, Sequence


@dataclass(frozen=True, slots=True)
class ClassificationMetrics:
    """Binary classification metrics for a selected positive label."""

    true_positive: int
    true_negative: int
    false_positive: int
    false_negative: int
    accuracy: float
    precision: float
    recall: float
    f1: float

    def to_dict(self) -> dict[str, int | float]:
        """Return counts and metrics."""
        return asdict(self)


def classification_metrics(
    y_true: Sequence[Hashable],
    y_pred: Sequence[Hashable],
    *,
    positive_label: Hashable = 1,
) -> ClassificationMetrics:
    """Compute binary metrics using zero for undefined precision, recall, and F1."""
    if len(y_true) != len(y_pred):
        raise ValueError("y_true and y_pred must have the same length")
    if len(y_true) == 0:
        raise ValueError("At least one sample is required")

    tp = tn = fp = fn = 0
    for actual, predicted in zip(y_true, y_pred, strict=True):
        actual_positive = actual == positive_label
        predicted_positive = predicted == positive_label
        if actual_positive and predicted_positive:
            tp += 1
        elif actual_positive:
            fn += 1
        elif predicted_positive:
            fp += 1
        else:
            tn += 1

    precision = tp / (tp + fp) if tp + fp else 0.0
    recall = tp / (tp + fn) if tp + fn else 0.0
    f1 = 2 * precision * recall / (precision + recall) if precision + recall else 0.0
    return ClassificationMetrics(
        tp, tn, fp, fn, (tp + tn) / len(y_true), precision, recall, f1
    )
