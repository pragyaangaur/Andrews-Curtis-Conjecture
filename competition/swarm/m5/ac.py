"""Independent implementation of the ac-r2-v1 move set, written from
upstream/competition/tools/verifier/README.md.  No code from acc/ is used.

State = (r0, r1) where each relator is a tuple of nonzero ints:
  1 = x, -1 = x^-1, 2 = y, -2 = y^-1.
Free reduction: single left fold, cancelling a letter against the top of
the output stack when they are inverse (as the spec prescribes).
"""

INV = {0: 0, 1: 1, 2: 3, 3: 2, 4: 5, 5: 4,
       6: 7, 7: 6, 8: 9, 9: 8, 10: 11, 11: 10, 12: 13, 13: 12}

TARGET = ((1,), (2,))
MOVES = tuple(range(14))

# relator indices *modified* by each move
TOUCHED = {0: frozenset([0]), 1: frozenset([1]), 2: frozenset([0]),
           3: frozenset([0]), 4: frozenset([1]), 5: frozenset([1]),
           6: frozenset([0]), 7: frozenset([0]), 8: frozenset([0]),
           9: frozenset([0]), 10: frozenset([1]), 11: frozenset([1]),
           12: frozenset([1]), 13: frozenset([1])}
# relator indices *read* by each move
READ = {0: frozenset([0]), 1: frozenset([1]), 2: frozenset([0, 1]),
        3: frozenset([0, 1]), 4: frozenset([0, 1]), 5: frozenset([0, 1]),
        6: frozenset([0]), 7: frozenset([0]), 8: frozenset([0]),
        9: frozenset([0]), 10: frozenset([1]), 11: frozenset([1]),
        12: frozenset([1]), 13: frozenset([1])}


def freduce(w):
    """Free reduction of an iterable of nonzero ints (single left fold)."""
    out = []
    for a in w:
        if out and out[-1] == -a:
            out.pop()
        else:
            out.append(a)
    return tuple(out)


def inv_word(w):
    return tuple(-a for a in reversed(w))


def conj(w, g):
    """g w g^-1, freely reduced (g is a single letter)."""
    return freduce((g,) + tuple(w) + (-g,))


def _mul(a, b):
    """(a b) freely reduced, given a and b already freely reduced."""
    i = len(a)
    j = 0
    # cancel the maximal overlapping inverse suffix/prefix
    while i > 0 and j < len(b) and a[i - 1] == -b[j]:
        i -= 1
        j += 1
    return tuple(a[:i]) + tuple(b[j:])


def _comul(a, b):
    """a b^-1 freely reduced."""
    i = len(a)
    j = len(b) - 1
    while i > 0 and j >= 0 and a[i - 1] == b[j]:
        i -= 1
        j -= 1
    return tuple(a[:i]) + tuple(-b[k] for k in range(j, -1, -1))


def apply(st, m):
    """Apply move m to state st = (r0, r1); result is freely reduced."""
    r0, r1 = st
    if m == 0:
        return (inv_word(r0), r1)
    if m == 1:
        return (r0, inv_word(r1))
    if m == 2:
        return (_mul(r0, r1), r1)
    if m == 3:
        return (_comul(r0, r1), r1)
    if m == 4:
        return (r0, _mul(r1, r0))
    if m == 5:
        return (r0, _comul(r1, r0))
    if m == 6:
        return (conj(r0, 1), r1)
    if m == 7:
        return (conj(r0, -1), r1)
    if m == 8:
        return (conj(r0, 2), r1)
    if m == 9:
        return (conj(r0, -2), r1)
    if m == 10:
        return (r0, conj(r1, 1))
    if m == 11:
        return (r0, conj(r1, -1))
    if m == 12:
        return (r0, conj(r1, 2))
    return (r0, conj(r1, -2))


def apply_ref(st, m):
    """Same semantics, implemented independently and slowly, for cross-check."""
    r0 = tuple(st[0])
    r1 = tuple(st[1])
    gen = {1: r0, 2: r1}
    if m == 0:
        r0 = inv_word(r0)
    elif m == 1:
        r1 = inv_word(r1)
    elif m == 2:
        r0 = r0 + r1
    elif m == 3:
        r0 = r0 + inv_word(r1)
    elif m == 4:
        r1 = r1 + r0
    elif m == 5:
        r1 = r1 + inv_word(r0)
    elif m in (6, 7, 8, 9):
        g = {6: 1, 7: -1, 8: 2, 9: -2}[m]
        r0 = (g,) + r0 + (-g,)
    else:
        g = {10: 1, 11: -1, 12: 2, 13: -2}[m]
        r1 = (g,) + r1 + (-g,)
    del gen
    return (freduce(r0), freduce(r1))


def replay(st, path):
    """Return (states, ok) with states[0] = st, states[len(path)] the end."""
    out = [st]
    cur = st
    for m in path:
        if not (0 <= m <= 13):
            return out, False
        cur = apply(cur, m)
        out.append(cur)
    return out, True


def total_len(st):
    return len(st[0]) + len(st[1])
