import sys,time
from quot import *
status=load_status()
CAP=int(sys.argv[1]); LIM=int(sys.argv[2])
res=[k for k,v in status.items() if all(s.startswith('resist') for s in v)]
und=set(canon(tuple(l.split('\t')[0].split(','))) for l in list(open('../resisters/round4/final_status_round4.tsv'))[1:])
print(len(res),'pure resisting classes;',len(und),'classes among the 66')
def verdict(k):
    L=tl(k)
    if min(len(x) for x in k.split(','))<=1: return 'TRIVIAL(primitive relator)'
    if L<12: return 'TRIVIAL(len<12)'
    s=status.get(k)
    if s:
        if 'ac-trivial' in s: return 'TRIVIAL(census)'
        if 'ak3-equivalent' in s: return 'AK3'
    return None
for r in sorted(res):
    t=time.time()
    seen={r:None}; fr=[r]; found=None; d=0; other=set()
    while fr and not found and len(seen)<LIM:
        nf=[]; d+=1
        for k in fr:
            for q in neighbours(k):
                if abs(len(q[0])+len(q[1]))>CAP+8: pass
                k2=canon(q)
                if tl(k2)>CAP or k2 in seen: continue
                seen[k2]=k; nf.append(k2)
                v=verdict(k2)
                if v: found=(v,k2); break
                if k2 in res and k2!=r: other.add(k2)
            if found: break
        fr=nf
    print(r, 'in66' if r in und else 'decided-earlier', 'classes',len(seen),'depth',d,'->',found, 'merges',len(other),'%.0fs'%(time.time()-t),flush=True)
    if found:
        path=[found[1]]
        while seen[path[-1]]: path.append(seen[path[-1]])
        print('   path:',' <- '.join(path))
