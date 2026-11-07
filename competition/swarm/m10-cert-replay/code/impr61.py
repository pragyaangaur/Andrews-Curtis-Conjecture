"""For scored ids that the artifact's greedy can solve and that runs/best.tsv
already holds, look for a shorter path: same reproduction as run20.py."""
import sys, os, json, time
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..', '..'))
CERT = os.path.join(HERE, '..', '.scratch/ac-certificates')
sys.path.insert(0, HERE); sys.path.insert(0, CERT)
import certlib as C, transport as T, bestfirst as B, index as I

THRESH = 200

def work(item):
    cid, ms = item
    import ac_search
    t0 = time.time()
    mv, nodes = ac_search.greedy_search([list(ms[0]), list(ms[1])], 25, 400_000)
    if mv is None:
        return {'id': cid, 'solved': False, 'nodes': nodes, 'seconds': round(time.time() - t0, 1)}
    path, end = C.classical_to_official([list(ms[0]), list(ms[1])], mv)
    suf = C.SUFFIX.get(end)
    if suf is None:
        return {'id': cid, 'solved': False, 'reason': 'endpoint %r' % (end,)}
    full = path + list(suf)
    pool = B.load_pool()
    tr = T.transport(ms, pool[cid], full)
    ok = tr is not None and T.check(pool[cid], tr)
    return {'id': cid, 'solved': True, 'nodes': nodes, 'seconds': round(time.time() - t0, 1),
            'length': len(tr) if tr else None, 'replay_ok': bool(ok),
            'ms': [list(ms[0]), list(ms[1])], 'path': tr}

def main():
    pool = B.load_pool()
    gre = I.load_ms_list('greedy_solved_presentations.txt')
    ip = I.index(pool.items())
    best = {}
    for line in open(os.path.join(ROOT, 'runs/best.tsv')):
        p = line.rstrip('\n').split('\t')
        if p[0] != 'id':
            best[p[0]] = int(p[1])
    cands = []
    for s in gre:
        for pid in ip.get(C.canon(s), []):
            if pid in best and best[pid] >= THRESH:
                cands.append((pid, s, best[pid]))
    out = os.path.join(HERE, 'impr61.jsonl')
    seen = set()
    if os.path.exists(out):
        for line in open(out):
            seen.add(json.loads(line)['id'])
    todo = [(c[0], c[1]) for c in cands if c[0] not in seen]
    print('candidates', len(cands), 'todo', len(todo), flush=True)
    from multiprocessing import Pool
    with Pool(3) as poolp, open(out, 'a') as f:
        for rec in poolp.imap_unordered(work, todo):
            f.write(json.dumps(rec) + '\n'); f.flush()
            print(rec['id'], rec['solved'], rec.get('length'), rec.get('seconds'), 'was', best[rec['id']], flush=True)

if __name__ == '__main__':
    main()
