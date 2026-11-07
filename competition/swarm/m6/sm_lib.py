"""S-move search: length-only candidate enumeration, greedy, beam."""
import time
from sm_core import (enc, invert, free_reduce, rot_left, least_rot, mul_cyc,
                     smove, invert as inv_w)


def loads(relators):
    return (free_reduce(enc(relators[0])), free_reduce(enc(relators[1])))


def canon_state(R):
    return (least_rot(R[0]), least_rot(R[1]))


def enum_cands(c0, c1):
    """All S-moves with their resulting total relator length.

    Returns a list of (total, i, r, k1, k2).  The new relator's length is
    computed without building canonical forms, which is the whole cost of
    the search."""
    L0, L1 = len(c0), len(c1)
    rots0 = [rot_left(c0, k) for k in range(L0)] or [c0]
    out = []
    for r in (0, 1):
        base = c1 if r == 0 else invert(c1)
        rots1 = [rot_left(base, k) for k in range(L1)] or [base]
        for k1 in range(L0):
            w0 = rots0[k1]
            lw0 = len(w0)
            neg = bytes(b ^ 1 for b in reversed(w0))
            for k2 in range(L1):
                w1 = rots1[k2]
                # junction cancellation of w0 * w1
                lo, lv = lw0, len(w1)
                c = 0
                while c < lo and c < lv and w0[lo - 1 - c] == (w1[c] ^ 1):
                    c += 1
                red = w0[:lo - c] + w1[c:]
                n = len(red)
                m = 0
                hi = n - 1
                while m < hi - m and red[m] == (red[hi - m] ^ 1):
                    m += 1
                red = red[m:n - m] if m else red
                if not red:
                    continue
                if red == w0:
                    continue
                out.append((len(red) + L1, 0, r, k1, k2))
                out.append((len(red) + L0, 1, r, k1, k2))
    return out


def apply_params(state, params):
    ns, skipped = smove(state, params)
    return ns


def greedy(R, budget=200, maxtotal=400, deadline=None):
    """Greedy descent on total relator length.  Returns (params, states)."""
    cur = canon_state(R)
    params = []
    states = [cur]
    for _ in range(budget):
        if deadline is not None and time.time() > deadline:
            break
        total = sum(len(w) for w in cur)
        if total <= 2:
            break
        if total > maxtotal:
            break
        cands = enum_cands(cur[0], cur[1])
        cands.sort()
        moved = False
        for tot, i, r, k1, k2 in cands:
            if tot >= total:
                break
            ns = apply_params(cur, (i, r, k1, k2))
            if ns == cur:
                continue
            params.append((i, r, k1, k2))
            cur = ns
            states.append(cur)
            moved = True
            break
        if not moved:
            break
    return params, states


def beam(R, width=32, budget=80, per_state=10, maxtotal=400, deadline=None):
    """Beam over S-moves, scored by total relator length, dedup by canonical state."""
    init = canon_state(R)
    frontier = [(sum(len(w) for w in init), init, ())]
    seen = {init}
    best = (sum(len(w) for w in init), init, ())
    for step in range(budget):
        if deadline is not None and time.time() > deadline:
            break
        pool = []
        for total, st, path in frontier:
            if total <= 2:
                return list(path), st
            if total > maxtotal:
                continue
            cands = enum_cands(st[0], st[1])
            cands.sort()
            taken = 0
            localseen = set()
            for tot, i, r, k1, k2 in cands:
                if tot > total:
                    break
                ns = apply_params(st, (i, r, k1, k2))
                if ns == st or ns in localseen or ns in seen:
                    continue
                localseen.add(ns)
                pool.append((tot, ns, path + ((i, r, k1, k2),)))
                taken += 1
                if taken >= per_state:
                    break
        if not pool:
            break
        pool.sort(key=lambda x: (x[0], len(x[2])))
        frontier = []
        for tot, ns, path in pool:
            if ns in seen:
                continue
            seen.add(ns)
            frontier.append((tot, ns, path))
            if len(frontier) >= width:
                break
        if not frontier:
            break
        if frontier[0][0] < best[0]:
            best = frontier[0]
    return list(best[2]), best[1]


def smove_fast(state, params):
    """S-move without the redundant canonicalisation work of sm_core.smove."""
    c0, c1 = state
    i, r, k1, k2 = params
    w0 = rot_left(c0, k1)
    base = c1 if r == 0 else invert(c1)
    w1 = rot_left(base, k2)
    new, _, _ = mul_cyc(w0, w1)
    if new == w0:
        return state
    new = least_rot(new)
    return (new, c1) if i == 0 else (c0, new)


def is_goal(state):
    a, b = state
    return len(a) == 1 and len(b) == 1 and (a[0] ^ 1) != b[0] and a[0] != b[0]


def beam2(R, width=32, budget=80, per_state=8, slack=6, maxtotal=400,
          deadline=None, widen=None):
    """Beam over S-moves with global dedup and a length-slack prune.

    ``slack`` is how far above the best total relator length seen so far a
    successor may sit.  With slack 0 the beam is monotone and reproduces
    greedy."""
    init = canon_state(R)
    t0 = sum(len(w) for w in init)
    frontier = [(t0, init, ())]
    seen = {init}
    best_total, best_state, best_path = t0, init, ()
    for step in range(budget):
        if deadline is not None and time.time() > deadline:
            break
        pool = []
        for total, st, path in frontier:
            if total > maxtotal:
                continue
            cs = enum_cands(st[0], st[1])
            cs.sort()
            cap = best_total + slack
            taken = 0
            for tot, i, r, k1, k2 in cs:
                if tot > cap:
                    break
                ns = smove_fast(st, (i, r, k1, k2))
                if ns == st:
                    continue
                pool.append((tot, step, ns, path + ((i, r, k1, k2),)))
                taken += 1
                if taken >= per_state:
                    break
        if not pool:
            break
        pool.sort(key=lambda x: (x[0], x[1]))
        frontier = []
        for tot, _, ns, path in pool:
            if ns in seen:
                continue
            seen.add(ns)
            frontier.append((tot, ns, path))
            if is_goal(ns):
                return list(path), ns
            if tot < best_total:
                best_total, best_state, best_path = tot, ns, path
            if len(frontier) >= (widen(step) if widen else width):
                break
        if not frontier:
            break
    return list(best_path), best_state
