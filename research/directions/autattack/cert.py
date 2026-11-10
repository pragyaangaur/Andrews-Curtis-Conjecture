# Turn a quotient path (list of canonical keys from qs/quot) into an explicit
# twelve-move certificate replayable by ../c14/replay14.py.
import sys
from f2 import *
from quot import WH, clen
ID=mkphi('a','b')
def comp(beta,alpha):  # beta after alpha
    return mkphi(apply(beta,alpha['a']),apply(beta,alpha['b']))
def phinv(phi):
    # inverse automorphism by search over Nielsen reduction of the basis (phi(a),phi(b))
    # track: we reduce basis (p,q) to letters by elementary moves, mirrored on (a,b) words.
    p,q=phi['a'],phi['b']; P,Q='a','b'   # invariant: phi(P)=p, phi(Q)=q
    while len(p)+len(q)>2:
        best=None
        for (np,nP) in [(red(p+q),red(P+Q)),(red(p+inv(q)),red(P+inv(Q))),(red(q+p),red(Q+P)),(red(inv(q)+p),red(inv(Q)+P))]:
            if len(np)<len(p) and (best is None or len(np)<len(best[0])): best=(np,q,nP,Q)
        for (nq,nQ) in [(red(q+p),red(Q+P)),(red(q+inv(p)),red(Q+inv(P))),(red(p+q),red(P+Q)),(red(inv(p)+q),red(inv(P)+Q))]:
            if len(nq)<len(q) and (best is None or len(nq)+len(p)<len(best[0])+len(best[1])): best=(p,nq,P,nQ)
        assert best, ('not a basis?',p,q)
        p,q,P,Q=best
    res={}
    for w,Wd in ((p,P),(q,Q)):
        if w in 'ab': res[w]=Wd
        else: res[INV[w]]=inv(Wd)
    out=mkphi(res['a'],res['b'])
    assert apply(phi,out['a'])=='a' and apply(phi,out['b'])=='b'
    return out
def skey_t(p):
    best=None
    for s in SP:
        k=key(app2(s,p))
        if best is None or k<best[0]: best=(k,s)
    return best
def canon_t(p):
    """returns (canonical key, alpha) with key == skey-class of alpha(p)."""
    p=(cyc(p[0]),cyc(p[1])); L=len(p[0])+len(p[1]); al=ID
    improved=True
    while improved:
        improved=False
        for g in WH:
            q=app2(g,p); q=(cyc(q[0]),cyc(q[1])); l2=len(q[0])+len(q[1])
            if l2<L: p,L,improved=q,l2,True; al=comp(g,al); break
    k0,s0=skey_t(p)
    seen={k0:comp(s0,al)}; st=[k0]
    while st:
        k=st.pop(); q=tuple(k.split(','))
        for g in WH:
            r=app2(g,q)
            if clen(r)==L:
                k2,s2=skey_t(r)
                if k2 not in seen: seen[k2]=comp(s2,comp(g,seen[k])); st.append(k2)
    best=min(seen)
    return best,seen[best]
def conjugator(X,Y):
    """g with X = g Y g^-1 (X,Y reduced, conjugate) else None"""
    def split(w):
        i=0;j=len(w)
        while j-i>=2 and w[i]==INV[w[j-1]]: i+=1;j-=1
        return w[:i],w[i:j]
    p,Xc=split(X); q,Yc=split(Y)
    if len(Xc)!=len(Yc): return None
    for i in range(max(1,len(Yc))):
        if Yc[i:]+Yc[:i]==Xc:
            s=Yc[:i]
            return red(p+inv(s)+inv(q))
    return None
class Tracker:
    def __init__(self,start):
        self.R=list(start); self.tok=[]; self.peak=len(start[0])+len(start[1])
    def _upd(self): self.peak=max(self.peak,len(self.R[0])+len(self.R[1]))
    def inv(self,i): self.R[i]=inv(self.R[i]); self.tok.append('i%d'%i)
    def conj(self,i,g):
        for c in reversed(g):
            self.R[i]=red(c+self.R[i]+INV[c]); self.tok.append('c%d%s'%(i,c)); self._upd()
    def mul(self,i): self.R[i]=red(self.R[i]+self.R[1-i]); self.tok.append('m%d'%i); self._upd()
    def make(self,i,target):
        """make relator i equal to target, which must be conjugate to R[i] or its inverse"""
        g=conjugator(target,self.R[i])
        if g is None:
            self.inv(i); g=conjugator(target,self.R[i]); assert g is not None,(target,self.R[i])
        self.conj(i,g); assert self.R[i]==target
def step(T,psi,k,k2):
    """T.R has psi(R) conj/inv/swap-equal to key k=(u,v). Move to key k2. returns new psi."""
    u,v=k.split(',')
    img=[apply(psi,T.R[0]),apply(psi,T.R[1])]
    # which actual relator corresponds to u
    if cmin(img[0])==cmin(u) and cmin(img[1])==cmin(v): s0,s1=0,1
    else:
        assert cmin(img[1])==cmin(u) and cmin(img[0])==cmin(v),(img,k); s0,s1=1,0
    psii=phinv(psi)
    vi=inv(v)
    for i in range(len(u)):
        x=u[i:]+u[:i]
        for y0 in (v,vi):
            for j in range(len(v)):
                y=y0[j:]+y0[:j]
                w=cyc(x+y)
                for which in (0,1):
                    Qn=(w,v) if which==0 else (u,w)
                    kk,al=canon_t(Qn)
                    if kk!=k2: continue
                    # realise: relator for u := psi^-1(x), relator for v := psi^-1(y)
                    if which==0:
                        T.make(s0,apply(psii,x)); T.make(s1,apply(psii,y)); T.mul(s0)
                    else:
                        # v replaced by conj of (x*y): use y*x = y (x y) y^-1, fine: r_v := y * x
                        T.make(s1,apply(psii,y)); T.make(s0,apply(psii,x)); T.mul(s1)
                    return comp(al,psi)
    raise Exception('no step %s -> %s'%(k,k2))
def bfs12(start,goal=('a','b'),cap=6):
    from collections import deque
    seen={tuple(start):None}; dq=deque([tuple(start)])
    while dq:
        s=dq.popleft()
        if s==goal:
            toks=[]
            while seen[s]: s,t=seen[s]; toks.append(t)
            return toks[::-1]
        for i in (0,1):
            cands=[('i%d'%i,inv(s[i])),('m%d'%i,red(s[i]+s[1-i]))]+[('c%d%s'%(i,c),red(c+s[i]+INV[c])) for c in 'aAbB']
            for t,w in cands:
                n=(w,s[1]) if i==0 else (s[0],w)
                if len(n[0])+len(n[1])<=cap and n not in seen: seen[n]=(s,t); dq.append(n)
    raise Exception('bfs12 failed')
def finish(T,psi):
    """key is a,b: psi(R) are conjugates of a^±,b^± (some order). Bring R to (a,b)."""
    psii=phinv(psi)
    img=[cyc(apply(psi,T.R[0])),cyc(apply(psi,T.R[1]))]
    assert sorted(x.lower() for x in img)==['a','b'],img
    # make R_i = psi^-1(letter) exactly: a basis (p,q)
    for i in (0,1): T.make(i,apply(psii,img[i]))
    # Nielsen reduction with tokens
    while len(T.R[0])+len(T.R[1])>2:
        done=False
        for i in (0,1):
            p,q=T.R[i],T.R[1-i]
            for e in (0,1):
                qq=inv(q) if e else q
                if len(red(p+qq))<len(p):
                    if e: T.inv(1-i)
                    T.mul(i); done=True; break
                if len(red(qq+p))<len(p):
                    if e: T.inv(1-i)
                    T.mul(i); T.conj(i,T.R[1-i]); assert T.R[i]==red(qq+p); done=True; break
            if done: break
        assert done,T.R
    for t in bfs12(T.R):
        if t[0]=='i': T.inv(int(t[1]))
        elif t[0]=='m': T.mul(int(t[1]))
        else: T.conj(int(t[1]),t[2])
    assert T.R==['a','b']
def certify(start,path):
    """start: actual pair (strings); path: keys from canon(start) to 'a,b' (python letter convention)"""
    T=Tracker(start)
    k0,psi=canon_t(start); assert k0==path[0],(k0,path[0])
    for k,k2 in zip(path,path[1:]):
        psi=step(T,psi,k,k2)
        sys.stderr.write('step ok, tokens %d, lens %d %d, psi sizes %d\n'%(len(T.tok),len(T.R[0]),len(T.R[1]),len(psi['a'])+len(psi['b'])))
    finish(T,psi)
    return T
