"""Regenerate the manuscript figures from the derived tables.

Inputs  : derived/*.csv  (run src/01_analysis.py first)
Outputs : figures/*.png  (300 dpi)

Run:  python src/02_figures.py
"""
import csv
import os
from collections import defaultdict

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
DER = os.path.join(ROOT, "derived")
FIG = os.path.join(ROOT, "figures")
os.makedirs(FIG, exist_ok=True)

plt.rcParams.update({"axes.spines.top": False, "axes.spines.right": False,
                     "font.size": 9.5, "font.family": "DejaVu Sans", "figure.dpi": 300})
PRIMARY, SECONDARY = "#2c3e50", "#7f8c8d"


def load(name):
    with open(os.path.join(DER, name), encoding="utf-8") as fh:
        return list(csv.DictReader(fh))


def years_from(rows):
    return sorted({int(r["year"]) for r in rows})


def fig1_structural():
    own = defaultdict(dict)
    for r in load("ownership_share_by_year.csv"):
        own[r["ownership"]][int(r["year"])] = float(r["pct"])
    bed = defaultdict(dict)
    for r in load("bedsize_share_by_year.csv"):
        bed[r["bedsize_band"]][int(r["year"])] = float(r["pct"])
    years = years_from(load("ownership_share_by_year.csv"))
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(9.2, 4.6))
    own_cats = ["Public", "Non-profit", "Private"]
    own_col = {"Public": PRIMARY, "Non-profit": SECONDARY, "Private": "#95a5a6"}
    bottom = [0] * len(years)
    for o in own_cats:
        vals = [own[o].get(y, 0) for y in years]
        ax1.bar(range(len(years)), vals, bottom=bottom, color=own_col[o], width=0.72, label=o)
        bottom = [b + v for b, v in zip(bottom, vals)]
    ax1.set_ylabel("Share of operative discharge episodes (%)")
    ax1.set_title("a  Ownership", loc="left", fontweight="bold")
    ax1.legend(frameon=False, fontsize=8, loc="lower center", bbox_to_anchor=(0.5, -0.28), ncol=3)
    bed_cats = ["≥1000", "800–999", "600–799", "400–599", "<400"]
    bed_col = {"≥1000": PRIMARY, "800–999": "#46617a", "600–799": SECONDARY,
               "400–599": "#95a5a6", "<400": "#b0b8bf"}
    bottom = [0] * len(years)
    for b in bed_cats:
        vals = [bed[b].get(y, 0) for y in years]
        ax2.bar(range(len(years)), vals, bottom=bottom, color=bed_col[b], width=0.72, label=b)
        bottom = [bb + v for bb, v in zip(bottom, vals)]
    ax2.set_title("b  Bed-size class (beds)", loc="left", fontweight="bold")
    ax2.legend(frameon=False, fontsize=8, loc="lower center", bbox_to_anchor=(0.5, -0.30), ncol=5)
    for ax in (ax1, ax2):
        ax.set_xticks(range(len(years)))
        ax.set_xticklabels(years)
        ax.set_ylim(0, 100)
        ax.grid(axis="y", color="#e6e6e6", lw=0.6)
        ax.set_axisbelow(True)
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "fig1_structural_distribution.png"), dpi=300, bbox_inches="tight")
    plt.close(fig)


def fig2_outcomes():
    def load_map(name, col):
        d = defaultdict(dict)
        for r in load(name):
            d[r["marker"]][r[col]] = (float(r["rate_pct"]), float(r["ci_lo"]), float(r["ci_hi"]))
        return d
    bd = load_map("outcome_by_bedsize_pooled.csv", "bedsize_band")
    ow = load_map("outcome_by_ownership_pooled.csv", "ownership")
    bands = ["≥1000", "800–999", "600–799", "400–599", "<400"]
    owners = ["Public", "Non-profit", "Private"]
    labels = bands + [""] + owners
    ypos = list(range(len(labels)))[::-1]
    ymap = dict(zip(labels, ypos))
    markers = [("In-hospital death", "a"), ("Reoperation", "b"),
               ("Intensive care", "c"), ("Ventilation ≥24 h", "d")]
    fig, axes = plt.subplots(2, 2, figsize=(9.2, 6.6))
    for ax, (m, tag) in zip(axes.flat, markers):
        for lab in bands:
            p, lo, hi = bd[m][lab]
            y = ymap[lab]
            ax.plot([lo, hi], [y, y], color=SECONDARY, lw=1.3)
            ax.scatter([p], [y], color=PRIMARY, s=26, zorder=3)
        for lab in owners:
            p, lo, hi = ow[m][lab]
            y = ymap[lab]
            ax.plot([lo, hi], [y, y], color=SECONDARY, lw=1.3)
            ax.scatter([p], [y], color="#8a5a44", s=26, zorder=3, marker="s")
        ax.set_yticks(ypos)
        ax.set_yticklabels(labels, fontsize=8)
        ax.set_title(f"{tag}  {m}", loc="left", fontsize=9.5, fontweight="bold")
        ax.set_xlabel("Rate (%)", fontsize=8)
        ax.grid(axis="x", color="#ececec", lw=0.6)
        ax.set_axisbelow(True)
        ax.axhline(ymap[""], color="#dddddd", lw=0.8)
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "fig2_outcome_by_structure.png"), dpi=300, bbox_inches="tight")
    plt.close(fig)


def fig3_states():
    rows = sorted(load("bundesland_pooled_rate_ci.csv"), key=lambda r: float(r["rate_per_100k"]))
    lands = [r["bundesland"] for r in rows]
    rate = [float(r["rate_per_100k"]) for r in rows]
    lo = [float(r["ci_lo"]) for r in rows]
    hi = [float(r["ci_hi"]) for r in rows]
    total = sum(int(r["pooled_N"]) for r in rows)
    pop = sum(int(r["population"]) for r in rows)
    nat = total / (pop * 6) * 100000
    fig, ax = plt.subplots(figsize=(7.2, 5.4))
    ax.axvline(nat, color=SECONDARY, lw=1, ls="--")
    ax.text(nat, len(lands) - 0.3, f" national {nat:.2f}", color=SECONDARY, fontsize=8, va="top")
    for i, (r, l, h) in enumerate(zip(rate, lo, hi)):
        ax.plot([l, h], [i, i], color=SECONDARY, lw=1.3)
    ax.scatter(rate, range(len(lands)), color=PRIMARY, s=26, zorder=3)
    ax.set_yticks(range(len(lands)))
    ax.set_yticklabels(lands, fontsize=8.5)
    ax.set_xlabel("Operative discharge episodes per 100 000 population per year")
    ax.grid(axis="x", color="#e6e6e6", lw=0.6)
    ax.set_axisbelow(True)
    ax.set_xlim(0, max(hi) * 1.1)
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "fig3_state_caterpillar.png"), dpi=300, bbox_inches="tight")
    plt.close(fig)


if __name__ == "__main__":
    fig1_structural()
    fig2_outcomes()
    fig3_states()
    print(f"Figures written to {FIG}")
