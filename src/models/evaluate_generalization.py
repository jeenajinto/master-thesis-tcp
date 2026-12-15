"""
evaluate_generalization.py

Evaluates RQ3 (Zero-Shot Cross-Project Generalization from Cloudify to Graylog2):
- Trains strictly on the 80% Cloudify training split (matching RQ1/RQ2) so zero
  future or target data is used.
- Benchmarks Random, RFF, Fastest-First, Raw Duration Transfer, Min-Max Normalized
  Transfer, and Log-Duration Scaled Transfer on Graylog2 failing builds.
- Saves real CSV output to reports/tables/table4_4_cross_project.csv.
"""

import sys
from pathlib import Path
import numpy as np
import pandas as pd
from scipy.stats import wilcoxon

sys.path.append(str(Path(__file__).resolve().parents[2]))
from src.evaluation.metrics import compute_apfd, compute_apfdc
from src.models.ranker import FEATURE_COLS, train_lambdamart_ranker, score_build
from src.models.baselines import (
    evaluate_random_baseline,
    rank_fastest_first,
    evaluate_rff_baseline,
)


def run_generalization():
    cloudify_path = Path("data/processed/cloudify_features.parquet")
    graylog_path = Path("data/processed/graylog_features.parquet")
    out_dir = Path("reports/tables")
    out_dir.mkdir(parents=True, exist_ok=True)

    df_cloudify = pd.read_parquet(cloudify_path).sort_values(by=["build_step"]).reset_index(drop=True)
    unique_c_builds = df_cloudify["build_id"].unique()
    train_c_builds = set(unique_c_builds[: int(len(unique_c_builds) * 0.8)])
    train_df = df_cloudify[df_cloudify["build_id"].isin(train_c_builds)].copy()

    print(f"Training source LightGBM ranker on {len(train_df):,} Cloudify rows (80% split)...")
    ranker = train_lambdamart_ranker(train_df, feature_cols=FEATURE_COLS)

    df_graylog = pd.read_parquet(graylog_path).sort_values(by=["build_step"]).reset_index(drop=True)
    g_fail_counts = df_graylog.groupby("build_id")["target"].sum()
    failing_g_builds = [
        b_id for b_id in g_fail_counts[g_fail_counts > 0].index
        if len(df_graylog[df_graylog["build_id"] == b_id]) >= 2
    ]
    print(f"Evaluating zero-shot transfer on {len(failing_g_builds)} failing Graylog2 builds...")

    strategies = {
        "Random Baseline (30-seed avg.)": {"apfd": [], "apfdc": []},
        "Recent-Failure-First (RFF)": {"apfd": [], "apfdc": []},
        "Fastest-First Heuristic": {"apfd": [], "apfdc": []},
        "Cross-Project LTR (Raw Duration)": {"apfd": [], "apfdc": []},
        "Cross-Project LTR (Min-Max Norm)": {"apfd": [], "apfdc": []},
        "Cross-Project LTR (Log-Duration)": {"apfd": [], "apfdc": []},
    }

    for b_id in failing_g_builds:
        b_df = df_graylog[df_graylog["build_id"] == b_id].copy()

        r_apfd, r_apfdc = evaluate_random_baseline(b_df, n_seeds=30)
        strategies["Random Baseline (30-seed avg.)"]["apfd"].append(r_apfd)
        strategies["Random Baseline (30-seed avg.)"]["apfdc"].append(r_apfdc)

        rff_apfd, rff_apfdc = evaluate_rff_baseline(b_df, n_seeds=30)
        strategies["Recent-Failure-First (RFF)"]["apfd"].append(rff_apfd)
        strategies["Recent-Failure-First (RFF)"]["apfdc"].append(rff_apfdc)

        ff_df = rank_fastest_first(b_df)
        strategies["Fastest-First Heuristic"]["apfd"].append(compute_apfd(ff_df["target"].tolist()))
        strategies["Fastest-First Heuristic"]["apfdc"].append(
            compute_apfdc(ff_df["target"].tolist(), ff_df["duration"].tolist())
        )

        for label, mode in [
            ("Cross-Project LTR (Raw Duration)", "raw_duration"),
            ("Cross-Project LTR (Min-Max Norm)", "in_project_norm"),
            ("Cross-Project LTR (Log-Duration)", "cross_project_log"),
        ]:
            ranked = score_build(ranker, b_df, FEATURE_COLS, scaling_mode=mode)
            strategies[label]["apfd"].append(compute_apfd(ranked["target"].tolist()))
            strategies[label]["apfdc"].append(
                compute_apfdc(ranked["target"].tolist(), ranked["duration"].tolist())
            )

    log_apfds = strategies["Cross-Project LTR (Log-Duration)"]["apfd"]
    log_apfdcs = strategies["Cross-Project LTR (Log-Duration)"]["apfdc"]

    rows = []
    print("\n" + "=" * 92)
    print(f"{'EVALUATION STRATEGY (RQ3 - GRAYLOG2)':<38} | {'APFD':<8} | {'MED APFD':<8} | {'APFDc':<8} | {'MED APFDc'}")
    print("=" * 92)

    for name, vals in strategies.items():
        m_apfd = float(np.mean(vals["apfd"]))
        med_apfd = float(np.median(vals["apfd"]))
        m_apfdc = float(np.mean(vals["apfdc"]))
        med_apfdc = float(np.median(vals["apfdc"]))

        if name == "Cross-Project LTR (Log-Duration)":
            p_apfd, p_apfdc = np.nan, np.nan
        else:
            _, p_apfd = wilcoxon(log_apfds, vals["apfd"])
            _, p_apfdc = wilcoxon(log_apfdcs, vals["apfdc"])

        print(f"{name:<38} | {m_apfd:<8.4f} | {med_apfd:<8.4f} | {m_apfdc:<8.4f} | {med_apfdc:<8.4f}")
        rows.append(
            {
                "strategy": name,
                "mean_apfd": round(m_apfd, 4),
                "median_apfd": round(med_apfd, 4),
                "mean_apfdc": round(m_apfdc, 4),
                "median_apfdc": round(med_apfdc, 4),
                "wilcoxon_p_apfd": p_apfd,
                "wilcoxon_p_apfdc": p_apfdc,
            }
        )

    print("=" * 92)
    pd.DataFrame(rows).to_csv(out_dir / "table4_4_cross_project.csv", index=False)
    print("Saved real CSV to reports/tables/table4_4_cross_project.csv")


if __name__ == "__main__":
    run_generalization()