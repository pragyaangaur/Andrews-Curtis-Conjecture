"""Sharpen the pattern bound with S5 (120 elements), computing each pair's
distance inside the subgroup H = <gx,gy> actually generated, which is the
strongest sound projected distance for that map."""
import itertools, sys, time, json, pickle
import numpy as np
from ab_bound import read, expsum
from exact_ball import ball as exact
ROOT="/workspace/nucleus/work/projects/p-412f6dd3641848eaad4bbd59bf746fae/repo"

def tables(n):
    pl=list(itertools.permutations(range(n))); idx={p:i for i,p in enumerate(pl)}; N=len(pl)
    comp=np.zeros(N*N,dtype=np.int32)
    for i,p in enumerate(pl):
        for j,q in enumerate(pl):
            comp[i*N+j]=idx[tuple(p[q[k]] for k in range(n))]
    inv=np.array([idx[tuple(p.index(k) for k in range(n))] for p in pl],dtype=np.int32)
    return pl,idx,comp,inv,N

def classes(N,comp,inv,limit=None):
    seen=set(); reps=[]
    for a in range(N):
        for b in range(N):
            if (a,b) in seen: continue
            orb=set()
            for q in range(N):
                qi=inv[q]; orb.add((comp[comp[q*N+a]*N+qi], comp[comp[q*N+b]*N+qi]))
            seen|=orb; reps.append((a,b))
            if limit and len(reps)>=limit: return reps
    return reps

def subgroup(a,b,N,comp,inv):
    S={0,a,b}; frontier=[a,b]
    while frontier:
        nf=[]
        for x in frontier:
            for y in (a,b,inv[a],inv[b]):
                z=comp[x*N+y]
                if z not in S: S.add(z); nf.append(z)
        frontier=nf
    return sorted(S)

def bfs_H(H,N,comp,inv,gx,gy,target):
    Hs=set(H)
    cg=[comp[comp[g*N+x]*N+inv[g]] for g in (gx,inv[gx],gy,inv[gy]) for x in [0]]
    cgj=[[comp[comp[g*N+x]*N+inv[g]] for x in H] for g in (gx,inv[gx],gy,inv[gy])]
    hpos={h:i for i,h in enumerate(H)}
    n=len(H)
    def ix(u): return hpos[u]
    dist={target:0}; fr=[target]; d=0
    mul=lambda x,y: comp[x*N+y]
    while fr:
        d+=1; nx=[]
        for (u,v) in fr:
            cand=[(inv[u],v),(u,inv[v]),(mul(u,v),v),(mul(u,inv[v]),v),(u,mul(v,u)),(u,mul(v,inv[u]))]
            for c in cgj:
                cand.append((c[ix(u)],v)); cand.append((u,c[ix(v)]))
            for s in cand:
                if s not in dist: dist[s]=d; nx.append(s)
        fr=nx
    return dist

def imgs(w,gx,gy,N,comp,inv):
    st=0
    for c in w:
        st=comp[st*N+(gx if c==1 else inv[gx] if c==-1 else gy if c==2 else inv[gy])]
    return st

if __name__=="__main__":
    which=sys.argv[1]; lim=int(sys.argv[2]) if len(sys.argv)>2 else 10**9
    cl=int(sys.argv[3]) if len(sys.argv)>3 else 10**9
    rows=read(f"{ROOT}/data/{which}.in")[:lim]
    pl,idx,comp,inv,N=tables(5)
    t=time.time(); reps=classes(N,comp,inv,limit=cl)
    print(f"S5: {N} elements, {len(reps)} conjugacy classes ({time.time()-t:.1f}s)")
    best={}
    t=time.time()
    for k,(gx,gy) in enumerate(reps):
        H=subgroup(gx,gy,N,comp,inv)
        dist=bfs_H(H,N,comp,inv,gx,gy,(gx,gy))
        for cid,rels in rows:
            u=imgs(rels[0],gx,gy,N,comp,inv); v=imgs(rels[1],gx,gy,N,comp,inv)
            s=(u,v)
            if s in dist and dist[s]>best.get(cid,-1): best[cid]=dist[s]
        if k%50==0: print(f"   {k}/{len(reps)} {time.time()-t:.1f}s", flush=True)
    print(f"done {time.time()-t:.1f}s")
    pickle.dump(best, open(f"s5_{which}_{len(rows)}.pkl","wb"))
    h={}
    for cid,_ in rows: h[best.get(cid,0)]=h.get(best.get(cid,0),0)+1
    print("S5 floor histogram:", dict(sorted(h.items())))
