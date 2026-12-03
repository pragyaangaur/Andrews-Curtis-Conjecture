"""Abstract best-first reachability search + lift; solves small scored ids.

Own code.  Priority = total relator length.  Prints and appends every
verified path to swarm/m6/bonus_paths.txt.
"""
import sys, time, json, heapq, itertools
sys.path.insert(0, '/workspace/nucleus/work/projects/p-412f6dd3641848eaad4bbd59bf746fae/repo/swarm/m6')
from acabst import abstract_successors, start_key, SUFFIX, verify_path
from bfs import load, tl, lift

GOALS = set(SUFFIX.keys())


def bestfirst(r0, r1, budget=60000):
    start = start_key(r0, r1)
    seen = {start: None}
    cnt = itertools.count()
    pq = [(tl(start), next(cnt), start)]
    n = 0
    while pq and n < budget:
        f, _, k = heapq.heappop(pq)
        n += 1
        for kind, nk in abstract_successors(k):
            if nk in seen:
                continue
            seen[nk] = (kind, k)
            if nk in GOALS:
                path = [kind]
                cur = k
                while seen[cur] is not None:
                    pkind, prev = seen[cur]
                    path.append(pkind)
                    cur = prev
                path.reverse()
                return path, len(seen)
            heapq.heappush(pq, (tl(nk), next(cnt), nk))
    return None, len(seen)


data = load('data/scored.in')
for cid in [l.strip() for l in open(sys.argv[1]) if l.strip()]:
    r0, r1 = data[cid]
    t0 = time.time()
    path, n = bestfirst(r0, r1)
    s = 'none'
    if path:
        mv = lift(r0, r1, path)
        ok = mv is not None and verify_path(r0, r1, mv)
        s = 'abs%d real%s ver%s' % (len(path), len(mv) if mv else None, ok)
        if ok:
            with open('swarm/m6/bonus_paths.txt', 'a') as f:
                f.write('%s\t%s\n' % (cid, json.dumps(mv)))
    print(cid, 'L0', len(r0) + len(r1), 'expanded', n, s, '%.1fs' % (time.time() - t0), flush=True)
