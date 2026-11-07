"""Minimum-total-length-first search in the abstract space (own code).

The priority queue is ordered by total relator length, so with budget N it
enumerates essentially every reachable class whose total relator length is
below some threshold, independent of the path depth.  That gives a much better
estimate of the smallest reachable total relator length than a depth-limited
ball.  It is a search, not a proof: the threshold is unknown.
"""
import sys, heapq, itertools, time, json, argparse
sys.path.insert(0, '/workspace/nucleus/work/projects/p-412f6dd3641848eaad4bbd59bf746fae/repo/swarm/m6')
from acabst import abstract_successors, start_key, SUFFIX, verify_path
from bfs import load, tl, lift

GOALS = set(SUFFIX.keys())


def pb(r0, r1, budget=100000):
    start = start_key(r0, r1)
    seen = {start}
    parent = {start: None}
    cnt = itertools.count()
    pq = [(tl(start), next(cnt), start)]
    best_tot = tl(start)
    best_min = min(len(start[0]), len(start[1]))
    best_key = start
    nt = 0
    path = None
    while pq and nt < budget:
        f, _, k = heapq.heappop(pq)
        nt += 1
        for kind, nk in abstract_successors(k):
            if nk in seen:
                continue
            seen.add(nk)
            parent[nk] = (kind, k)
            t = tl(nk)
            m = min(len(nk[0]), len(nk[1]))
            if t < best_tot:
                best_tot = t
                best_key = nk
            if m < best_min:
                best_min = m
            if nk in GOALS:
                pk = [parent[nk][0]]
                cur = k
                while parent[cur] is not None:
                    pkind, prev = parent[cur]
                    pk.append(pkind)
                    cur = prev
                pk.reverse()
                path = pk
                return dict(best_tot=best_tot, best_min=best_min, pops=nt,
                            states=len(seen), path=path, best_key=best_key)
            heapq.heappush(pq, (t, next(cnt), nk))
    return dict(best_tot=best_tot, best_min=best_min, pops=nt,
                states=len(seen), path=path, best_key=best_key)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--idfile', required=True)
    ap.add_argument('--budget', type=int, default=100000)
    ap.add_argument('--out', default='swarm/m6/pb60.tsv')
    a = ap.parse_args()
    data = load('data/ms.in')
    ids = [l.strip() for l in open(a.idfile) if l.strip()]
    out = open(a.out, 'w')
    out.write("id\tL0\tbest_tot\tbest_min\tpops\tstates\tsolved\treal_len\ttime_s\n")
    t00 = time.time()
    nsolved = 0
    for cid in ids:
        r0, r1 = data[cid]
        t0 = time.time()
        res = pb(r0, r1, a.budget)
        dt = time.time() - t0
        solved = 0
        real = ''
        if res['path'] is not None:
            mv = lift(r0, r1, res['path'])
            if mv is not None and verify_path(r0, r1, mv):
                solved = 1
                nsolved += 1
                real = len(mv)
        out.write("%s\t%d\t%d\t%d\t%d\t%d\t%d\t%s\t%.3f\n" % (
            cid, tl(start_key(r0, r1)), res['best_tot'], res['best_min'],
            res['pops'], res['states'], solved, real, dt))
        out.flush()
        print("%s L0=%d best_tot=%d best_min=%d pops=%d solved=%d %.2fs" % (
            cid, tl(start_key(r0, r1)), res['best_tot'], res['best_min'],
            res['pops'], solved, dt), flush=True)
    out.close()
    print("total %.1fs solved %d/%d" % (time.time() - t00, nsolved, len(ids)))


if __name__ == '__main__':
    main()
