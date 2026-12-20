"""Per-donor allele balance at SRL rs58255304 from public RNA-seq read counts.

Input: TSVs written by count3.py on Netcup (one row per run; first 15M reads per run).
Ref allele = five C (GRCh38), alt = four C; three-C reads reported separately.
Het donor: >=3 reads of each of the 5C and 4C alleles across all its runs.
Test (pre-registered in QUESTION-LOCK.json): mean reference-allele share among het donors
with >=10 allele reads, against 0.5, with a minimum effect of 0.1 and >=40 het donors.
"""
import csv, glob, statistics, sys, collections

rows = []
for path in glob.glob(sys.argv[1] + "/*.tsv"):
    with open(path) as f:
        # Full-depth runs only: the locked question is the first 15,000,000 reads of each run.
        rows += [r for r in csv.DictReader(f, delimiter="\t") if int(r["reads"]) >= 15000000]

donor = collections.defaultdict(lambda: collections.Counter())
for r in rows:
    d = donor[r["sample"]]
    d["reads"] += int(r["reads"])
    d["exon2"] += int(r["exon2_reads"])
    d["n3"] += int(r["n3"]); d["n4"] += int(r["n4"]); d["n5"] += int(r["n5"])
    d["study:" + r["study"]] += 1

calls = collections.Counter()
het_share = []
for s, d in donor.items():
    a4, a5 = d["n4"], d["n5"]
    if a4 + a5 < 1:
        calls["no_tract_reads"] += 1
        continue
    if a4 >= 3 and a5 >= 3:
        calls["het"] += 1
        if a4 + a5 >= 10:
            het_share.append(a5 / (a4 + a5))
    elif a5 >= 3 and a4 < 3:
        calls["hom_ref_5C"] += 1
    elif a4 >= 3 and a5 < 3:
        calls["hom_alt_4C"] += 1
    else:
        calls["low_reads"] += 1

print("donors:", len(donor), dict(calls))
print("het donors with >=10 allele reads:", len(het_share))
if len(het_share) >= 40:
    m = statistics.mean(het_share)
    sd = statistics.stdev(het_share)
    se = sd / len(het_share) ** 0.5
    print("mean reference (5C) share among het donors: %.3f  (sd %.3f, se %.3f, 95%% CI %.3f-%.3f)" % (m, sd, se, m - 1.96 * se, m + 1.96 * se))
    print("pre-registered test: reference share <= 0.40 (0.5 minus 0.1 minimum effect) ->", "SUPPORTED" if m + 1.96 * se <= 0.40 else ("NOT SUPPORTED" if m - 1.96 * se >= 0.40 else "INCONCLUSIVE"))
else:
    print("NOT TESTABLE YET: fewer than 40 het donors with >=10 allele reads")
