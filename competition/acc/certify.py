"""Collect every exact certification run into one table.

A certification is a complete breadth first search from the presentation meeting
a ball of known distances around the target. If the search finds nothing within
8 plus the forward radius, no path of that length exists, so the length we hold
is optimal and the leaderboard target below it is unreachable for every team.

The source files are the engine's exact-mode outputs, each paired with the radius
used, because the certified bound is basketball depth plus that radius.
"""
import glob
import json
import os
import sys

BALL_DEPTH = 7


def load(path, radius):
    out = {}
    if not os.path.exists(path):
        return out
    for line in open(path):
        p = line.rstrip("\n").split("\t")
        if len(p) < 3:
            continue
        cid = p[0]
        if p[1] == "-1":
            out[cid] = ("none_within", BALL_DEPTH + radius)
        elif len(p) >= 4:
            out[cid] = ("found", int(p[1]), p[4] if len(p) > 4 else "-")
    return out


def main():
    runs = [
        (".scratch/ch0.out", 0), (".scratch/ch2.out", 2), (".scratch/ch3.out", 3),
        (".scratch/ch5.out", 5), (".scratch/t12b.out", 5), (".scratch/t13.out", 6),
    ]
    runs += [(f, 7) for f in glob.glob(".scratch/t14_all.out")] + \
            [(f, 7) for f in glob.glob(".scratch/t14p_*.out")]
    best = {}
    for path, r in runs:
        for cid, v in load(path, r).items():
            if v[0] == "none_within":
                if cid not in best or v[1] > best[cid][1]:
                    best[cid] = v
            else:
                if cid not in best or best[cid][0] == "none_within":
                    best[cid] = v
    rows = []
    for cid, v in sorted(best.items()):
        rows.append((cid, v[0], v[1], v[2] if len(v) > 2 else "-"))
    with open("runs/work/certified.tsv", "w") as f:
        f.write("id\toutcome\tbound\tmark\n")
        for r in rows:
            f.write("%s\t%s\t%d\t%s\n" % r)
    none = [r for r in rows if r[1] == "none_within"]
    found = [r for r in rows if r[1] == "found"]
    print("certified ids: %d" % len(rows))
    print("  no shorter path exists within the certified bound: %d" % len(none))
    print("  shorter path found: %d" % len(found))
    for r in found[:10]:
        print("   ", r)
    return 0


if __name__ == "__main__":
    sys.exit(main())
