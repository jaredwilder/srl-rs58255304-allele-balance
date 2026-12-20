"""Per-study breakdown of the read-level five-C share, full-depth runs only.

Input: receipts/netcup/res/*.tsv (full-depth rows: reads >= 15,000,000) and ENA run metadata
in receipts/ena/filereport-<study>.tsv (platform, library selection).
Reports, per study and pooled: runs, donors, four-C and five-C spanning reads, five-C share with
an exact Clopper-Pearson 95% interval, the left-anchor five-C share where that column exists, and
the donors called heterozygous (>=3 four-C and >=3 five-C reads across their full-depth runs).
Writes nothing; captured to receipts/study-breakdown.txt.
"""
import csv
import glob
import os
import sys
from collections import Counter, defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from discordance_test import clopper_pearson  # noqa: E402

RECEIPTS = os.path.join(HERE, "..", "receipts")
CAP = 15000000
STUDIES = ["SRP602591", "SRP526608", "SRP439857", "SRP614107"]


def ena_meta():
    meta = {}
    for study in STUDIES:
        path = os.path.join(RECEIPTS, "ena", "filereport-%s.tsv" % study)
        with open(path, encoding="utf-8") as f:
            for r in csv.DictReader(f, delimiter="\t"):
                meta[r["run_accession"]] = r
    return meta


def full_rows():
    rows = []
    for path in sorted(glob.glob(os.path.join(RECEIPTS, "netcup", "res", "*.tsv"))):
        with open(path, encoding="utf-8") as f:
            rows += [r for r in csv.DictReader(f, delimiter="\t") if int(r["reads"]) >= CAP]
    return rows


def share_line(label, k5, n):
    if n == 0:
        return "%-14s no spanning reads" % label
    lo, hi = clopper_pearson(k5, n)
    return "%-14s five-C %4d of %4d = %5.1f%%  (95%% CI %4.1f%% to %4.1f%%)" % (
        label, k5, n, 100.0 * k5 / n, 100.0 * lo, 100.0 * hi)


def main():
    meta = ena_meta()
    rows = full_rows()
    print("full-depth runs: %d   donors: %d" % (len(rows), len(set(r["sample"] for r in rows))))
    print()
    print("Five-C share of tract-spanning reads, by study (right-flank count)")
    tot4 = tot5 = 0
    for study in STUDIES:
        sub = [r for r in rows if r["study"] == study]
        n4 = sum(int(r["n4"]) for r in sub)
        n5 = sum(int(r["n5"]) for r in sub)
        tot4 += n4
        tot5 += n5
        donors = len(set(r["sample"] for r in sub))
        print("%s  runs %2d  donors %2d  4C %4d  5C %3d" % (study, len(sub), donors, n4, n5))
        print("   " + share_line("", n5, n4 + n5))
        models = Counter(meta[r["run"]]["instrument_model"] for r in sub if r["run"] in meta)
        libs = Counter(meta[r["run"]]["library_selection"] for r in sub if r["run"] in meta)
        print("   platform %s; library %s" % (dict(models), dict(libs)))
        left = [r for r in sub if "left4" in r]
        if left:
            l4 = sum(int(r["left4"]) for r in left)
            l5 = sum(int(r["left5"]) for r in left)
            print("   left-anchor (no right flank required): five-C %d of %d = %.1f%%  (%d runs)"
                  % (l5, l4 + l5, 100.0 * l5 / (l4 + l5) if l4 + l5 else 0.0, len(left)))
    print()
    print(share_line("POOLED", tot5, tot4 + tot5))
    left = [r for r in rows if "left4" in r]
    l4 = sum(int(r["left4"]) for r in left)
    l5 = sum(int(r["left5"]) for r in left)
    print("POOLED left-anchor: five-C %d of %d = %.1f%%  (%d runs with the column)"
          % (l5, l4 + l5, 100.0 * l5 / (l4 + l5) if l4 + l5 else 0.0, len(left)))
    print()
    per = defaultdict(lambda: [0, 0, set()])
    for r in rows:
        d = per[r["sample"]]
        d[0] += int(r["n4"])
        d[1] += int(r["n5"])
        d[2].add(r["study"])
    het = sorted((s, v) for s, v in per.items() if v[0] >= 3 and v[1] >= 3)
    print("donors with spanning reads: %d" % sum(1 for v in per.values() if v[0] + v[1] > 0))
    print("donors called heterozygous (>=3 four-C and >=3 five-C): %d" % len(het))
    for s, v in het:
        print("  %s  4C %d  5C %d  study %s" % (s, v[0], v[1], ",".join(sorted(v[2]))))
    print("pre-registered gate: 40 heterozygous donors; currently %d" % len(het))


if __name__ == "__main__":
    main()
