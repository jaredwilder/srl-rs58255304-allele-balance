import sys, re, collections
left = "ACAATGATGGGACTCTCCCT"
c_after = re.compile(r"ACAATGATGGGACTCTCCCT(C*)")
lens = collections.Counter(); total = 0; with_left = 0
for i, line in enumerate(sys.stdin):
    if i % 4 != 1: continue
    total += 1
    s = line.strip()
    if left in s:
        with_left += 1
        m = c_after.search(s)
        lens[len(m.group(1))] += 1
print("reads", total, "with_left_anchor", with_left)
print("C-run length right after left anchor:", sorted(lens.items())[:12])
