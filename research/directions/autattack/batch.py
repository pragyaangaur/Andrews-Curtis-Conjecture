import subprocess,sys,os
from concurrent.futures import ThreadPoolExecutor
extra=int(sys.argv[1]); budget=sys.argv[2]; workers=int(sys.argv[3]); outfn=sys.argv[4]; tmo=int(sys.argv[5])
todo=[l.split() for l in open(sys.argv[6])]
done=set()
if os.path.exists(outfn):
    done=set(l.split('\t')[0] for l in open(outfn) if '\tHIT' in l)
def run(item):
    i,p=item
    L=len(p)-1
    env=dict(os.environ,FULL='1',QUIETMERGE='1',NOSTOP_AK3='1')
    try:
        o=subprocess.run(['./qs5',str(L+extra),budget,'1','../c14/final_classes.txt',p],capture_output=True,text=True,env=env,timeout=tmo).stdout
    except subprocess.TimeoutExpired:
        return i,p,'TIMEOUT',''
    st=[x for x in o.split('\n') if x.startswith('start')]
    k0=st[0].split('->')[1].strip() if st else '?'
    path=[x for x in o.split('\n') if x.startswith('PATH')]
    hit=[x for x in o.split('\n') if x.startswith('HIT TRIVIAL')]
    if hit and path: return i,p,'HIT',k0+'\t'+path[-1][5:]
    last=o.strip().split('\n')[-1]
    return i,p,last.split(' states')[0][:40],k0
with ThreadPoolExecutor(workers) as ex, open(outfn,'a') as out:
    n=h=0
    for i,p,st,info in ex.map(run,[t for t in todo if t[0] not in done]):
        n+=1; h+=st=='HIT'
        out.write('%s\t%s\t%s\t%s\n'%(i,p,st,info)); out.flush()
        if n%100==0: print(n,'done',h,'hits',flush=True)
    print(n,'done',h,'hits')
