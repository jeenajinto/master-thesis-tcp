"""Baseline models for TCP ranking and regression experiments."""

from __future__ import annotations

from typing import Iterable


class RandomBaseline:
    """Simple random baseline for benchmarking."""

    def predict(self, X):
        return [0.0 for _ in range(len(X))]


class RFFBaseline:
    """Placeholder for a relevance-first/fastest-first baseline."""

    def predict(self, X):
        return [0.0 for _ in range(len(X))]


class FastestFirstBaseline:
    """Placeholder for a fastest-first heuristic baseline."""

    def predict(self, X):
        return [0.0 for _ in range(len(X))]
