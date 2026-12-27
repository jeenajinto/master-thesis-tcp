import os
import matplotlib.pyplot as plt
import matplotlib.patches as patches

os.makedirs("reports/figures", exist_ok=True)
plt.rcParams["font.family"] = "Times New Roman"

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
         "Fetches 5 Causal Features\nLightGBM Inference + Cost\nScore = y_hat+ / (1 + d_norm)\nLatency: 2.02 ms/build",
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
         "Non-Personal Telemetry Only (test_id, status, duration)\nRolling Windows (w=5, w=10) & Pass Streaks",
         hdr_col="#5B2C6F", bg_col="#F5EEF8")

draw_box(6.4, 0.4, 4.1, 1.85,
         "MLOps Drift & Fallback Governance",
         "Proposed: Rolling APFD Monitoring, Periodic Retraining\nFallback to Default Order if Ranking > 10 ms",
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
