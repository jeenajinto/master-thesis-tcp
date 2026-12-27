import os
import matplotlib.pyplot as plt
import matplotlib.patches as patches

os.makedirs("reports/figures", exist_ok=True)
plt.rcParams["font.family"] = "Times New Roman"

# =========================================================
# FIGURE 2.1: System Architecture (Updated)
# =========================================================
fig, ax = plt.subplots(figsize=(9.5, 4.8), dpi=300)
ax.set_xlim(0, 12)
ax.set_ylim(0, 6.2)
ax.axis("off")

def stage_box(x, y, w, h, title, body, header_col="#1B365D", fill_col="#F4F6F9"):
    outer = patches.FancyBboxPatch(
        (x, y), w, h, boxstyle="round,pad=0.06,rounding_size=0.14",
        facecolor=fill_col, edgecolor=header_col, linewidth=1.4
    )
    ax.add_patch(outer)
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
    "Two-Tier Runtime Fusion\n--------------------\nScore = y_hat / (dur + eps)\n\n• Balances APFD & APFDc\n• Prioritizes Fast Failures\n• Latency: 3.88 ms/build",
    header_col="#B9770E", fill_col="#FEF9E7"
)

stage_box(
    9.25, 2.5, 2.50, 3.1,
    "4. Prioritized CI Queue",
    "Fail-Fast Execution Order\n--------------------\n1. High-Risk Fast Tests\n2. Moderate-Risk Tests\n3. Stable Long Suites\n\nEarly Developer Feedback",
    header_col="#2E4053", fill_col="#F2F4F4"
)

# Bottom row: Cross-cutting modules
stage_box(
    1.5, 0.35, 4.1, 1.55,
    "TreeSHAP Explainability Module",
    "Exact Game-Theoretic Attribution: F(x) = phi_0 + sum(phi_k)\nAudits feature contributions (87.6% streak + duration dominance)",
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


# =========================================================
# FIGURE 3.1: Chronological Data Partitioning (Updated)
# =========================================================
fig, ax = plt.subplots(figsize=(9.2, 4.6), dpi=300)
ax.set_xlim(0, 11.5)
ax.set_ylim(0, 6.0)
ax.axis("off")

def draw_node(x, y, w, h, title, desc, bg="#F4F6F9", border="#1B365D", title_bg=None):
    box = patches.FancyBboxPatch(
        (x, y), w, h, boxstyle="round,pad=0.05,rounding_size=0.12",
        facecolor=bg, edgecolor=border, linewidth=1.35
    )
    ax.add_patch(box)
    if title_bg:
        th = 0.44
        tbox = patches.FancyBboxPatch(
            (x, y + h - th), w, th, boxstyle="round,pad=0.05,rounding_size=0.10",
            facecolor=title_bg, edgecolor=title_bg, linewidth=1.0
        )
        ax.add_patch(tbox)
        ax.text(x + w / 2, y + h - th / 2, title, ha="center", va="center",
                color="white", fontsize=9.2, fontweight="bold")
        ax.text(x + w / 2, y + (h - th) / 2, desc, ha="center", va="center",
                color="#111111", fontsize=8.4, linespacing=1.3)
    else:
        ax.text(x + w / 2, y + h * 0.68, title, ha="center", va="center",
                color=border, fontsize=9.2, fontweight="bold")
        ax.text(x + w / 2, y + h * 0.30, desc, ha="center", va="center",
                color="#111111", fontsize=8.3, linespacing=1.25)

# Cloudify Branch (Top)
draw_node(0.25, 3.3, 2.5, 2.1,
          "RTPTorrent: Cloudify",
          "295,132 Test Executions\nFailure Rate: 0.21%\nCausal Window (B < t)",
          bg="#EBF1F6", border="#1B365D", title_bg="#1B365D")

draw_node(3.25, 4.25, 2.5, 1.15,
          "Train Set (First 80%)",
          "235,216 Executions\nFits LightGBM LambdaMART",
          bg="#E8F8F5", border="#117864")

draw_node(3.25, 2.85, 2.5, 1.15,
          "Test Set (Final 20%)",
          "59,916 Executions\n96 Held-Out Failing Builds",
          bg="#FEF9E7", border="#B9770E")

draw_node(6.3, 4.25, 2.35, 1.15,
          "Trained Ranker",
          "100 Trees, 31 Leaves\nCost Scaling: y_hat / dur",
          bg="#E8F8F5", border="#117864")

draw_node(9.05, 2.85, 2.2, 2.55,
          "RQ1 & RQ2 Eval",
          "• APFD & APFDc\n• Latency (<5 ms)\n• 5-Feature Ablation\n• TreeSHAP Audit",
          bg="#F5EEF8", border="#5B2C6F", title_bg="#5B2C6F")

# Graylog2 Branch (Bottom)
draw_node(0.25, 0.45, 2.5, 2.1,
          "RTPTorrent: Graylog2",
          "1,373,749 Executions\nFailure Rate: 0.03%\n263 Failing Builds",
          bg="#FDEDEC", border="#78281F", title_bg="#78281F")

draw_node(3.25, 0.45, 2.5, 2.1,
          "Within-Build Scaling",
          "Min-Max Duration Norm\nd_norm in [0, 1]\nZero Target Retraining",
          bg="#FEF9E7", border="#B9770E", title_bg="#B9770E")

draw_node(6.3, 0.45, 4.95, 2.1,
          "RQ3: Zero-Shot Cross-Project Generalization",
          "Evaluates Cloudify-trained model directly on 263 unseen Graylog2 builds\nCompares Random vs. Raw Duration vs. Normalized Duration (APFD & APFDc)",
          bg="#EBF1F6", border="#1B365D", title_bg="#1B365D")

# Arrows
akw = dict(arrowstyle="->", color="#1B365D", lw=1.5)
ax.annotate("", xy=(3.18, 4.82), xytext=(2.82, 4.55), arrowprops=akw)
ax.annotate("", xy=(3.18, 3.42), xytext=(2.82, 4.05), arrowprops=akw)
ax.annotate("", xy=(6.23, 4.82), xytext=(5.82, 4.82), arrowprops=akw)
ax.annotate("", xy=(8.98, 4.45), xytext=(8.72, 4.75), arrowprops=akw)
ax.annotate("", xy=(8.98, 3.42), xytext=(5.82, 3.42), arrowprops=akw)

# Zero-shot transfer arrow
zkw = dict(arrowstyle="->", color="#78281F", lw=1.6, linestyle="--")
ax.annotate("", xy=(7.48, 2.62), xytext=(7.48, 4.18), arrowprops=zkw)
ax.text(7.62, 3.12, "Zero-Shot\nTransfer", fontsize=8.2, fontweight="bold", color="#78281F")

# Graylog arrows
ax.annotate("", xy=(3.18, 1.50), xytext=(2.82, 1.50), arrowprops=akw)
ax.annotate("", xy=(6.23, 1.50), xytext=(5.82, 1.50), arrowprops=akw)

ax.set_title("Chronological Data Partitioning and Experimental Evaluation Pipeline",
             fontsize=12.5, fontweight="bold", pad=6)

plt.tight_layout()
plt.savefig("reports/figures/fig3_1_experimental_pipeline.png", dpi=300, bbox_inches="tight")
plt.close()
print("Saved reports/figures/fig3_1_experimental_pipeline.png!")


# =========================================================
# FIGURE 5.1: Operational CI/CD Integration (Updated)
# =========================================================
fig, ax = plt.subplots(figsize=(9.4, 4.6), dpi=300)
ax.set_xlim(0, 12)
ax.set_ylim(0, 6.0)
ax.axis("off")

def draw_box(x, y, w, h, title, body, hdr_col="#1B365D", bg_col="#F4F6F9"):
    box = patches.FancyBboxPatch(
        (x, y), w, h, boxstyle="round,pad=0.05,rounding_size=0.12",
        facecolor=bg_col, edgecolor=hdr_col, linewidth=1.4
    )
    ax.add_patch(box)
    th = 0.46
    hdr = patches.FancyBboxPatch(
        (x, y + h - th), w, th, boxstyle="round,pad=0.05,rounding_size=0.10",
        facecolor=hdr_col, edgecolor=hdr_col, linewidth=1.0
    )
    ax.add_patch(hdr)
    ax.text(x + w / 2, y + h - th / 2, title, ha="center", va="center",
            color="white", fontsize=9.2, fontweight="bold")
    ax.text(x + w / 2, y + (h - th) / 2, body, ha="center", va="center",
            color="#111111", fontsize=8.4, linespacing=1.3)

# Top Pipeline Flow (Synchronous Critical Path < 5 ms)
draw_box(0.25, 3.2, 2.45, 2.1,
         "1. CI Commit Trigger",
         "Git Push / Pull Request\nTest Suite Discovery\n(JUnit / Pytest / Maven)\nExtracts Candidate IDs",
         hdr_col="#2E4053", bg_col="#F2F4F4")

draw_box(3.20, 3.2, 2.65, 2.1,
         "2. Stateless LTR Service",
         "Fetches 5 Causal Features\nLightGBM Inference + Cost\nScore = y_hat / (dur + eps)\nLatency: 3.88 ms/build",
         hdr_col="#1B365D", bg_col="#EBF1F6")

draw_box(6.35, 3.2, 2.55, 2.1,
         "3. Fail-Fast Execution",
         "Runs Prioritized Queue\nEarly Regression Detection\nHalts Broken Builds Early\nSaves Cloud Compute",
         hdr_col="#117864", bg_col="#E8F8F5")

draw_box(9.40, 3.2, 2.35, 2.1,
         "4. Developer Feedback",
         "Pass / Fail Build Verdict\nTreeSHAP Audit Log\nOptional Smoke Overrides\nRapid PR Merge Decision",
         hdr_col="#B9770E", bg_col="#FEF9E7")

# Bottom Asynchronous Feedback & Governance Loop
draw_box(1.5, 0.4, 4.1, 1.85,
         "Causal Metadata Store (GDPR-Compliant)",
         "Stores Non-Personal Telemetry Only (test_id, status, duration)\nUpdates Rolling Windows (w=5, w=10) & Consecutive Pass Streaks",
         hdr_col="#5B2C6F", bg_col="#F5EEF8")

draw_box(6.4, 0.4, 4.1, 1.85,
         "MLOps Drift & Fallback Governance",
         "Monitors 20-Build Rolling APFD | Bi-Weekly Shadow Retraining\nAutomatic Fastest-First Circuit Breaker if Service Timeout > 10 ms",
         hdr_col="#78281F", bg_col="#FDEDEC")

# Synchronous arrows
akw = dict(arrowstyle="->", color="#1B365D", lw=1.6)
ax.annotate("", xy=(3.13, 4.25), xytext=(2.77, 4.25), arrowprops=akw)
ax.annotate("", xy=(6.28, 4.25), xytext=(5.92, 4.25), arrowprops=akw)
ax.annotate("", xy=(9.33, 4.25), xytext=(8.97, 4.25), arrowprops=akw)

# Asynchronous feedback arrows
dkw = dict(arrowstyle="->", color="#5B2C6F", lw=1.4, linestyle="--")
ax.annotate("", xy=(4.52, 3.13), xytext=(3.8, 2.32), arrowprops=dkw)
ax.annotate("", xy=(5.67, 1.32), xytext=(7.62, 3.13), arrowprops=dkw)
ax.annotate("", xy=(8.45, 2.32), xytext=(8.1, 3.13), arrowprops=dkw)

ax.set_title("Operational CI/CD Integration Architecture and Asynchronous Governance Loop",
             fontsize=12.2, fontweight="bold", pad=6)

plt.tight_layout()
plt.savefig("reports/figures/fig5_1_cicd_integration.png", dpi=300, bbox_inches="tight")
plt.close()
print("Saved reports/figures/fig5_1_cicd_integration.png!")