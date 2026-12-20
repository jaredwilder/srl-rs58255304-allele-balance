"""Donor table, heterogeneity across studies, and a leave-one-donor check. Full-depth runs only.

Input:  receipts/netcup/res/*.tsv (rows with reads >= 15,000,000).
Writes: receipts/donor-table.tsv   (one row per donor, with the same call rules as het_count.py)
        receipts/heterogeneity-and-donors.txt (captured by replay_all.py)

Heterogeneity: chi-square test of five-C versus four-C counts across the four studies
(df = 3). p-value from the exact closed form for df = 3 (no external library).
Leave-one-donor: for each study, the five-C share recomputed with each single donor removed,
reported as the min and max. A range that stays on one side of the other studies means no
single donor makes the study split.
"""
import csv
import glob
import math
import os
from collections import defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
RECEIPTS = os.path.join(HERE, "..", "receipts")
CAP = 15000000
STUDIES = ["SRP602591", "SRP526608", "SRP439857", "SRP614107"]


def full_rows():
    rows = []
    for path in sorted(glob.glob(os.path.join(RECEIPTS, "netcup", "res", "*.tsv"))):
        with open(path, encoding="utf-8") as f:
            rows += [r for r in csv.DictReader(f, delimiter="\t") if int(r["reads"]) >= CAP]
    return rows


def call(a4, a5):
    if a4 + a5 < 1:
        return "no_tract_reads"
    if a4 >= 3 and a5 >= 3:
        return "het"
    if a5 >= 3 and a4 < 3:
        return "hom_ref_5C"
    if a4 >= 3 and a5 < 3:
        return "hom_alt_4C"
    return "low_reads"


def chi2_sf_df3(x):
    """Survival function of chi-square with 3 degrees of freedom (exact closed form)."""
    return math.erfc(math.sqrt(x / 2.0)) + math.sqrt(2.0 * x / math.pi) * math.exp(-x / 2.0)


def chi_square_heterogeneity(table):
    """table: list of (k5, n) per study. 2 x S contingency test on five-C vs four-C."""
    total5 = sum(k for k, _ in table)
    total = sum(n for _, n in table)
    p = total5 / total
    stat = 0.0
    for k, n in table:
        e5 = n * p
        e4 = n * (1 - p)
        stat += (k - e5) ** 2 / e5 + ((n - k) - e4) ** 2 / e4
    return stat, chi2_sf_df3(stat)


def main():
    rows = full_rows()
    per = defaultdict(lambda: {"study": set(), "runs": 0, "n4": 0, "n5": 0})
    for r in rows:
        d = per[r["sample"]]
        d["study"].add(r["study"])
        d["runs"] += 1
        d["n4"] += int(r["n4"])
        d["n5"] += int(r["n5"])

    with open(os.path.join(RECEIPTS, "donor-table.tsv"), "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f, delimiter="\t")
        w.writerow(["sample", "study", "full_depth_runs", "four_c", "five_c", "five_c_share", "call"])
        for s in sorted(per, key=lambda k: (sorted(per[k]["study"]), k)):
            d = per[s]
            tot = d["n4"] + d["n5"]
            w.writerow([s, ",".join(sorted(d["study"])), d["runs"], d["n4"], d["n5"],
                        "%.3f" % (d["n5"] / tot) if tot else "", call(d["n4"], d["n5"])])

    print("DONOR TABLE: %d donors -> receipts/donor-table.tsv" % len(per))
    print()
    print("Calls across all donors:")
    calls = defaultdict(int)
    for d in per.values():
        calls[call(d["n4"], d["n5"])] += 1
    for k in ("het", "hom_alt_4C", "hom_ref_5C", "low_reads", "no_tract_reads"):
        print("  %-15s %d" % (k, calls.get(k, 0)))
    print()

    # Study-level counts (donor = sample; a donor belongs to one study here)
    table = []
    print("Study heterogeneity (five-C vs four-C, read level):")
    for study in STUDIES:
        sub = [r for r in rows if r["study"] == study]
        k = sum(int(r["n5"]) for r in sub)
        n = sum(int(r["n4"]) + int(r["n5"]) for r in sub)
        table.append((k, n))
        print("  %s  five-C %d of %d" % (study, k, n))
    stat, p = chi_square_heterogeneity(table)
    print("chi-square, 4 studies, df=3: %.2f, p = %.2e" % (stat, p))
    print()

    print("Leave-one-donor range of the five-C share, within each study:")
    for study in STUDIES:
        donors = [(s, d) for s, d in per.items() if study in d["study"]]
        if not donors:
            continue
        k_all = sum(d["n5"] for _, d in donors)
        n_all = sum(d["n4"] + d["n5"] for _, d in donors)
        shares = []
        for s, d in donors:
            k = k_all - d["n5"]
            n = n_all - (d["n4"] + d["n5"])
            if n > 0:
                shares.append(100.0 * k / n)
        full_share = 100.0 * k_all / n_all if n_all else float("nan")
        if shares:
            print("  %s  all donors %.1f%%   leave-one-out min %.1f%%  max %.1f%%"
                  % (study, full_share, min(shares), max(shares)))
    print()

    print("Within-study spread (donors with at least one spanning read):")
    for study in STUDIES:
        vals = []
        for s, d in per.items():
            if study in d["study"] and d["n4"] + d["n5"] > 0:
                vals.append(d["n5"] / (d["n4"] + d["n5"]))
        if vals:
            vals.sort()
            med = vals[len(vals) // 2]
            with_5c = sum(1 for v in vals if v > 0)
            print("  %s  donors %d  median donor five-C share %.1f%%  donors with any five-C read %d"
                  % (study, len(vals), 100.0 * med, with_5c))


if __name__ == "__main__":
    main()
