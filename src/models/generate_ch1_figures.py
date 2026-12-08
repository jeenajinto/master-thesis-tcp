import os
import matplotlib.pyplot as plt
import matplotlib.patches as patches
import numpy as np

os.makedirs("reports/figures", exist_ok=True)
plt.rcParams["font.family"] = "Times New Roman"

# ---------------------------------------------------------
# FIGURE 1.1: PRISMA 2020 Flow Diagram
# ---------------------------------------------------------
fig, ax = plt.subplots(figsize=(8.5, 6.2), dpi=300)
ax.set_xlim(0, 10)
ax.set_ylim(0, 8.2)
ax.axis("off")

def draw_box(x, y, w, h, text, facecolor="#F4F6F9", edgecolor="#1B365D", fontsize=9.5, bold=False):
    box = patches.FancyBboxPatch(
        (x, y), w, h,
        boxstyle="round,pad=0.08,rounding_size=0.12",
        facecolor=facecolor, edgecolor=edgecolor, linewidth=1.3
    )
    ax.add_patch(box)
    ax.text(
        x + w / 2, y + h / 2, text,
        ha="center", va="center", fontsize=fontsize,
        fontweight="bold" if bold else "normal", color="#111111"
    )

# Phase labels on left
phases = [
    (0.2, 6.8, "Identification"),
    (0.2, 4.7, "Screening"),
    (0.2, 2.5, "Eligibility"),
    (0.2, 0.5, "Included"),
]
for px, py, label in phases:
    draw_box(px, py, 1.35, 0.9, label, facecolor="#1B365D", edgecolor="#1B365D", fontsize=9.5, bold=True)
    ax.texts[-1].set_color("white")

# Main flow boxes
draw_box(1.9, 6.7, 3.6, 1.1,
         "Records identified via Boolean search\n(n = 542)\nScopus (400), IEEE Xplore, ACM DL, ScienceDirect",
         facecolor="#EBF1F6")
draw_box(6.1, 6.7, 3.5, 1.1,
         "Duplicate records removed\nin Zotero\n(n = 118)",
         facecolor="#FDF2E9", edgecolor="#B9770E")

draw_box(1.9, 4.6, 3.6, 1.1,
         "Records screened by\ntitle and abstract\n(n = 424)",
         facecolor="#EBF1F6")
draw_box(6.1, 4.6, 3.5, 1.1,
         "Records excluded\n(Non-regression testing / non-ML)\n(n = 296)",
         facecolor="#FDF2E9", edgecolor="#B9770E")

draw_box(1.9, 2.4, 3.6, 1.1,
         "Full-text articles assessed\nfor eligibility\n(n = 128)",
         facecolor="#EBF1F6")
draw_box(6.1, 2.4, 3.5, 1.1,
         "Full-text articles excluded\n(Surveys, non-CI, lack of metrics)\n(n = 78)",
         facecolor="#FDF2E9", edgecolor="#B9770E")

draw_box(1.9, 0.4, 3.6, 1.1,
         "Studies included in bibliometric\nand qualitative synthesis\n(n = 50: 22 Journals, 28 Conferences)",
         facecolor="#E8F8F5", edgecolor="#117864", bold=True)

# Arrows
arrow_kw = dict(arrowstyle="->", color="#1B365D", lw=1.4)
ax.annotate("", xy=(3.7, 5.78), xytext=(3.7, 6.62), arrowprops=arrow_kw)
ax.annotate("", xy=(3.7, 3.58), xytext=(3.7, 4.52), arrowprops=arrow_kw)
ax.annotate("", xy=(3.7, 1.58), xytext=(3.7, 2.32), arrowprops=arrow_kw)

ax.annotate("", xy=(6.02, 7.25), xytext=(5.58, 7.25), arrowprops=arrow_kw)
ax.annotate("", xy=(6.02, 5.15), xytext=(5.58, 5.15), arrowprops=arrow_kw)
ax.annotate("", xy=(6.02, 2.95), xytext=(5.58, 2.95), arrowprops=arrow_kw)

plt.tight_layout()
plt.savefig("reports/figures/fig1_1_prisma_flow.png", dpi=300, bbox_inches="tight")
plt.close()

# ---------------------------------------------------------
# FIGURE 1.2: Temporal Publication Trend (2018-2025)
# ---------------------------------------------------------
years = [2018, 2019, 2020, 2021, 2022, 2023, 2024, 2025]
counts = [1, 2, 3, 3, 6, 13, 13, 11]

fig, ax = plt.subplots(figsize=(7.2, 4.0), dpi=300)
ax.plot(years, counts, marker="o", linewidth=2.2, markersize=7, color="#D9820B")
for x, y in zip(years, counts):
    ax.annotate(str(y), (x, y), textcoords="offset points", xytext=(0, 8),
                ha="center", fontsize=10, fontweight="bold", color="#222222")

ax.set_title("Publication Trend in ML-Based Test Case Prioritization (2018–2025)", fontsize=12, fontweight="bold", pad=12)
ax.set_xlabel("Publication Year", fontsize=11)
ax.set_ylabel("Number of Publications", fontsize=11)
ax.set_ylim(0, 15.5)
ax.set_xticks(years)
ax.grid(True, linestyle="--", alpha=0.45)
ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)

plt.tight_layout()
plt.savefig("reports/figures/fig1_2_publication_trend.png", dpi=300, bbox_inches="tight")
plt.close()

# ---------------------------------------------------------
# FIGURE 1.3: Citation Distribution Across 50 Curated Papers
# ---------------------------------------------------------
bins_labels = ["0–6", "7–13", "14–19", "20–26", "27–33", "34–40", "41–46", "47–58", "59–65"]
paper_counts = [35, 5, 3, 2, 1, 1, 1, 0, 2]

fig, ax = plt.subplots(figsize=(7.2, 4.0), dpi=300)
bars = ax.bar(bins_labels, paper_counts, color="#E09F1F", edgecolor="#8C620A", width=0.72)
for bar in bars:
    h = bar.get_height()
    if h > 0:
        ax.annotate(str(h), xy=(bar.get_x() + bar.get_width() / 2, h),
                    xytext=(0, 4), textcoords="offset points", ha="center", fontsize=9.5, fontweight="bold")

ax.set_title("Citation Distribution Across Curated Literature Corpus (n = 50)", fontsize=12, fontweight="bold", pad=12)
ax.set_xlabel("Scopus Citation Range", fontsize=11)
ax.set_ylabel("Number of Papers", fontsize=11)
ax.set_ylim(0, 39)
ax.grid(axis="y", linestyle="--", alpha=0.45)
ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)

plt.tight_layout()
plt.savefig("reports/figures/fig1_3_citation_distribution.png", dpi=300, bbox_inches="tight")
plt.close()

print("Saved fig1_1_prisma_flow.png, fig1_2_publication_trend.png, and fig1_3_citation_distribution.png!")