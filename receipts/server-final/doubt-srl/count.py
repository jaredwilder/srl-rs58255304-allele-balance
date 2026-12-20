import sys, re
run, mate = sys.argv[1], sys.argv[2]
fwd = re.compile(r"ACAATGATGGGACTCTCCCT(C+)TGATGTCCCTCC")
rev = re.compile(r"GGAGGGACATCA(G+)AGGGAGAGTCCCATCATTGT")
counts = {}
n = 0; hit = 0
for i, line in enumerate(sys.stdin):
    if i % 4 != 1:
        continue
    n += 1
    s = line.strip()
    m = fwd.search(s)
    if m:
        L = len(m.group(1))
    else:
        m = rev.search(s)
        if not m:
            continue
        L = len(m.group(1))
    hit += 1
    counts[L] = counts.get(L, 0) + 1
with open("/srv/doubt-srl/out/%s.%s.tsv" % (run, mate), "w") as f:
    f.write("run\tmate\treads\tspanning\tn3\tn4\tn5\tn_other\n")
    f.write("%s\t%s\t%d\t%d\t%d\t%d\t%d\t%d\n" % (run, mate, n, hit, counts.get(3,0), counts.get(4,0), counts.get(5,0), hit - counts.get(3,0)-counts.get(4,0)-counts.get(5,0)))
print(run, mate, n, hit, counts)
