import sys, re
study, run, sample = sys.argv[1], sys.argv[2], sys.argv[3]
anch = open("/srv/doubt-srl/anchors2.txt").read().split()
fwd = re.compile(r"ACAATGATGGGACTCTCCCT(C+)TGATGTCCCTCC")
rev = re.compile(r"GGAGGGACATCA(G+)AGGGAGAGTCCCATCATTGT")
lfwd = re.compile(r"ACAATGATGGGACTCTCCCT(C+)")
lrev = re.compile(r"(G+)AGGGAGAGTCCCATCATTGT")
n = 0; exon = 0; span = {}; left = {}
for i, line in enumerate(sys.stdin):
    if i % 4 != 1: continue
    n += 1
    s = line.strip()
    if any(a in s for a in anch): exon += 1
    m = fwd.search(s) or rev.search(s)
    if m:
        L = len(m.group(1)); span[L] = span.get(L, 0) + 1
    m2 = lfwd.search(s)
    if m2:
        L2 = len(m2.group(1)); left[L2] = left.get(L2, 0) + 1
    else:
        m3 = lrev.search(s)
        if m3:
            L3 = len(m3.group(1)); left[L3] = left.get(L3, 0) + 1
tot = sum(span.values())
with open("/srv/doubt-srl/res/%s.tsv" % run, "w") as f:
    f.write("study\trun\tsample\treads\texon2_reads\tn3\tn4\tn5\tn_other\tleft3\tleft4\tleft5\tleft_other\n")
    lo = sum(left.values())
    f.write("%s\t%s\t%s\t%d\t%d\t%d\t%d\t%d\t%d\t%d\t%d\t%d\t%d\n" % (study, run, sample, n, exon, span.get(3,0), span.get(4,0), span.get(5,0), tot-span.get(3,0)-span.get(4,0)-span.get(5,0), left.get(3,0), left.get(4,0), left.get(5,0), lo-left.get(3,0)-left.get(4,0)-left.get(5,0)))
