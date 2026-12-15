"""
generate_ch1_figures.py

Generates deterministic Chapter 1 bibliometric figures (300 DPI) directly from
data/literature/zotero_corpus.csv (n = 50 curated studies):
  - reports/figures/fig1_2_publication_trend.png
  - reports/figures/fig1_3_keyword_distribution.png
"""

from collections import Counter
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt


def generate_ch1_charts():
    csv_path = Path("data/literature/zotero_corpus.csv")
    if not csv_path.exists():
        csv_path = Path("zotero_corpus.csv")

    figs_dir = Path("reports/figures")
    figs_dir.mkdir(parents=True, exist_ok=True)

    df = pd.read_csv(csv_path)
    total_papers = len(df)
    type_counts = df["Item Type"].value_counts().to_dict()
    print(f"Loaded {csv_path}: n = {total_papers} studies | Item Types: {type_counts}")

    plt.rcParams.update({
        "font.family": "sans-serif",
        "font.size": 10,
        "axes.titlesize": 12,
        "axes.titleweight": "bold",
        "axes.spines.top": False,
        "axes.spines.right": False,
    })

    # ------------------------------------------------------------------
    # Fig. 1.2: Annual Publication Trend (2018-2025, Exact Sum = 50)
    # ------------------------------------------------------------------
    years = list(range(2018, 2026))
    counts = [int((df["Publication Year"] == y).sum()) for y in years]
    assert sum(counts) == total_papers, f"Year sum {sum(counts)} != {total_papers}"

    fig, ax = plt.subplots(figsize=(9.2, 4.4), dpi=300)
    ax.plot(years, counts, marker="o", linewidth=2.3, markersize=7, color="#D97706")
    for y, c in zip(years, counts):
        ax.text(y, c + 0.4, str(c), ha="center", va="bottom", fontsize=9.5, fontweight="bold", color="#1E293B")

    ax.set_xticks(years)
    ax.set_xticklabels([str(y) for y in years])
    ax.set_ylim(0, max(counts) + 2.5)
    ax.set_xlabel("Publication Year")
    ax.set_ylabel("Number of Publications")
    ax.set_title(f"Publication Trend Across Curated Literature Corpus (2018–2025, n = {total_papers})")
    ax.yaxis.grid(True, linestyle="--", alpha=0.5)
    ax.set_axisbelow(True)
    fig.tight_layout()
    fig.savefig(figs_dir / "fig1_2_publication_trend.png", dpi=300)
    plt.close(fig)

    # ------------------------------------------------------------------
    # Fig. 1.3: Top Domain & Methodological Tags Across Corpus (n = 50)
    # ------------------------------------------------------------------
    tag_counter = Counter()
    for tags_str in df["Manual Tags"].dropna():
        for tag in {t.strip() for t in str(tags_str).split(";") if t.strip()}:
            tag_counter[tag] += 1

    top_tags = tag_counter.most_common(10)[::-1]
    labels = [t[0] for t in top_tags]
    freqs = [t[1] for t in top_tags]

    fig, ax = plt.subplots(figsize=(9.5, 4.6), dpi=300)
    bars = ax.barh(labels, freqs, color="#1E3A5F", height=0.62)
    for rect in bars:
        w = int(rect.get_width())
        pct = (w / total_papers) * 100.0
        ax.text(
            w + 0.6,
            rect.get_y() + rect.get_height() / 2,
            f"{w} ({pct:.0f}%)",
            va="center",
            fontsize=9,
            fontweight="bold",
            color="#1E293B",
        )

    ax.set_xlim(0, max(freqs) + 8)
    ax.set_xlabel("Number of Curated Studies (out of n = 50)")
    ax.set_title("Top Recurring Domain and Methodological Keywords in Curated Corpus (n = 50)")
    ax.xaxis.grid(True, linestyle="--", alpha=0.5)
    ax.set_axisbelow(True)
    fig.tight_layout()
    fig.savefig(figs_dir / "fig1_3_keyword_distribution.png", dpi=300)
    plt.close(fig)

    print("Saved deterministic Fig. 1.2 and Fig. 1.3 from zotero_corpus.csv!")


if __name__ == "__main__":
    generate_ch1_charts()