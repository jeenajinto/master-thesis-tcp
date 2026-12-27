"""
generate_ch1_network.py

Generates Fig. 1.4 deterministically from the actual Manual Tags co-occurrence
matrix of data/literature/zotero_corpus.csv (n = 50) using NetworkX
spring_layout(seed=42) — zero random coordinates or fabricated nodes.
"""

from collections import Counter
from itertools import combinations
from pathlib import Path
import pandas as pd
import networkx as nx
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D


def generate_keyword_network():
    csv_path = Path("data/literature/zotero_corpus.csv")
    if not csv_path.exists():
        csv_path = Path("zotero_corpus.csv")

    figs_dir = Path("reports/figures")
    figs_dir.mkdir(parents=True, exist_ok=True)

    df = pd.read_csv(csv_path)

    tag_freq = Counter()
    edge_weights = Counter()

    for tags_str in df["Manual Tags"].dropna():
        tags = sorted({t.strip() for t in str(tags_str).split(";") if t.strip()})
        for t in tags:
            tag_freq[t] += 1
        for u, v in combinations(tags, 2):
            edge_weights[(u, v)] += 1

    # Retain keywords appearing in >= 2 studies for a clean, readable co-occurrence map
    selected_tags = {t for t, c in tag_freq.items() if c >= 2}

    G = nx.Graph()
    for tag in sorted(selected_tags):
        G.add_node(tag, freq=tag_freq[tag])

    for (u, v), w in edge_weights.items():
        if u in selected_tags and v in selected_tags and w >= 2:
            G.add_edge(u, v, weight=w)

    # Thematic cluster assignment for visual grouping
    cluster_map = {
        "CI/CD": 1, "Regression Testing": 1, "Software Testing": 1,
        "Test Case Prioritization": 1, "Test Selection": 1, "Fault Detection": 1,
        "Coverage": 2, "Defects4J": 2, "Empirical": 2,
        "Machine Learning": 3, "Reinforcement Learning": 3, "Neural Network": 3,
        "Ranking": 3, "Random Forest": 3, "Pairwise Learning": 3,
    }
    palette = {1: "#1E3A5F", 2: "#D97706", 3: "#0F766E"}

    pos = nx.spring_layout(G, weight="weight", k=1.15, iterations=150, seed=42)

    node_colors = [palette.get(cluster_map.get(n, 3), "#0F766E") for n in G.nodes]
    node_sizes = [140 + G.nodes[n]["freq"] * 26 for n in G.nodes]
    widths = [0.6 + G[u][v]["weight"] * 0.22 for u, v in G.edges]

    fig, ax = plt.subplots(figsize=(10.5, 6.2), dpi=300)
    nx.draw_networkx_edges(G, pos, ax=ax, edge_color="#CBD5E1", width=widths, alpha=0.8)
    nx.draw_networkx_nodes(
        G, pos, ax=ax, node_color=node_colors, node_size=node_sizes,
        edgecolors="#0F172A", linewidths=1.1, alpha=0.95
    )

    for node, (x, y) in pos.items():
        ax.text(
            x, y - 0.065, f"{node} ({G.nodes[node]['freq']})",
            fontsize=8.2, fontweight="bold", ha="center", va="top", color="#0F172A",
            bbox=dict(boxstyle="round,pad=0.2", facecolor="white", edgecolor="#E2E8F0", alpha=0.9),
        )

    legend_handles = [
        Line2D([0], [0], marker="o", color="w", label="Cluster 1: CI/CD Regression Testing & Fault Detection", markerfacecolor="#1E3A5F", markersize=9),
        Line2D([0], [0], marker="o", color="w", label="Cluster 2: Coverage Criteria & Empirical Benchmarks", markerfacecolor="#D97706", markersize=9),
        Line2D([0], [0], marker="o", color="w", label="Cluster 3: ML, Reinforcement Learning & Ranking Models", markerfacecolor="#0F766E", markersize=9),
    ]
    ax.legend(
        handles=legend_handles,
        loc="upper center",
        bbox_to_anchor=(0.5, -0.02),
        frameon=True,
        fontsize=8.5,
    )
    ax.set_title("Empirical Keyword Co-Occurrence Network Across Curated Zotero Corpus (n = 50)", fontsize=12, fontweight="bold", pad=12)
    ax.axis("off")

    fig.tight_layout()
    fig.savefig(figs_dir / "fig1_4_citation_network.png", dpi=300, bbox_inches="tight")
    plt.close(fig)
    print(f"Saved deterministic keyword co-occurrence network ({G.number_of_nodes()} nodes, {G.number_of_edges()} edges) to reports/figures/fig1_4_citation_network.png!")


if __name__ == "__main__":
    generate_keyword_network()