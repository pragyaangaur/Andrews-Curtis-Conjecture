# Search in the quotient of AC states by Out(F2), conjugation, inversion, swap.
import sys, heapq, time, pickle, os
from f2 import *
WH=[mkphi(x,y) for x,y in [('ab','b'),('aB','b'),('a','ba'),('a','bA')]]
def clen(p): return len(cyc(p[0]))+len(cyc(p[1]))
_cache={}
def canon(p):
    """canonical representative of the Out(F2) x conj x inv x swap orbit (Whitehead)."""
    p=(cyc(p[0]),cyc(p[1])); L=len(p[0])+len(p[1])
    improved=True
    while improved:
        improved=False
        for g in WH:
            q=app2(g,p); q=(cyc(q[0]),cyc(q[1])); l2=len(q[0])+len(q[1])
            if l2<L: p,L,improved=q,l2,True; break
    k0=skey(p)
    if k0 in _cache: return _cache[k0]
    seen={k0}; st=[k0]
    while st:
        k=st.pop(); q=tuple(k.split(','))
        for g in WH:
            r=app2(g,q)
            if clen(r)==L:
                k2=skey(r)
                if k2 not in seen: seen.add(k2); st.append(k2)
    best=min(seen)
    for k in seen: _cache[k]=best
    return best
def neighbours(k):
    u,v=k.split(',')
    out=set()
    ru=[u[i:]+u[:i] for i in range(len(u))]
    rv=[v[i:]+v[:i] for i in range(len(v))]
    vi=inv(v); rvi=[vi[i:]+vi[:i] for i in range(len(v))]
    for x in ru:
        for y in rv+rvi:
            w=cyc(x+y)
            out.add((w,v)); out.add((u,w))
    return out
def load_status():
    fn='status.pkl'
    if os.path.exists(fn): return pickle.load(open(fn,'rb'))
    status={}
    for line in open('../c14/final_classes.txt'):
        L,st,p=[s.strip() for s in line.split('|')]
        status.setdefault(canon(tuple(p.split(','))),set()).add(st)
    pickle.dump(status,open(fn,'wb'))
    return status
