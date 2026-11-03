"""Beam / best-first search in the abstract circular-word space of ac-r2-v1.

Own code. Usage:
  python3 search.py --ids data/ms.in --file out.tsv --n 60 --beam 300 --steps 40
"""
import sys, time, json, argparse, itertools, random
from collections import defaultdict
sys.path.insert(0, '/workspace/nucleus/work/projects/p-412f6dd3641848eaad4bbd59bf746fae/repo/swarm/m6')
from acabst import (fred, inv, cyc_red, canon, abstract_successors, apply_abstract,
                   start_state, start_key, SUFFIX, replay, verify_path, TARGET, move)


GOALS = set(SUFFIX.keys())


def tl(k):
    return len(k[0]) + len(k[1])


def score_min(k):
    return (min(len(k[0]), len(k[1])), tl(k))


def score_tot(k):
    return (tl(k), -min(len(k[0]), len(k[1])))


def score_mixed(k):
    return (tl(k) + max(len(k[0]), len(k[1])), tl(k))


SCORERS = {'tot': score_tot, 'min': score_min, 'mixed': score_mixed}


def beam(start, beam=300, steps=40, scorer='tot', visited=None, track=None):
    """Beam search in the abstract graph. Returns (path_kinds, best_stats)."""
    f = SCORERS[scorer]
    seen = set() if visited is None else visited
    seen.add(start)
    frontier = [start]
    parent = {start: None}
    tot_best = tl(start)
    min_best = min(len(start[0]), len(start[1]))
    if track is not None:
        track['tot'] = min(track['tot'], tot_best)
        track['min'] = min(track['min'], min_best)
    for step in range(steps):
        cand = {}
        for k in frontier:
            for kind, nk in abstract_successors(k):
                if nk in seen:
                    continue
                seen.add(nk)
                if nk not in cand:
                    cand[nk] = (kind, k)
                if track is not None:
                    track['tot'] = min(track['tot'], tl(nk))
                    track['min'] = min(track['min'], min(len(nk[0]), len(nk[1])))
        if not cand:
            return None, track
        for nk in cand:
            if nk in GOALS:
                path = [cand[nk][0]]
                cur = cand[nk][1]
                while parent[cur] is not None:
                    pkind, pcur = parent[cur]
                    path.append(pkind)
                    cur = pcur
                path.reverse()
                return path, track
        order = sorted(cand.items(), key=lambda kv: f(kv[0]))
        frontier = [nk for nk, _ in order[:beam]]
        for nk in frontier:
            parent[nk] = cand[nk]
    return None, track


def lift(r0, r1, path_kinds):
    """Turn an abstract path into a real ac-r2-v1 move list."""
    state, mv = start_state(tuple(r0), tuple(r1))
    moves = list(mv)
    for kind in path_kinds:
        state, mv = apply_abstract(state, kind)
        if state is None:
            return None
        moves.extend(mv)
    key = state
    if key not in SUFFIX:
        return None
    moves.extend(SUFFIX[key])
    return moves


def load(inp):
    d = {}
    for line in open(inp):
        line = line.strip()
        if not line:
            continue
        p = line.split('\t')
        d[p[0]] = ([int(t) for t in p[1].split(',')], [int(t) for t in p[2].split(',')])
    return d


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--ids', default='data/ms.in')
    ap.add_argument('--idfile', default=None, help='file with one id per line')
    ap.add_argument('--n', type=int, default=60)
    ap.add_argument('--beam', type=int, default=300)
    ap.add_argument('--steps', type=int, default=40)
    ap.add_argument('--scorer', default='tot')
    ap.add_argument('--out', default='swarm/m6/ms_scan.tsv')
    ap.add_argument('--paths', default='swarm/m6/ms_paths.txt')
    ap.add_argument('--seed', type=int, default=0)
    a = ap.parse_args()

    data = load(a.ids)
    if a.idfile:
        ids = [l.strip() for l in open(a.idfile) if l.strip()]
    else:
        ids = sorted(data)
    random.Random(a.seed).shuffle(ids)
    ids = ids[:a.n]

    out = open(a.out, 'w')
    out.write("id\tinit_total\tinit_min\tbest_total\tbest_min\tabstract_depth\tsolved\treal_len\ttime_s\n")
    pf = open(a.paths, 'w')
    t00 = time.time()
    nsolved = 0
    for cid in ids:
        r0, r1 = data[cid]
        t0 = time.time()
        sk = start_key(r0, r1)
        track = {'tot': tl(sk), 'min': min(len(sk[0]), len(sk[1]))}
        visited = set()
        path, _ = beam(sk, a.beam, a.steps, a.scorer, visited, track)
        dt = time.time() - t0
        solved = 0
        real = ''
        depth = ''
        if path is not None:
            mv = lift(r0, r1, path)
            depth = len(path)
            if mv is not None and verify_path(tuple(r0), tuple(r1), mv):
                solved = 1
                nsolved += 1
                real = len(mv)
                pf.write("%s\t%s\n" % (cid, json.dumps(mv)))
            else:
                real = 'LIFTFAIL'
        out.write("%s\t%d\t%d\t%d\t%d\t%s\t%d\t%s\t%.3f\n" % (
            cid, tl(sk), min(len(sk[0]), len(sk[1])), track['tot'], track['min'],
            depth, solved, real, dt))
        out.flush()
        print(cid, 'init', tl(sk), 'best_total', track['tot'], 'best_min', track['min'],
              'solved', solved, real, '%.2fs' % dt, flush=True)
    pf.close(); out.close()
    print('total time %.1fs solved %d/%d' % (time.time() - t00, nsolved, len(ids)))


if __name__ == '__main__':
    main()
