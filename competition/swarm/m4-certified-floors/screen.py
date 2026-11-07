"""Independent invariant screen for AC presentations.

AC moves (ac-r2-v1) are Tietze transformations: inversion of a relator,
right multiplication by the other relator, and conjugation by a generator.
All three preserve the group presented by (x,y | r0, r1) up to isomorphism.
The AC target (x, y) presents the trivial group.  Hence

    presentation is solvable  =>  presented group is trivial.

Every row is a 2x2 integer matrix of exponent sums; the abelianisation of the
group is Z^2 / rowspan(M).  So |det M| != 1 proves the group is nontrivial,
hence the presentation is NOT solvable.  This is a certified ceiling.
"""
import sys, json, itertools

ROOT = "/workspace/nucleus/work/projects/p-412f6dd3641848eaad4bbd59bf746fae/repo"


def parse(path):
    out = []
    with open(path) as f:
        for line in f:
            line = line.rstrip("\n")
            if not line.strip():
                continue
            parts = line.split("\t")
            cid = parts[0]
            rels = [tuple(int(t) for t in p.split(",") if t.strip()) for p in parts[1:]]
            out.append((cid, rels))
    return out


def expsum(w):
    """(exponent sum of x, exponent sum of y)"""
    return (sum(1 for c in w if c == 1) - sum(1 for c in w if c == -1),
            sum(1 for c in w if c == 2) - sum(1 for c in w if c == -2))


def det2(rels):
    a = expsum(rels[0]); b = expsum(rels[1])
    return a[0] * b[1] - a[1] * b[0]


if __name__ == "__main__":
    for name in ["scored", "train", "ms"]:
        rows = parse(f"{ROOT}/data/{name}.in")
        ds = {}
        bad = []
        for cid, rels in rows:
            if len(rels) != 2:
                ds[f"nrel={len(rels)}"] = ds.get(f"nrel={len(rels)}", 0) + 1
                continue
            d = det2(rels)
            key = d if abs(d) <= 6 else ("big" if abs(d) < 100 else "huge")
            ds[key] = ds.get(key, 0) + 1
            if abs(d) != 1:
                bad.append((cid, d))
        print(name, len(rows), "rows; det histogram:",
              dict(sorted(ds.items(), key=lambda kv: str(kv[0]))))
        print("   |det| != 1 count:", len(bad), "first:", bad[:5])
