"""For each candidate scored id: run the artifact's greedy (ac_search.py) on the
matched Miller-Schupp presentation, convert to official ac-r2-v1 moves,
transport to the scored presentation, and checkpoint the path."""
import sys, os, json, time
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..', '..'))
CERT = os.path.join(HERE, '..', '.scratch/ac-certificates')
sys.path.insert(0, HERE); sys.path.insert(0, CERT)
import certlib as C, transport as T, bestfirst as B
import index as I

def work(item):
    cid, ms = item
    import ac_search
    t0 = time.time()
    mv, nodes = ac_search.greedy_search([list(ms[0]), list(ms[1])], 25, 500_000)
    if mv is None:
        return {'id': cid, 'solved': False, 'nodes': nodes,
                'seconds': round(time.time() - t0, 1)}
    path, end = C.classical_to_official([list(ms[0]), list(ms[1])], mv)
    suf = C.SUFFIX.get(end)
    if suf is None:
        return {'id': cid, 'solved': False, 'reason': 'bad endpoint %r' % (end,)}
    full = path + list(suf)
    assert T.check(ms, full), 'internal replay failed'
    pool = B.load_pool()
    Q = pool[cid]
    tr = T.transport(ms, Q, full)
    ok = tr is not None and T.check(Q, tr)
    return {'id': cid, 'solved': True, 'nodes': nodes,
            'seconds': round(time.time() - t0, 1), 'ms_length': len(full),
            'length': len(tr) if tr else None, 'replay_ok': bool(ok),
            'ms': [list(ms[0]), list(ms[1])], 'path': tr}

def main():
    pool = B.load_pool()
    gre = I.load_ms_list('greedy_solved_presentations.txt')
    ip = I.index(pool.items())
    best = set()
    for line in open(os.path.join(ROOT, 'runs/best.tsv')):
        p = line.rstrip('\n').split('\t')
        if p[0] != 'id':
            best.add(p[0])
    cands = []
    for s in gre:
        for pid in ip.get(C.canon(s), []):
            if pid not in best:
                cands.append((pid, s))
    seen = set()
    out = os.path.join(HERE, 'solved2.jsonl')
    if os.path.exists(out):
        for line in open(out):
            seen.add(json.loads(line)['id'])
    todo = [c for c in cands if c[0] not in seen]
    print('candidates', len(cands), 'todo', len(todo), flush=True)
    from multiprocessing import Pool
    with Pool(3) as poolp, open(out, 'a') as f:
        for rec in poolp.imap_unordered(work, todo):
            f.write(json.dumps(rec) + '\n'); f.flush()
            print(rec['id'], rec['solved'], rec.get('length'), rec.get('seconds'), flush=True)

if __name__ == '__main__':
    main()
