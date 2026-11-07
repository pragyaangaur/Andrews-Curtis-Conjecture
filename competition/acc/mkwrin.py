"""Convert runs/best.tsv plus data/scored.in into the window-repair tool's format.

The tool reads, per line:

    id n0 n1 L r0_1 .. r0_n0 r1_1 .. r1_n1 m_1 .. m_L

that is the id, the two initial relators with their lengths, the number of moves,
then the relators, then the moves. This is the format m9's `wr.c` expects.
"""
import sys

MINLEN = int(sys.argv[1]) if len(sys.argv) > 1 else 0


def main():
    init = {}
    for line in open("data/scored.in"):
        p = line.rstrip("\n").split("\t")
        if len(p) == 3:
            init[p[0]] = ([int(x) for x in p[1].split(",")] if p[1] else [],
                          [int(x) for x in p[2].split(",")] if p[2] else [])
    out = []
    for line in open("runs/best.tsv"):
        p = line.rstrip("\n").split("\t")
        if len(p) < 5 or p[0] == "id":
            continue
        cid, ln = p[0], int(p[1])
        if ln <= MINLEN:
            continue
        r0, r1 = init[cid]
        mv = p[4].strip()[1:-1]
        moves = [int(x) for x in mv.split(",")] if mv else []
        if len(moves) != ln:
            print("length mismatch on %s: %d vs %d" % (cid, len(moves), ln), file=sys.stderr)
            continue
        row = [cid, str(len(r0)), str(len(r1)), str(ln)]
        row += [str(x) for x in r0] + [str(x) for x in r1] + [str(x) for x in moves]
        out.append(" ".join(row))
    with open("runs/wr_in.txt", "w") as f:
        f.write("\n".join(out) + "\n")
    print("wrote %d paths with length > %d to runs/wr_in.txt" % (len(out), MINLEN))


if __name__ == "__main__":
    main()
