from collections import Counter
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.patches as patches

CSV_PATH = Path("data/literature/zotero_corpus.csv")
FIGS_DIR = Path("reports/figures")
FIGS_DIR.mkdir(parents=True, exist_ok=True)


def generate_ch1_data_figures():
    if not CSV_PATH.exists():
        raise FileNotFoundError(f"Missing corpus file: {CSV_PATH}")

    df = pd.read_csv(CSV_PATH)
    total_papers = len(df)
    print(f"Loaded {CSV_PATH}: n = {total_papers} studies")

    plt.rcParams.update({
        "font.family": "sans-serif",
        "font.size": 10,
        "axes.titlesize": 12,
        "axes.titleweight": "bold",
        "axes.spines.top": False,
        "axes.spines.right": False,
    })

    # Fig. 1.2: Annual Publication Trend (computed directly from CSV)
    years = sorted(df["Publication Year"].dropna().astype(int).unique().tolist())
    full_years = list(range(min(years), max(years) + 1))
    counts = [int((df["Publication Year"] == y).sum()) for y in full_years]
    assert sum(counts) == total_papers, f"Year sum {sum(counts)} != {total_papers}"

    fig, ax = plt.subplots(figsize=(9.2, 4.4), dpi=300)
    ax.plot(full_years, counts, marker="o", linewidth=2.3, markersize=7, color="#D97706")
    for y, c in zip(full_years, counts):
        ax.text(y, c + 0.4, str(c), ha="center", va="bottom",
                fontsize=9.5, fontweight="bold", color="#1E293B")

    ax.set_xticks(full_years)
    ax.set_xticklabels([str(y) for y in full_years])
    ax.set_ylim(0, max(counts) + 2.5)
    ax.set_xlabel("Publication Year")
    ax.set_ylabel("Number of Publications")
    ax.set_title(f"Publication Trend Across Curated Literature Corpus ({full_years[0]}–{full_years[-1]}, n = {total_papers})")
    ax.yaxis.grid(True, linestyle="--", alpha=0.5)
    ax.set_axisbelow(True)
    fig.tight_layout()
    fig.savefig(FIGS_DIR / "fig1_2_publication_trend.png", dpi=300)
    plt.close(fig)

    # Fig. 1.3: Top 10 Keywords (computed directly from CSV Manual Tags)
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
        ax.text(w + 0.6, rect.get_y() + rect.get_height() / 2,
                f"{w} ({pct:.0f}%)", va="center",
                fontsize=9, fontweight="bold", color="#1E293B")

    ax.set_xlim(0, max(freqs) + 8)
    ax.set_xlabel(f"Number of Curated Studies (out of n = {total_papers})")
    ax.set_title(f"Top Recurring Domain and Methodological Keywords in Curated Corpus (n = {total_papers})")
    ax.xaxis.grid(True, linestyle="--", alpha=0.5)
    ax.set_axisbelow(True)
    fig.tight_layout()
    fig.savefig(FIGS_DIR / "fig1_3_keyword_distribution.png", dpi=300)
    plt.close(fig)

    # Fig. 1.1: PRISMA 2020 Flow Diagram
    fig, ax = plt.subplots(figsize=(8.5, 6.2), dpi=300)
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 8.2)
    ax.axis("off")

    def draw_box(x, y, w, h, text, facecolor="#F4F6F9", edgecolor="#1B365D", fontsize=9.5, bold=False, text_color="#111111"):
        box = patches.FancyBboxPatch(
            (x, y), w, h, boxstyle="round,pad=0.08,rounding_size=0.12",
            facecolor=facecolor, edgecolor=edgecolor, linewidth=1.3
        )
        ax.add_patch(box)
        ax.text(x + w / 2, y + h / 2, text, ha="center", va="center",
                fontsize=fontsize, fontweight="bold" if bold else "normal", color=text_color)

    for px, py, label in [(0.2, 6.8, "Identification"), (0.2, 4.7, "Screening"), (0.2, 2.5, "Eligibility"), (0.2, 0.5, "Included")]:
        draw_box(px, py, 1.35, 0.9, label, facecolor="#1B365D", edgecolor="#1B365D", bold=True, text_color="white")

    draw_box(1.9, 6.7, 3.6, 1.1, "Records identified via Boolean search\n(n = 451)\nScopus, ACM DL, ScienceDirect, IEEE Xplore", facecolor="#EBF1F6")
    draw_box(6.1, 6.7, 3.5, 1.1, "Duplicate records removed\nin Zotero\n(n = 27)", facecolor="#FDF2E9", edgecolor="#B9770E")
    draw_box(1.9, 4.6, 3.6, 1.1, "Records screened by\ntitle and abstract\n(n = 424)", facecolor="#EBF1F6")
    draw_box(6.1, 4.6, 3.5, 1.1, "Records excluded\n(Not regression testing /\nno ML or search-based method)\n(n = 296)", facecolor="#FDF2E9", edgecolor="#B9770E")
    draw_box(1.9, 2.4, 3.6, 1.1, "Full-text articles assessed\nfor eligibility\n(n = 128)", facecolor="#EBF1F6")
    draw_box(6.1, 2.4, 3.5, 1.1, "Full-text articles excluded\n(No regression-testing evaluation /\ninsufficient detail)\n(n = 78)", facecolor="#FDF2E9", edgecolor="#B9770E")
    draw_box(1.9, 0.4, 3.6, 1.1, f"Studies included in bibliometric\nand qualitative synthesis\n(n = {total_papers})", facecolor="#E8F8F5", edgecolor="#117864", fontsize=8.8, bold=True)

    akw = dict(arrowstyle="->", color="#1B365D", lw=1.4)
    ax.annotate("", xy=(3.7, 5.78), xytext=(3.7, 6.62), arrowprops=akw)
    ax.annotate("", xy=(3.7, 3.58), xytext=(3.7, 4.52), arrowprops=akw)
    ax.annotate("", xy=(3.7, 1.58), xytext=(3.7, 2.32), arrowprops=akw)
    ax.annotate("", xy=(6.02, 7.25), xytext=(5.58, 7.25), arrowprops=akw)
    ax.annotate("", xy=(6.02, 5.15), xytext=(5.58, 5.15), arrowprops=akw)
    ax.annotate("", xy=(6.02, 2.95), xytext=(5.58, 2.95), arrowprops=akw)

    fig.tight_layout()
    fig.savefig(FIGS_DIR / "fig1_1_prisma_flow.png", dpi=300, bbox_inches="tight")
    plt.close(fig)
    print("Saved fig1_1_prisma_flow.png, fig1_2_publication_trend.png, and fig1_3_keyword_distribution.png")


if __name__ == "__main__":
    generate_ch1_data_figures()