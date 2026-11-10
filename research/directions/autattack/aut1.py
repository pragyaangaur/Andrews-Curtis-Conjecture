import sys
from f2 import *
status={}
for line in open('../c14/final_classes.txt'):
    L,st,p=[s.strip() for s in line.split('|')]
    status[skey(tuple(p.split(',')))]=st
print(len(status),'skeys')
res=[l.split('\t')[0] for l in open('../resisters/round4/final_status_round4.tsv')][1:]
CAP=int(sys.argv[1]) if len(sys.argv)>1 else 16
for r in res:
    p=tuple(r.split(','))
    k0=skey(p)
    seen={k0}; fr=[k0]; hits={}
    while fr:
        nf=[]
        for k in fr:
            q=tuple(k.split(','))
            for g in NG:
                k2=skey(app2(g,q))
                if tl(k2)>CAP or k2 in seen: continue
                seen.add(k2); nf.append(k2)
                if tl(k2)<=14:
                    st=status.get(k2,'?len<12' if tl(k2)<12 else '?')
                    hits.setdefault(st,[]).append(k2)
        fr=nf
    print(r,status.get(k0),len(seen),{s:len(v) for s,v in hits.items()}, [v[0] for s,v in hits.items() if s.startswith('ac-triv') or s.startswith('?len')][:2])
