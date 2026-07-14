"""Reproduce every derived table from the extracted §21 aggregate inputs.

Inputs  : data/*.csv  (fill the header-only templates in data/templates first;
                        see data/README.md for the extraction protocol)
Outputs : derived/*.csv

Run:  python src/01_analysis.py
The unit of analysis is the hospital discharge episode. Ownership and bed-size
class are administrative characteristics from the Krankenhaus-Verteilung
register and do not measure neurosurgical capacity or procedure volume.
"""
import csv
import os
from collections import defaultdict

from stats import wilson, risk_difference, risk_ratio, poisson_rate

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
DATA = os.path.join(ROOT, "data")
OUT = os.path.join(ROOT, "derived")
os.makedirs(OUT, exist_ok=True)

BANDS = ["≥1000", "800–999", "600–799", "400–599", "<400"]
OWNERS = ["Public", "Non-profit", "Private"]
OWN_MAP = {"Öffentlich": "Public", "Freigemeinnützig": "Non-profit",
           "Privat": "Private", "---": "Rest"}
MARKER_LABELS = {
    "mortality": "In-hospital death", "reoperation": "Reoperation",
    "icu": "Intensive care", "vent_ge24h": "Ventilation ≥24 h",
    "vent_ge96h": "Ventilation ≥96 h", "tracheostomy": "Tracheostomy",
    "transfusion": "Transfusion", "csf_evd": "CSF external drainage",
    "csf_shunt": "CSF shunt"}


def read(name):
    path = os.path.join(DATA, name)
    with open(path, encoding="utf-8") as fh:
        rows = list(csv.DictReader(fh))
    if not rows:
        raise SystemExit(
            f"{name} is empty. Fill the templates in data/templates first "
            "(see data/README.md).")
    return rows


def band(value):
    if value.startswith("1000"):
        return "≥1000"
    if value.startswith("800"):
        return "800–999"
    if value.startswith("600"):
        return "600–799"
    if value.startswith("500") or value.startswith("400"):
        return "400–599"
    if value == "Rest":
        return "Rest"
    return "<400"


def pct(k, n):
    return round(100 * wilson(k, n)[0], 2)


def ci(k, n):
    _, lo, hi = wilson(k, n)
    return round(100 * lo, 2), round(100 * hi, 2)


def main():
    base = {int(r["year"]): int(r["N"]) for r in read("base_year_info.csv")}
    years = sorted(base)
    total = sum(base.values())

    # --- cohort-level marker prevalence by year -----------------------------
    cohort = defaultdict(dict)
    for r in read("markers_cohort_prevalence.csv"):
        cohort[r["marker"]][int(r["year"])] = int(r["N"])
    with open(os.path.join(OUT, "marker_prevalence_ci.csv"), "w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["marker", "year", "events", "denom", "pct", "ci_lo", "ci_hi"])
        for m in ["mortality", "reoperation", "icu", "vent_ge24h", "vent_ge96h",
                  "tracheostomy", "transfusion", "csf_evd", "csf_shunt"]:
            for y in years:
                if y in cohort.get(m, {}):
                    k = cohort[m][y]
                    lo, hi = ci(k, base[y])
                    w.writerow([MARKER_LABELS[m], y, k, base[y], pct(k, base[y]), lo, hi])

    # --- structural distribution (ownership, bed size) by year --------------
    b_rows = read("bedsize_ownership_by_year.csv")
    own_year = defaultdict(lambda: defaultdict(int))
    bed_year = defaultdict(lambda: defaultdict(int))
    for r in b_rows:
        y, o, b, n = int(r["year"]), OWN_MAP.get(r["traegerschaft"], r["traegerschaft"]), band(r["bettengroessenklasse"]), int(r["faelle"])
        if o != "Rest":
            own_year[y][o] += n
        if b != "Rest":
            bed_year[y][b] += n
    with open(os.path.join(OUT, "ownership_share_by_year.csv"), "w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["year", "ownership", "N", "denom", "pct", "ci_lo", "ci_hi"])
        for y in years:
            for o in OWNERS:
                k = own_year[y][o]
                lo, hi = ci(k, base[y])
                w.writerow([y, o, k, base[y], pct(k, base[y]), lo, hi])
    with open(os.path.join(OUT, "bedsize_share_by_year.csv"), "w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["year", "bedsize_band", "N", "denom", "pct", "ci_lo", "ci_hi"])
        for y in years:
            for bnd in BANDS:
                k = bed_year[y][bnd]
                lo, hi = ci(k, base[y])
                w.writerow([y, bnd, k, base[y], pct(k, base[y]), lo, hi])

    # --- outcomes by structure (pooled) -------------------------------------
    base_band = defaultdict(int)
    base_own = defaultdict(int)
    for r in b_rows:
        b, o, n = band(r["bettengroessenklasse"]), OWN_MAP.get(r["traegerschaft"], r["traegerschaft"]), int(r["faelle"])
        if b != "Rest" and o != "Rest":
            base_band[b] += n
            base_own[o] += n

    num_band = defaultdict(lambda: defaultdict(int))
    num_own = defaultdict(lambda: defaultdict(int))

    def add(marker, bg, tr, cnt):
        b, o = band(bg), OWN_MAP.get(tr, tr)
        if b != "Rest" and o != "Rest":
            num_band[marker][b] += cnt
            num_own[marker][o] += cnt

    for r in read("markers_bedsize_ownership_by_year.csv"):
        add(r["marker"], r["bettengroessenklasse"], r["traegerschaft"], int(r["faelle"]))
    for r in read("mortality_bedsize_ownership_by_year.csv"):
        add("mortality", r["bettengroessenklasse"], r["traegerschaft"], int(r["deaths"]))

    markers4 = [("mortality", "In-hospital death"), ("reoperation", "Reoperation"),
                ("icu", "Intensive care"), ("vent_ge24h", "Ventilation ≥24 h")]

    def write_outcome(fname, groups, base_g, num_g, col):
        with open(os.path.join(OUT, fname), "w", newline="") as fh:
            w = csv.writer(fh)
            w.writerow(["marker", col, "events", "denom", "rate_pct", "ci_lo", "ci_hi"])
            for key, label in markers4:
                for g in groups:
                    k, n = num_g[key][g], base_g[g]
                    lo, hi = ci(k, n)
                    w.writerow([label, g, k, n, pct(k, n), lo, hi])

    write_outcome("outcome_by_bedsize_pooled.csv", BANDS, base_band, num_band, "bedsize_band")
    write_outcome("outcome_by_ownership_pooled.csv", OWNERS, base_own, num_own, "ownership")

    # --- pre-specified comparative effect sizes -----------------------------
    def collapse(marker, bands):
        return (sum(num_band[marker][b] for b in bands),
                sum(base_band[b] for b in bands))

    contrasts = [
        ("In-hospital death", "≥1000 beds vs <1000 beds",
         (num_band["mortality"]["≥1000"], base_band["≥1000"]),
         collapse("mortality", ["800–999", "600–799", "400–599", "<400"])),
        ("Reoperation", "≥1000 beds vs <400 beds",
         (num_band["reoperation"]["≥1000"], base_band["≥1000"]),
         (num_band["reoperation"]["<400"], base_band["<400"])),
        ("Reoperation", "Public vs private",
         (num_own["reoperation"]["Public"], base_own["Public"]),
         (num_own["reoperation"]["Private"], base_own["Private"])),
        ("In-hospital death", "Public vs private",
         (num_own["mortality"]["Public"], base_own["Public"]),
         (num_own["mortality"]["Private"], base_own["Private"])),
        ("Intensive care", "Non-profit vs private",
         (num_own["icu"]["Non-profit"], base_own["Non-profit"]),
         (num_own["icu"]["Private"], base_own["Private"])),
    ]
    with open(os.path.join(OUT, "effect_sizes.csv"), "w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["outcome", "contrast", "p1_pct", "p2_pct",
                    "risk_difference_pp_95CI", "risk_ratio_95CI"])
        for outcome, label, (k1, n1), (k2, n2) in contrasts:
            rd, rlo, rhi = risk_difference(k1, n1, k2, n2)
            rr, rrlo, rrhi = risk_ratio(k1, n1, k2, n2)
            w.writerow([outcome, label, f"{100*k1/n1:.1f}", f"{100*k2/n2:.1f}",
                        f"{100*rd:+.1f} ({100*rlo:+.1f} to {100*rhi:+.1f})",
                        f"{rr:.2f} ({rrlo:.2f}–{rrhi:.2f})"])

    # --- federal-state crude rates ------------------------------------------
    pop = {r["bundesland"]: int(r["population"]) for r in read("population_denominator.csv")}
    bl = defaultdict(dict)
    for r in read("bundesland_by_year.csv"):
        bl[r["bundesland"]][int(r["year"])] = int(r["N"])
    with open(os.path.join(OUT, "bundesland_pooled_rate_ci.csv"), "w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["bundesland", "pooled_N", "population", "rate_per_100k", "ci_lo", "ci_hi"])
        for land in sorted(bl):
            k = sum(bl[land].values())
            rate, lo, hi = poisson_rate(k, pop[land] * len(years))
            w.writerow([land, k, pop[land], round(rate, 2), round(lo, 2), round(hi, 2)])

    nat = poisson_rate(total, sum(pop.values()) * len(years))[0]
    print(f"Analysis complete. Operative episodes {total:,} across {years[0]}–{years[-1]}.")
    print(f"National pooled rate {nat:.2f} per 100,000 population per year.")
    print(f"Derived tables written to {OUT}")


if __name__ == "__main__":
    main()
