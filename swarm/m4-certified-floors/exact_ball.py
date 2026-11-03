"""Unbounded BFS: distances from I in the 6-generator row-operation graph.
No entry bound, so the result is the exact d_ab."""
import sys, time
from ab_bound import gen, read, expsum
ROOT="/workspace/nucleus/work/projects/p-412f6dd3641848eaad4bbd59bf746fae/repo"

def ball(maxdepth):
    dist = {(1,0,0,1): 0}
    frontier = [(1,0,0,1)]
    sizes=[1]
    for d in range(1, maxdepth+1):
        nxt=[]
        for m in frontier:
            for n in gen(*m):
                if n not in dist:
                    dist[n]=d; nxt.append(n)
        frontier=nxt; sizes.append(len(dist))
    return dist, sizes

t=time.time()
dist, sizes = ball(14)
print("exact ball depth 14:", len(dist), "matrices; cumulative sizes:", sizes, f"{time.time()-t:.2f}s")
# largest entry in the ball
print("max |entry| in ball:", max(max(abs(t) for t in m) for m in dist))
import json
out={}
for name in ("scored","train","ms"):
    for cid, rels in read(f"{ROOT}/data/{name}.in"):
        a,b=expsum(rels[0]); c,d=expsum(rels[1])
        out[cid]=dist[(a,b,c,d)]
json.dump(out, open("floors.json","w"))
print("wrote floors.json", len(out))
