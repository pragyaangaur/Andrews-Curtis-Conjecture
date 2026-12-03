# Free group F(a,b) words as strings over a,A,b,B (A=a^-1, B=b^-1).
import itertools
INV = {'a':'A','A':'a','b':'B','B':'b'}
def red(w):
    out=[]
    for c in w:
        if out and out[-1]==INV[c]: out.pop()
        else: out.append(c)
    return ''.join(out)
def inv(w): return ''.join(INV[c] for c in reversed(w))
def cyc(w):
    w=red(w)
    i=0;j=len(w)
    while j-i>=2 and w[i]==INV[w[j-1]]: i+=1;j-=1
    return w[i:j]
def cmin(w):
    """least representative of cyclic word up to rotation and inversion"""
    w=cyc(w)
    if not w: return w
    best=None
    for u in (w,inv(w)):
        d=u+u
        for i in range(len(u)):
            c=d[i:i+len(u)]
            if best is None or c<best: best=c
    return best
def key(p):
    r=sorted((cmin(p[0]),cmin(p[1])),key=lambda s:(len(s),s))
    return r[0]+','+r[1]
def apply(phi,w):
    return red(''.join(phi[c] for c in w))
def mkphi(xa,xb):
    return {'a':xa,'A':inv(xa),'b':xb,'B':inv(xb)}
def app2(phi,p): return (apply(phi,p[0]),apply(phi,p[1]))
# signed permutations (8)
SP=[mkphi(x,y) for x,y in [('a','b'),('A','b'),('a','B'),('A','B'),('b','a'),('B','a'),('b','A'),('B','A')]]
def skey(p):
    """key up to signed letter permutations as well"""
    return min(key(app2(s,p)) for s in SP)
# Nielsen generators of Aut(F2) (transvections); with SP they generate Aut(F2)
NG=[mkphi(x,y) for x,y in [('ab','b'),('aB','b'),('ba','b'),('Ba','b'),('a','ba'),('a','bA'),('a','ab'),('a','Ab')]]
def tl(k):
    return len(k)-1
