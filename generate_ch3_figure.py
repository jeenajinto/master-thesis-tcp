import os
import matplotlib.pyplot as plt
import matplotlib.patches as patches

os.makedirs("reports/figures", exist_ok=True)
plt.rcParams["font.family"] = "Times New Roman"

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
          "368,915 Test Executions\nFailure Rate: 0.21%\nCausal Window (B < t)",
          bg="#EBF1F6", border="#1B365D", title_bg="#1B365D")

draw_node(3.25, 4.25, 2.5, 1.15,
          "Train Set (First 80%)",
          "295,132 Executions\nFits LightGBM LambdaMART",
          bg="#E8F8F5", border="#117864")

draw_node(3.25, 2.85, 2.5, 1.15,
          "Test Set (Final 20%)",
          "73,783 Executions\n96 Held-Out Failing Builds",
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
          "1,294,180 Executions\nFailure Rate: 0.03%\n263 Failing Builds",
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

# Zero-shot transfer arrow from Trained Ranker down to RQ3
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
