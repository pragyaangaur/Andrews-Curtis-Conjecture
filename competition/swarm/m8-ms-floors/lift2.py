"""Lift an abstract (conjugation-quotient) AC path to real ac-r2-v1 moves.

The abstract state is a pair of *circular* words: conjugation by any word is a
real move, so only the class matters.  A step in the abstract search is
    (i, sign, s, t):  r_i  <-  class( rot_s(r_i) * rot_t(r_j)^sign )
where s, t index the stored canonical (least-rotation) representatives.

The set of reachable classes from a class does not depend on which
representative is used (only the indexing of s,t does), so the lift keeps a
running exact representative and an offset (k0,k1) saying where it starts
relative to the stored canonical representative.  The real cost of a step is
(s-k_i mod a) + (t-k_j mod b) + 1 + (letters moved by the cyclic reduction).
"""
import sys

def free_reduce(w):
    out = []
    for c in w:
        if out and out[-1] == -c: out.pop()
        else: out.append(c)
    return out

def apply_move(st, m):
    r0, r1 = list(st[0]), list(st[1])
    if m == 0: r0 = [-c for c in reversed(r0)]
    elif m == 1: r1 = [-c for c in reversed(r1)]
    elif m == 2: r0 = r0 + r1
    elif m == 3: r0 = r0 + [-c for c in reversed(r1)]
    elif m == 4: r1 = r1 + r0
    elif m == 5: r1 = r1 + [-c for c in reversed(r0)]
    elif m == 6: r0 = [1] + r0 + [-1]
    elif m == 7: r0 = [-1] + r0 + [1]
    elif m == 8: r0 = [2] + r0 + [-2]
    elif m == 9: r0 = [-2] + r0 + [2]
    elif m == 10: r1 = [1] + r1 + [-1]
    elif m == 11: r1 = [-1] + r1 + [1]
    elif m == 12: r1 = [2] + r1 + [-2]
    elif m == 13: r1 = [-2] + r1 + [2]
    else: raise ValueError("bad move %r" % (m,))
    return (free_reduce(r0), free_reduce(r1))

CONJ = {0: {1: 6, -1: 7, 2: 8, -2: 9}, 1: {1: 10, -1: 11, 2: 12, -2: 13}}
MULID = {(0, 1): 2, (0, -1): 3, (1, 1): 4, (1, -1): 5}

def inv(w): return [-c for c in reversed(w)]

def cyc(w):
    w = list(w); i, j = 0, len(w) - 1
    while i < j and w[i] == -w[j]: i += 1; j -= 1
    return w[i:j+1]

def least_rot_shift(u):
    n = len(u)
    if n <= 1: return 0
    best, bs = u, 0
    for s in range(1, n):
        r = u[s:] + u[:s]
        if r < best: best, bs = r, s
    return bs

def conj_by(st, which, g):
    moves = []
    for c in reversed(g):
        m = CONJ[which][c]; st = apply_move(st, m); moves.append(m)
    return st, moves

def rotate_to(st, which, k, a):
    """conjugate relator which until it starts at old index k counted from the
    current start; k is the number of starting letters to move to the back."""
    if k == 0: return st, []
    pre = st[which][:k]
    return conj_by(st, which, inv(pre))

SUFFIX = {(1,2):[],(1,-2):[1],(-1,2):[0],(-1,-1-0):[0,1],
          (-2,1):[2,5,2,8],(2,-1):[3,4,3,10],(-2,-1):[2,0,4,3],(2,1):[0,2,5,2,8]}
SUFFIX = {(1,2):[],(1,-2):[1],(-1,2):[0],(-1,-2):[0,1],
          (-2,1):[2,5,2,8],(2,-1):[3,4,3,10],(-2,-1):[2,0,4,3],(2,1):[0,2,5,2,8]}

def lift(init0, init1, steps):
    """steps: list of (i, sign, s, t)"""
    st = (free_reduce(list(init0)), free_reduce(list(init1)))
    moves = []
    # initial canonical reference: cyclic reduction only, and record offsets
    k = [0, 0]
    for which in (0, 1):
        w = st[which]
        i, j = 0, len(w) - 1
        while i < j and w[i] == -w[j]: i += 1; j -= 1
        if i:
            st, mv = conj_by(st, which, inv(w[:i])); moves += mv
        n = len(st[which])
        if n:
            h = least_rot_shift(st[which])
            k[which] = (-h) % n
    for (ii, sign, s, t) in steps:
        # stored canonical representative = least rotation of the cyclic reduction
        lens = [len(st[0]), len(st[1])]
        # apply the move: rotate r_ii to start at (s - k[ii]) mod a
        jj = 1 - ii
        a = lens[ii]
        pre_s = (s - k[ii]) % a
        st, mv = rotate_to(st, ii, pre_s, a); moves += mv
        b = lens[jj]
        pre_t = (t - k[jj]) % b
        st, mv = rotate_to(st, jj, pre_t, b); moves += mv
        k[jj] = (k[jj] + pre_t) % b
        st = apply_move(st, MULID[(ii, sign)]); moves.append(MULID[(ii, sign)])
        # cyclically reduce r_ii, then update both offsets to the canonical reference
        w = st[ii]
        i, j = 0, len(w) - 1
        while i < j and w[i] == -w[j]: i += 1; j -= 1
        if i:
            st, mv = conj_by(st, ii, inv(w[:i])); moves += mv
        # the exact word is cyclically reduced; k satisfies exact = rot_k(least)
        n = len(st[ii])
        if n:
            h = least_rot_shift(st[ii])
            k[ii] = (-h) % n
    r0, r1 = st
    if len(r0) == 1 and len(r1) == 1 and abs(r0[0]) != abs(r1[0]):
        moves += SUFFIX[(r0[0], r1[0])]
    else:
        raise ValueError("lift did not end at a signed permutation: %r %r" % (r0, r1))
    return moves

def replay(init0, init1, moves):
    st = (free_reduce(list(init0)), free_reduce(list(init1)))
    for m in moves: st = apply_move(st, m)
    return st
