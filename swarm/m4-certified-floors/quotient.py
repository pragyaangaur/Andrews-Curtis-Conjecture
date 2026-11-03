"""Nontrivial finite quotient screen.

If r0(a,b) = r1(a,b) = 1 for a pair of permutations (a,b) in a finite group Q
with (a,b) != identity pair, then (x,y | r0, r1) maps onto a nontrivial
subgroup of Q, so the presented group is nontrivial, so by Tietze invariance the
AC presentation is NOT solvable.  For a presentation of the trivial group the
ONLY satisfying pair in any group is the identity pair, so this screen is exact
evidence in one direction: any hit is a certified impossibility, and a miss is
only "no obstruction in the groups tested".

Implemented with numpy over all pairs at once.
"""
import sys
import numpy as np

ROOT = "/workspace/nucleus/work/projects/p-412f6dd3641848eaad4bbd59bf746fae/repo"


def perms(n):
    import itertools
    return list(itertools.permutations(range(n)))


def group_tables(n, gens=None):
    """Return (comp_flat, perm_list) where comp_flat[p*n+q] = index of p after q."""
    pl = perms(n)
    idx = {p: i for i, p in enumerate(pl)}
    comp = np.zeros((len(pl), len(pl)), dtype=np.int32)
    for i, p in enumerate(pl):
        for j, q in enumerate(pl):
            # (p after q)[k] = p[q[k]]
            comp[i, j] = idx[tuple(p[q[k]] for k in range(n))]
    return comp.reshape(-1), pl, idx


def pairs(n, ok=None):
    pl = perms(n)
    idx = {p: i for i, p in enumerate(pl)}
    out = []
    for a in range(len(pl)):
        for b in range(len(pl)):
            if ok is None or ok(pl[a], pl[b]):
                out.append((a, b))
    return np.array(out, dtype=np.int32)


def read(path):
    out = []
    for line in open(path):
        line = line.rstrip("\n")
        if not line.strip():
            continue
        p = line.split("\t")
        rels = [tuple(int(t) for t in s.split(",") if t.strip()) for s in p[1:]]
        out.append((p[0], rels))
    return out


def screen(rows, n, ok=None, label=""):
    comp, pl, idx = group_tables(n)
    N = len(pl)
    P = pairs(n, ok)          # (m,2) pair indices
    m = len(P)
    ident = idx[tuple(range(n))]
    inv = np.array([idx[tuple(sorted(range(n), key=lambda k: p[k]))] for p in pl], dtype=np.int32)
    # inverse permutation: p^{-1} = positions
    inv = np.array([idx[tuple(p.index(k) for k in range(n))] for p in pl], dtype=np.int32)
    img = {1: P[:, 0], -1: inv[P[:, 0]], 2: P[:, 1], -2: inv[P[:, 1]]}
    bad = []
    nl = 0
    for cid, rels in rows:
        sat = np.ones(m, dtype=bool)
        for w in rels:
            st = np.full(m, ident, dtype=np.int32)
            for c in w:
                nl += 1
                st = comp[st * N + img[c]]
            sat &= (st == ident)
        if sat.sum() == 0:
            # no homomorphism at all -> the presentation's group is not a
            # subgroup of Q; also impossible since the trivial group has one
            bad.append((cid, "no-hom"))
        elif sat.sum() > 1:
            # report the first satisfying pair that is not the identity pair
            nz = np.where(sat)[0]
            pick = None
            for j in nz:
                if not (P[j, 0] == ident and P[j, 1] == ident):
                    pick = int(j)
                    break
            bad.append((cid, "nontrivial-quotient", int(sat.sum()),
                        None if pick is None else tuple(int(x) for x in P[pick])))
    print(f"  {label} Q=S{n}{'' if ok is None else '/A'}: {len(rows)} ids, "
          f"{m} pairs, {nl} letter-applications, hits: {len(bad)}")
    return bad


if __name__ == "__main__":
    which = sys.argv[1] if len(sys.argv) > 1 else "scored"
    rows = read(f"{ROOT}/data/{which}.in")
    if len(sys.argv) > 2:
        rows = rows[:int(sys.argv[2])]
    print(which, len(rows), "ids")
    even = lambda a, b: True
    allb = []
    allb += [(x, "S2") for x in screen(rows, 2, None, "n=2")]
    allb += [(x, "S3") for x in screen(rows, 3, None, "n=3")]
    allb += [(x, "S4") for x in screen(rows, 4, None, "n=4")]
    print("total hits:", len(allb), allb[:10])
