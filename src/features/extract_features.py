"""
extract_features.py

Computes strictly leak-free historical execution metadata features (b < t)
for Test Case Prioritization (TCP) without using current-build duration or outcomes.
"""

import argparse
from collections import defaultdict, deque
from pathlib import Path
import numpy as np
import pandas as pd


def normalize_input_schema(df: pd.DataFrame) -> pd.DataFrame:
    """
    Maps common RTPTorrent / parsed CSV column variants onto canonical
    columns: ['build_id', 'test_id', 'target', 'duration'].
    """
    df = df.copy()
    col_map = {}

    # 1. Build identifier
    for cand in ["build_id", "travisJobId", "job_id", "build_number", "build"]:
        if cand in df.columns:
            col_map[cand] = "build_id"
            break

    # 2. Test identifier
    for cand in ["test_id", "test_name", "testName", "name", "testcase"]:
        if cand in df.columns:
            col_map[cand] = "test_id"
            break

    # 3. Binary failure target
    for cand in ["target", "failed", "is_failed", "failure", "failures", "errors"]:
        if cand in df.columns:
            col_map[cand] = "target"
            break

    # 4. Execution duration
    for cand in ["duration", "execution_time", "time", "runtime"]:
        if cand in df.columns:
            col_map[cand] = "duration"
            break

    df = df.rename(columns=col_map)

    # Derive binary target if only string status/verdict column exists
    if "target" not in df.columns:
        for status_col in ["status", "verdict", "result", "outcome"]:
            if status_col in df.columns:
                s = df[status_col].astype(str).str.lower().str.strip()
                df["target"] = s.isin(["fail", "failed", "failure", "error", "errored", "1", "true"]).astype(int)
                break

    required_cols = {"build_id", "test_id", "target", "duration"}
    missing = required_cols - set(df.columns)
    if missing:
        raise ValueError(
            f"Missing required columns: {sorted(missing)}. Available columns: {list(df.columns)}"
        )

    df["target"] = (pd.to_numeric(df["target"], errors="coerce").fillna(0) > 0).astype(int)
    df["duration"] = pd.to_numeric(df["duration"], errors="coerce")
    return df


def extract_leak_free_features(df: pd.DataFrame) -> pd.DataFrame:
    """
    Processes builds sequentially in chronological order so that all features
    for build B_t depend exclusively on execution outcomes in builds b < t.

    Cold-start rules (first-seen test case at build B_t):
      - mean_duration_last5: median duration of strictly prior builds (b < t),
        or 1.0s on the initial build (never uses current-build duration).
      - hist_fail_rate_last5: 0.0
      - hist_fail_rate_last10: 0.0
      - consecutive_passes: -1 (distinguishes unseen tests from newly failed tests = 0)
      - recency: -1 (distinguishes unseen tests from tests run in the previous build = 1)
    """
    df = normalize_input_schema(df)

    # Filter corrupted or negative durations
    df = df[df["duration"].notna() & (df["duration"] >= 0)].reset_index(drop=True)

    # Chronological build order. RTPTorrent rows are NOT stored in time order,
    # so builds are ordered by Travis CI job ID, which Travis assigns in
    # increasing order over time. A stable sort keeps the test order inside
    # each build unchanged.
    if "build_step" not in df.columns:
        df = df.sort_values(by="build_id", kind="mergesort").reset_index(drop=True)
        unique_builds = df["build_id"].drop_duplicates().tolist()
        build_to_step = {b_id: idx for idx, b_id in enumerate(unique_builds)}
        df["build_step"] = df["build_id"].map(build_to_step)
    else:
        df = df.sort_values(by=["build_step"]).reset_index(drop=True)

    # Per-test causal state trackers (updated ONLY after a build is emitted)
    dur_hist_5 = defaultdict(lambda: deque(maxlen=5))
    fail_hist_5 = defaultdict(lambda: deque(maxlen=5))
    fail_hist_10 = defaultdict(lambda: deque(maxlen=10))
    consec_passes = defaultdict(int)
    last_seen_step = {}

    # Rolling history of prior build durations (b < t) for leak-free cold-start fallback
    prior_build_durations = deque(maxlen=5000)

    feature_rows = []

    for (build_step, build_id), b_df in df.groupby(["build_step", "build_id"], sort=False):
        if len(prior_build_durations) > 0:
            causal_fallback_dur = float(np.median(prior_build_durations))
        else:
            causal_fallback_dur = 1.0

        # 1. Read features strictly from prior state (b < t)
        for row in b_df.itertuples(index=False):
            tid = row.test_id
            is_seen = tid in last_seen_step

            if is_seen:
                mean_dur_5 = float(np.mean(dur_hist_5[tid]))
                fail_rate_5 = float(np.mean(fail_hist_5[tid]))
                fail_rate_10 = float(np.mean(fail_hist_10[tid]))
                c_passes = int(consec_passes[tid])
                rec = int(build_step - last_seen_step[tid])
            else:
                mean_dur_5 = causal_fallback_dur
                fail_rate_5 = 0.0
                fail_rate_10 = 0.0
                c_passes = -1
                rec = -1

            feature_rows.append(
                {
                    "build_step": int(build_step),
                    "build_id": build_id,
                    "test_id": tid,
                    "mean_duration_last5": mean_dur_5,
                    "hist_fail_rate_last5": fail_rate_5,
                    "hist_fail_rate_last10": fail_rate_10,
                    "consecutive_passes": c_passes,
                    "recency": rec,
                    "target": int(row.target),
                    "duration": float(row.duration),
                }
            )

        # 2. Update historical trackers AFTER all features for build B_t are extracted
        for row in b_df.itertuples(index=False):
            tid = row.test_id
            failed = int(row.target) > 0
            dur = float(row.duration)

            dur_hist_5[tid].append(dur)
            fail_hist_5[tid].append(1.0 if failed else 0.0)
            fail_hist_10[tid].append(1.0 if failed else 0.0)
            consec_passes[tid] = 0 if failed else (consec_passes[tid] + 1)
            last_seen_step[tid] = int(build_step)
            prior_build_durations.append(dur)

    return pd.DataFrame(feature_rows)


def main():
    parser = argparse.ArgumentParser(description="Extract leak-free TCP features.")
    parser.add_argument(
        "--input",
        type=str,
        default="data/processed/cloudify_clean.csv",
        help="Path to cleaned build log CSV or Parquet file.",
    )
    parser.add_argument(
        "--output",
        type=str,
        default="data/processed/cloudify_features.csv",
        help="Output path for leak-free feature dataset.",
    )
    args = parser.parse_args()

    in_path = Path(args.input)
    out_path = Path(args.output)
    out_path.parent.mkdir(parents=True, exist_ok=True)

    df_raw = pd.read_parquet(in_path) if in_path.suffix == ".parquet" else pd.read_csv(in_path)
    df_feat = extract_leak_free_features(df_raw)

    if out_path.suffix == ".parquet":
        df_feat.to_parquet(out_path, index=False)
    else:
        df_feat.to_csv(out_path, index=False)

    print(f"Saved {len(df_feat):,} leak-free rows to {out_path}")


if __name__ == "__main__":
    main()