import sys, re
run, mate = sys.argv[1], sys.argv[2]
anch = open('/srv/doubt-srl/anchors2.txt').read().split()
fwd = re.compile(r'ACAATGATGGGACTCTCCCT(C+)TGATGTCCCTCC')
rev = re.compile(r'GGAGGGACATCA(G+)AGGGAGAGTCCCATCATTGT')
n = 0; exon = 0; span = {}
for i, line in enumerate(sys.stdin):
    if i % 4 != 1: continue
    n += 1
    s = line.strip()
    if any(a in s for a in anch): exon += 1
    m = fwd.search(s) or rev.search(s)
    if m:
        L = len(m.group(1)); span[L] = span.get(L, 0) + 1
with open('/srv/doubt-srl/out/%s.%s.cov.tsv' % (run, mate), 'w') as f:
    f.write('run\tmate\treads\texon2_reads\tn3\tn4\tn5\n')
    f.write('%s\t%s\t%d\t%d\t%d\t%d\t%d\n' % (run, mate, n, exon, span.get(3,0), span.get(4,0), span.get(5,0)))
print(run, mate, n, exon, span)
