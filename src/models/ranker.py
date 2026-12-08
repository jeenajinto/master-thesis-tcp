"""Model interfaces for learning to rank or regress on TCP outcomes."""

from __future__ import annotations


class Ranker:
    """Simple placeholder model wrapper."""

    def __init__(self, model=None):
        self.model = model

    def fit(self, X, y):
        if self.model is None:
            raise ValueError("No underlying model provided.")
        self.model.fit(X, y)
        return self

    def predict(self, X):
        if self.model is None:
            raise ValueError("No underlying model provided.")
        return self.model.predict(X)
