"""
ranker.py

Implements the Pairwise LightGBM LambdaMART ranker and two-tier cost-aware
runtime scaling regimes (in-project min-max normalization vs. zero-shot
cross-project logarithmic calibration).
"""

import numpy as np
import pandas as pd
import lightgbm as lgb


FEATURE_COLS = [
    "mean_duration_last5",
    "hist_fail_rate_last5",
    "hist_fail_rate_last10",
    "consecutive_passes",
    "recency",
]


def train_lambdamart_ranker(
    train_df: pd.DataFrame,
    feature_cols: list[str] = FEATURE_COLS,
    n_estimators: int = 100,
    learning_rate: float = 0.05,
    num_leaves: int = 31,
    random_state: int = 42,
) -> lgb.LGBMRanker:
    """
    Trains a query-grouped LightGBM LambdaMART ranker where each CI build
    forms an independent ranking query group.
    """
    train_groups = train_df.groupby("build_id", sort=False).size().to_numpy()
    ranker = lgb.LGBMRanker(
        objective="lambdarank",
        n_estimators=n_estimators,
        learning_rate=learning_rate,
        num_leaves=num_leaves,
        random_state=random_state,
        # Single-threaded, deterministic training so results are identical
        # on every computer (multi-threaded sums can differ slightly).
        n_jobs=1,
        deterministic=True,
        force_row_wise=True,
        verbose=-1,
    )
    ranker.fit(train_df[feature_cols], train_df["target"], group=train_groups)
    return ranker


def compute_positive_propensity(raw_scores: np.ndarray, eps: float = 1e-8) -> np.ndarray:
    """
    Maps unbounded LambdaMART logits onto a strictly positive [0.01, 1.01]
    within-build propensity scale so cost division preserves rank direction.
    """
    s_min = float(raw_scores.min())
    s_max = float(raw_scores.max())
    return (raw_scores - s_min) / (s_max - s_min + eps) + 0.01


def score_build(
    ranker: lgb.LGBMRanker,
    build_df: pd.DataFrame,
    feature_cols: list[str] = FEATURE_COLS,
    scaling_mode: str = "in_project_norm",
) -> pd.DataFrame:
    """
    Scores and orders candidate tests within a single CI build.

    Supported scaling_mode values:
      - 'unweighted': ranks purely by positive propensity score (no cost division)
      - 'in_project_norm': divides propensity by (1 + min_max_norm(duration))
      - 'cross_project_log': divides propensity by (1 + log1p(duration))
      - 'raw_duration': divides propensity by (duration + 1e-4)
    """
    scored = build_df.copy()
    raw_scores = ranker.predict(scored[feature_cols])
    pos_scores = compute_positive_propensity(raw_scores)

    durations = scored["mean_duration_last5"].to_numpy(dtype=float)

    if scaling_mode == "unweighted":
        final_scores = pos_scores
    elif scaling_mode == "in_project_norm":
        d_min, d_max = float(durations.min()), float(durations.max())
        if d_max > d_min:
            norm_dur = (durations - d_min) / (d_max - d_min)
        else:
            norm_dur = np.zeros_like(durations)
        final_scores = pos_scores / (1.0 + norm_dur)
    elif scaling_mode == "cross_project_log":
        final_scores = pos_scores / (1.0 + np.log1p(np.maximum(durations, 0.0)))
    elif scaling_mode == "raw_duration":
        final_scores = pos_scores / (np.maximum(durations, 0.0) + 1e-4)
    else:
        raise ValueError(f"Unknown scaling_mode: {scaling_mode}")

    scored["priority_score"] = final_scores
    return scored.sort_values(by="priority_score", ascending=False, kind="mergesort")