import os
import matplotlib.pyplot as plt
import matplotlib.patches as patches

os.makedirs("reports/figures", exist_ok=True)
plt.rcParams["font.family"] = "Times New Roman"

fig, ax = plt.subplots(figsize=(9.5, 4.8), dpi=300)
ax.set_xlim(0, 12)
ax.set_ylim(0, 6.2)
ax.axis("off")

def stage_box(x, y, w, h, title, body, header_col="#1B365D", fill_col="#F4F6F9"):
    # Outer container
    outer = patches.FancyBboxPatch(
        (x, y), w, h, boxstyle="round,pad=0.06,rounding_size=0.14",
        facecolor=fill_col, edgecolor=header_col, linewidth=1.4
    )
    ax.add_patch(outer)
    # Header bar
    hdr_h = 0.52
    hdr = patches.FancyBboxPatch(
        (x, y + h - hdr_h), w, hdr_h, boxstyle="round,pad=0.06,rounding_size=0.12",
        facecolor=header_col, edgecolor=header_col, linewidth=1.0
    )
    ax.add_patch(hdr)
    ax.text(x + w / 2, y + h - hdr_h / 2, title, ha="center", va="center",
            color="white", fontsize=9.5, fontweight="bold")
    ax.text(x + w / 2, y + (h - hdr_h) / 2, body, ha="center", va="center",
            color="#111111", fontsize=8.6, linespacing=1.35)

# Top row: 4 main stages
stage_box(
    0.25, 2.5, 2.55, 3.1,
    "1. Leak-Free Feature Engine",
    "Causal Window (B < t)\nZero Instrumentation\n--------------------\n• mean_duration_last5\n• hist_fail_rate_last5\n• hist_fail_rate_last10\n• consecutive_passes\n• recency",
    header_col="#1B365D", fill_col="#EBF1F6"
)

stage_box(
    3.25, 2.5, 2.55, 3.1,
    "2. Pairwise LTR Ranker",
    "Query Grouping by Build\nLightGBM LambdaMART\n--------------------\n• 100 Boosted Trees\n• Pairwise NDCG Gradients\n• Handles <0.3% Sparsity\n• Outputs Propensity y_hat",
    header_col="#117864", fill_col="#E8F8F5"
)

stage_box(
    6.25, 2.5, 2.55, 3.1,
    "3. Cost-Aware Scaling",
    "Two-Tier Runtime Fusion\n--------------------\nScore = y_hat / (dur + eps)\n\n• Balances APFD & APFDc\n• Prioritizes Fast Failures\n• Latency: 3.76 ms/build",
    header_col="#B9770E", fill_col="#FEF9E7"
)

stage_box(
    9.25, 2.5, 2.50, 3.1,
    "4. Prioritized CI Queue",
    "Fail-Fast Execution Order\n--------------------\n1. High-Risk Fast Tests\n2. Moderate-Risk Tests\n3. Stable Long Suites\n\nEarly Developer Feedback",
    header_col="#2E4053", fill_col="#F2F4F4"
)

# Bottom row: Cross-cutting modules (Explainability & Zero-Shot Transfer)
stage_box(
    1.5, 0.35, 4.1, 1.55,
    "TreeSHAP Explainability Module",
    "Exact Game-Theoretic Attribution: F(x) = phi_0 + sum(phi_k)\nAudits feature contributions (87.7% streak + duration dominance)",
    header_col="#5B2C6F", fill_col="#F5EEF8"
)

stage_box(
    6.4, 0.35, 4.1, 1.55,
    "Zero-Shot Cross-Project Normalization",
    "Within-Build Min-Max Runtime Scaling: d_norm in [0, 1]\nEnables Cloudify -> Graylog2 transfer without retraining",
    header_col="#78281F", fill_col="#FDEDEC"
)

# Connecting arrows
arrow_kw = dict(arrowstyle="->", color="#1B365D", lw=1.6)
ax.annotate("", xy=(3.18, 4.05), xytext=(2.87, 4.05), arrowprops=arrow_kw)
ax.annotate("", xy=(6.18, 4.05), xytext=(5.87, 4.05), arrowprops=arrow_kw)
ax.annotate("", xy=(9.18, 4.05), xytext=(8.87, 4.05), arrowprops=arrow_kw)

dash_kw = dict(arrowstyle="->", color="#5B2C6F", lw=1.3, linestyle="--")
ax.annotate("", xy=(4.3, 2.43), xytext=(3.8, 1.98), arrowprops=dash_kw)

dash_kw2 = dict(arrowstyle="->", color="#78281F", lw=1.3, linestyle="--")
ax.annotate("", xy=(7.5, 2.43), xytext=(8.1, 1.98), arrowprops=dash_kw2)

ax.set_title("Proposed Dynamic and Cost-Aware Machine Learning TCP Architecture",
             fontsize=12.5, fontweight="bold", pad=6)

plt.tight_layout()
plt.savefig("reports/figures/fig2_1_architecture.png", dpi=300, bbox_inches="tight")
plt.close()
print("Saved reports/figures/fig2_1_architecture.png!")
