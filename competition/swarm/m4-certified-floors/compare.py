import json
from ab_bound import ball, read, expsum
from exact_ball import ball as exact
ROOT="/workspace/nucleus/work/projects/p-412f6dd3641848eaad4bbd59bf746fae/repo"
b40 = ball(14, bound=40)
ex, _ = exact(14)
rows = read(f"{ROOT}/data/scored.in")
d1 = [b40[(expsum(r[0])+expsum(r[1]))] for _,r in rows]
d2 = [ex[(expsum(r[0])+expsum(r[1]))] for _,r in rows]
print("bounded(bound=40) vs exact(unbounded) distances identical:", d1==d2)
print("hist:", {k: d2.count(k) for k in sorted(set(d2))})
# cross-check against runs/best.tsv
import statistics
best={}
for line in open(f"{ROOT}/runs/best.tsv"):
    p=line.rstrip("\n").split("\t")
    if len(p)>=5 and p[0]!="id":
        best[p[0]]=(int(p[1]), p[3])
fl = {cid: d2[i] for i,(cid,_) in enumerate(rows)}
pairs = [(fl[c], best[c][0]) for c in best]
print("rows:", len(pairs), " floor range:", min(p[0] for p in pairs), max(p[0] for p in pairs))
import math
def spearman(x,y):
    def rk(v):
        s=sorted(range(len(v)), key=lambda i:v[i]); r=[0]*len(v)
        for pos,i in enumerate(s): r[i]=pos
        return r
    rx,ry=rk(x),rk(y); n=len(x)
    mx=sum(rx)/n; my=sum(ry)/n
    num=sum((rx[i]-mx)*(ry[i]-my) for i in range(n))
    den=math.sqrt(sum((rx[i]-mx)**2 for i in range(n))*sum((ry[i]-my)**2 for i in range(n)))
    return num/den
print("Spearman(floor, recorded length) on runs/best.tsv: %.3f" % spearman([p[0] for p in pairs],[p[1] for p in pairs]))
# by floor bucket: min recorded length
from collections import defaultdict
bk=defaultdict(list)
for f,l in pairs: bk[f].append(l)
for f in sorted(bk): print("  floor",f,"n=",len(bk[f]),"min/median/max length:",min(bk[f]),statistics.median(bk[f]),max(bk[f]))
