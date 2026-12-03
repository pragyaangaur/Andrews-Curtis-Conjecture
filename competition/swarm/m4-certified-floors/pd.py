"""Non-abelian pattern-database lower bounds.

For a homomorphism pi: F2 -> Q into a finite group and a target pair
(gx, gy) = (pi(x), pi(y)), project the whole problem to Q^2:
    state (pi(r0), pi(r1)),  target (gx, gy).
Each ac-r2-v1 move induces one of these operations on the projected state:
    invert one component                                    (moves 0,1)
    multiply one component by the other or its inverse      (moves 2-5)
    conjugate one component by gx^{+-1} or gy^{+-1}         (moves 6-13)
conjugation is NOT free here (unlike in the abelianisation, where it is the
identity), so the projected distance is a strictly finer lower bound than
d_ab.  A real path of length L projects to a projected walk of length <= L, so

    L >= dist_Q(start state, target state),

which is a certified lower bound on the length of EVERY AC solution.

The projected distance only depends on the pair (gx,gy) up to simultaneous
conjugation by Q, so we enumerate generating pairs up to conjugacy and take
the maximum over them.  For a fixed pair one BFS over Q^2 serves all ids.
"""
import itertools
import numpy as np

ROOT = "/workspace/nucleus/work/projects/p-412f6dd3641848eaad4bbd59bf746fae/repo"


def tables(n):
    pl = list(itertools.permutations(range(n)))
    idx = {p: i for i, p in enumerate(pl)}
    N = len(pl)
    comp = np.zeros(N * N, dtype=np.int32)
    for i, p in enumerate(pl):
        for j, q in enumerate(pl):
            comp[i * N + j] = idx[tuple(p[q[k]] for k in range(n))]
    inv = np.array([idx[tuple(p.index(k) for k in range(n))] for p in pl], dtype=np.int32)
    return pl, idx, comp, inv, N


def conj_classes_of_pairs(N, comp, inv):
    """representatives of (gx,gy) under simultaneous conjugation, generating only."""
    seen = set()
    reps = []
    for a in range(N):
        for b in range(N):
            if (a, b) in seen:
                continue
            orb = set()
            for q in range(N):
                qi = inv[q]
                orbit = (comp[comp[q * N + a] * N + qi], comp[comp[q * N + b] * N + qi])
                orb.add(orbit)
            seen |= orb
            reps.append((a, b, orb))
    return reps


def bfs_from(N, comp, inv, gx, gy, target):
    """dist over Q^2 from `target`, using the projected move set for (gx,gy)."""
    gxi, gyi = inv[gx], inv[gy]
    gens = [(gxi, None), (None, gyi),
            (gx, gy), ] if False else None
    steps = [(0, 1), (0, -1), (1, 0), (1, -1)]  # (which comp, multiply by other^s)
    conj0 = [gx, gxi, gy, gyi]
    edges = []
    # precompute for each component the conjugation maps
    cgx = [comp[comp[g * N + a] * N + inv[g]] for g in conj0 for a in [0]]  # placeholder
    cgj = [[comp[comp[g * N + a] * N + inv[g]] for a in range(N)] for g in conj0]
    dist = {target: 0}
    frontier = [target]
    d = 0
    while frontier:
        d += 1
        nxt = []
        for (u, v) in frontier:
            cand = [(inv[u], v), (u, inv[v]),
                    (comp[u * N + v], v), (comp[u * N + inv[v]], v),
                    (u, comp[v * N + u]), (u, comp[v * N + inv[u]])]
            for c in cgj:
                cand.append((c[u], v))
                cand.append((u, c[v]))
            for s in cand:
                if s not in dist:
                    dist[s] = d
                    nxt.append(s)
        frontier = nxt
    return dist


def word_image(w, gx, gy, comp, inv, N):
    st = 0  # identity permutation index
    for c in w:
        st = comp[st * N + (gx if c == 1 else (inv[gx] if c == -1 else (gy if c == 2 else inv[gy])))]
    return st


def bound_for_group(rows, n, verbose=True):
    pl, idx, comp, inv, N = tables(n)
    reps = conj_classes_of_pairs(N, comp, inv)
    if verbose:
        print(f"  S{n}: {N} elements, {len(reps)} conjugacy classes of pairs")
    best = {}
    for (gx, gy, orb) in reps:
        dist = bfs_from(N, comp, inv, gx, gy, (gx, gy))
        for cid, rels in rows:
            k = dist.get((word_image(rels[0], gx, gy, comp, inv, N),
                          word_image(rels[1], gx, gy, comp, inv, N)))
            if k is not None and k > best.get(cid, -1):
                best[cid] = k
    return best


if __name__ == "__main__":
    import sys, json
    from ab_bound import read, expsum
    which = sys.argv[1] if len(sys.argv) > 1 else "train"
    lim = int(sys.argv[2]) if len(sys.argv) > 2 else 10 ** 9
    rows = read(f"{ROOT}/data/{which}.in")[:lim]
    print(which, len(rows), "ids")
    import time
    t = time.time()
    b3 = bound_for_group(rows, 3)
    print(f"   S3 done {time.time()-t:.1f}s")
    t = time.time()
    b4 = bound_for_group(rows, 4)
    print(f"   S4 done {time.time()-t:.1f}s")
    import pickle
    pickle.dump((b3, b4), open(f"pd_{which}_{len(rows)}.pkl", "wb"))
    comb = {cid: max(b3.get(cid, 0), b4.get(cid, 0)) for cid, _ in rows}
    h = {}
    for v in comb.values():
        h[v] = h.get(v, 0) + 1
    print("   max-over-S3,S4 bound histogram:", dict(sorted(h.items())))
