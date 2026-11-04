"""AC move machinery for move spec ac-r2-v1.

Written from the frozen move table in
upstream/competition/tools/verifier/README.md and from the prose definition
of free reduction.  Words are tuples of nonzero ints; 1 = x, -1 = x^-1,
2 = y, -2 = y^-1.  A state is the ordered pair (r0, r1) of freely reduced
words.  The target is ((1,), (2,)).
"""

TARGET = ((1,), (2,))
GENS = (1, -1, 2, -2)


def free_reduce(word):
    out = []
    for a in word:
        if out and out[-1] == -a:
            out.pop()
        else:
            out.append(a)
    return tuple(out)


def invert(word):
    return tuple(-a for a in reversed(word))


def apply_move(state, m):
    r0, r1 = state
    if m == 0:
        return (invert(r0), r1)
    if m == 1:
        return (r0, invert(r1))
    if m == 2:
        return (free_reduce(r0 + r1), r1)
    if m == 3:
        return (free_reduce(r0 + invert(r1)), r1)
    if m == 4:
        return (r0, free_reduce(r1 + r0))
    if m == 5:
        return (r0, free_reduce(r1 + invert(r0)))
    if 6 <= m <= 9:
        g = GENS[m - 6]
        return (free_reduce((g,) + r0 + (-g,)), r1)
    if 10 <= m <= 13:
        g = GENS[m - 10]
        return (r0, free_reduce((g,) + r1 + (-g,)))
    raise ValueError("bad move id: %r" % (m,))


def total(state):
    return len(state[0]) + len(state[1])


def maxrel(state):
    return len(state[0]) if len(state[0]) > len(state[1]) else len(state[1])


def abelian_state(state):
    """Return ((a,b),(c,d)), the abelianised image of (r0, r1)."""
    def v(w):
        return (sum(1 for a in w if a == 1) - sum(1 for a in w if a == -1),
                sum(1 for a in w if a == 2) - sum(1 for a in w if a == -2))
    return (v(state[0]), v(state[1]))


def abelian_len(state):
    """|b(r0)|_1 + |b(r1)|_1, the second half of the beam score."""
    (a, b), (c, d) = abelian_state(state)
    return abs(a) + abs(b) + abs(c) + abs(d)


def swap_gens(word):
    """Map x <-> y in a word."""
    return tuple(2 if a == 1 else (-2 if a == -1 else (1 if a == 2 else -1))
                 for a in word)

def canonical(state):
    """Canonical form up to generator swap and relator inversions.

    The symmetry group is the relator-order swap combined with the generator
    swap (x <-> y); each resulting state is then reduced by inverting relators
    to its lexicographic minimum.  Dedup key only; never used to claim a path.
    """
    best = None
    for st in (state, (swap_gens(state[1]), swap_gens(state[0]))):
        for inv0 in (False, True):
            for inv1 in (False, True):
                cand = (invert(st[0]) if inv0 else st[0],
                        invert(st[1]) if inv1 else st[1])
                if best is None or cand < best:
                    best = cand
    return best
