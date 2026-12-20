import sys
anch=open('/srv/doubt-srl/seqs.txt').read().split()
seqs=[]
for n,line in enumerate(sys.stdin):
    if n%4==1:
        seqs.append(line.strip())
    if len(seqs)>=3000000: break
print('reads',len(seqs))
for a in anch:
    c=sum(1 for r in seqs if a in r)
    print(a,c)
