"""
generate_ch4_figures.py

Generates all Chapter 4 high-resolution (300 DPI) figures directly from the
real empirical CSV outputs in reports/tables/:
  - reports/figures/fig4_1_baseline_comparison.png (from table4_1_within_project.csv)
  - reports/figures/fig4_2_latency_distribution.png (from table4_2_latency_raw.csv)
  - reports/figures/fig4_3_ablation_shap.png (from table4_3_ablation_shap.csv)
  - reports/figures/fig4_4_zero_shot_transfer.png (from table4_4_cross_project.csv)
"""

from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt


def generate_all_ch4_figures():
    tables_dir = Path("reports/tables")
    figs_dir = Path("reports/figures")
    figs_dir.mkdir(parents=True, exist_ok=True)

    plt.rcParams.update({
        "font.family": "sans-serif",
        "font.size": 10,
        "axes.titlesize": 12,
        "axes.titleweight": "bold",
        "axes.spines.top": False,
        "axes.spines.right": False,
    })

    # ------------------------------------------------------------------
    # Fig. 4.1: Within-Project APFD & APFDc Comparison (Cloudify, n=112)
    # ------------------------------------------------------------------
    df1 = pd.read_csv(tables_dir / "table4_1_within_project.csv")
    n_builds = len(pd.read_csv(tables_dir / "table4_2_latency_raw.csv"))
    labels_1 = [
        "Random\n(30-seed)",
        "Recent-Failure-\nFirst (RFF)",
        "Fastest-First\nHeuristic",
        "LightGBM LTR\n(No Cost)",
        "LightGBM Cost-\nAware (Ours)",
    ]
    x = np.arange(len(df1))
    w = 0.36

    fig, ax = plt.subplots(figsize=(9.5, 4.8), dpi=300)
    b1 = ax.bar(x - w / 2, df1["mean_apfd"], width=w, label="Mean APFD", color="#1E3A5F")
    b2 = ax.bar(x + w / 2, df1["mean_apfdc"], width=w, label="Mean APFDc", color="#D97706")

    for rect in b1:
        h = rect.get_height()
        ax.text(rect.get_x() + rect.get_width() / 2, h + 0.015, f"{h:.4f}", ha="center", va="bottom", fontsize=8.5, fontweight="bold")
    for rect in b2:
        h = rect.get_height()
        ax.text(rect.get_x() + rect.get_width() / 2, h + 0.015, f"{h:.4f}", ha="center", va="bottom", fontsize=8.5, fontweight="bold")

    ax.set_xticks(x)
    ax.set_xticklabels(labels_1)
    ax.set_ylim(0, 1.02)
    ax.set_ylabel("Score (0.0 – 1.0)")
    ax.set_title(f"Prioritization Performance Comparison on Cloudify Test Set (n = {n_builds} Failing Builds)")
    ax.yaxis.grid(True, linestyle="--", alpha=0.5)
    ax.set_axisbelow(True)
    ax.legend(frameon=True, loc="upper left")
    fig.tight_layout()
    fig.savefig(figs_dir / "fig4_1_baseline_comparison.png", dpi=300)
    plt.close(fig)

    # ------------------------------------------------------------------
    # Fig. 4.2: Real Per-Build Inference Latency Distribution (n=112)
    # ------------------------------------------------------------------
    df2 = pd.read_csv(tables_dir / "table4_2_latency_raw.csv")
    lat = df2["latency_ms"].to_numpy()
    mean_lat = float(np.mean(lat))
    p95_lat = float(np.percentile(lat, 95))

    # Plot main distribution (<= 10 ms) and annotate any single cold-cache outlier
    in_budget = lat[lat <= 10.0]
    outliers = lat[lat > 10.0]

    fig, ax = plt.subplots(figsize=(9.0, 4.5), dpi=300)
    ax.hist(in_budget, bins=16, color="#1F7A6E", edgecolor="white", alpha=0.92)
    ax.axvline(mean_lat, color="#1E3A5F", linestyle="-", linewidth=2.0, label=f"Mean Latency ({mean_lat:.3f} ms)")
    ax.axvline(p95_lat, color="#D97706", linestyle="-.", linewidth=1.8, label=f"95th Percentile ({p95_lat:.3f} ms)")
    ax.axvline(5.0, color="#B91C1C", linestyle="--", linewidth=2.0, label="Real-Time CI/CD Target (5.00 ms)")

    if len(outliers) > 0:
        ax.text(
            0.98, 0.72,
            f"Note: {len(outliers)} build(s) above 10 ms omitted from x-axis\n(max {lat.max():.2f} ms); {int((lat < 5.0).sum())} of {len(lat)} builds under 5.00 ms",
            transform=ax.transAxes, ha="right", va="top", fontsize=8.5,
            bbox=dict(boxstyle="round,pad=0.35", facecolor="#F8FAFC", edgecolor="#CBD5E1"),
        )

    ax.set_xlabel("End-to-End Build Ranking Latency (milliseconds)")
    ax.set_ylabel("Number of Builds")
    ax.set_title(f"Measured Per-Build CPU Inference Latency Across Cloudify Test Builds (n = {len(lat)})")
    ax.yaxis.grid(True, linestyle="--", alpha=0.5)
    ax.set_axisbelow(True)
    ax.legend(frameon=True, loc="upper right")
    fig.tight_layout()
    fig.savefig(figs_dir / "fig4_2_latency_distribution.png", dpi=300)
    plt.close(fig)

    # ------------------------------------------------------------------
    # Fig. 4.3: TreeSHAP Share vs. Leave-One-Feature-Out Ablation
    # ------------------------------------------------------------------
    df3 = pd.read_csv(tables_dir / "table4_3_ablation_shap.csv")
    sub3 = df3[df3["configuration"] != "None (Full 5-Feature Model)"].copy()
    sub3 = sub3.sort_values(by="shap_share_pct", ascending=True)

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.5, 4.4), dpi=300, sharey=True)
    y = np.arange(len(sub3))

    b_shap = ax1.barh(y, sub3["shap_share_pct"], color="#5B21B6", height=0.58)
    for rect in b_shap:
        val = rect.get_width()
        ax1.text(val + 1.0, rect.get_y() + rect.get_height() / 2, f"{val:.2f}%", va="center", fontsize=8.5, fontweight="bold")
    ax1.set_yticks(y)
    ax1.set_yticklabels(sub3["configuration"])
    ax1.set_xlim(0, 56)
    ax1.set_xlabel("Global TreeSHAP Attribution Share (%)")
    ax1.set_title("(a) Game-Theoretic TreeSHAP Importance")
    ax1.xaxis.grid(True, linestyle="--", alpha=0.5)
    ax1.set_axisbelow(True)

    b_abl = ax2.barh(y, sub3["delta_apfdc"], color="#B45309", height=0.58)
    ax2.axvline(0, color="#334155", linewidth=1.0)
    for rect in b_abl:
        val = rect.get_width()
        offset = -0.002 if val < 0 else 0.002
        ha = "right" if val < 0 else "left"
        ax2.text(val + offset, rect.get_y() + rect.get_height() / 2, f"{val:+.4f}", va="center", ha=ha, fontsize=8.5, fontweight="bold")
    ax2.set_xlim(-0.052, 0.018)
    ax2.set_xlabel("Cost Efficiency Change upon Removal (Δ APFDc)")
    ax2.set_title("(b) Leave-One-Feature-Out APFDc Impact")
    ax2.xaxis.grid(True, linestyle="--", alpha=0.5)
    ax2.set_axisbelow(True)

    fig.tight_layout()
    fig.savefig(figs_dir / "fig4_3_ablation_shap.png", dpi=300)
    plt.close(fig)

    # ------------------------------------------------------------------
    # Fig. 4.4: Zero-Shot Cross-Project Transfer (Cloudify -> Graylog2)
    # ------------------------------------------------------------------
    df4 = pd.read_csv(tables_dir / "table4_4_cross_project.csv")
    labels_4 = [
        "Random\n(30-seed)",
        "Recent-Failure-\nFirst (RFF)",
        "Fastest-First\nHeuristic",
        "Zero-Shot LTR\n(Raw Dur.)",
        "Zero-Shot LTR\n(Min-Max)",
        "Zero-Shot LTR\n(Log-Dur.)",
    ]
    x4 = np.arange(len(df4))

    fig, ax = plt.subplots(figsize=(10.2, 4.8), dpi=300)
    r1 = ax.bar(x4 - w / 2, df4["mean_apfd"], width=w, label="Mean APFD", color="#1E3A5F")
    r2 = ax.bar(x4 + w / 2, df4["mean_apfdc"], width=w, label="Mean APFDc", color="#0F766E")

    for rect in r1:
        h = rect.get_height()
        ax.text(rect.get_x() + rect.get_width() / 2, h + 0.015, f"{h:.4f}", ha="center", va="bottom", fontsize=8.0, fontweight="bold")
    for rect in r2:
        h = rect.get_height()
        ax.text(rect.get_x() + rect.get_width() / 2, h + 0.015, f"{h:.4f}", ha="center", va="bottom", fontsize=8.0, fontweight="bold")

    ax.set_xticks(x4)
    ax.set_xticklabels(labels_4)
    ax.set_ylim(0, 1.0)
    ax.set_ylabel("Score (0.0 – 1.0)")
    ax.set_title("Zero-Shot Cross-Project Transfer: Cloudify → Graylog2 (n = 263 Failing Builds)")
    ax.yaxis.grid(True, linestyle="--", alpha=0.5)
    ax.set_axisbelow(True)
    ax.legend(frameon=True, loc="upper left")
    fig.tight_layout()
    fig.savefig(figs_dir / "fig4_4_zero_shot_transfer.png", dpi=300)
    plt.close(fig)

    print("Successfully generated all 4 real Chapter 4 figures in reports/figures/!")


if __name__ == "__main__":
    generate_all_ch4_figures()