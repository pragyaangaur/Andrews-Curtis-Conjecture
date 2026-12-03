import subprocess,sys,os
from concurrent.futures import ThreadPoolExecutor
extra=int(sys.argv[1]); workers=int(sys.argv[2]); outfn=sys.argv[3]; tmo=int(sys.argv[4]); budget=sys.argv[5]
todo=[l.split() for l in open('targets.txt')]
done=set(l.split('\t')[0] for l in open(outfn)) if os.path.exists(outfn) else set()
def run(item):
    lab,p=item; L=len(p)-1
    env=dict(os.environ,FULL='1',QUIETMERGE='1',NOSTOP_AK3='1',TARGETFILE='targets.txt')
    try:
        o=subprocess.run(['./qs6',str(L+extra),budget,'1','../c14/final_classes.txt',p],capture_output=True,text=True,env=env,timeout=tmo).stdout
    except subprocess.TimeoutExpired as e:
        o=(e.stdout or b'').decode() if isinstance(e.stdout,bytes) else (e.stdout or ''); o+='\nTIMEOUT'
    tg=sorted(set(x.split()[1] for x in o.split('\n') if x.startswith('TGT')))
    hit=any(x.startswith('HIT TRIVIAL') for x in o.split('\n'))
    last=[x for x in o.split('\n') if x.startswith(('EXHAUSTED','BUDGET','TIMEOUT'))]
    return lab,'TRIVIAL' if hit else (last[-1].split(' slack')[0] if last else '?'),tg
with ThreadPoolExecutor(workers) as ex, open(outfn,'a') as out:
    n=0
    for lab,st,tg in ex.map(run,[t for t in todo if t[0] not in done]):
        n+=1; out.write('%s\t%s\t%s\n'%(lab,st,' '.join(tg))); out.flush()
        if n%100==0: print(n,flush=True)
