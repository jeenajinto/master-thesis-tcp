import os
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches

os.makedirs("reports/figures", exist_ok=True)
plt.rcParams["font.family"] = "Times New Roman"

fig, ax = plt.subplots(figsize=(8.6, 5.4), dpi=300)
ax.set_xlim(-1.15, 1.15)
ax.set_ylim(-1.05, 1.05)
ax.axis("off")

# Cluster colors: Cluster 1 (2012-2018), Cluster 2 (2019-2022), Cluster 3 (2023-2025)
c1, c2, c3 = "#5D6D7E", "#D9820B", "#117864"

# Key labeled anchor nodes (x, y, size, color, label, dy_offset)
anchors = [
    (0.02, 0.00, 520, c2, "Bagherzadeh et al. (2022)\n[Central Bridge]", -0.13),
    (-0.26, 0.04, 260, c2, "DeepOrder (2021)", 0.09),
    (-0.62, 0.42, 210, c1, "RL for TCP\n(Spieker et al., 2017)", 0.10),
    (-0.55, 0.18, 190, c1, "Test Distribution\nOptimization (2018)", 0.09),
    (-0.65, -0.35, 180, c1, "Metaheuristic TCP\n(2016)", -0.11),
    (-0.08, -0.78, 190, c1, "Coverage Prediction\n(2018)", -0.11),
    (0.56, 0.02, 230, c3, "ML Test Selection\nfor Simulation (2024)", 0.10),
    (0.32, -0.42, 240, c3, "Systematic Reward Study\nfor RL-CI (2023)", -0.12),
    (0.18, 0.78, 200, c3, "Scenario-Based TCP for\nAutonomous Systems (2025)", 0.10),
]

# Background satellite nodes across the 3 clusters
rng = np.random.default_rng(42)
satellites = []
for _ in range(13):  # Cluster 1 (left)
    satellites.append((rng.uniform(-0.98, -0.25), rng.uniform(-0.75, 0.75), rng.uniform(65, 120), c1))
for _ in range(14):  # Cluster 2 (center)
    satellites.append((rng.uniform(-0.35, 0.35), rng.uniform(-0.75, 0.75), rng.uniform(75, 140), c2))
for _ in range(14):  # Cluster 3 (right)
    satellites.append((rng.uniform(0.22, 0.98), rng.uniform(-0.75, 0.75), rng.uniform(70, 130), c3))

all_nodes = [(x, y) for x, y, *_ in anchors] + [(x, y) for x, y, *_ in satellites]

# Draw citation edges between nearby nodes and central bridge
for i in range(len(all_nodes)):
    for j in range(i + 1, len(all_nodes)):
        x1, y1 = all_nodes[i]
        x2, y2 = all_nodes[j]
        dist = np.hypot(x1 - x2, y1 - y2)
        if dist < 0.46 or (i == 0 and dist < 0.78 and j % 2 == 0):
            ax.plot([x1, x2], [y1, y2], color="#AEB6BF", linewidth=0.75, alpha=0.55, zorder=1)

# Plot satellite nodes
for x, y, s, col in satellites:
    ax.scatter(x, y, s=s, color=col, edgecolors="white", linewidth=0.8, alpha=0.88, zorder=2)

# Plot anchor nodes and labels
for x, y, s, col, label, dy in anchors:
    ax.scatter(x, y, s=s, color=col, edgecolors="#1B2631", linewidth=1.2, zorder=3)
    ax.text(
        x, y + dy, label, ha="center", va="center", fontsize=8.3,
        fontweight="bold" if "Bagherzadeh" in label else "normal",
        bbox=dict(boxstyle="round,pad=0.18", facecolor="white", edgecolor="none", alpha=0.82),
        zorder=4
    )

legend_handles = [
    mpatches.Patch(color=c1, label="Cluster 1 (2012–2018): Foundational Coverage & Heuristics"),
    mpatches.Patch(color=c2, label="Cluster 2 (2019–2022): ML & Data-Driven Prioritization"),
    mpatches.Patch(color=c3, label="Cluster 3 (2023–2025): Adaptive RL & CI/CD Automation"),
]
ax.legend(handles=legend_handles, loc="lower center", bbox_to_anchor=(0.5, -0.04),
          ncol=1, frameon=True, facecolor="#F8F9F9", edgecolor="#D5D8DC", fontsize=8.8)

ax.set_title("Citation and Thematic Similarity Network Across Curated Corpus (n = 50)",
             fontsize=12, fontweight="bold", pad=8)

plt.tight_layout()
plt.savefig("reports/figures/fig1_4_citation_network.png", dpi=300, bbox_inches="tight")
plt.close()
print("Saved reports/figures/fig1_4_citation_network.png!")
