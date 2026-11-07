"""Cross-check the certified abelianisation floor against runs/best.tsv.

For every row of runs/best.tsv:
  * floor = d_ab(initial exponent-sum matrix), a certified lower bound on the
    length of ANY ac-r2-v1 path from that presentation to (x,y);
  * if recorded length == floor, the recorded path is certified optimal with no
    search at all;
  * if recorded length < floor, either the invariance argument is wrong or the
    row is wrong - a hard contradiction, so we look for it explicitly.
"""
import json
from ab_bound import ball, expsum, read

ROOT = "/workspace/nucleus/work/projects/p-412f6dd3641848eaad4bbd59bf746fae/repo"

dist = ball(16)
floor = {}
pres = {}
for cid, rels in read(f"{ROOT}/data/scored.in"):
    a, b = expsum(rels[0]); c, d = expsum(rels[1])
    floor[cid] = dist[(a, b, c, d)]
    pres[cid] = rels

rows = []
with open(f"{ROOT}/runs/best.tsv") as f:
    hdr = f.readline().rstrip("\n").split("\t")
    for line in f:
        p = line.rstrip("\n").split("\t")
        if len(p) < 5:
            continue
        cid, length, method, po, path = p[0], int(p[1]), p[2], p[3], p[4]
        moves = json.loads(path)
        rows.append((cid, length, method, po, moves))

print("rows", len(rows), "header", hdr)
viol = [r for r in rows if r[1] < floor.get(r[0], 99)]
print("rows whose length is below the certified floor:", len(viol), [(v[0], v[1], floor.get(v[0])) for v in viol][:10])
print("rows with path length != recorded length:",
      [(r[0], r[1], len(r[4])) for r in rows if len(r[4]) != r[1]][:10])
missing = [r[0] for r in rows if r[0] not in floor]
print("rows not in data/scored.in:", len(missing), missing[:5])
tight = [(r[0], r[1], floor[r[0]], r[3]) for r in rows if r[0] in floor and r[1] == floor[r[0]]]
print("rows certified OPTIMAL by the floor (length == floor):", len(tight))
for t in tight:
    print("   ", t)
gap = sorted((r[1] - floor[r[0]], r[0], r[1], floor[r[0]], r[3]) for r in rows if r[0] in floor)
print("smallest gaps (length - floor):", gap[:12])
print("largest gaps:", gap[-5:])
po = [r for r in rows if r[3] == "yes"]
print("proven_optimal=yes rows:", len(po), " lengths:", sorted(r[1] for r in po))
print("   of those, floor == length:", sum(1 for r in po if r[1] == floor.get(r[0])))
print("   of those, length - floor:", sorted(r[1] - floor[r[0]] for r in po if r[0] in floor))
