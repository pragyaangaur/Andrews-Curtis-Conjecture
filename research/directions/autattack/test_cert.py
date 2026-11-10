# test on a resister decided earlier: find path with python BFS to 'a,b', then certify and print
import sys
from quot import *
from cert import certify
def findpath(start,cap,lim=200000):
    r=canon(start); seen={r:None}; fr=[r]
    while fr:
        nf=[]
        for k in fr:
            for q in neighbours(k):
                k2=canon(q)
                if tl(k2)>cap or k2 in seen: continue
                seen[k2]=k; nf.append(k2)
                if k2=='a,b' or k2=='A,B' or tl(k2)==2:
                    path=[k2]
                    while seen[path[-1]]: path.append(seen[path[-1]])
                    return path[::-1]
        fr=nf
    return None
start=tuple(sys.argv[1].split(',')); cap=int(sys.argv[2])
path=findpath(start,cap); print('path',path,file=sys.stderr)
T=certify(start,path)
print('%s|%s|std'%(','.join(start),' '.join(T.tok)))
print('tokens',len(T.tok),'peak',T.peak,file=sys.stderr)
