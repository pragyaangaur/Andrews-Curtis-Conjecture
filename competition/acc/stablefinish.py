"""Cheapest stable finish from any reachable state, using the official semantics.

The Stable AC target is the empty presentation, so a stable path need not pass
through (x, y). It may stop as soon as the remaining relators can be removed by
destabilising, and for some states that is much cheaper than the published AC
suffix. This file computes, with the official `stable_core.apply_move`, the
fewest stable moves from each of the eight signed permutations to empty, then
scans the prefix states of every AC path for a cheaper stopping point.

Everything here uses the verifier's own move code, so a result is a real stable
path and not a reconstruction.
"""
import sys

sys.path.insert(0, "upstream/competition/tools")
sys.path.insert(0, "acc")
from verifier import stable_core as SC
import engine as E


def stable_finish(start, cap=8):
    """Fewest stable moves from `start` to the empty presentation, or None."""
    if not start:
        return 0
    frontier = [start]
    seen = {start}
    for d in range(1, cap + 1):
        nxt = []
        for st in frontier:
            for m in range(257):
                ns, why = SC.apply_move(st, m)
                if ns is None or ns in seen:
                    continue
                if not ns:
                    return d
                seen.add(ns)
                nxt.append(ns)
        frontier = nxt
        if len(seen) > 400000:
            return None
    return None


def perms():
    out = []
    for a in (1, -1, 2, -2):
        for b in (1, -1, 2, -2):
            if abs(a) != abs(b):
                out.append(((a,), (b,)))
    return out


def main():
    costs = {}
    print("stable finish cost from each signed permutation (official semantics):")
    for p in perms():
        c = stable_finish(p)
        costs[p] = c
        ac = E.canonical_suffix(p)
        print("  %-14s stable %-5s AC suffix %s" % (str(p), c, len(ac) if ac is not None else "n/a"))

    init = {}
    for line in open("data/scored.in"):
        q = line.rstrip("\n").split("\t")
        if len(q) == 3:
            init[q[0]] = ([int(x) for x in q[1].split(",")] if q[1] else [],
                          [int(x) for x in q[2].split(",")] if q[2] else [])

    improved = []
    total = 0
    for line in open("runs/best.tsv"):
        q = line.rstrip("\n").split("\t")
        if len(q) < 5 or q[0] == "id":
            continue
        total += 1
        cid = q[0]
        mv = [int(x) for x in q[4][1:-1].split(",")] if len(q[4]) > 2 else []
        cur = len(mv) + 2
        s = (tuple(init[cid][0]), tuple(init[cid][1]))
        best = cur
        best_at = None
        for i in range(len(mv) + 1):
            key = (s[0], s[1])
            if key in costs and costs[key] is not None and i + costs[key] < best:
                best = i + costs[key]
                best_at = i
            if i == len(mv):
                break
            s = E.apply_move(s, mv[i])
        if best_at is not None:
            improved.append((cid, cur, best, best_at, mv))

    saved = sum(c - b for _, c, b, _, _ in improved)
    print("\n%d of %d ids can stop earlier at a signed permutation" % (len(improved), total))
    print("stable moves saved: %d" % saved)
    with open("runs/stable-early.tsv", "w") as f:
        for cid, cur, best, at, mv in improved:
            f.write("%s\t%d\t%d\t%d\t%s\n" % (cid, cur, best, at, ",".join(map(str, mv[:at]))))
    return 0


if __name__ == "__main__":
    sys.exit(main())
