import subprocess,sys
import certc
reps=['AAAABBB,ABABBAb','AABAbab,ABaBAbb','AABaB,ABBBBBAbb','AABabaB,ABaBAbb','AAABaaB,ABBBabb','AABBaab,ABABabb','AAABaab,ABBBabb','AABAAbb,ABBAbab','AAAABaB,ABBBAbb']
ck={certc.canon_t(tuple(r.split(',')))[0]:r for r in reps}
out=open('merge_certs.txt','w'); done=set()
for A in ['AAAABBB,ABABBAb','AAABaaB,ABBBabb','AAABaab,ABBBabb']:
    o=subprocess.run(['./qs','22','100000','4','../c14/final_classes.txt',A],capture_output=True,text=True).stdout
    for line in o.split('\n'):
        if line.startswith('PATH'):
            path=line.split()[1:]; B=ck.get(path[-1])
            if B and (A,B) not in done:
                done.add((A,B))
                T,phi=certc.certify_merge(tuple(A.split(',')),tuple(B.split(',')),path)
                out.write('%s|%s|%s|%s|phi:a->%s,b->%s\n'%(A,' '.join(T.tok),','.join(T.R),B,phi['a'],phi['b'])); out.flush()
                print(A,'~',B,len(T.tok),'moves, peak',T.peak,flush=True)
