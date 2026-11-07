"""Expand a sequence of S-moves into official ac-r2-v1 elementary moves.

Derivation, using only the published 14-row table of ac-r2-v1:

  * A left rotation of a relator by one letter is a conjugation by that
    first letter: q^-1 (q w) q = w q.  That is move 7/6/9/8 on r0 and
    11/10/13/12 on r1 according to whether the first letter is x, x^-1, y
    or y^-1.  Cost one move per letter rotated.
  * The product is move 2 (r0 <- r0 r1), move 3 (r0 <- r0 r1^-1),
    move 4 (r1 <- r1 r0) or move 5 (r1 <- r1 r0^-1).  Because r1 r0 is a
    rotation of r0 r1 the cyclic word of the result does not depend on
    which slot the product is written into, so the slot is free.
  * A multiplication by the inverse of the other relator is reached by
    rotating that relator the other way and using move 3, which costs the
    same as a rotation and avoids an inversion and its undo.
  * Cyclic reduction of w = P mid P^-1 by m letters is the m conjugations
    by p_1^-1, p_2^-1, ..., p_m^-1 applied in that order; each is one move
    and each shortens the relator by two letters, so the last one lands
    exactly on mid.

Every expansion is checked against the abstract S-move it claims to
implement.
"""

_WANT_COSTS = False

from sm_core import (enc, dec, invert, free_reduce, rot_left, least_rot,
                     rot_offset, cyc_cancel, mul_cyc, apply_move)


# r_slot <- q^-1 r q  == left rotation by one letter q = first letter
ROT_OP = {0: (7, 6, 9, 8), 1: (11, 10, 13, 12)}
# r_slot <- q r q^-1
CONJ_OP = {0: (6, 7, 8, 9), 1: (10, 11, 12, 13)}


def abstract_init(relators):
    """(r0, r1) integer lists -> canonical abstract state."""
    return (least_rot(free_reduce(enc(relators[0]))),
            least_rot(free_reduce(enc(relators[1]))))


def _rot_left_real(R, slot, k, path):
    """Apply k left rotations to R[slot]; returns the new word."""
    w = R[slot]
    for _ in range(k):
        q = w[0]
        path.append(ROT_OP[slot][q])
        w = free_reduce(bytes([q ^ 1]) + w + bytes([q]))
    return w


def expand(real, params_list, check=True, cost_out=None):
    """real: (bytes, bytes), freely reduced.  params_list: [(i,r,k1,k2), ...].

    Returns (elementary_moves, final_real_state, abstract_states)."""
    R = [real[0], real[1]]
    path = []
    cur = (least_rot(R[0]), least_rot(R[1]))
    abst = [cur]
    for step, (i, r, k1, k2) in enumerate(params_list):
        c0, c1 = cur
        L0, L1 = len(c0), len(c1)
        n0 = len(path)
        # relator 0 is rotated to rot^k1(c0) in both cases
        o0 = rot_offset(c0, R[0])
        if o0 is None:
            raise AssertionError("step %d: relator 0 not a rotation of canon" % step)
        R[0] = _rot_left_real(R, 0, (k1 - o0) % L0 if L0 else 0, path)
        if i == 0 and r == 0:
            o1 = rot_offset(c1, R[1])
            R[1] = _rot_left_real(R, 1, (k2 - o1) % L1 if L1 else 0, path)
            assert least_rot(R[1]) == c1
            path.append(2)
            X = free_reduce(R[0] + R[1])
            R[0] = X
        elif i == 0 and r == 1:
            # move 3 multiplies by r1^-1, so the rotation is the other way
            a = (-k2) % L1 if L1 else 0
            o1 = rot_offset(c1, R[1])
            R[1] = _rot_left_real(R, 1, (a - o1) % L1 if L1 else 0, path)
            assert least_rot(R[1]) == c1
            path.append(3)
            X = free_reduce(R[0] + invert(R[1]))
            R[0] = X
        elif i == 1 and r == 0:
            o1 = rot_offset(c1, R[1])
            R[1] = _rot_left_real(R, 1, (k2 - o1) % L1 if L1 else 0, path)
            assert least_rot(R[1]) == c1
            path.append(4)
            X = free_reduce(R[1] + R[0])
            R[1] = X
        else:
            path.append(1)
            R[1] = invert(R[1])
            o1 = rot_offset(invert(c1), R[1])
            R[1] = _rot_left_real(R, 1, (k2 - o1) % L1 if L1 else 0, path)
            path.append(4)
            X = free_reduce(R[1] + R[0])
            R[1] = X
        # cyclic reduction: w = P mid P^-1, conjugate by p_1^-1, p_2^-1, ...
        m = cyc_cancel(X)
        if cost_out is not None:
            cost_out.append(len(path) - n0)
        for j in range(m):
            q = X[j] ^ 1
            path.append(CONJ_OP[i][q])
            if i == 0:
                R[0] = free_reduce(bytes([q]) + R[0] + bytes([q ^ 1]))
            else:
                R[1] = free_reduce(bytes([q]) + R[1] + bytes([q ^ 1]))
        # predicted abstract state
        w0 = rot_left(c0, k1)
        base = c1 if r == 0 else invert(c1)
        w1 = rot_left(base, k2)
        new, _, _ = mul_cyc(w0, w1)
        new = least_rot(new)
        pred = (new, c1) if i == 0 else (c0, new)
        nxt = (least_rot(R[0]), least_rot(R[1]))
        if check and nxt != pred:
            raise AssertionError("step %d %r: real %r != predicted %r"
                                 % (step, (i, r, k1, k2), nxt, pred))
        cur = pred
        abst.append(cur)
    return path, (R[0], R[1]), abst


def finalise(state, maxdepth=6, maxlen=12):
    """Shortest elementary suffix from total relator length 2 to (x, y)."""
    goal = (bytes([0]), bytes([2]))
    if state == goal:
        return []
    seen = {state: ()}
    frontier = [state]
    for depth in range(maxdepth):
        nxt = []
        for st in frontier:
            base = seen[st]
            for mid in range(14):
                ns = apply_move(st, mid)
                if sum(len(w) for w in ns) > maxlen:
                    continue
                if ns in seen:
                    continue
                seen[ns] = base + (mid,)
                if ns == goal:
                    return list(seen[ns])
                nxt.append(ns)
        frontier = nxt
        if not frontier:
            break
    return None


def full_path(relators, params_list, check=True):
    """S-move sequence -> elementary path reaching exactly (x, y)."""
    R = (free_reduce(enc(relators[0])), free_reduce(enc(relators[1])))
    costs = []
    path, Rend, abst = expand(R, params_list, check=check, cost_out=costs)
    tail = finalise(Rend)
    if tail is None:
        return None
    if _WANT_COSTS:
        return path + tail, costs, len(tail)
    return path + tail
