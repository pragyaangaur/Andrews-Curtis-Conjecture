"""Exact-duplicate structure of the scored pool (data integrity, no relabelling claims).
Classes: identical ordered pair, and the two order-preserving involutions
  R: swap the two relators,  I: invert r0,  J: invert r1  (and combinations).
"""
from collections import defaultdict
from ab_bound import read
ROOT="/workspace/nucleus/work/projects/p-412f6dd3641848eaad4bbd59bf746fae/repo"

def inv(w): return tuple(-c for c in reversed(w))

def canon(rels, kind):
    r0, r1 = rels
    if kind=="id":   return (r0, r1)
    if kind=="swap": return tuple(sorted([r0, r1]))
    if kind=="inv0": return tuple(sorted([min(r0, inv(r0)), r1]))
    if kind=="all":
        c=[]
        for a in (r0, inv(r0)):
            for b in (r1, inv(r1)):
                c.append(tuple(sorted([a,b])))
        return min(c)
    raise ValueError

rows = read(f"{ROOT}/data/scored.in")
for kind in ("id","swap","inv0","all"):
    d=defaultdict(list)
    for cid, rels in rows: d[canon(rels, kind)].append(cid)
    cls=[v for v in d.values() if len(v)>1]
    print(f"{kind:5s}: {len(d)} classes, {len(cls)} classes of size>1, "
          f"{sum(len(v) for v in cls)} ids involved, largest {max((len(v) for v in cls), default=1)}")
    if kind=="id" and cls: print("   example:", cls[0][:6])
