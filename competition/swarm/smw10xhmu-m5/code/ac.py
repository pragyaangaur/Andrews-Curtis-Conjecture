"""Two-generator Andrews-Curtis engine for move spec ac-r2-v1.

State is a pair of tuples of integers, 1 = x, -1 = x^-1, 2 = y, -2 = y^-1,
both freely reduced, in the order (r0, r1).  Target is ((1,), (2,)).
"""

# move table: (which relator, kind, letter)
#   kind 'inv' : r -> r^-1
#   kind 'mul' : r -> r * other^sgn
#   kind 'conj': r -> g r g^-1  with g = letter
MOVES = [
    (0, "inv", 0),
    (1, "inv", 0),
    (0, "mul", 1),
    (0, "mul", -1),
    (1, "mul", 1),
    (1, "mul", -1),
    (0, "conj", 1),
    (0, "conj", -1),
    (0, "conj", 2),
    (0, "conj", -2),
    (1, "conj", 1),
    (1, "conj", -1),
    (1, "conj", 2),
    (1, "conj", -2),
]

TARGET = ((1,), (2,))


def free_reduce(w):
    out = []
    for a in w:
        if out and out[-1] == -a:
            out.pop()
        else:
            out.append(a)
    return tuple(out)


def inv(w):
    return tuple(-a for a in reversed(w))


def mul(a, b):
    return free_reduce(a + b)


def cyc_reduce(w):
    """Remove cancelling letters at the wrap point.  Result is a rotation of w."""
    i, j = 0, len(w) - 1
    while i <= j and w[i] == -w[j]:
        i += 1
        j -= 1
    return w[i:j + 1]


def conjugate(w, g):
    """g w g^-1, freely reduced.  No cyclic reduction: the official move does
    only free reduction, and a rotation is a different ordered word."""
    return free_reduce((g,) + w + (-g,))


def booth_min_rotation(w):
    """Booth's algorithm: index of the lexicographically least rotation."""
    n = len(w)
    if n == 0:
        return w
    ww = w + w
    f = [-1] * (2 * n)
    k = 0
    for j in range(1, 2 * n):
        i = f[j - k - 1]
        while i != -1 and ww[j] != ww[k + i + 1]:
            if ww[j] < ww[k + i + 1]:
                k = j - i - 1
            i = f[i]
        if ww[j] != ww[k + i + 1]:
            if ww[j] < ww[k]:
                k = j
            f[j - k] = -1
        else:
            f[j - k] = i + 1
    return ww[k:k + n]


def canon_word(w):
    w = cyc_reduce(w)
    if not w:
        return ()
    a = booth_min_rotation(w)
    b = booth_min_rotation(inv(w))
    return a if a <= b else b


def canon_state(s):
    """Canonical key: relator order, cyclic rotation, inversion all forgotten."""
    return tuple(sorted((canon_word(s[0]), canon_word(s[1]))))


def apply_move(s, m):
    which, kind, x = MOVES[m]
    r0, r1 = s
    if kind == "inv":
        if which == 0:
            return (inv(r0), r1)
        return (r0, inv(r1))
    if kind == "mul":
        other = r1 if which == 0 else r0
        if x == -1:
            other = inv(other)
        if which == 0:
            return (free_reduce(r0 + other), r1)
        return (r0, free_reduce(r1 + other))
    # conj
    if which == 0:
        return (conjugate(r0, x), r1)
    return (r0, conjugate(r1, x))


def total(s):
    return len(s[0]) + len(s[1])


def abel(w):
    """Exponent sums of x and y in w."""
    return (sum(1 if a == 1 else (-1 if a == -1 else 0) for a in w),
            sum(1 if a == 2 else (-1 if a == -2 else 0) for a in w))


def replay(init, moves):
    s = (tuple(init[0]), tuple(init[1]))
    for m in moves:
        s = apply_move(s, m)
    return s


# suffix table from the verifier README (maps final state to moves to target)
SUFFIX = {
    ((1,), (2,)): [],
    ((1,), (-2,)): [1],
    ((-1,), (2,)): [0],
    ((-1,), (-2,)): [0, 1],
    ((-2,), (1,)): [2, 5, 2, 8],
    ((2,), (-1,)): [3, 4, 3, 10],
    ((-2,), (-1,)): [2, 0, 4, 3],
    ((2,), (1,)): [0, 2, 5, 2, 8],
}


def finish(s):
    """Moves that take a signed permutation state to ((1,),(2,)), or None."""
    return SUFFIX.get((s[0], s[1]))


def is_perm_pair(s):
    return s in SUFFIX


def solve_path(init, moves, budget=200000):
    """Return a full path to TARGET or None.  Appends a canonical finish."""
    s = replay(init, moves)
    tail = finish(s)
    if tail is None:
        return None
    return list(moves) + tail
