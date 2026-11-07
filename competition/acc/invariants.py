"""Necessary conditions for AC-triviality, checked on the whole scored pool.

If a presentation has the trivial group then its abelianised relation matrix
must have determinant +-1.  A failure is a proof that no AC path exists.
"""
import json
import collections

m = json.load(open("upstream/competition/tools/verifier/data/manifest.json"))["challenges"]
ac = [c for c in m if c["challenge_id"].startswith("ac-")]


def exps(w):
    a = b = 0
    for c in w:
        if c == 1:
            a += 1
        elif c == -1:
            a -= 1
        elif c == 2:
            b += 1
        else:
            b -= 1
    return a, b


detc = collections.Counter()
bad = []
for c in ac:
    r0, r1 = c["initial_relators"]
    (a1, a2), (b1, b2) = exps(r0), exps(r1)
    d = a1 * b2 - a2 * b1
    detc[d] += 1
    if abs(d) != 1:
        bad.append((c["challenge_id"], d, len(r0) + len(r1)))

print("determinant distribution (top):", detc.most_common(8))
print("instances with |det| != 1:", len(bad))
print("examples:", bad[:8])
print("total AC challenges:", len(ac))
