"""Own implementation of ac-r2-v1 moves plus an exact abstraction.

Written from upstream/competition/tools/verifier/README.md only.
No code from acc/ is read or imported.

Key idea of the abstraction (argued in report.md):
  Conjugation is a no-op on the *circular* (cyclic) word of a relator, and
  multiplication r0 <- r0 r1^s acts on circular words A,B by A <- cyc_red(A.B^s),
  which is well defined independently of the starting points of A and B.
  So the reachable set of (total relator length, single relator lengths) is
  exactly the reachable set in the abstract graph on pairs of circular words
  with 6 effective moves; every abstract edge lifts to a real AC path
  (conjugations cost moves, see apply_abstract()).
"""


def fred(w):
    """Free reduction: single left fold, cancel a letter against the stack top."""
    out = []
    for a in w:
        if out and out[-1] == -a:
            out.pop()
        else:
            out.append(a)
    return tuple(out)


def inv(w):
    """Inverse of a freely reduced word."""
    return tuple(-a for a in reversed(w))


def cyc_red(w):
    """Return (p, c) with w = p c p^-1 and c cyclically reduced."""
    i, j = 0, len(w)
    p = []
    while i < j and w[i] == -w[j - 1]:
        p.append(w[i])
        i += 1
        j -= 1
    return tuple(p), w[i:j]


def canon(w):
    """Canonical circular form: cyclically reduced word, minimal rotation.

    Free reduction first: cyc_red only makes sense on a reduced word.
    """
    w = fred(w)
    _, c = cyc_red(w)
    if not c:
        return ()
    n = len(c)
    best = c
    for k in range(1, n):
        r = c[k:] + c[:k]
        if r < best:
            best = r
    return best


def conj_by(w, q):
    """Conjugation of the reduced word w by the word q: q w q^-1, reduced."""
    return fred(q + w + inv(q))


def conj_letter(w, a):
    """Conjugate reduced word w by the single letter a: a w a^-1, then reduce."""
    return fred((a,) + w + (-a,))


def rotation_letters(w, target):
    """Letter list q (cheapest) with conj_by(w, q) == target.

    w and target are two linear representatives of one circular word,
    target = w[k:] + w[:k].  Conjugating by w[:k]^-1 costs k, by w[k:] costs n-k.
    The list returned is applied left to right; conj by q1 then q2 == conj by q2 q1,
    so the emitted AC moves are the letters of q in reverse order.
    """
    n = len(w)
    if n == 0:
        return []
    for k in range(n):
        if w[k:] + w[:k] == target:
            if k <= n - k:
                return [-a for a in reversed(w[:k])]
            return [a for a in w[k:]]
    return None


def move(state, m):
    """Real ac-r2-v1 move m on a linear state (l0, l1)."""
    l0, l1 = state
    if m == 0:
        return (inv(l0), l1)
    if m == 1:
        return (l0, inv(l1))
    if m == 2:
        return (fred(l0 + l1), l1)
    if m == 3:
        return (fred(l0 + inv(l1)), l1)
    if m == 4:
        return (l0, fred(l1 + l0))
    if m == 5:
        return (l0, fred(l1 + inv(l0)))
    if m == 6:
        return (conj_letter(l0, 1), l1)
    if m == 7:
        return (conj_letter(l0, -1), l1)
    if m == 8:
        return (conj_letter(l0, 2), l1)
    if m == 9:
        return (conj_letter(l0, -2), l1)
    if m == 10:
        return (l0, conj_letter(l1, 1))
    if m == 11:
        return (l0, conj_letter(l1, -1))
    if m == 12:
        return (l0, conj_letter(l1, 2))
    if m == 13:
        return (l0, conj_letter(l1, -2))
    raise ValueError(m)


TARGET = ((1,), (2,))

# canonicalisation suffixes published in the verifier README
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


def replay(state, moves):
    s = (tuple(state[0]), tuple(state[1]))
    for m in moves:
        s = move(s, m)
    return s


def verify_path(r0, r1, moves):
    return replay((r0, r1), moves) == TARGET


# ---------------------------------------------------------------- abstraction
def _mul(a, b, s):
    w = a + (b if s > 0 else inv(b))
    return canon(w)


def abstract_successors(key):
    """8 abstract moves; returns list of (move_kind, new_key)."""
    a, b = key
    out = [(('inv', 0), (canon(inv(a)), b)),
           (('inv', 1), (a, canon(inv(b)))),
           (('mul', 0, 1), (_mul(a, b, 1), b)),
           (('mul', 0, -1), (_mul(a, b, -1), b)),
           (('mul', 1, 1), (a, _mul(b, a, 1))),
           (('mul', 1, -1), (a, _mul(b, a, -1)))]
    return out


# ---------------------------------------------------------------- lifting
CONJ_MOVE = {0: {1: 6, -1: 7, 2: 8, -2: 9}, 1: {1: 10, -1: 11, 2: 12, -2: 13}}


def normalize(state, extra=()):
    """Conjugate each relator to its canonical circular form.

    Returns (new_state, moves) where moves realises the transformation.
    """
    moves = list(extra)
    out = []
    for i in (0, 1):
        w = state[i]
        p, c = cyc_red(w)
        q = inv(p)                       # conj by p^-1 gives the cyclic core c
        if q:
            w = conj_by(w, q)
            moves.extend(CONJ_MOVE[i][a] for a in reversed(q))
        tgt = canon(state[i])
        if w != tgt:
            rr = rotation_letters(w, tgt)
            if rr is None:
                return None, None
            w2 = conj_by(w, tuple(rr))
            if w2 != tgt:
                return None, None
            moves.extend(CONJ_MOVE[i][a] for a in reversed(rr))
            w = w2
        out.append(w)
    return (out[0], out[1]), moves


def apply_abstract(state, kind):
    """Apply one abstract move to the real canonical state, return (state, moves)."""
    which = kind[1]
    l0, l1 = state
    if kind[0] == 'inv':
        if which == 0:
            return normalize((inv(l0), l1), [0])
        return normalize((l0, inv(l1)), [1])
    rel, sgn = kind[1], kind[2]
    if rel == 0:
        w = fred(l0 + (l1 if sgn > 0 else inv(l1)))
        return normalize((w, l1), [2 if sgn > 0 else 3])
    w = fred(l1 + (l0 if sgn > 0 else inv(l0)))
    return normalize((l0, w), [4 if sgn > 0 else 5])


def start_state(r0, r1):
    s, mv = normalize((tuple(r0), tuple(r1)))
    return s, mv


def start_key(r0, r1):
    return (canon(tuple(r0)), canon(tuple(r1)))
