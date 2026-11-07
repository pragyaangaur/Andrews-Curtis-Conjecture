"""Validate the certified lower bound against the 424 OFFICIAL published training
paths (upstream/competition/examples/training_424.json).  A lower bound that is
sound must never exceed a known solution length.  This is an external test: the
paths are published by the competition, not produced by us."""
import json, pickle, statistics
from ab_bound import expsum
from exact_ball import ball as exact
ROOT="/workspace/nucleus/work/projects/p-412f6dd3641848eaad4bbd59bf746fae/repo"
d=json.load(open(f"{ROOT}/upstream/competition/examples/training_424.json"))
b3,b4=pickle.load(open("pd_train_424.pkl","rb"))
ex,_=exact(14)
viol=[]; tight=[]; gaps=[]
for inst in d["instances"]:
    tid=inst["training_id"]; r0=tuple(inst["initial_relators"][0]); r1=tuple(inst["initial_relators"][1])
    L=len(inst["moves"])
    a,b=expsum(r0); c,dd=expsum(r1)
    ab=ex[(a,b,c,dd)]
    pd=max(b3.get(tid,0), b4.get(tid,0))
    fl=max(ab,pd)
    if fl>L: viol.append((tid,L,fl,ab,pd))
    if fl==L: tight.append((tid,L))
    gaps.append(L-fl)
print("instances:", len(d["instances"]))
print("VIOLATIONS (floor > published length):", len(viol), viol[:5])
print("certified optimal (floor == published length):", len(tight), tight[:8])
print("gap published_length - floor: min %d median %d mean %.2f max %d" %
      (min(gaps), statistics.median(gaps), statistics.mean(gaps), max(gaps)))
h={}
for g in gaps: h[g]=h.get(g,0)+1
print("gap histogram:", dict(sorted(h.items())))
print("published length stats:", d["length_stats"])
