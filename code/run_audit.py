"""Per-run audit: status of every run the batch has written, from the receipts folder.

FULL-DEPTH  = reads >= 15,000,000 (the counting cap); counted in every total.
TRUNCATED   = reads < 15,000,000 (a stream dropped or a job was stopped); quarantined, never counted.
Writes receipts/run-audit.tsv.
"""
import csv
import glob
import os

HERE = os.path.dirname(os.path.abspath(__file__))
RECEIPTS = os.path.join(HERE, "..", "receipts", "netcup")
OUT = os.path.join(HERE, "..", "receipts", "run-audit.tsv")
CAP = 15000000

rows = []
seen = set()
# One row per run. A run's current result in res/ wins over any older copy in res-truncated/,
# so a run that was quarantined and later re-run is counted once, by its current result.
for folder in ("res", "res-truncated"):
    for path in sorted(glob.glob(os.path.join(RECEIPTS, folder, "*.tsv"))):
        with open(path) as f:
            for r in csv.DictReader(f, delimiter="\t"):
                if r["run"] in seen:
                    continue
                seen.add(r["run"])
                reads = int(r["reads"])
                status = "FULL-DEPTH" if (folder == "res" and reads >= CAP) else "TRUNCATED-QUARANTINED"
                rows.append([status, r["study"], r["run"], r["sample"], reads,
                             r["exon2_reads"], r["n3"], r["n4"], r["n5"], r["n_other"]])

with open(OUT, "w", newline="") as f:
    w = csv.writer(f, delimiter="\t")
    w.writerow(["status", "study", "run", "sample", "reads", "exon2_reads", "n3", "n4", "n5", "other"])
    w.writerows(sorted(rows, key=lambda r: (r[0], r[2])))

full = [r for r in rows if r[0] == "FULL-DEPTH"]
short = [r for r in rows if r[0] != "FULL-DEPTH"]
print("runs audited: %d" % len(rows))
print("full-depth: %d   quarantined: %d" % (len(full), len(short)))
print("full-depth spanning reads: 4C=%d 5C=%d" % (sum(int(r[7]) for r in full), sum(int(r[8]) for r in full)))
