"""Retry the four long-path ids the first shortening pass missed, with a larger
node budget."""
import sys, os, json, time
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..', '..'))
CERT = os.path.join(HERE, '..', '.scratch/ac-certificates')
sys.path.insert(0, HERE); sys.path.insert(0, CERT)
import certlib as C, transport as T, bestfirst as B, index as I

IDS = ['ac-08031', 'ac-04520', 'ac-06717', 'ac-00677']

def work(item):
    cid, ms = item
    import ac_search
    t0 = time.time()
    mv, nodes = ac_search.greedy_search([list(ms[0]), list(ms[1])], 25, 900_000)
    if mv is None:
        return {'id': cid, 'solved': False, 'nodes': nodes, 'seconds': round(time.time()-t0, 1)}
    p, end = C.classical_to_official([list(ms[0]), list(ms[1])], mv)
    suf = C.SUFFIX.get(end)
    if suf is None:
        return {'id': cid, 'solved': False, 'reason': 'endpoint'}
    full = p + list(suf)
    pool = B.load_pool()
    tr = T.transport(ms, pool[cid], full)
    return {'id': cid, 'solved': True, 'nodes': nodes, 'seconds': round(time.time()-t0, 1),
            'length': len(tr) if tr else None, 'replay_ok': bool(tr and T.check(pool[cid], tr)),
            'path': tr}

def main():
    pool = B.load_pool()
    gre = I.load_ms_list('greedy_solved_presentations.txt')
    ip = I.index(pool.items())
    want = {}
    for s in gre:
        for pid in ip.get(C.canon(s), []):
            if pid in IDS:
                want[pid] = s
    todo = [(k, want[k]) for k in IDS if k in want]
    print('todo', len(todo), flush=True)
    from multiprocessing import Pool
    out = os.path.join(HERE, 'retry4.jsonl')
    with Pool(2) as pl, open(out, 'w') as f:
        for rec in pl.imap_unordered(work, todo):
            f.write(json.dumps(rec) + '\n'); f.flush()
            print(rec['id'], rec['solved'], rec.get('length'), rec.get('seconds'), flush=True)

if __name__ == '__main__':
    main()
