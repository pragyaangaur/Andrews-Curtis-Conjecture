"""Merge a submission-grammar file into a copy of best.tsv.

Keeps the existing row when it is shorter, and reports both counts. Written for
the m2 working snapshot under .scratch, never for the real runs/best.tsv.
"""
import sys, os

best_in, sub_in, out_path, method = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4]

rows = {}
order = []
for i, line in enumerate(open(best_in)):
    line = line.rstrip('\n')
    if not line:
        continue
    if i == 0 and line.startswith('id\t'):
        continue
    f = line.split('\t')
    rows[f[0]] = f
    order.append(f[0])

def parse(line):
    line = line.strip()
    if not line or line.startswith('#'):
        return None, None
    cid, rest = line.split(':', 1)
    cid = cid.strip()
    moves = [int(x) for x in rest.strip().lstrip('[').rstrip(']').split(',') if x.strip()]
    return cid, moves

kept = replaced = added = skipped = 0
for line in open(sub_in):
    cid, moves = parse(line)
    if cid is None:
        continue
    if cid in rows:
        old = [int(x) for x in rows[cid][4].strip('[]').split(',') if x.strip()]
        if len(moves) < len(old):
            rows[cid] = [cid, str(len(moves)), method, 'no', '[' + ','.join(map(str, moves)) + ']']
            replaced += 1
        else:
            kept += 1
    else:
        rows[cid] = [cid, str(len(moves)), method, 'no', '[' + ','.join(map(str, moves)) + ']']
        order.append(cid)
        added += 1

with open(out_path, 'w') as f:
    f.write('id\tlength\tmethod\tproven_optimal\tpath\n')
    for cid in sorted(rows):
        f.write('\t'.join(rows[cid]) + '\n')
print('rows %d  added %d  replaced %d  kept-existing %d' % (len(rows), added, replaced, kept))
