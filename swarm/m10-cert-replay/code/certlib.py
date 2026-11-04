"""Library for direction J: convert classical AC move logs from the
ac-certificates artifact into official ac-r2-v1 move sequences, and match
presentations against the scored pool under the AC-derivable symmetry group.

No dependency outside the standard library.
"""
import json

# ---------- free reduction and word helpers ----------

def freered(w):
    out = []
    for a in w:
        if out and out[-1] == -a:
            out.pop()
        else:
            out.append(a)
    return out

def winv(w):
    return [-a for a in reversed(w)]

def rot(w, k):
    if not w:
        return list(w)
    k %= len(w)
    return list(w[k:]) + list(w[:k])

# ---------- official ac-r2-v1 moves ----------
# 0  r0 <- r0^-1 ; 1 r1 <- r1^-1
# 2  r0 <- r0 r1 ; 3 r0 <- r0 r1^-1
# 4  r1 <- r1 r0 ; 5 r1 <- r1 r0^-1
# 6  r0 <- x  r0 x^-1 ; 7 r0 <- x^-1 r0 x
# 8  r0 <- y  r0 y^-1 ; 9 r0 <- y^-1 r0 y
# 10 r1 <- x  r1 x^-1 ; 11 r1 <- x^-1 r1 x
# 12 r1 <- y  r1 y^-1 ; 13 r1 <- y^-1 r1 y

def apply_official(state, m):
    r0, r1 = list(state[0]), list(state[1])
    if m == 0:
        r0 = winv(r0)
    elif m == 1:
        r1 = winv(r1)
    elif m == 2:
        r0 = r0 + r1
    elif m == 3:
        r0 = r0 + winv(r1)
    elif m == 4:
        r1 = r1 + r0
    elif m == 5:
        r1 = r1 + winv(r0)
    elif m == 6:
        r0 = [1] + r0 + [-1]
    elif m == 7:
        r0 = [-1] + r0 + [1]
    elif m == 8:
        r0 = [2] + r0 + [-2]
    elif m == 9:
        r0 = [-2] + r0 + [2]
    elif m == 10:
        r1 = [1] + r1 + [-1]
    elif m == 11:
        r1 = [-1] + r1 + [1]
    elif m == 12:
        r1 = [2] + r1 + [-2]
    elif m == 13:
        r1 = [-2] + r1 + [2]
    else:
        raise ValueError('bad move %r' % (m,))
    return (tuple(freered(r0)), tuple(freered(r1)))

def replay(state, path):
    s = (tuple(freered(state[0])), tuple(freered(state[1])))
    for m in path:
        s = apply_official(s, m)
    return s

# conjugation of relator i by the letter g (+-1 or +-2), as an official move id
def conj_move(i, g):
    if i == 0:
        return {1: 6, -1: 7, 2: 8, -2: 9}[g]
    else:
        return {1: 10, -1: 11, 2: 12, -2: 13}[g]

def cycle_path(state, i, k, cur=None):
    """Official moves that cyclically rotate relator i left by k letters.

    A left rotation by one letter of w = g.u is exactly the conjugation by
    g^-1: [g^-1] + [g] + u + [g] reduces to u.g.  A right rotation by one
    letter of w = u.g is the conjugation by g.  Both are single official
    moves, so a rotation is emitted in whichever direction is shorter and the
    number of moves equals min(k mod L, L - k mod L), the artifact's own
    classical count."""
    w = list(state[i])
    L = len(w)
    if L == 0:
        raise ValueError('empty relator')
    k %= L
    if k <= L - k:
        out = []
        for _ in range(k):
            g = w[0]
            out.append(conj_move(i, -g))
            w = freered(w[1:] + [g]) if False else rot(w, 1)
        return out
    out = []
    for _ in range(L - k):
        g = w[-1]
        out.append(conj_move(i, g))
        w = rot(w, L - 1)
    return out

# ---------- classical log -> official path ----------

TARGET = ((1,), (2,))

# canonicalisation suffixes from the official verifier README
SUFFIX = {
    TARGET: [],
    ((1,), (-2,)): [1],
    ((-1,), (2,)): [0],
    ((-1,), (-2,)): [0, 1],
    ((-2,), (1,)): [2, 5, 2, 8],
    ((2,), (-1,)): [3, 4, 3, 10],
    ((-2,), (-1,)): [2, 0, 4, 3],
    ((2,), (1,)): [0, 2, 5, 2, 8],
}

def classical_to_official(initial, moves):
    """initial: list of two relator words. moves: list in the artifact language
    (['invert',i] / ['conj',i,g] / ['mul',i,j,s] / ['cycle',i,k]).
    Returns (path, state_after) with path a list of official move ids and the
    state after applying each move in the artifact's own semantics."""
    state = [list(freered(r)) for r in initial]
    path = []
    for mv in moves:
        op = mv[0]
        if op == 'invert':
            i = mv[1]
            path.append(0 if i == 0 else 1)
            state[i] = freered(winv(state[i]))
        elif op == 'conj':
            i, g = mv[1], mv[2]
            if abs(g) != 1 and abs(g) != 2:
                raise ValueError('generator out of rank 2')
            path.append(conj_move(i, g))
            state[i] = freered([g] + state[i] + [-g])
        elif op == 'mul':
            i, j, s = mv[1], mv[2], mv[3]
            if (i, j, s) in ((0, 1, 1),):
                path.append(2)
            elif (i, j, s) == (0, 1, -1):
                path.append(3)
            elif (i, j, s) == (1, 0, 1):
                path.append(4)
            elif (i, j, s) == (1, 0, -1):
                path.append(5)
            else:
                raise ValueError('bad mul %r' % (mv,))
            rj = state[j] if s == 1 else winv(state[j])
            state[i] = freered(state[i] + rj)
        elif op == 'cycle':
            i, k = mv[1], mv[2]
            path += cycle_path(state, i, k)
            state[i] = freered(rot(state[i], k))
        else:
            raise ValueError('bad op %r' % (mv,))
    return path, (tuple(state[0]), tuple(state[1]))

def is_trivial_up_to_sign(state):
    """True if the state is a trivial presentation: one letter relator each,
    covering {1,2} up to sign and order (what the artifact calls trivial)."""
    seen = set()
    for r in state:
        if len(r) != 1:
            return False
        seen.add(abs(r[0]))
    return seen == {1, 2}

def finish_path(initial, moves):
    """Full official path from initial to the exact ordered target (x,y),
    or None if the log does not end at a trivial presentation."""
    path, end = classical_to_official(initial, moves)
    if end == TARGET:
        return path, end
    if is_trivial_up_to_sign(end):
        suf = SUFFIX.get(end)
        if suf is None:
            return None
        return path + suf, end
    return None

# ---------- symmetry group on rank-2 presentations ----------

def orbit(r0, r1):
    """All presentations equivalent by the AC-derivable symmetries used in the
    artifact's own equivalence check: relator order, relator inversion, and
    cyclic rotation of each relator independently."""
    out = set()
    cands0 = [tuple(r0), tuple(winv(r0))]
    cands1 = [tuple(r1), tuple(winv(r1))]
    for a in cands0:
        for b in cands1:
            ra = a if a else ()
            rb = b if b else ()
            for ka in range(max(len(ra), 1)):
                x = ra[ka:] + ra[:ka] if ra else ()
                for kb in range(max(len(rb), 1)):
                    y = rb[kb:] + rb[:kb] if rb else ()
                    out.add((x, y))
    return out

def canon(state):
    """Canonical key: minimum over the orbit, with the pair sorted so that the
    two relators are interchangeable."""
    orb = orbit(state[0], state[1])
    return min(min(o, (o[1], o[0])) for o in orb)
