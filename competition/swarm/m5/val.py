import sys, json
import ac
ROOT='../../../'
M=json.load(open(ROOT+'upstream/competition/tools/verifier/data/manifest.json'))
INIT={c['challenge_id']:tuple(map(tuple,c['initial_relators'])) for c in M['challenges'] if c['challenge_id'].startswith('ac-')}
tot_b=tot_a=0; bad=[]; n=0; gains=[]
for line in open(sys.argv[1]):
    cid,b,a,p=line.rstrip('\n').split('\t')
    b=int(b); a=int(a); path=[int(x) for x in p.split(',')] if p else []
    s=INIT[cid]
    for m in path: s=ac.apply(s,m)
    if s!=ac.TARGET or len(path)!=a:
        bad.append((cid,a,len(path))); continue
    n+=1; tot_b+=b; tot_a+=len(path)
    if len(path)<b: gains.append((cid,b,len(path),b-len(path)))
print("validated",n,"bad",len(bad),bad[:5])
print("before",tot_b,"after",tot_a,"saved",tot_b-tot_a,"(%.2f%%)"%(100.0*(tot_b-tot_a)/max(tot_b,1)))
gains.sort(key=lambda z:-z[3])
print("improved ids:",len(gains),"top:",gains[:12])
