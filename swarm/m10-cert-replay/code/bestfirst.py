"""Best-first search over official ac-r2-v1 moves, reproducing the greedy of
ac_search.py from the ac-certificates artifact (best-first on total relator
length, per-relator length cap, node budget).  Moves are official ids so any
path found can be handed straight to the official verifier.

usage: python3 bestfirst.py <id> <max_len> <max_nodes> [<seed>]
reads data/scored.in, writes one json line per attempt to work/solved.jsonl
"""
import json, os, sys, time, heapq
HERE = os.path.dirname(os.path.abspath(__file__))

REPO = '/workspace/nucleus/work/projects/p-412f6dd3641848eaad4bbd59bf746fae/repo'

def freered(w):
    out = []
    for a in w:
        if out and out[-1] == -a:
            out.pop()
        else:
            out.append(a)
    return tuple(out)

def step(state, m):
    """Apply official move m; returns new state or None if over the length cap."""
    a, b = state
    if m == 0:
        return (freered([-x for x in reversed(a)]), b)
    if m == 1:
        return (a, freered([-x for x in reversed(b)]))
    if m == 2:
        return (freered(a + b), b)
    if m == 3:
        return (freered(a + tuple(-x for x in reversed(b))), b)
    if m == 4:
        return (a, freered(b + a))
    if m == 5:
        return (a, freered(b + tuple(-x for x in reversed(a))))
    if m == 6:
        return (freered((1,) + a + (-1,)), b)
    if m == 7:
        return (freered((-1,) + a + (1,)), b)
    if m == 8:
        return (freered((2,) + a + (-2,)), b)
    if m == 9:
        return (freered((-2,) + a + (2,)), b)
    if m == 10:
        return (a, freered((1,) + b + (-1,)))
    if m == 11:
        return (a, freered((-1,) + b + (1,)))
    if m == 12:
        return (a, freered((2,) + b + (-2,)))
    if m == 13:
        return (a, freered((-2,) + b + (2,)))
    raise ValueError(m)

TARGET = ((1,), (2,))

def is_triv(s):
    a, b = s
    if len(a) != 1 or len(b) != 1:
        return False
    return {abs(a[0]), abs(b[0])} == {1, 2}

SUFFIX = {TARGET: [],
          ((1,), (-2,)): (1,),
          ((-1,), (2,)): (0,),
          ((-1,), (-2,)): (0, 1),
          ((-2,), (1,)): (2, 5, 2, 8),
          ((2,), (-1,)): (3, 4, 3, 10),
          ((-2,), (-1,)): (2, 0, 4, 3),
          ((2,), (1,)): (0, 2, 5, 2, 8)}

def search(start, max_len=25, max_nodes=500_000, deadline=None, verbose=False):
    start = (freered(start[0]), freered(start[1]))
    if start == TARGET:
        return [], start, 0
    parent = {start: None}
    heap = [(len(start[0]) + len(start[1]), 0, start)]
    counter = 1
    nodes = 0
    t0 = time.time()
    moves = tuple(range(14))
    while heap and nodes < max_nodes:
        if deadline is not None and (nodes & 1023) == 0 and time.time() > deadline:
            return None, None, nodes
        _, _, st = heapq.heappop(heap)
        nodes += 1
        for m in moves:
            ns = step(st, m)
            if ns is None:
                continue
            # per-relator length cap, as in the artifact's greedy
            if max(len(ns[0]), len(ns[1])) > max_len:
                continue
            if ns in parent:
                continue
            parent[ns] = (st, m)
            if is_triv(ns):
                path = []
                cur = ns
                while parent[cur] is not None:
                    prev, mm = parent[cur]
                    path.append(mm)
                    cur = prev
                path.reverse()
                return path + list(SUFFIX[ns]), ns, nodes
            heapq.heappush(heap, (len(ns[0]) + len(ns[1]), counter, ns))
            counter += 1
    return None, None, nodes

def load_pool():
    out = {}
    for line in open(REPO + '/data/scored.in'):
        p = line.rstrip('\n').split('\t')
        out[p[0]] = (tuple(map(int, p[1].split(','))), tuple(map(int, p[2].split(','))))
    return out

def main(argv):
    cid = argv[1]
    max_len = int(argv[2]) if len(argv) > 2 else 25
    max_nodes = int(argv[3]) if len(argv) > 3 else 500_000
    pool = load_pool()
    t0 = time.time()
    path, end, nodes = search(pool[cid], max_len, max_nodes, verbose=True)
    dt = time.time() - t0
    rec = {'id': cid, 'max_len': max_len, 'max_nodes': max_nodes, 'nodes': nodes,
           'seconds': round(dt, 1), 'solved': path is not None,
           'length': len(path) if path else None, 'path': path}
    with open(os.path.join(HERE,'solved.jsonl'), 'a') as f:
        f.write(json.dumps(rec) + '\n')
    print(cid, 'solved' if path else 'FAIL', 'nodes', nodes, 'len', len(path) if path else '-', '%.1fs' % dt, flush=True)
    return 0 if path else 1

if __name__ == '__main__':
    sys.exit(main(sys.argv))
