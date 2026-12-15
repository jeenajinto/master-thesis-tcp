"""
explain_model.py

Executes RQ2 on Cloudify:
- Runs full 5-feature leave-one-feature-out ablation retraining.
- Computes exact game-theoretic TreeSHAP attributions across ALL held-out test rows.
- Saves real CSV output to reports/tables/table4_3_ablation_shap.csv.
"""

import sys
from pathlib import Path
import numpy as np
import pandas as pd
import shap

sys.path.append(str(Path(__file__).resolve().parents[2]))
from src.evaluation.metrics import compute_apfd, compute_apfdc
from src.models.ranker import FEATURE_COLS, train_lambdamart_ranker, compute_positive_propensity


def evaluate_subset(train_df, test_df, failing_builds, cols):
    ranker = train_lambdamart_ranker(train_df, feature_cols=cols)
    apfds, apfdcs = [], []

    for b_id in failing_builds:
        b_df = test_df[test_df["build_id"] == b_id].copy()
        raw_scores = ranker.predict(b_df[cols])
        pos_scores = compute_positive_propensity(raw_scores)

        if "mean_duration_last5" in cols:
            durs = b_df["mean_duration_last5"].to_numpy(dtype=float)
            d_min, d_max = float(durs.min()), float(durs.max())
            norm_dur = (durs - d_min) / (d_max - d_min) if d_max > d_min else np.zeros_like(durs)
            b_df["score"] = pos_scores / (1.0 + norm_dur)
        else:
            b_df["score"] = pos_scores

        ranked = b_df.sort_values(by="score", ascending=False, kind="mergesort")
        apfds.append(compute_apfd(ranked["target"].tolist()))
        apfdcs.append(compute_apfdc(ranked["target"].tolist(), ranked["duration"].tolist()))

    return float(np.mean(apfds)), float(np.mean(apfdcs))


def run_ablation_and_shap():
    data_path = Path("data/processed/cloudify_features.parquet")
    out_dir = Path("reports/tables")
    out_dir.mkdir(parents=True, exist_ok=True)

    df = pd.read_parquet(data_path).sort_values(by=["build_step"]).reset_index(drop=True)
    unique_builds = df["build_id"].unique()
    split_idx = int(len(unique_builds) * 0.8)

    train_df = df[df["build_id"].isin(set(unique_builds[:split_idx]))].copy()
    test_df = df[df["build_id"].isin(set(unique_builds[split_idx:]))].copy()

    test_fail_counts = test_df.groupby("build_id")["target"].sum()
    failing_builds = [
        b_id for b_id in test_fail_counts[test_fail_counts > 0].index
        if len(test_df[test_df["build_id"] == b_id]) >= 2
    ]

    full_apfd, full_apfdc = evaluate_subset(train_df, test_df, failing_builds, FEATURE_COLS)
    full_ranker = train_lambdamart_ranker(train_df, feature_cols=FEATURE_COLS)

    print(f"Computing exact TreeSHAP values across all {len(test_df):,} held-out test rows...")
    explainer = shap.TreeExplainer(full_ranker)
    shap_values = explainer.shap_values(test_df[FEATURE_COLS])
    mean_abs_shap = np.abs(shap_values).mean(axis=0)
    shap_shares = (mean_abs_shap / mean_abs_shap.sum()) * 100.0
    shap_map = dict(zip(FEATURE_COLS, zip(mean_abs_shap, shap_shares)))

    records = [
        {
            "configuration": "None (Full 5-Feature Model)",
            "mean_apfd": round(full_apfd, 4),
            "delta_apfd": 0.0000,
            "mean_apfdc": round(full_apfdc, 4),
            "delta_apfdc": 0.0000,
            "mean_abs_shap": np.nan,
            "shap_share_pct": np.nan,
        }
    ]

    print("\n" + "=" * 88)
    print(f"{'REMOVED FEATURE':<26} | {'APFD':<8} | {'Δ APFD':<9} | {'APFDc':<8} | {'Δ APFDc':<9} | {'SHAP %'}")
    print("=" * 88)

    for feat in FEATURE_COLS:
        sub_cols = [c for c in FEATURE_COLS if c != feat]
        ab_apfd, ab_apfdc = evaluate_subset(train_df, test_df, failing_builds, sub_cols)
        d_apfd = ab_apfd - full_apfd
        d_apfdc = ab_apfdc - full_apfdc
        s_val, s_pct = shap_map[feat]

        print(
            f"{feat:<26} | {ab_apfd:<8.4f} | {d_apfd:<+9.4f} | {ab_apfdc:<8.4f} | {d_apfdc:<+9.4f} | {s_pct:>6.2f}%"
        )
        records.append(
            {
                "configuration": feat,
                "mean_apfd": round(ab_apfd, 4),
                "delta_apfd": round(d_apfd, 4),
                "mean_apfdc": round(ab_apfdc, 4),
                "delta_apfdc": round(d_apfdc, 4),
                "mean_abs_shap": round(float(s_val), 4),
                "shap_share_pct": round(float(s_pct), 2),
            }
        )

    print("=" * 88)
    pd.DataFrame(records).to_csv(out_dir / "table4_3_ablation_shap.csv", index=False)
    print("Saved real CSV to reports/tables/table4_3_ablation_shap.csv")


if __name__ == "__main__":
    run_ablation_and_shap()