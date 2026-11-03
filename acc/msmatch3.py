"""Match MS-1190 rows to pool ids using only the symmetry relation the pool itself
uses: relator order, cyclic rotation, and inversion.  Deliberately excludes the
generator swap x <-> y, which is not one of the pool's identifications and which
over-matches: a swap copy of an MS instance is a different pool presentation that
happens to be relabelled.

Reports the tight count and the number of additional pool ids that are only
reachable through the generator swap.
"""
import csv
import json


def word_cycles(w):
    n = len(w)
    out = set()
    for i in range(n):
        rot = tuple(w[i:] + w[:i])
        out.add(rot)
        out.add(tuple(-c for c in reversed(rot)))
    if n == 0:
        out.add(())
    return out


def keys_noswap(pair):
    a, b = list(pair[0]), list(pair[1])
    ca, cb = min(word_cycles(a)), min(word_cycles(b))
    return (min(ca, cb), max(ca, cb))


def keys_swap(pair):
    f = lambda c: (2 if c == 1 else -2 if c == -1 else 1 if c == 2 else -1)
    return keys_noswap(([f(c) for c in pair[0]], [f(c) for c in pair[1]]))


def build(n, w):
    def freduce(word):
        out = []
        for a in word:
            if out and out[-1] == -a:
                out.pop()
            else:
                out.append(a)
        return out
    r0 = [1 * -1] + [2] * n + [1] + [-2] * (n + 1)
    r1 = [1] + [-c for c in reversed(w)]
    return freduce(r0), freduce(r1)


def main():
    rows = list(csv.DictReader(open("upstream/competition/tools/verifier/data/ms1190_metadata.csv")))
    tight = {}
    for r in rows:
        n = int(r["n"])
        w = [int(t) for t in r["w_vector"].split()]
        tight.setdefault(keys_noswap(build(n, w)), r)

    m = json.load(open("upstream/competition/tools/verifier/data/manifest.json"))["challenges"]
    ac = [(c["challenge_id"], (tuple(c["initial_relators"][0]), tuple(c["initial_relators"][1])))
          for c in m if c["challenge_id"].startswith("ac-")]

    hits = {"open": [], "uncertified": [], "certified": []}
    swap_only = []
    for cid, pair in sorted(ac):
        r = tight.get(keys_noswap(pair))
        if r is not None:
            hits[r["status_at_freeze"]].append([cid, r["seq"], int(r["n"]), r["w"], r["w_vector"]])
            continue
        if keys_swap(pair) in tight:
            swap_only.append(cid)
    total = sum(len(v) for v in hits.values())
    print("tight matches (no generator swap):")
    for k, v in hits.items():
        print("  %-12s ids %4d  distinct rows %4d" % (k, len(v), len({x[1] for x in v})))
    print("  total ids %d ; rows touched %d of 1190" % (total, len({x[1] for v in hits.values() for x in v})))
    print("generator-swap-only pool ids:", len(swap_only))
    json.dump({"tight": hits, "swap_only": swap_only}, open("data/ms_hits_tight.json", "w"), indent=1)


if __name__ == "__main__":
    main()
