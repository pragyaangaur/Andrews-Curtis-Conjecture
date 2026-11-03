"""Exact certified lower bound on AC path length from the abelianisation alone.

State projection: M = exponent-sum matrix, row i = (e_x(r_i), e_y(r_i)).
Effects of the 14 ac-r2-v1 moves on M:
  0,1  invert r_i            -> row_i := -row_i        (cost 1)
  2-5  r_i := r_i r_j^{+-1}  -> row_i := row_i +- row_j (cost 1)
  6-13 conjugate r_i by g    -> row_i unchanged        (cost 0)
Target (x,y) has M = I.

So any AC path of length L projects to a sequence of <= L elementary
operations taking M to I, each either a row sign flip or a row += row.
Therefore  L >= d_ab(M)  where d_ab is the exact minimum number of such
operations.  That is a certified lower bound on the length of EVERY AC
solution of the instance, computed without any search over presentations.

We BFS in the graph on integer 2x2 matrices with generators
  (row0 -> -row0), (row1 -> -row1), (row0 += row1), (row0 -= row1),
  (row1 += row0), (row1 -= row0),
from I outwards, and read off d_ab for every matrix we meet.
"""

ROOT = "/workspace/nucleus/work/projects/p-412f6dd3641848eaad4bbd59bf746fae/repo"


def expsum(w):
    return (sum(1 for c in w if c == 1) - sum(1 for c in w if c == -1),
            sum(1 for c in w if c == 2) - sum(1 for c in w if c == -2))


def gen(a, b, c, d):
    yield (-a, -b, c, d)          # invert r0
    yield (a, b, -c, -d)          # invert r1
    yield (a + c, b + d, c, d)    # r0 := r0 r1
    yield (a - c, b - d, c, d)    # r0 := r0 r1^-1
    yield (a, b, c + a, d + b)    # r1 := r1 r0
    yield (a, b, c - a, d - b)    # r1 := r1 r0^-1


def ball(maxdepth, bound=40):
    dist = {(1, 0, 0, 1): 0}
    frontier = [(1, 0, 0, 1)]
    for d in range(1, maxdepth + 1):
        nxt = []
        for m in frontier:
            for n in gen(*m):
                if max(abs(t) for t in n) > bound:
                    continue
                if n not in dist:
                    dist[n] = d
                    nxt.append(n)
        frontier = nxt
    return dist


def read(path):
    out = []
    for line in open(path):
        line = line.rstrip("\n")
        if not line.strip():
            continue
        p = line.split("\t")
        rels = [tuple(int(t) for t in s.split(",") if t.strip()) for s in p[1:]]
        out.append((p[0], rels))
    return out


if __name__ == "__main__":
    import sys
    D = int(sys.argv[1]) if len(sys.argv) > 1 else 10
    dist = ball(D)
    print("matrix ball depth", D, "size", len(dist))
    hist = {}
    unreached = []
    for name in ["scored", "train", "ms"]:
        hist = {}
        unreached = []
        for cid, rels in read(f"{ROOT}/data/{name}.in"):
            a, b = expsum(rels[0])
            c, d = expsum(rels[1])
            k = (a, b, c, d)
            if k in dist:
                hist[dist[k]] = hist.get(dist[k], 0) + 1
            else:
                unreached.append(cid)
        print(name, "lower-bound histogram (d_ab: count):", dict(sorted(hist.items())),
              " unproved:", len(unreached), unreached[:5])
