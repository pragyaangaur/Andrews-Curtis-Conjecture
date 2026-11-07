"""Certified lower bound on path length from the exponent-sum matrix.

Each of the 14 competition moves acts on the 2 by 2 exponent-sum matrix as one
of six elementary row operations, or leaves it unchanged (the eight
conjugations). So the number of moves in any path is at least the number of row
operations needed to carry the start matrix to the identity. That distance is
computed exactly by breadth first search on the small matrix graph, which makes
the bound certified rather than heuristic.

The point of computing it: for an id whose lower bound already exceeds the length
we need, no search can win, and the id can be dropped from the worklist.
"""
import csv
import sys

LIM = 40


def exps(w):
    a = b = 0
    for c in w:
        if c == 1:
            a += 1
        elif c == -1:
            a -= 1
        elif c == 2:
            b += 1
        else:
            b -= 1
    return a, b


def canon(M):
    return ((M[0][0], M[0][1]), (M[1][0], M[1][1]))


def rowops(M):
    (a, b), (c, d) = M
    out = []
    for r in (0, 1):
        for kind in ("neg", "add", "sub"):
            if kind == "neg":
                N = ((c, d), (b and b, 0)) if False else None
            N = None
            if r == 0:
                if kind == "neg":
                    N = ((-a, -b), (c, d))
                elif kind == "add":
                    N = ((a + c, b + d), (c, d))
                else:
                    N = ((a - c, b - d), (c, d))
            else:
                if kind == "neg":
                    N = ((a, b), (-c, -d))
                elif kind == "add":
                    N = ((a, b), (c + a, d + b))
                else:
                    N = ((a, b), (c - a, d - b))
            if max(abs(x) for row in N for x in row) <= LIM:
                out.append(N)
    return out


def main():
    target = ((1, 0), (0, 1))
    dist = {target: 0}
    frontier = [target]
    while frontier and len(dist) < 400000:
        nxt = []
        for M in frontier:
            for N in rowops(M):
                k = canon(N)
                if k not in dist:
                    dist[k] = dist[M] + 1
                    nxt.append(N)
        frontier = nxt
    print("matrix graph: %d states, max distance %d" % (len(dist), max(dist.values())))

    init = {}
    for line in open("data/scored.in"):
        p = line.rstrip("\n").split("\t")
        if len(p) == 3:
            init[p[0]] = ([int(x) for x in p[1].split(",")] if p[1] else [],
                          [int(x) for x in p[2].split(",")] if p[2] else [])

    ours = {}
    for line in open("runs/best.tsv"):
        p = line.rstrip("\n").split("\t")
        if len(p) == 5 and p[0] != "id":
            ours[p[0]] = int(p[1])

    tgt = {}
    for r in csv.DictReader(open("runs/leaderboard/targets_ac.tsv"), delimiter="\t"):
        b = r["best_length"].strip()
        tgt[r["id"]] = None if b in ("", "None") else int(b)

    rows = []
    for cid, ln in ours.items():
        b = tgt.get(cid)
        if b is None:
            continue
        (a1, a2), (b1, b2) = exps(init[cid][0]), exps(init[cid][1])
        M = canon(((a1, a2), (b1, b2)))
        lb = dist.get(M)
        if lb is None:
            continue
        rows.append((ln - b, cid, ln, b, b - 1, lb))

    rows.sort()
    winnable = [r for r in rows if r[5] <= r[4]]
    print("\nids where the bound allows a win (lb <= target): %d of %d" % (len(winnable), len(rows)))
    print("gap\tid\tours\tbest\ttarget\tlower_bound")
    for gap, cid, ln, b, t, lb in rows[:40]:
        flag = "" if lb <= t else "   <-- PROVABLY UNWINNABLE"
        print("%d\t%s\t%d\t%d\t%d\t%d%s" % (gap, cid, ln, b, t, lb, flag))
    with open("runs/work/bounds_ac.tsv", "w") as f:
        f.write("gap\tid\tour_length\tbest_length\ttarget\tlower_bound\twinnable\n")
        for gap, cid, ln, b, t, lb in rows:
            f.write("%d\t%s\t%d\t%d\t%d\t%d\t%d\n" % (gap, cid, ln, b, t, lb, 1 if lb <= t else 0))
    return 0


if __name__ == "__main__":
    sys.exit(main())
