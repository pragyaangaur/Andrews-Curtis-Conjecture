"""Rank-2 ac-r2-v1 moves, mirroring the official verifier semantics.

State: ordered pair (r0, r1) of freely reduced tuples of nonzero ints.
1 = x, -1 = x^-1, 2 = y, -2 = y^-1.
"""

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


def apply_path(state, moves):
    for m in moves:
        state = apply_move(state, m)
    return state


TARGET = ((1,), (2,))

# Published shortest suffixes from each signed permutation of (x, y) to T,
# from upstream/competition/tools/verifier/README.md.
CANON_SUFFIX = {
    ((1,), (2,)): (),
    ((1,), (-2,)): (1,),
    ((-1,), (2,)): (0,),
    ((-1,), (-2,)): (0, 1),
    ((-2,), (1,)): (2, 5, 2, 8),
    ((2,), (-1,)): (3, 4, 3, 10),
    ((-2,), (-1,)): (2, 0, 4, 3),
    ((2,), (1,)): (0, 2, 5, 2, 8),
}


def canon_suffix(state):
    """Return the published shortest suffix if state is a signed permutation
    of (x, y), else None."""
    return CANON_SUFFIX.get(state)
