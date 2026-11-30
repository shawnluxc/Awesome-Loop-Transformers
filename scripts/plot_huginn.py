"""Render the eight benchmark columns of Geiping et al., Table 1 (arXiv v2)."""

import csv
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import NullLocator

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "huginn-depth.csv"
IMAGE = ROOT / "assets" / "huginn-depth.png"


def main():
    with DATA.open(newline="", encoding="utf-8") as source:
        rows = list(csv.DictReader(source))

    depths = [int(row["loops"]) for row in rows]
    benchmarks = [column for column in rows[0] if column != "loops"]
    fig, axes = plt.subplots(2, 4, figsize=(12, 5.8))
    paper, ink, muted, line = "#FAF8F3", "#162D36", "#415761", "#106B73"
    fig.patch.set_facecolor(paper)
    fig.subplots_adjust(left=0.062, right=0.97, bottom=0.18, top=0.73,
                        wspace=0.38, hspace=0.73)
    fig.text(0.062, 0.895, "What does another pass buy?", color=ink,
             fontsize=27, weight="bold")
    fig.text(0.062, 0.805,
             "Huginn-0125  /  One 3.5B checkpoint, four inference depths, eight zero-shot benchmarks",
             color=muted, fontsize=12)
    for index, (ax, task) in enumerate(zip(axes.flat, benchmarks)):
        values = [float(row[task]) for row in rows]
        ax.set_facecolor(paper)
        ax.set_xscale("log", base=2)
        ax.set_xlim(3.4, 37.5)
        ax.set_ylim(0, 100)
        ax.set_xticks(depths, labels=[str(depth) for depth in depths])
        ax.xaxis.set_minor_locator(NullLocator())
        ax.set_yticks([0, 50, 100])
        ax.tick_params(axis="both", labelsize=9, length=0, colors=muted, pad=4)
        ax.tick_params(axis="y", labelleft=index % 4 == 0)
        ax.grid(axis="y", color="#CBCFCB", linewidth=0.75)
        ax.spines[:].set_visible(False)
        ax.set_title(task, loc="left", fontsize=12, color=ink, weight="bold", pad=7)
        ax.plot(depths, values, linewidth=2.3, color=line, marker="o",
                markersize=5, zorder=3)
    fig.text(0.062, 0.078, "x   Recurrent passes (doublings)      y   Accuracy (%)",
             fontsize=10, color=ink)
    fig.text(0.062, 0.032,
             "Source: Geiping et al., Table 1. Normalized accuracy where provided. Points are the authors’ reported scores.",
             fontsize=9, color=muted)
    fig.savefig(IMAGE, dpi=150, facecolor=paper)
    plt.close(fig)


if __name__ == "__main__":
    main()
