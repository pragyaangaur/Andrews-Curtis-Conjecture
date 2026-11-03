"""Remove loops from found paths.

If a path visits the same state twice, the segment between the two visits is a
closed walk that returns the presentation to where it already was. Deleting it
shortens the path and cannot change the endpoint. This is the first of the two
shortening steps in the plan; the second, replacing a subpath by an optimal one,
is not implemented.
"""
import sys

sys.path.insert(0, "acc")
import engine as E


def strip_loops(state, moves):
    state = (tuple(state[0]), tuple(state[1]))
    moves = list(moves)
    while True:
        seen = {state: -1}
        s = state
        cut = None
        for i, m in enumerate(moves):
            s = E.apply_move(s, m)
            if s in seen:
                cut = (seen[s], i)
                break
            seen[s] = i
        if cut is None:
            return moves
        start, i = cut
        moves = moves[:start + 1] + moves[i + 1:]


def main():
    src, dst = sys.argv[1], sys.argv[2]
    out = []
    saved = 0
    n = 0
    with open(src) as f:
        for line in f:
            p = line.rstrip("\n").split("\t")
            if len(p) < 4 or p[1] == "-1":
                out.append(line.rstrip("\n"))
                continue
            cid, ln, work, mv = p[0], int(p[1]), p[2], p[3]
            assert mv.startswith("[") and mv.endswith("]")
            moves = [int(x) for x in mv[1:-1].split(",")] if len(mv) > 2 else []
            init = INIT[cid]
            new = strip_loops(init, moves)
            ok, fin = E.check_path(init, new)
            if not ok:
                out.append(line.rstrip("\n"))
                continue
            saved += ln - len(new)
            n += 1
            out.append("%s\t%d\t%s\t[%s]\t-" % (cid, len(new), work, ",".join(map(str, new))))
    open(dst, "w").write("\n".join(out) + "\n")
    print("shortened %d paths, total moves removed %d" % (n, saved))


INIT = {}
if __name__ == "__main__":
    for line in open("data/scored.in"):
        p = line.rstrip("\n").split("\t")
        if len(p) == 3:
            INIT[p[0]] = ([int(x) for x in p[1].split(",")] if p[1] else [],
                          [int(x) for x in p[2].split(",")] if p[2] else [])
    main()
