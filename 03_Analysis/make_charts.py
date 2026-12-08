"""Build the published NovaMart charts from the analysis tables.

Run from the repository root:

    python 03_Analysis/make_charts.py
"""
import csv
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
RESULTS = ROOT / "03_Analysis"
FIGURES = RESULTS / "figures"
FIGURES.mkdir(exist_ok=True)

TEAL = "#0E7C86"
RUST = "#C0563B"
INK = "#1F2937"
MUTED = "#6B7280"


def read_bands():
    with (RESULTS / "tables_by_discount.csv").open(encoding="utf-8", newline="") as source:
        return list(csv.DictReader(source))


def margin_chart(rows):
    labels = ["0%", "10-20%", "20-40%", ">40%"]
    margins = [100 * float(row["profit_margin"]) for row in rows]
    profit = [float(row["profit"]) for row in rows]
    lines = [int(row["order_lines"]) for row in rows]
    colors = [TEAL if value >= 0 else RUST for value in margins]

    fig, ax = plt.subplots(figsize=(9, 4.8), dpi=200, layout="constrained")
    bars = ax.bar(labels, margins, color=colors, width=0.58, zorder=3)

    for bar, value, gain, count in zip(bars, margins, profit, lines):
        x = bar.get_x() + bar.get_width() / 2
        sign = "-" if gain < 0 else ""
        profit_text = f"{sign}${abs(gain):,.0f} profit\n{count} lines"

        if abs(value) < 3:
            # A near-zero bar has no room for an inside label.
            ax.annotate(
                f"{value:+.1f}%",
                (x, value),
                xytext=(0, -10),
                textcoords="offset points",
                ha="center",
                va="top",
                fontsize=11,
                fontweight="bold",
                color=INK,
            )
            ax.annotate(
                profit_text,
                (x, max(value, 0)),
                xytext=(0, 8),
                textcoords="offset points",
                ha="center",
                va="bottom",
                fontsize=8.5,
                color=MUTED,
            )
        else:
            ax.annotate(
                f"{value:+.1f}%",
                (x, value),
                xytext=(0, 7 if value >= 0 else -7),
                textcoords="offset points",
                ha="center",
                va="bottom" if value >= 0 else "top",
                fontsize=11,
                fontweight="bold",
                color=INK,
            )
            ax.annotate(
                profit_text,
                (x, value / 2),
                ha="center",
                va="center",
                fontsize=8.5,
                fontweight="bold",
                color="white",
            )

    ax.axhline(0, color=INK, linewidth=0.9, zorder=4)
    ax.axvline(1.5, color=MUTED, linewidth=0.8, linestyle=(0, (3, 3)), zorder=1)
    ax.text(1.53, ax.get_ylim()[1] * 0.92, "20% cutoff", fontsize=8.5, color=MUTED)

    ax.set_ylim(-72, 30)
    ax.set_ylabel("Profit margin (%)", fontsize=10, color=MUTED)
    ax.set_xlabel("Discount band", fontsize=10, color=MUTED)
    ax.tick_params(colors=MUTED, labelsize=10)
    for spine in ("top", "right"):
        ax.spines[spine].set_visible(False)
    ax.spines["left"].set_color("#D1D5DB")
    ax.spines["bottom"].set_color("#D1D5DB")
    ax.grid(axis="y", color="#E5E7EB", linewidth=0.7, zorder=0)

    fig.suptitle(
        "Tables turn loss-making above a 20% discount",
        x=0.01,
        ha="left",
        fontsize=16,
        fontweight="bold",
        color=INK,
    )
    ax.set_title(
        "Profit margin by discount band · 319 Table order lines, 2014–2017",
        loc="left",
        fontsize=10,
        color=MUTED,
        pad=8,
    )
    fig.text(
        0.01,
        -0.02,
        "Source: NovaMart cleaned order lines. Profit is recorded, not estimated. "
        "Small line counts mean these bands select cases to review, not a blanket rule.",
        fontsize=8,
        color=MUTED,
        ha="left",
    )
    out = FIGURES / "tables_discount_margin.png"
    fig.savefig(out, bbox_inches="tight", facecolor="white")
    plt.close(fig)
    print(f"Saved {out.relative_to(ROOT)}")


def main():
    rows = read_bands()
    assert len(rows) == 4
    assert sum(int(row["order_lines"]) for row in rows) == 319
    margin_chart(rows)


if __name__ == "__main__":
    main()
