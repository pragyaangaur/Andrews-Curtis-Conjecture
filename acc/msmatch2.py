"""Match MS-1190 presentations to pool ids up to the symmetries the pool may use.

Two words are related if one is a cyclic rotation of the other or of its
inverse (the latter is cyclic rotation read backwards).  A presentation is
matched up to relator order and the generator swap x <-> y.
"""
import csv
import json

from msmatch import build, canon


def word_cycles(w):
    """All cyclic rotations of w and of w-inverse, as tuples."""
    n = len(w)
    out = set()
    for i in range(n):
        rot = tuple(w[i:] + w[:i])
        out.add(rot)
        out.add(tuple(-c for c in reversed(rot)))
    if n == 0:
        out.add(())
    return out


def pair_keys(pair):
    """Canonical keys, invariant under rotation, inversion, order and x/y swap."""
    a, b = list(pair[0]), list(pair[1])
    keys = set()
    for swap in (False, True):
        if swap:
            fa = lambda c: (2 if c == 1 else -2 if c == -1 else 1 if c == 2 else -1)
            a2 = [fa(c) for c in a]
            b2 = [fa(c) for c in b]
        else:
            a2, b2 = a, b
        ca = min(word_cycles(a2))
        cb = min(word_cycles(b2))
        keys.add((min(ca, cb), max(ca, cb)) if ca != cb else (ca, cb))
    return keys


def main():
    rows = list(csv.DictReader(open("upstream/competition/tools/verifier/data/ms1190_metadata.csv")))
    index = {}
    for r in rows:
        n = int(r["n"])
        w = [int(t) for t in r["w_vector"].split()]
        for k in pair_keys(build(n, w)):
            index.setdefault(k, r)

    m = json.load(open("upstream/competition/tools/verifier/data/manifest.json"))["challenges"]
    ac = [(c["challenge_id"], canon(c["initial_relators"])) for c in m if c["challenge_id"].startswith("ac-")]

    hits = {"open": [], "uncertified": [], "certified": []}
    unmatched = 0
    for cid, pair in sorted(ac):
        r = None
        for k in pair_keys(pair):
            if k in index:
                r = index[k]
                break
        if r is None:
            unmatched += 1
        else:
            hits[r["status_at_freeze"]].append([cid, r["seq"], int(r["n"]), r["w"], r["w_vector"], r.get("training_id", "")])
    for k, v in hits.items():
        print(k, len(v))
    print("unmatched (draw instances):", unmatched)
    json.dump(hits, open("data/ms_hits.json", "w"), indent=1)
    print("open examples:", hits["open"][:4])


if __name__ == "__main__":
    main()
