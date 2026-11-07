"""Screen against SL(2,5), the binary icosahedral group (order 120): the one
small perfect group with no faithful 2-generated action inside S5."""
import numpy as np, itertools, time
from quotient import read
ROOT="/workspace/nucleus/work/projects/p-412f6dd3641848eaad4bbd59bf746fae/repo"

def build(p):
    els=[(a,b,c,d) for a in range(p) for b in range(p) for c in range(p) for d in range(p)
         if (a*d-b*c)%p==1%p]
    idx={e:i for i,e in enumerate(els)}
    n=len(els)
    comp=np.zeros(n*n,dtype=np.int32)
    for i,(a,b,c,d) in enumerate(els):
        for j,(e,f,g,h) in enumerate(els):
            comp[i*n+j]=idx[((a*e+b*g)%p,(a*f+b*h)%p,(c*e+d*g)%p,(c*f+d*h)%p)]
    inv=np.array([idx[((d)%p,(-b)%p,(-c)%p,(a)%p)] for (a,b,c,d) in els],dtype=np.int32)
    return els,idx,comp,inv

def screen(rows,p=5):
    els,idx,comp,inv=build(p)
    n=len(els)
    P=np.array([(a,b) for a in range(n) for b in range(n)],dtype=np.int32)
    I=idx[(1,0,0,1)]
    img={1:P[:,0],-1:inv[P[:,0]],2:P[:,1],-2:inv[P[:,1]]}
    m=len(P); hits=[]; t=time.time(); nl=0
    for cid,rels in rows:
        sat=np.ones(m,dtype=bool)
        for w in rels:
            st=np.full(m,I,dtype=np.int32)
            for c in w:
                nl+=1
                st=comp[st*n+img[c]]
            sat&=(st==I)
        if sat.sum()!=1:
            hits.append((cid,int(sat.sum())))
    print(f"SL(2,{p}): order {n}, {m} pairs, {nl} letters, {time.time()-t:.1f}s, hits {len(hits)}", hits[:5])
    return hits

if __name__=="__main__":
    import sys
    which=sys.argv[1]; lim=int(sys.argv[2]) if len(sys.argv)>2 else 10**9
    rows=read(f"{ROOT}/data/{which}.in")[:lim]
    print(which,len(rows),"ids")
    screen(rows,5)
