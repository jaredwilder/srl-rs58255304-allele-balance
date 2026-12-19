import csv, sys, collections
rows = list(csv.DictReader(sys.stdin, delimiter="\t", fieldnames=["study","run","sample","reads","exon2","n3","n4","n5","other"]))
donor = collections.Counter()
per = collections.defaultdict(lambda: [0, 0])
for r in rows:
    if r["run"] == "run":
        continue
    per[r["sample"]][0] += int(r["n4"])
    per[r["sample"]][1] += int(r["n5"])
het = [s for s, (a4, a5) in per.items() if a4 >= 3 and a5 >= 3]
print("HET %d donors_seen %d runs %d" % (len(het), len(per), len(rows)))
