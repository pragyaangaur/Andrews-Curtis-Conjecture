# every resister the campaign decided is settled in the quotient at a small cap
import subprocess
from quot import *
st=load_status()
allres=[l.split('|')[2].strip() for l in open('../c14/final_classes.txt') if 'resist' in l]
und=set(l.split('\t')[0] for l in list(open('../resisters/round4/final_status_round4.tsv'))[1:])
four={canon(tuple(r.split(','))) for r in ['AAAABBB,ABABBAb','AABAbab,ABaBAbb','AABaB,ABBBBBAbb','AABabaB,ABaBAbb','AAAABaB,ABBBAbb','AAABaaB,ABBBabb','AABBaab,ABABabb','AAABaab,ABBBabb','AABAAbb,ABBAbab']}
print(len(allres),'resisters in the census')
classes={}
for r in allres: classes.setdefault(canon(tuple(r.split(','))),[]).append(r)
n50=sum(len(v) for k,v in classes.items() if k in four); print('members of the nine open automorphism classes:',n50)
ok=0; worst=0
for k,v in classes.items():
    if k in four: continue
    s=st[k]
    if 'ac-trivial' in s or 'ak3-equivalent' in s: ok+=len(v); continue   # Lemma 1 / PU directly
    for cap in range(15,20):
        o=subprocess.run(['./qs',str(cap),'100000','2','../c14/final_classes.txt',v[0]],capture_output=True,text=True).stdout
        h=[x for x in o.split('\n') if x.startswith('HIT TRIVIAL') or x.startswith('HIT AK3')]
        if h: ok+=len(v); worst=max(worst,cap); print(len(v),k,'cap',cap,h[0].split(' at')[0]); break
    else: print('NOT SETTLED',k,len(v))
print('settled',ok,'of',len(allres)-n50,'worst cap',worst)
