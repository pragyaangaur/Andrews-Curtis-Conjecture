import json, pickle, statistics
from ab_bound import read, expsum
from exact_ball import ball as exact
ROOT="/workspace/nucleus/work/projects/p-412f6dd3641848eaad4bbd59bf746fae/repo"
b3,b4 = pickle.load(open("pd_scored_10115.pkl","rb"))
ex,_ = exact(14)
rows = read(f"{ROOT}/data/scored.in")
fl={}; pd={}; comb={}
for cid, rels in rows:
    a,b=expsum(rels[0]); c,d=expsum(rels[1])
    ab=ex[a,b,c,d]; p=max(b3.get(cid,0), b4.get(cid,0))
    fl[cid]=ab; pd[cid]=p; comb[cid]=max(ab,p)
h={}
for v in comb.values(): h[v]=h.get(v,0)+1
print("combined floor histogram:", dict(sorted(h.items())))
better=[cid for cid in fl if pd[cid]>fl[cid]]
print("ids where the S3/S4 pattern bound strictly beats the abelianisation bound:", len(better), better[:5])
print("mean abelian floor %.2f, mean pattern floor %.2f, mean combined %.2f" %
      (statistics.mean(fl.values()), statistics.mean(pd.values()), statistics.mean(comb.values())))
# against live runs/best.tsv
best={}
for line in open(f"{ROOT}/runs/best.tsv"):
    p=line.rstrip("\n").split("\t")
    if len(p)>=5 and p[0]!="id": best[p[0]]=(int(p[1]), p[3])
print("runs/best.tsv rows:", len(best))
viol=[(c,best[c][0],comb[c]) for c in best if c in comb and best[c][0]<comb[c]]
print("rows below the COMBINED certified floor:", len(viol), viol[:5])
eq=[(c,best[c][0]) for c in best if c in comb and best[c][0]==comb[c]]
print("rows certified optimal by the combined floor:", len(eq), eq[:10])
gaps=sorted((best[c][0]-comb[c], c, best[c][0], comb[c]) for c in best if c in comb)
print("smallest gaps:", gaps[:10])
json.dump(comb, open("floors_combined.json","w"))
print("wrote floors_combined.json")
