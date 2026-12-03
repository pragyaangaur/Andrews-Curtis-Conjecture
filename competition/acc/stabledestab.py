"""Early destabilisation with the verifier's own move code.

The Stable AC target is the empty presentation.  A stable path therefore does
not have to reach (x, y): it may stop at any state whose relators can be
removed by `destabilize`, which costs one move per generator.  Our stored AC
paths all end at (x, y) and pay the two-move finish [16, 15] on top, so a
prefix state that is already destabilisable can give a shorter stable path.

Earlier attempts (acc/earlydestab.py) replayed the paths with the in-house
engine and then guessed the rank-one tail, which produced paths the official
verifier rejects with `destabilize_precondition`.  This script replays every
move with `verifier.stable_core.apply_move` and searches the tail with the same
function, so a candidate written out here is a real stable path.

  python3 acc/stabledestab.py [max_gap] [out]

It scans the ids whose current stable length is at most `max_gap` moves above
the best known stable length (default 12), since a saving larger than that is
needed to win anywhere else and the tail saving is small.
"""
import json
import sys

sys.path.insert(0, "upstream/competition/tools")
from verifier import stable_core as SC


def finish(state, cap=3):
    """Cheapest official-move continuation from a rank-one state to empty."""
    if not state:
        return []
    if len(state) != 1:
        return None
    frontier = [(state, [])]
    seen = {state}
    for _ in range(cap):
        nxt = []
        for st, pm in frontier:
            for m in range(257):
                ns, why = SC.apply_move(st, m)
                if ns is None or ns in seen:
                    continue
                if not ns:
                    return pm + [m]
                seen.add(ns)
                nxt.append((ns, pm + [m]))
        frontier = nxt
    return None


PERMS = [((a,), (b,)) for a in (1, -1, 2, -2) for b in (1, -1, 2, -2)
         if abs(a) != abs(b)]


def perm_finish():
    """Shortest official-move continuation from each signed permutation to empty."""
    out = {}
    for p in PERMS:
        best = None
        for m in (15, 16):
            ns, why = SC.apply_move(p, m)
            if ns is None:
                continue
            tail = finish(ns, cap=4)
            if tail is None:
                continue
            cand = [m] + tail
            if best is None or len(cand) < len(best):
                best = cand
        out[p] = best
    return out


def scan(init, path, slen, pfin):
    """Best stable path that leaves `path` early and destabilises, or None."""
    s = init
    best = None
    for i in range(len(path) + 1):
        tail = pfin.get(s)
        if tail is not None:
            cand = list(path[:i]) + list(tail)
            if best is None or len(cand) < len(best):
                best = cand
        for m in (15, 16):
            ns, why = SC.apply_move(s, m)
            if ns is None:
                continue
            tail = finish(ns)
            if tail is None:
                continue
            cand = list(path[:i]) + [m] + tail
            if best is None or len(cand) < len(best):
                best = cand
            if len(best) == i + 1:
                break
        if i == len(path):
            break
        s, why = SC.apply_move(s, path[i])
        if s is None:
            return None
    return best


def main():
    max_gap = int(sys.argv[1]) if len(sys.argv) > 1 else 12
    out_path = sys.argv[2] if len(sys.argv) > 2 else "runs/stable-destab.tsv"
    best = {}
    for line in open("runs/leaderboard/targets_stable.tsv"):
        q = line.rstrip("\n").split("\t")
        if q[0] == "id" or q[1] == "None":
            continue
        best[q[0]] = (int(q[1]), int(q[2]))
    init = {}
    for line in open("data/scored.in"):
        q = line.rstrip("\n").split("\t")
        if len(q) == 3:
            init[q[0]] = tuple(tuple(int(x) for x in (c.split(",") if c else []))
                               for c in (q[1], q[2]))
    pfin = perm_finish()
    print("permutation finishes:", {str(k): len(v) if v else None for k, v in pfin.items()})
    rows = []
    tried = 0
    shorter = 0
    saved = 0
    for line in open("runs/best.tsv"):
        q = line.rstrip("\n").split("\t")
        if q[0] == "id" or len(q) < 5:
            continue
        cid = q[0]
        sac = "sac-" + cid.split("-")[1]
        if sac not in best:
            continue
        bl, kt = best[sac]
        if len(init[cid]) != 2:
            continue
        cur = int(q[1]) + 2
        if cur - bl > max_gap:
            continue
        path = [int(x) for x in q[4][1:-1].split(",")] if len(q[4]) > 2 else []
        tried += 1
        cand = scan(init[cid], path, cur, pfin)
        if cand is not None and len(cand) < cur:
            shorter += 1
            saved += cur - len(cand)
            rows.append(("sac-" + cid.split("-")[1], len(cand), bl, kt, cand))
    rows.sort(key=lambda r: (r[1] - r[2], r[3], r[0]))
    with open(out_path, "w") as f:
        f.write("id\tlength\tbest\tk_teams\tpath\n")
        for r in rows:
            f.write("%s\t%d\t%d\t%d\t%s\n"
                    % (r[0], r[1], r[2], r[3], json.dumps(r[4])))
    wins = [r for r in rows if r[1] < r[2]]
    print("scanned %d ids within %d of best" % (tried, max_gap))
    print("shorter stable path: %d ids, %d moves saved" % (shorter, saved))
    print("strictly under best_length: %d" % len(wins))
    for r in wins[:15]:
        print("  %s  %d < %d  (k=%d)" % (r[0], r[1], r[2], r[3]))
    return 0


if __name__ == "__main__":
    sys.exit(main())
