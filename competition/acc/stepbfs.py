"""Exact bidirectional search between two Miller-Schupp presentations.

For the family Q(n,w) = <x,y | x^-1 y^n x y^-(n+1), x w^-1>, the chain down to
n=1 needs a path from Q(n,w) to Q(n-1,w). Those steps are the missing link in
every chain, so this finds them exactly, with a cap on total relator length that
keeps the frontier small.

Move handling is the official verifier's own core, so a path found here is a
competition path.
"""
import sys
from collections import deque

sys.path.insert(0, "upstream/competition/tools")
from verifier import core

X, XI, Y, YI = 1, -1, 2, -2


def Q(n, w):
    """The classical Miller-Schupp pair for (n, w)."""
    r0 = core.free_reduce((XI,) + (Y,) * n + (X,) + (YI,) * (n + 1))
    winv = tuple(-c for c in reversed(w))
    r1 = core.free_reduce((X,) + winv)
    return (r0, r1)


def tot(s):
    return len(s[0]) + len(s[1])


def bidir(A, B, cap, maxdepth=9):
    """Shortest path A -> B using at most cap total relator length."""
    if A == B:
        return []
    if tot(A) > cap:
        return None
    f = {A: None}          # state -> (parent, move)
    b = {B: None}
    fq = deque([A])
    bq = deque([B])
    fd = {A: 0}
    bd = {B: 0}

    def expand(queue, seen, dist, other):
        nxt = deque()
        while queue:
            s = queue.popleft()
            d = dist[s]
            if d >= maxdepth:
                continue
            for m in range(14):
                t = core.apply_move(s, m)
                if tot(t) > cap:
                    continue
                if t in seen:
                    continue
                seen[t] = (s, m)
                dist[t] = d + 1
                if t in other:
                    return t, nxt
                nxt.append(t)
        return None, nxt

    for _ in range(maxdepth + 1):
        hit, fq = expand(fq, f, fd, b)
        if hit is not None:
            return rebuild(f, b, hit)
        hit, bq = expand(bq, b, bd, f)
        if hit is not None:
            return rebuild(f, b, hit)
        if not fq and not bq:
            return None
    return None


def rebuild(f, b, meet):
    left = []
    s = meet
    while f[s] is not None:
        p, m = f[s]
        left.append(m)
        s = p
    left.reverse()
    right = []
    s = meet
    while b[s] is not None:
        p, m = b[s]
        right.append(core.INVERSE_MOVE[m])
        s = p
    return left + right


def main():
    import csv
    rows = [l.rstrip("\n").split("\t") for l in open(".ultramath/smw3oz0yy/m8/work/chainmap.tsv") if not l.startswith("id")]
    pairs = []
    for r in rows:
        cid, status, n, w = r[0], r[1], int(r[2]), tuple(int(x) for x in r[3].split())
        if n != 2 or status != "open":
            continue
        pairs.append((cid, w))
    print("open n=2 ids:", len(pairs))
    out = []
    for cid, w in pairs:
        A, B = Q(2, w), Q(1, w)
        L0 = tot(A)
        got = None
        for extra in (2, 3, 4, 5, 6):
            got = bidir(A, B, L0 + extra, maxdepth=10)
            if got is not None:
                break
        if got is None:
            print("  %s  w=%s  no path (cap %d)" % (cid, " ".join(map(str, w)), L0 + 6))
            continue
        # confirm with the official core
        s = A
        for m in got:
            s = core.apply_move(s, m)
        ok = (s == B)
        print("  %s  w=%s  len %d  ok=%s" % (cid, " ".join(map(str, w)), len(got), ok))
        if ok:
            out.append((cid, got, w))
    with open("runs/ms_steps_2to1.tsv", "w") as f:
        for cid, mv, w in out:
            f.write("%s\t%s\t%s\n" % (cid, " ".join(map(str, w)), ",".join(map(str, mv))))
    print("solved steps:", len(out), "of", len(pairs))


if __name__ == "__main__":
    main()
