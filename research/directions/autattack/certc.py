# Certificates from paths printed by the C++ engines (their canonical order: a<b<A<B, separator last).
import sys
import cert
from f2 import *
from quot import WH, clen
TR=str.maketrans('abAB','0123'); RT=str.maketrans('0123','abAB')
def cmin_c(w):
    w=cyc(w)
    if not w: return w
    best=None
    for u in (w,inv(w)):
        d=(u+u).translate(TR)
        for i in range(len(u)):
            c=d[i:i+len(u)]
            if best is None or c<best: best=c
    return best
def key_c(p):
    r=sorted((cmin_c(p[0]),cmin_c(p[1])),key=lambda s:(len(s),s))
    return r[0]+'9'+r[1]
def skey_t(p):
    best=None
    for s in SP:
        k=key_c(app2(s,p))
        if best is None or k<best[0]: best=(k,s)
    return best
def show(k): return k.translate(RT).replace('9',',')
def canon_t(p):
    p=(cyc(p[0]),cyc(p[1])); L=len(p[0])+len(p[1]); al=cert.ID
    improved=True
    while improved:
        improved=False
        for g in WH:
            q=app2(g,p); q=(cyc(q[0]),cyc(q[1])); l2=len(q[0])+len(q[1])
            if l2<L: p,L,improved=q,l2,True; al=cert.comp(g,al); break
    k0,s0=skey_t(p)
    seen={k0:cert.comp(s0,al)}; st=[k0]
    while st:
        k=st.pop(); q=tuple(show(k).split(','))
        for g in WH:
            r=app2(g,q)
            if clen(r)==L:
                k2,s2=skey_t(r)
                if k2 not in seen: seen[k2]=cert.comp(s2,cert.comp(g,seen[k])); st.append(k2)
    best=min(seen)
    return show(best),seen[best]
cert.canon_t=canon_t   # step() and certify() now use the C++ order
def certify_std(start,path):
    return cert.certify(start,path)
def certify_merge(A,B,path):
    """path: C++ keys from canon(A) to canon(B). Returns (tracker, phi, endpair) with
       endpair == tracker.R and each endpair relator equal to phi(B_j)^(+-1) for a bijection j."""
    T=cert.Tracker(A)
    k0,psi=canon_t(A); assert k0==path[0],(k0,path[0])
    for k,k2 in zip(path,path[1:]): psi=cert.step(T,psi,k,k2)
    kB,beta=canon_t(B); assert kB==path[-1],(kB,path[-1])
    phi=cert.comp(cert.phinv(psi),beta)
    tg=[apply(phi,B[0]),apply(phi,B[1])]
    # match
    def conjinv(x,y): return cert.conjugator(x,y) is not None or cert.conjugator(x,inv(y)) is not None
    if conjinv(tg[0],T.R[0]) and conjinv(tg[1],T.R[1]): order=(0,1)
    else: assert conjinv(tg[1],T.R[0]) and conjinv(tg[0],T.R[1]); order=(1,0)
    for i in (0,1):
        t=tg[order[i]]
        if cert.conjugator(t,T.R[i]) is None: t=inv(t)
        T.make(i,t)
    return T,phi
if __name__=='__main__':
    mode=sys.argv[1]
    if mode=='std':
        start=tuple(sys.argv[2].split(',')); path=sys.argv[3:]
        T=certify_std(start,path)
        print('%s|%s|std'%(','.join(start),' '.join(T.tok))); sys.stderr.write('tokens %d peak %d\n'%(len(T.tok),T.peak))
    else:
        A=tuple(sys.argv[2].split(',')); B=tuple(sys.argv[3].split(',')); path=sys.argv[4:]
        T,phi=certify_merge(A,B,path)
        print('%s|%s|%s|%s|phi:a->%s,b->%s'%(','.join(A),' '.join(T.tok),','.join(T.R),','.join(B),phi['a'],phi['b']))
        sys.stderr.write('tokens %d peak %d\n'%(len(T.tok),T.peak))
