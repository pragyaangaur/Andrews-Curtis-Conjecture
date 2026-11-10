#!/usr/bin/env python3
"""Independent checker for automorphism-merge certificates.  Standard library only,
shares no code with the generator.

Line format:  A | moves | E | B | phi:a->U,b->V
Claims checked:
  1. replaying the twelve-move tokens (iN, cNL, mN as in c14/replay14.py) from A gives exactly E;
  2. phi (a->U, b->V) is an automorphism of F(a,b): the pair (U,V) Nielsen-reduces to letters;
  3. the two relators of E are, in some order and up to inversion, phi(B_0) and phi(B_1).
Consequence: A is AC-equivalent to phi(B).  Since phi maps AC paths to AC paths and maps
(a,b) to a basis, which is Nielsen- hence AC-equivalent to (a,b), A is AC-trivial iff B is.
"""
import sys
I={'a':'A','A':'a','b':'B','B':'b'}
def R(w):
    o=[]
    for c in w:
        if o and o[-1]==I[c]: o.pop()
        else: o.append(c)
    return ''.join(o)
def V(w): return ''.join(I[c] for c in reversed(w))
def replay(pair,toks):
    r=list(pair); peak=len(r[0])+len(r[1])
    for t in toks:
        n=int(t[1]); assert n in (0,1)
        if t[0]=='i' and len(t)==2: r[n]=V(r[n])
        elif t[0]=='m' and len(t)==2: r[n]=R(r[n]+r[1-n])
        elif t[0]=='c' and len(t)==3 and t[2] in I: r[n]=R(t[2]+r[n]+I[t[2]])
        else: raise ValueError(t)
        peak=max(peak,len(r[0])+len(r[1]))
    return r,peak
def is_basis(u,v):
    u,v=R(u),R(v)
    while len(u)+len(v)>2:
        c=[(R(u+v),v),(R(u+V(v)),v),(R(v+u),v),(R(V(v)+u),v),(u,R(v+u)),(u,R(v+V(u))),(u,R(u+v)),(u,R(V(u)+v))]
        b=min(c,key=lambda p:len(p[0])+len(p[1]))
        if len(b[0])+len(b[1])>=len(u)+len(v): return False
        u,v=b
    return sorted([u.lower(),v.lower()])==['a','b']
def img(U,Vv,w): return R(''.join({'a':U,'A':V(U),'b':Vv,'B':V(Vv)}[c] for c in w))
ok=bad=0
for line in open(sys.argv[1]):
    line=line.strip()
    if not line: continue
    A,toks,E,B,phi=line.split('|')
    A=A.split(','); E=E.split(','); B=B.split(',')
    U,Vv=[s.split('->')[1] for s in phi[4:].split(',')]
    try:
        for w in A+B+E+[U,Vv]: assert w and R(w)==w and set(w)<=set(I)
        end,peak=replay(A,toks.split())
        assert end==E,'replay mismatch'
        assert is_basis(U,Vv),'phi not an automorphism'
        t=[img(U,Vv,B[0]),img(U,Vv,B[1])]
        assert any(E[0] in (t[p],V(t[p])) and E[1] in (t[1-p],V(t[1-p])) for p in (0,1)),'end is not phi(B)'
        ok+=1; print('PASS %s ~ phi(%s), %d moves, peak %d, phi: a->%s b->%s'%(','.join(A),','.join(B),len(toks.split()),peak,U,Vv))
    except AssertionError as e:
        bad+=1; print('FAIL',','.join(A),e)
print('%d passed, %d failed'%(ok,bad)); sys.exit(1 if bad else 0)
