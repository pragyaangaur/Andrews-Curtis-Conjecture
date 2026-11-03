import sys
solved=set()
for l in open('runs/best.tsv'):
    p=l.split('\t')
    if p[0]!='id': solved.add(p[0])
rows=[l.rstrip('\n') for l in open('data/scored.in') if l.split('\t')[0] not in solved]
open('runs/unsolved.in','w').write('\n'.join(rows)+'\n')
print('unsolved',len(rows),'of',len(rows)+len(solved))
