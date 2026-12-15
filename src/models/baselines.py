"""
baselines.py

Implements deterministic and stochastic Test Case Prioritization (TCP)
baselines for benchmarking against LightGBM Cost-Aware LTR.
"""

import numpy as np
import pandas as pd
from src.evaluation.metrics import compute_apfd, compute_apfdc


def evaluate_random_baseline(
    build_df: pd.DataFrame, n_seeds: int = 30
) -> tuple[float, float]:
    """
    Computes the Monte Carlo expected APFD and APFDc across `n_seeds`
    independent uniform random permutations of a build's test suite.
    """
    apfds, apfdcs = [], []
    durations = build_df["duration"].tolist()
    for seed in range(n_seeds):
        shuffled = build_df.sample(frac=1.0, random_state=seed)
        apfds.append(compute_apfd(shuffled["target"].tolist()))
        apfdcs.append(
            compute_apfdc(shuffled["target"].tolist(), shuffled["duration"].tolist())
        )
    return float(np.mean(apfds)), float(np.mean(apfdcs))


def rank_fastest_first(build_df: pd.DataFrame) -> pd.DataFrame:
    """
    Sorts candidate tests in ascending order of historical rolling duration
    (mean_duration_last5).
    """
    return build_df.sort_values(
        by="mean_duration_last5", ascending=True, kind="mergesort"
    )


def evaluate_rff_baseline(
    build_df: pd.DataFrame, n_seeds: int = 30
) -> tuple[float, float]:
    """
    Recent-Failure-First (RFF): sorts descending by short-term failure rate
    (hist_fail_rate_last5) with unbiased 30-seed Monte Carlo tie-breaking.
    """
    apfds, apfdcs = [], []
    for seed in range(n_seeds):
        shuffled = build_df.sample(frac=1.0, random_state=seed)
        rff_df = shuffled.sort_values(
            by="hist_fail_rate_last5", ascending=False, kind="mergesort"
        )
        apfds.append(compute_apfd(rff_df["target"].tolist()))
        apfdcs.append(
            compute_apfdc(rff_df["target"].tolist(), rff_df["duration"].tolist())
        )
    return float(np.mean(apfds)), float(np.mean(apfdcs))