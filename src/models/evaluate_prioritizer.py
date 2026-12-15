"""
evaluate_prioritizer.py

Evaluates RQ1 on Cloudify using strictly leak-free features:
- Benchmarks Random (30-seed Monte Carlo), Fastest-First, Recent-Failure-First (RFF),
  Unweighted LightGBM LTR, and Cost-Aware LightGBM LTR (Normalized).
- Computes Wilcoxon signed-rank p-values and 95% bootstrap confidence intervals.
- Profiles per-build CPU inference latency after a 10-build warm-up pass.
- Saves real CSV outputs to reports/tables/table4_1_within_project.csv and
  reports/tables/table4_2_latency_raw.csv.
"""

import sys
import time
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


def bootstrap_ci(values: list[float], n_boot: int = 1000, seed: int = 42) -> tuple[float, float]:
    rng = np.random.default_rng(seed)
    arr = np.asarray(values, dtype=float)
    means = [float(np.mean(rng.choice(arr, size=len(arr), replace=True))) for _ in range(n_boot)]
    return float(np.percentile(means, 2.5)), float(np.percentile(means, 97.5))


def run_evaluation():
    data_path = Path("data/processed/cloudify_features.parquet")
    out_dir = Path("reports/tables")
    out_dir.mkdir(parents=True, exist_ok=True)

    print(f"Loading leak-free feature dataset from: {data_path} ...")
    df = pd.read_parquet(data_path).sort_values(by=["build_step"]).reset_index(drop=True)

    unique_builds = df["build_id"].unique()
    total_builds = len(unique_builds)
    build_fail_counts = df.groupby("build_id")["target"].sum()
    failing_builds_total = int((build_fail_counts > 0).sum())

    split_idx = int(total_builds * 0.8)
    train_builds = set(unique_builds[:split_idx])
    test_builds = set(unique_builds[split_idx:])

    train_df = df[df["build_id"].isin(train_builds)].copy()
    test_df = df[df["build_id"].isin(test_builds)].copy()

    print(f"Total builds: {total_builds:,} | Total failing builds: {failing_builds_total}")
    print(f"Train rows: {len(train_df):,} | Test rows: {len(test_df):,}")

    ranker = train_lambdamart_ranker(train_df, feature_cols=FEATURE_COLS)

    test_fail_counts = test_df.groupby("build_id")["target"].sum()
    test_failing_builds = [
        b_id for b_id in test_fail_counts[test_fail_counts > 0].index
        if len(test_df[test_df["build_id"] == b_id]) >= 2
    ]
    print(f"Evaluating strategies on {len(test_failing_builds)} held-out failing builds...")

    # 10-build warm-up pass prior to latency profiling
    for b_id in test_failing_builds[:10]:
        b_df = test_df[test_df["build_id"] == b_id]
        _ = score_build(ranker, b_df, FEATURE_COLS, scaling_mode="in_project_norm")

    metrics = {
        "Random Ordering (30-seed avg.)": {"apfd": [], "apfdc": []},
        "Recent-Failure-First (RFF)": {"apfd": [], "apfdc": []},
        "Fastest-First Heuristic": {"apfd": [], "apfdc": []},
        "LightGBM LTR (No Cost Scaling)": {"apfd": [], "apfdc": []},
        "LightGBM Cost-Aware LTR (Proposed)": {"apfd": [], "apfdc": []},
    }
    latency_records = []

    for b_id in test_failing_builds:
        b_df = test_df[test_df["build_id"] == b_id].copy()

        # Random (30 seeds)
        r_apfd, r_apfdc = evaluate_random_baseline(b_df, n_seeds=30)
        metrics["Random Ordering (30-seed avg.)"]["apfd"].append(r_apfd)
        metrics["Random Ordering (30-seed avg.)"]["apfdc"].append(r_apfdc)

        # RFF (30-seed unbiased tie-breaking)
        rff_apfd, rff_apfdc = evaluate_rff_baseline(b_df, n_seeds=30)
        metrics["Recent-Failure-First (RFF)"]["apfd"].append(rff_apfd)
        metrics["Recent-Failure-First (RFF)"]["apfdc"].append(rff_apfdc)

        # Fastest-First
        ff_df = rank_fastest_first(b_df)
        metrics["Fastest-First Heuristic"]["apfd"].append(compute_apfd(ff_df["target"].tolist()))
        metrics["Fastest-First Heuristic"]["apfdc"].append(
            compute_apfdc(ff_df["target"].tolist(), ff_df["duration"].tolist())
        )

        # LightGBM LTR (Unweighted / No Cost Scaling)
        unw_df = score_build(ranker, b_df, FEATURE_COLS, scaling_mode="unweighted")
        metrics["LightGBM LTR (No Cost Scaling)"]["apfd"].append(
            compute_apfd(unw_df["target"].tolist())
        )
        metrics["LightGBM LTR (No Cost Scaling)"]["apfdc"].append(
            compute_apfdc(unw_df["target"].tolist(), unw_df["duration"].tolist())
        )

        # LightGBM Cost-Aware LTR (Proposed) + Wall-Clock Latency Measurement
        t0 = time.perf_counter()
        prop_df = score_build(ranker, b_df, FEATURE_COLS, scaling_mode="in_project_norm")
        t1 = time.perf_counter()
        lat_ms = (t1 - t0) * 1000.0
        latency_records.append(
            {"build_id": b_id, "num_tests": len(b_df), "latency_ms": round(lat_ms, 4)}
        )

        metrics["LightGBM Cost-Aware LTR (Proposed)"]["apfd"].append(
            compute_apfd(prop_df["target"].tolist())
        )
        metrics["LightGBM Cost-Aware LTR (Proposed)"]["apfdc"].append(
            compute_apfdc(prop_df["target"].tolist(), prop_df["duration"].tolist())
        )

    prop_apfds = metrics["LightGBM Cost-Aware LTR (Proposed)"]["apfd"]
    prop_apfdcs = metrics["LightGBM Cost-Aware LTR (Proposed)"]["apfdc"]

    rows = []
    print("\n" + "=" * 96)
    print(f"{'PRIORITIZATION STRATEGY':<36} | {'APFD':<8} | {'APFD 95% CI':<17} | {'APFDc':<8} | {'p-val (APFD)'}")
    print("=" * 96)

    for name, vals in metrics.items():
        m_apfd = float(np.mean(vals["apfd"]))
        sd_apfd = float(np.std(vals["apfd"], ddof=1))
        med_apfd = float(np.median(vals["apfd"]))
        ci_low, ci_high = bootstrap_ci(vals["apfd"])

        m_apfdc = float(np.mean(vals["apfdc"]))
        sd_apfdc = float(np.std(vals["apfdc"], ddof=1))
        med_apfdc = float(np.median(vals["apfdc"]))
        cic_low, cic_high = bootstrap_ci(vals["apfdc"])

        if name == "LightGBM Cost-Aware LTR (Proposed)":
            p_apfd, p_apfdc = np.nan, np.nan
            p_str = "Reference"
        else:
            _, p_apfd = wilcoxon(prop_apfds, vals["apfd"])
            _, p_apfdc = wilcoxon(prop_apfdcs, vals["apfdc"])
            p_str = f"{p_apfd:.2e}"

        print(
            f"{name:<36} | {m_apfd:<8.4f} | [{ci_low:.4f}, {ci_high:.4f}] | {m_apfdc:<8.4f} | {p_str}"
        )
        rows.append(
            {
                "strategy": name,
                "mean_apfd": round(m_apfd, 4),
                "std_apfd": round(sd_apfd, 4),
                "median_apfd": round(med_apfd, 4),
                "ci95_apfd_low": round(ci_low, 4),
                "ci95_apfd_high": round(ci_high, 4),
                "mean_apfdc": round(m_apfdc, 4),
                "std_apfdc": round(sd_apfdc, 4),
                "median_apfdc": round(med_apfdc, 4),
                "ci95_apfdc_low": round(cic_low, 4),
                "ci95_apfdc_high": round(cic_high, 4),
                "wilcoxon_p_apfd": p_apfd,
                "wilcoxon_p_apfdc": p_apfdc,
            }
        )

    print("=" * 96)
    pd.DataFrame(rows).to_csv(out_dir / "table4_1_within_project.csv", index=False)

    lat_df = pd.DataFrame(latency_records)
    lat_df.to_csv(out_dir / "table4_2_latency_raw.csv", index=False)
    print(
        f"Latency (ms/build) -> Mean: {lat_df['latency_ms'].mean():.3f} | "
        f"Median: {lat_df['latency_ms'].median():.3f} | "
        f"P95: {np.percentile(lat_df['latency_ms'], 95):.3f} | "
        f"Max: {lat_df['latency_ms'].max():.3f}"
    )
    print("Saved real CSVs to reports/tables/table4_1_within_project.csv and table4_2_latency_raw.csv")


if __name__ == "__main__":
    run_evaluation()