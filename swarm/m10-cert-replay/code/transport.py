"""Move a path between two presentations that are equal up to the
AC-derivable symmetry group (relator order, relator inversion, cyclic
rotation, generator swap).  Every transported path is checked by replay."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import certlib as C

IDX_SWAP = {0: 1, 1: 0, 2: 4, 4: 2, 3: 5, 5: 3, 6: 10, 10: 6, 7: 11, 11: 7,
            8: 12, 12: 8, 9: 13, 13: 9}
LETTER_SWAP = {1: 2, -1: -2, 2: 1, -2: -1}

def gen_swap_path(path):
    return [m if m < 6 else {6: 8, 8: 6, 7: 9, 9: 7, 10: 12, 12: 10,
                             11: 13, 13: 11}[m] for m in path]

def rotate_left(state, i, k):
    """k single-step left rotations of relator i, one official move each."""
    moves = []
    for _ in range(k):
        g = state[i][0]
        m = C.conj_move(i, -g)
        state = C.apply_official(state, m)
        moves.append(m)
    return moves, state

def rotate_right(state, i, k):
    moves = []
    for _ in range(k):
        g = state[i][-1]
        m = C.conj_move(i, g)
        state = C.apply_official(state, m)
        moves.append(m)
    return moves, state

def unrotate(state, i, k):
    """Inverse of rotate-left-by-k: the cheaper of left(L-k) and right(k)."""
    L = len(state[i])
    k %= L
    if k <= L - k:
        return rotate_right(state, i, k)
    return rotate_left(state, i, L - k)

def find_sigma(S, Q):
    """Search the symmetry group for sigma with sigma(S) == Q.
    Returns (swap, i0, i1, k0, k1) or None."""
    for swap in (False, True):
        base = (S[1], S[0]) if swap else (S[0], S[1])
        for i0 in (0, 1):
            a0 = C.winv(base[0]) if i0 else list(base[0])
            if not a0:
                continue
            for i1 in (0, 1):
                a1 = C.winv(base[1]) if i1 else list(base[1])
                if not a1:
                    continue
                if len(a1) != len(Q[1]):
                    continue
                for k1 in range(len(a1)):
                    if tuple(C.rot(a1, k1)) != tuple(Q[1]):
                        continue
                    if len(a0) != len(Q[0]):
                        continue
                    for k0 in range(len(a0)):
                        if tuple(C.rot(a0, k0)) == tuple(Q[0]):
                            return (swap, i0, i1, k0, k1)
    return None

def transport(S, Q, path):
    """path maps S to the exact target (x,y).  Returns a path mapping Q to the
    exact target, or None if Q is not in the symmetry orbit of S."""
    S = (tuple(S[0]), tuple(S[1]))
    Q = (tuple(Q[0]), tuple(Q[1]))
    if S == Q:
        return list(path)
    sg = find_sigma(S, Q)
    if sg is None:
        return None
    swap, i0, i1, k0, k1 = sg
    if swap:
        path = [IDX_SWAP[m] for m in path]
        tail = [0, 2, 5, 2, 8]      # (y,x) -> (x,y)
    else:
        tail = []
    # prefix: Q -> base, relator by relator (moves on distinct relators commute)
    state = Q
    pre = []
    for j, (ij, kj) in enumerate(((i0, k0), (i1, k1))):
        if kj:
            mv, state = unrotate(state, j, kj)
            pre += mv
        if ij:
            m = 0 if j == 0 else 1
            state = C.apply_official(state, m)
            pre.append(m)
    full = pre + list(path) + tail
    return full

def check(start, path, target=((1,), (2,))):
    return C.replay(start, path) == (tuple(target[0]), tuple(target[1]))

def transport_path(S, Q):
    """Explicit official path from S to Q when Q = sigma(S) and sigma uses no
    relator-order swap (rotations and relator inversions are AC moves; the
    relator swap is not).  None when no such sigma exists."""
    S = (tuple(S[0]), tuple(S[1])); Q = (tuple(Q[0]), tuple(Q[1]))
    if S == Q:
        return []
    sg = find_sigma(S, Q)
    if sg is None or sg[0]:
        return None
    _, i0, i1, k0, k1 = sg
    state = Q
    pre = []
    for j, (ij, kj) in enumerate(((i0, k0), (i1, k1))):
        if kj:
            mv, state = unrotate(state, j, kj)
            pre += mv
        if ij:
            m = 0 if j == 0 else 1
            state = C.apply_official(state, m)
            pre.append(m)
    return pre if C.replay(Q, pre) == S else None

def sigma_forward_path(S, Q):
    """Explicit official path from S to Q when Q = sigma(S) and sigma uses no
    relator-order swap.  None otherwise."""
    S = (tuple(S[0]), tuple(S[1])); Q = (tuple(Q[0]), tuple(Q[1]))
    if S == Q:
        return []
    sg = find_sigma(S, Q)
    if sg is None or sg[0]:
        return None
    _, i0, i1, k0, k1 = sg
    state = S
    mv = []
    for j, (ij, kj) in enumerate(((i0, k0), (i1, k1))):
        if ij:
            m = 0 if j == 0 else 1
            state = C.apply_official(state, m)
            mv.append(m)
        if kj:
            L = len(state[j])
            k = kj % L
            if k <= L - k:
                out, state = rotate_left(state, j, k)
            else:
                out, state = rotate_right(state, j, L - k)
            mv += out
    return mv if state == Q else None
