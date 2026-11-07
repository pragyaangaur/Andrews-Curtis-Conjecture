"""Exhaustive depth-limited BFS in the abstract circular-word space.

Own code. The abstraction is exact for reachable relator lengths (see report):
conjugation acts trivially on circular words, multiplication acts on circular
words independently of the chosen starting point.  So the BFS below is a
*complete* search: every state it reports is AC-reachable with a real path,
and every AC-reachable abstract state at that depth is in the ball.

Reports per id: ball size at each depth, the minimum total relator length and
minimum single-relator length in the whole ball, and a real verified path if
one of the 8 signed-permutation targets is hit.
"""
import sys, json, time, argparse, random
sys.path.insert(0, '/workspace/nucleus/work/projects/p-412f6dd3641848eaad4bbd59bf746fae/repo/swarm/m6')
from acabst import (fred, inv, cyc_red, canon, abstract_successors, apply_abstract,
                    start_state, start_key, SUFFIX, verify_path, TARGET)

GOALS = set(SUFFIX.keys())


def tl(k):
    return len(k[0]) + len(k[1])


def lift(r0, r1, path_kinds):
    state, mv = start_state(tuple(r0), tuple(r1))
    moves = list(mv)
    for kind in path_kinds:
        state, mv = apply_abstract(state, kind)
        if state is None:
            return None
        moves.extend(mv)
    if state not in SUFFIX:
        return None
    moves.extend(SUFFIX[state])
    return moves


def bfs(r0, r1, maxdepth=6, cap=300000, watch_kinds=None):
    """Return dict with per-depth stats and (if found) an abstract path."""
    start = start_key(r0, r1)
    L0 = tl(start)
    seen = {start: (None, None)}
    frontier = [start]
    stats = []
    best_tot = L0
    best_min = min(len(start[0]), len(start[1]))
    best_tot_depth = 0
    path = None
    for d in range(1, maxdepth + 1):
        nxt = []
        for k in frontier:
            for kind, nk in abstract_successors(k):
                if nk in seen:
                    continue
                if len(seen) >= cap:
                    stats.append(dict(depth=d, size=len(seen), capped=True))
                    return dict(start_total=L0, start_min=best_min if False else min(len(start[0]), len(start[1])),
                                best_tot=best_tot, best_min=best_min, best_tot_depth=best_tot_depth,
                                path=path, stats=stats, capped=True)
                seen[nk] = (k, kind)
                nxt.append(nk)
                t = tl(nk)
                m = min(len(nk[0]), len(nk[1]))
                if t < best_tot:
                    best_tot = t
                    best_tot_depth = d
                if m < best_min:
                    best_min = m
                if path is None and nk in GOALS:
                    pk = [kind]
                    cur = k
                    while seen[cur][0] is not None:
                        pkind, prev = seen[cur][1], seen[cur][0]
                        pk.append(pkind)
                        cur = prev
                    pk.reverse()
                    path = pk
        stats.append(dict(depth=d, size=len(seen), layer=len(nxt)))
        frontier = nxt
        if not frontier:
            break
    return dict(start_total=L0, best_tot=best_tot, best_min=best_min,
                best_tot_depth=best_tot_depth, path=path, stats=stats, capped=False)


def load(inp):
    d = {}
    for line in open(inp):
        p = line.strip().split('\t')
        d[p[0]] = ([int(t) for t in p[1].split(',')], [int(t) for t in p[2].split(',')])
    return d


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--idfile', required=True)
    ap.add_argument('--depth', type=int, default=5)
    ap.add_argument('--cap', type=int, default=300000)
    ap.add_argument('--out', default='swarm/m6/bfs_out.tsv')
    ap.add_argument('--paths', default='swarm/m6/bfs_paths.txt')
    a = ap.parse_args()
    data = load('data/ms.in')
    ids = [l.strip() for l in open(a.idfile) if l.strip()]
    out = open(a.out, 'w')
    out.write("id\tL0\tbest_tot\tbest_min\tbest_tot_depth\tball\tsolved\treal_len\ttime_s\n")
    pf = open(a.paths, 'w')
    nsolved = 0
    t00 = time.time()
    for cid in ids:
        r0, r1 = data[cid]
        t0 = time.time()
        res = bfs(r0, r1, a.depth, a.cap)
        dt = time.time() - t0
        solved = 0
        real = ''
        if res['path'] is not None:
            mv = lift(r0, r1, res['path'])
            if mv is not None and verify_path(r0, r1, mv):
                solved = 1
                nsolved += 1
                real = len(mv)
                pf.write("%s\t%s\n" % (cid, json.dumps(mv)))
                pf.flush()
        out.write("%s\t%d\t%d\t%d\t%d\t%d\t%d\t%s\t%.3f\n" % (
            cid, res['start_total'], res['best_tot'], res['best_min'],
            res['best_tot_depth'], res['stats'][-1]['size'], solved, real, dt))
        out.flush()
        print("%s L0=%d best_tot=%d (d=%d) best_min=%d ball=%d solved=%d %.2fs" % (
            cid, res['start_total'], res['best_tot'], res['best_tot_depth'],
            res['best_min'], res['stats'][-1]['size'], solved, dt), flush=True)
    pf.close(); out.close()
    print("total %.1fs solved %d/%d" % (time.time() - t00, nsolved, len(ids)))


if __name__ == '__main__':
    main()
