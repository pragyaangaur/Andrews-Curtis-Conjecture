"""Stable ball around the empty presentation, and what it says about our paths.

The Stable AC target is empty, so any state within a few stable moves of empty
can be finished cheaply. This builds that ball with the official semantics and
scans the prefix states of every AC path for a state inside it, which would make
the stable path shorter than AC plus two.
"""
import sys

sys.path.insert(0, "upstream/competition/tools")
sys.path.insert(0, "acc")
from verifier import stable_core as SC
import engine as E

DEPTH = int(sys.argv[1]) if len(sys.argv) > 1 else 3


def build(depth):
    dist = {(): 0}
    frontier = [()]
    for d in range(1, depth + 1):
        nxt = []
        for st in frontier:
            for m in range(257):
                ns, why = SC.apply_move(st, m)
                if ns is None or ns in dist:
                    continue
                dist[ns] = d
                nxt.append(ns)
        frontier = nxt
        print("  stable depth %d: %d new, %d total" % (d, len(nxt), len(dist)))
    return dist


def main():
    print("building stable ball to depth %d" % DEPTH)
    dist = build(DEPTH)
    init = {}
    for line in open("data/scored.in"):
        p = line.rstrip("\n").split("\t")
        if len(p) == 3:
            init[p[0]] = ([int(x) for x in p[1].split(",")] if p[1] else [],
                          [int(x) for x in p[2].split(",")] if p[2] else [])
    hits = 0
    saved = 0
    out = []
    for line in open("runs/best.tsv"):
        p = line.rstrip("\n").split("\t")
        if len(p) < 5 or p[0] == "id":
            continue
        cid = p[0]
        mv = [int(x) for x in p[4][1:-1].split(",")] if len(p[4]) > 2 else []
        cur = len(mv) + 2
        s = (tuple(init[cid][0]), tuple(init[cid][1]))
        best = cur
        at = None
        for i in range(len(mv) + 1):
            if s in dist and i + dist[s] < best:
                best = i + dist[s]
                at = i
            if i == len(mv):
                break
            s = E.apply_move(s, mv[i])
        if at is not None:
            hits += 1
            saved += cur - best
            out.append((cid, cur, best, at, mv[:at]))
    print("\n%d of our paths can be finished inside the stable ball" % hits)
    print("stable moves saved: %d" % saved)
    with open("runs/stable-ball-hits.tsv", "w") as f:
        for cid, cur, best, at, pre in out:
            f.write("%s\t%d\t%d\t%d\t%s\n" % (cid, cur, best, at, ",".join(map(str, pre))))
    return 0


if __name__ == "__main__":
    sys.exit(main())
