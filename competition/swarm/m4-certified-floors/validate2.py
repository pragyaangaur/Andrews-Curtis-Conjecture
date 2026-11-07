import json, pickle, statistics
from ab_bound import expsum
from exact_ball import ball as exact
ROOT="/workspace/nucleus/work/projects/p-412f6dd3641848eaad4bbd59bf746fae/repo"
d=json.load(open(f"{ROOT}/upstream/competition/examples/training_424.json"))
b3,b4=pickle.load(open("pd_train_424.pkl","rb"))
b5=pickle.load(open("s5_train_424.pkl","rb"))
ex,_=exact(14)
def floors(inst):
    tid=inst["training_id"]; r0=tuple(inst["initial_relators"][0]); r1=tuple(inst["initial_relators"][1])
    a,b=expsum(r0); c,dd=expsum(r1)
    ab=ex[(a,b,c,dd)]; p4=max(b3.get(tid,0),b4.get(tid,0)); p5=b5.get(tid,0)
    return ab,p4,p5
for name,sel in (("ab",lambda f:f[0]),("ab+S4",lambda f:max(f[0],f[1])),("ab+S4+S5",lambda f:max(f))):
    gaps=[]; viol=0; tight=0
    for inst in d["instances"]:
        L=len(inst["moves"]); fl=sel(floors(inst))
        if fl>L: viol+=1
        if fl==L: tight+=1
        gaps.append(L-fl)
    print(f"{name:10s} violations {viol}  certified-optimal {tight}  gap min {min(gaps)} median {statistics.median(gaps)} mean {statistics.mean(gaps):.1f}")
