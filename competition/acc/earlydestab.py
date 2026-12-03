"""Early destabilisation: a stable-specific shortcut our AC transfer never uses.

The Stable AC target is the empty presentation, not (x, y). So a stable path does
not have to pass through (x, y) at all, and the destabilise move can fire the
moment a relator becomes a lone generator that is absent from the others.

This script walks the prefix states of each AC path and asks whether some
relator has become a single positive generator g that does not occur in the
other relator. If so, destabilising there drops the rank, and at rank one the
only remaining moves are inversion and conjugation, which leave the cyclic word
of the last relator unchanged. So the presentation can be finished exactly when
the last relator cyclically reduces to a single generator.

Where the test succeeds the stable path is shorter than AC plus two, and that is
the shape of saving the leaderboard shows other teams making.
"""
import sys

sys.path.insert(0, "acc")
import engine as E


def cyc_reduce(w):
    w = list(E.free_reduce(w))
    while len(w) > 1 and w[0] == -w[-1]:
        w = w[1:-1]
    return w


def destab_index(state):
    """Return (i, g) if relator i is a lone positive generator absent from the other."""
    r0, r1 = state
    if len(r0) == 1 and r0[0] > 0 and r0[0] not in [abs(c) for c in r1]:
        return 0, r0[0]
    if len(r1) == 1 and r1[0] > 0 and r1[0] not in [abs(c) for c in r0]:
        return 1, r1[0]
    return None


def finish_rank1(word, gen):
    """Moves to empty from a rank-1 presentation with one relator over `gen`."""
    w = cyc_reduce(word)
    if len(w) == 1 and w[0] == gen:
        return [15]           # destabilise relator 0
    if len(w) == 1 and w[0] == -gen:
        return [0, 15]        # invert, then destabilise
    return None


def try_early_destab(init, path):
    """Look for the earliest position where destabilisation leads to a finish."""
    s = (tuple(init[0]), tuple(init[1]))
    best = None
    for i in range(len(path) + 1):
        d = destab_index(s)
        if d is not None:
            rel, g = d
            other = s[1] if rel == 0 else s[0]
            # after removing relator `rel`, the surviving relator is relabelled
            tail = finish_rank1(other, g if other and abs(other[0]) == g else g)
            if tail is None:
                # the surviving generator index after removal is what remains
                tail = finish_rank1(other, other[0] if other else 1) if other else None
            if tail is not None:
                cand = list(path[:i]) + [15 + rel] + list(tail)
                if best is None or len(cand) < len(best):
                    best = cand
        if i == len(path):
            break
        s = E.apply_move(s, path[i])
    return best


def main():
    init = {}
    for line in open("data/scored.in"):
        p = line.rstrip("\n").split("\t")
        if len(p) == 3:
            init[p[0]] = ([int(x) for x in p[1].split(",")] if p[1] else [],
                          [int(x) for x in p[2].split(",")] if p[2] else [])
    out = []
    tried = 0
    wins = 0
    saved = 0
    for line in open("runs/best.tsv"):
        p = line.rstrip("\n").split("\t")
        if len(p) < 5 or p[0] == "id":
            continue
        cid = p[0]
        mv = [int(x) for x in p[4][1:-1].split(",")] if len(p[4]) > 2 else []
        tried += 1
        cand = try_early_destab(init[cid], mv)
        if cand is not None and len(cand) < len(mv) + 2:
            out.append((cid, len(cand), cand))
            wins += 1
            saved += (len(mv) + 2) - len(cand)
    print("scanned %d paths, early destabilisation beats AC+2 on %d, saving %d stable moves"
          % (tried, wins, saved))
    with open("runs/stable-early.out", "w") as f:
        for cid, n, mv in out:
            f.write("%s\t%d\t0\t[%s]\t-\n" % ("sac-" + cid.split("-")[1], n, ",".join(map(str, mv))))
    return 0


if __name__ == "__main__":
    sys.exit(main())
