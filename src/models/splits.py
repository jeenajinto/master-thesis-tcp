"""
splits.py

Chronological train/test split shared by RQ1, RQ2 and RQ3.

Builds are taken in time order (build_step, from Travis CI job IDs). All
training builds come strictly before all test builds, so no future build
is ever used for training.

SPLIT_MODE:
  - "failing_builds": cut at the point in time where 80% of all failing
    builds lie before it (default). Keeps enough failing builds in the test
    period for statistical testing.
  - "all_builds": cut after the first 80% of all builds.
"""

import numpy as np
import pandas as pd

SPLIT_MODE = "failing_builds"
SPLIT_RATIO = 0.8


def chronological_split(df: pd.DataFrame, mode: str = SPLIT_MODE, ratio: float = SPLIT_RATIO):
    df = df.sort_values(by=["build_step"], kind="mergesort").reset_index(drop=True)
    unique_builds = df["build_id"].unique()

    if mode == "all_builds":
        split_idx = int(len(unique_builds) * ratio)
    elif mode == "failing_builds":
        build_fails = df.groupby("build_id", sort=False)["target"].sum().reindex(unique_builds) > 0
        cum_share = np.cumsum(build_fails.to_numpy()) / build_fails.sum()
        split_idx = int(np.searchsorted(cum_share, ratio)) + 1
    else:
        raise ValueError(f"Unknown split mode: {mode}")

    train_builds = set(unique_builds[:split_idx])
    train_df = df[df["build_id"].isin(train_builds)].copy()
    test_df = df[~df["build_id"].isin(train_builds)].copy()
    return train_df, test_df, split_idx, len(unique_builds)
