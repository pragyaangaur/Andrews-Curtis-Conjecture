"""Free solutions: an unsolved id whose presentation already appears in our paths.

Every recorded path visits states. If the initial presentation of an id we have
not solved appears as a state somewhere in one of those paths, then the tail of
that path is already a solution to that id. This costs one pass over the union of
recorded states and can only produce verified paths, because the tail is made of
moves we already trust.
"""
import sys

sys.path.insert(0, "acc")
import engine as E


def key(s):
    return (tuple(s[0]), tuple(s[1]))


def main():
    init = {}
    for line in open("data/scored.in"):
        p = line.rstrip("\n").split("\t")
        if len(p) == 3:
            init[p[0]] = ([int(x) for x in p[1].split(",")] if p[1] else [],
                          [int(x) for x in p[2].split(",")] if p[2] else [])

    held = set()
    for line in open("runs/best.tsv"):
        p = line.rstrip("\n").split("\t")
        if len(p) == 5 and p[0] != "id":
            held.add(p[0])
    targets = {c for c in init if c not in held}
    want = {key(init[c]): c for c in targets}
    print("unsolved ids: %d, looking for their presentations among path states" % len(targets))

    # walk every recorded path, remembering the index at each state
    hits = {}
    for line in open("runs/best.tsv"):
        p = line.rstrip("\n").split("\t")
        if len(p) < 5 or p[0] == "id":
            continue
        cid = p[0]
        mv = [int(x) for x in p[4][1:-1].split(",")] if len(p[4]) > 2 else []
        s = key(init[cid])
        if s in want and want[s] not in hits:
            hits[want[s]] = (cid, 0, mv)
        for i, m in enumerate(mv):
            s = E.apply_move(s, m)
            if s in want and want[s] not in hits:
                hits[want[s]] = (cid, i + 1, mv[i + 1:])
    print("free solutions found: %d" % len(hits))
    with open("runs/statelookup.out", "w") as f:
        for cid, (src, at, tail) in sorted(hits.items()):
            f.write("%s\t%d\t0\t[%s]\t-\n" % (cid, len(tail), ",".join(map(str, tail))))
    return 0


if __name__ == "__main__":
    sys.exit(main())
