"""Convert window-repair output back into the engine result format.

The tool writes, per line:  id newlen m_1 m_2 ... m_newlen
The rest of the pipeline expects:  id <TAB> len <TAB> work <TAB> [moves] <TAB> -
"""
import sys

src, dst = sys.argv[1], sys.argv[2]
n = 0
with open(src) as fi, open(dst, "w") as fo:
    for line in fi:
        p = line.split()
        if len(p) < 2:
            continue
        cid, ln = p[0], int(p[1])
        moves = p[2:2 + ln]
        if len(moves) != ln:
            print("bad row %s: %d moves for length %d" % (cid, len(moves), ln), file=sys.stderr)
            continue
        fo.write("%s\t%d\t0\t[%s]\t-\n" % (cid, ln, ",".join(moves)))
        n += 1
print("converted %d rows from %s to %s" % (n, src, dst))
