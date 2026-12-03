import json
tab=json.load(open("floors_pool.json"))
with open("floors_pool.tsv","w") as f:
    f.write("id\tfloor_ab\tfloor_pattern\tfloor_combined\n")
    for cid in sorted(tab):
        a,p,c=tab[cid]
        f.write(f"{cid}\t{a}\t{p}\t{c}\n")
print("wrote floors_pool.tsv", len(tab), "rows")
best={}
for line in open("/workspace/nucleus/work/projects/p-412f6dd3641848eaad4bbd59bf746fae/repo/runs/best.tsv"):
    p=line.rstrip("\n").split("\t")
    if len(p)>=5 and p[0]!="id": best[p[0]]=(int(p[1]),p[3])
near=[{"id":c,"best_known_length":best[c][0],"certified_floor":tab[c][2],"proven_optimal_claimed":best[c][1]}
      for c in best if c in tab and best[c][0]-tab[c][2]<=3]
json.dump(sorted(near,key=lambda r:(r["best_known_length"]-r["certified_floor"], r["id"])), open("near_floor.json","w"), indent=1)
print("near-floor rows (gap<=3):", len(near))
