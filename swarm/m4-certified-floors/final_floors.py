"""Final certified floor table for the scored pool: max of
  ab  exact distance in the (Z^2,2) abelianisation pattern database   (unbounded)
  S4  pattern database over S4, max over conjugacy classes of pairs
  S5  pattern database over S5, max over conjugacy classes of pairs
and a cross-check against the live runs/best.tsv."""
import json, pickle, statistics
from ab_bound import read, expsum
from exact_ball import ball as exact
ROOT="/workspace/nucleus/work/projects/p-412f6dd3641848eaad4bbd59bf746fae/repo"
b3,b4=pickle.load(open("pd_scored_10115.pkl","rb"))
b5=pickle.load(open("s5_scored_10115.pkl","rb"))
ex,_=exact(14)
rows=read(f"{ROOT}/data/scored.in")
tab={}
for cid,rels in rows:
    a,b=expsum(rels[0]); c,d=expsum(rels[1])
    ab=ex[a,b,c,d]; p=max(b3.get(cid,0),b4.get(cid,0),b5.get(cid,0))
    tab[cid]=(ab,p,max(ab,p))
json.dump(tab, open("floors_pool.json","w"))
h={}
for v in tab.values(): h[v[2]]=h.get(v[2],0)+1
print("combined floor histogram:", dict(sorted(h.items())))
print("means: ab %.2f  pattern %.2f  combined %.2f" %
      (statistics.mean(v[0] for v in tab.values()), statistics.mean(v[1] for v in tab.values()),
       statistics.mean(v[2] for v in tab.values())))
print("ids where pattern bound alone beats ab:", sum(1 for v in tab.values() if v[1]>v[0]))
best={}
for line in open(f"{ROOT}/runs/best.tsv"):
    p=line.rstrip("\n").split("\t")
    if len(p)>=5 and p[0]!="id": best[p[0]]=(int(p[1]), p[3])
print("live runs/best.tsv rows:", len(best))
viol=[(c,best[c][0],tab[c][2]) for c in best if c in tab and best[c][0]<tab[c][2]]
print("rows BELOW certified floor (would be a contradiction):", len(viol), viol[:5])
eq=[(c,best[c][0],best[c][1]) for c in best if c in tab and best[c][0]==tab[c][2]]
print("rows certified optimal by the floor:", len(eq), eq[:10])
gaps=sorted((best[c][0]-tab[c][2],c,best[c][0],tab[c][2]) for c in best if c in tab)
print("smallest gaps:", gaps[:8])
