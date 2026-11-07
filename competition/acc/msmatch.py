"""Reconstruct MS-1190 presentations from (n, w_vector) and match them to the pool.

Frozen instance encoding from the verifier data README:
    r0 = x^-1 y^n x y^-(n+1)
    r1 = x w^-1
with x=1, y=2, and free reduction applied.
"""
import csv
import json

X, XINV, Y, YINV = 1, -1, 2, -2


def parse_wvec(s):
    return [int(t) for t in s.split()]


def build(n, w):
    r0 = [XINV] + [Y] * n + [X] + [YINV] * (n + 1)
    # r1 = x * w^-1 :  w^-1 is w reversed with signs flipped
    winv = [-c for c in reversed(w)]
    r1 = [X] + winv
    return freduce(r0), freduce(r1)


def freduce(word):
    out = []
    for a in word:
        if out and out[-1] == -a:
            out.pop()
        else:
            out.append(a)
    return out


def canon(pair):
    return (tuple(pair[0]), tuple(pair[1]))


def main():
    rows = list(csv.DictReader(open("upstream/competition/tools/verifier/data/ms1190_metadata.csv")))
    ms = {}
    for r in rows:
        n = int(r["n"])
        w = parse_wvec(r["w_vector"])
        r0, r1 = build(n, w)
        ms[canon((r0, r1))] = r

    m = json.load(open("upstream/competition/tools/verifier/data/manifest.json"))["challenges"]
    ac = {c["challenge_id"]: canon(c["initial_relators"]) for c in m if c["challenge_id"].startswith("ac-")}

    hits = {"open": [], "uncertified": [], "certified": []}
    for cid, pair in sorted(ac.items()):
        r = ms.get(pair)
        if r is not None:
            hits[r["status_at_freeze"]].append((cid, r["seq"], r["n"], r["w"]))
    for k, v in hits.items():
        print(k, len(v))
    print("first open:", hits["open"][:5])
    # also check reversed pair (r1, r0) since ordering could differ
    ms_rev = {canon((p[1], p[0])): r for p, r in ms.items()}
    extra = 0
    for cid, pair in ac.items():
        r = ms_rev.get(pair)
        if r is not None and r["status_at_freeze"] == "open":
            extra += 1
    print("open found only via swapped order:", extra)
    json.dump({k: v for k, v in hits.items()}, open("data/ms_hits.json", "w"), indent=1)

    # AK(3) = <x,y | xyx y^-1 x^-1 y^-1 ; x^3 y^-4>
    ak3 = ((1, 2, 1, -2, -1, -1), (1, 1, 1, -2, -2, -2, -2))
    for cid, pair in ac.items():
        if pair == ak3:
            print("AK(3) found in pool as", cid)
    print("AK(3) length", sum(len(w) for w in ak3))


if __name__ == "__main__":
    main()
