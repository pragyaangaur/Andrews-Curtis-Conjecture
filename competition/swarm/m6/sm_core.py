"""S-move core, reimplemented from ACSolverX envs/ac_moves.py (commit 6a12515).

Letter encoding: 0 = x, 1 = x^-1, 2 = y, 3 = y^-1.  Inverse of e is e ^ 1.
A relator is a Python bytes object over 0..3, freely reduced.

Reference semantics (s_move in envs/ac_moves.py), for a state (r0, r1) and
parameters (i, r, k1, k2):

  w0 = left rotation of r0 by k1 letters
  w1 = left rotation of (r1 inverted if r else r1) by k2 letters
  new = cyclic_reduce( free_reduce( w0 * w1 ) )
  slot i becomes new, the other slot is untouched

The reference additionally rewrites the new relator as its lexicographically
least rotation.  That is a canonicalisation of a cyclic word and does not
change the set of reachable presentations, so here the canonical form is
carried only as a search key.
"""

INV = bytes([1, 0, 3, 2])
X, XI, Y, YI = 0, 1, 2, 3


def enc(seq):
    """List of integers in {1,-1,2,-2} -> bytes."""
    out = bytearray()
    for a in seq:
        if a == 1:
            out.append(0)
        elif a == -1:
            out.append(1)
        elif a == 2:
            out.append(2)
        elif a == -2:
            out.append(3)
        else:
            raise ValueError("bad letter %r" % (a,))
    return bytes(out)


def dec(w):
    """bytes -> list of integers in {1,-1,2,-2}."""
    m = (1, -1, 2, -2)
    return [m[b] for b in w]


def invert(w):
    return bytes(b ^ 1 for b in reversed(w))


def free_reduce(w):
    """Single left fold, as the official verifier does."""
    out = bytearray()
    for b in w:
        if out and out[-1] == (b ^ 1):
            out.pop()
        else:
            out.append(b)
    return bytes(out)


def free_reduce_pair(u, v):
    """free_reduce(u + v) for freely reduced u, v.  Cancellation only at the join."""
    lo, lv = len(u), len(v)
    c = 0
    while c < lo and c < lv and u[lo - 1 - c] == (v[c] ^ 1):
        c += 1
    return u[:lo - c] + v[c:], c


def cyc_cancel(w):
    """Number of letters cancelled from each end by cyclic reduction."""
    n = len(w)
    m = 0
    while m < n - m - 1 and w[m] == (w[n - 1 - m] ^ 1):
        m += 1
    return m


def cyc_red(w):
    m = cyc_cancel(w)
    return w[m:len(w) - m] if m else w


def rot_left(w, k):
    n = len(w)
    if n == 0:
        return w
    k %= n
    if k == 0:
        return w
    return w[k:] + w[:k]


def least_rot(w):
    """Lexicographically least left rotation (ties broken by the least index)."""
    n = len(w)
    if n <= 1:
        return w
    best = w
    for k in range(1, n):
        c = w[k:] + w[:k]
        if c < best:
            best = c
    return best


def rot_offset(canon, real):
    """Smallest j with rot_left(canon, j) == real, or None."""
    n = len(canon)
    if n == 0:
        return 0 if real == canon else None
    for j in range(n):
        if rot_left(canon, j) == real:
            return j
    return None


def mul_cyc(u, v):
    """Cyclic word of the product of two cyclic words given as representatives.

    Returns (reduced word, junction cancellation c, cyclic cancellation m)."""
    r, c = free_reduce_pair(u, v)
    m = cyc_cancel(r)
    return r[m:len(r) - m] if m else r, c, m


# ----------------------------------------------------------------------------
# The abstract S-move on canonical cyclic words.
# ----------------------------------------------------------------------------

def smove(state, params):
    """state = (c0, c1) canonical cyclically reduced words.

    params = (i, r, k1, k2).  Returns (new_state, same_flag) where same_flag
    is True when the reference implementation would skip the update because
    the product equals the rotated first relator."""
    c0, c1 = state
    i, r, k1, k2 = params
    w0 = rot_left(c0, k1)
    base = c1 if r == 0 else invert(c1)
    w1 = rot_left(base, k2)
    new, _, _ = mul_cyc(w0, w1)
    if new == w0 and len(w0) == len(new):
        return state, True
    new = least_rot(new)
    if i == 0:
        return (new, c1), False
    return (c0, new), False


def successors(state, dedup=True):
    """All S-move successors.  Returns [(params, new_state), ...]."""
    c0, c1 = state
    L0, L1 = len(c0), len(c1)
    out = []
    for r in (0, 1):
        base = c1 if r == 0 else invert(c1)
        for k1 in range(L0):
            w0 = rot_left(c0, k1)
            for k2 in range(L1):
                new, _, _ = mul_cyc(w0, rot_left(base, k2))
                if new == w0:
                    continue
                new = least_rot(new)
                out.append(((0, r, k1, k2), (new, c1)))
                out.append(((1, r, k1, k2), (c0, new)))
    if dedup:
        seen = set()
        uniq = []
        for p, s in out:
            if s in seen or s == state:
                continue
            seen.add(s)
            uniq.append((p, s))
        return uniq
    return out


# ----------------------------------------------------------------------------
# Official ac-r2-v1 move table, independent reimplementation.
# ----------------------------------------------------------------------------

def _conj(w, q, slot):
    """Op ids for r_slot <- q^-1 r q, from the published table."""
    if slot == 0:
        return (7, 6, 9, 8)[q]
    return (11, 10, 13, 12)[q]


def _conj_inv(w, q, slot):
    """Op ids for r_slot <- q r q^-1."""
    if slot == 0:
        return (6, 7, 8, 9)[q]
    return (10, 11, 12, 13)[q]


def apply_move(state, mid):
    r0, r1 = state
    if mid == 0:
        return (invert(r0), r1)
    if mid == 1:
        return (r0, invert(r1))
    if mid == 2:
        return (free_reduce(r0 + r1), r1)
    if mid == 3:
        return (free_reduce(r0 + invert(r1)), r1)
    if mid == 4:
        return (r0, free_reduce(r1 + r0))
    if mid == 5:
        return (r0, free_reduce(r1 + invert(r0)))
    if mid == 6:
        return (free_reduce(bytes([X]) + r0 + bytes([XI])), r1)
    if mid == 7:
        return (free_reduce(bytes([XI]) + r0 + bytes([X])), r1)
    if mid == 8:
        return (free_reduce(bytes([Y]) + r0 + bytes([YI])), r1)
    if mid == 9:
        return (free_reduce(bytes([YI]) + r0 + bytes([Y])), r1)
    if mid == 10:
        return (r0, free_reduce(bytes([X]) + r1 + bytes([XI])))
    if mid == 11:
        return (r0, free_reduce(bytes([XI]) + r1 + bytes([X])))
    if mid == 12:
        return (r0, free_reduce(bytes([Y]) + r1 + bytes([YI])))
    if mid == 13:
        return (r0, free_reduce(bytes([YI]) + r1 + bytes([Y])))
    raise ValueError("bad move id %r" % (mid,))


def replay(state, path):
    for mid in path:
        state = apply_move(state, mid)
    return state
