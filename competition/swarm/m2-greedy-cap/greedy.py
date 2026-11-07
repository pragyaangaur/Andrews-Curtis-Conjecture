"""Greedy relator-length descent with random restarts and a growing cap.

Method (a) of the plan.  A single trajectory at a time: steepest descent on
total relator length over the 14 moves of ac-r2-v1, subject to a cap on the
length of a single relator.  At a stall the trajectory is perturbed by a
short random walk (the "kick") and descent resumes; every `grow_every`
stalls that fail to improve the best total seen, the cap grows by `grow`.
"""

import random
import time

from ac import TARGET, apply_move, total, maxrel, abelian_len

MOVES = tuple(range(14))

#: suffix from each signed permutation of (x, y) to ((1,), (2,)),
#: transcribed from the verifier README canonicalization table and
#: re-checked by replay in selftest.py
SUFFIX = {
    ((1,), (2,)): (),
    ((1,), (-2,)): (1,),
    ((-1,), (2,)): (0,),
    ((-1,), (-2,)): (0, 1),
    ((-2,), (1,)): (2, 5, 2, 8),
    ((2,), (-1,)): (3, 4, 3, 10),
    ((-2,), (-1,)): (2, 0, 4, 3),
    ((2,), (1,)): (0, 2, 5, 2, 8),
}


def replay(state, path):
    for m in path:
        state = apply_move(state, m)
    return state


class Params(object):
    def __init__(self, cap0=6, grow=1, grow_every=1, kick=6, slack=2,
                 patience=4, restart="best", tie="random", wtot=4, wab=1):
        self.tie = tie
        self.wtot = wtot
        self.wab = wab
        self.cap0 = cap0
        self.grow = grow
        self.grow_every = grow_every
        self.kick = kick
        self.slack = slack
        self.patience = patience
        self.restart = restart

    def __repr__(self):
        return ("cap0=%d grow=%d grow_every=%d kick=%d slack=%d patience=%d "
                "restart=%s" % (self.cap0, self.grow, self.grow_every,
                                self.kick, self.slack, self.patience,
                                self.restart))


def _key(state, tie, wtot=4, wab=1):
    if tie == "abelian":
        return (total(state), abelian_len(state))
    if tie == "blend":
        return (wtot * total(state) + wab * abelian_len(state),)
    return (total(state),)


def descend(state, path, cap, rng, tie="random", wtot=4, wab=1):
    """Steepest descent on total relator length; the tie-break is random or
    the abelianised length."""
    while True:
        cur = _key(state, tie, wtot, wab)
        best_k = None
        best = []
        for m in MOVES:
            ns = apply_move(state, m)
            if maxrel(ns) > cap:
                continue
            k = _key(ns, tie, wtot, wab)
            if best_k is None or k < best_k:
                best_k = k
                best = [(m, ns)]
            elif k == best_k:
                best.append((m, ns))
        if best_k is None or best_k >= cur:
            return state, path, False
        if tie in ("abelian", "blend"):
            m, ns = best[0]
        else:
            m, ns = best[0] if len(best) == 1 else best[rng.randrange(len(best))]
        path.append(m)
        state = ns
        if total(state) == 2:
            return state, path, True


def kick_walk(state, path, cap, rng, steps, slack, last=None):
    """Random walk keeping max relator <= cap and total <= start + slack."""
    bound = total(state) + slack
    for _ in range(steps):
        n = 0
        pick = None
        for m in MOVES:
            if m == last:
                continue
            ns = apply_move(state, m)
            if maxrel(ns) <= cap and total(ns) <= bound:
                n += 1
                if rng.randrange(n) == 0:
                    pick = (m, ns)
        if pick is None:
            break
        last = pick[0]
        path.append(last)
        state = pick[1]
        if total(state) == 2:
            return state, path, True
    return state, path, False


def _complete(start, state, path):
    """Append the canonicalization suffix and check the whole path."""
    suf = SUFFIX.get(state)
    if suf is None:
        return None
    full = path + list(suf)
    if replay(start, full) != TARGET:
        return None
    return full


def solve(state0, budget, params=None, seed=0, deadline=None):
    """Greedy + restarts + growing cap for `budget` seconds.

    Returns (path or None, best_total, stats).  The path is the exact
    ac-r2-v1 move list to ((1,), (2,)), replayed before return.
    """
    p = params or Params()
    rng = random.Random(seed)
    t_end = deadline if deadline is not None else time.time() + budget
    start = state0
    best_state, best_path, best_tot = state0, [], total(state0)
    cap = max(p.cap0, maxrel(state0))
    state, path = state0, []
    stalls = 0
    since = 0
    attempts = 0
    kicks = 0
    while time.time() <= t_end:
        attempts += 1
        state, path, hit = descend(state, path, cap, rng, p.tie, p.wtot, p.wab)
        if hit:
            full = _complete(start, state, path)
            if full is not None:
                return full, 2, dict(attempts=attempts, kicks=kicks, cap=cap)
        t = total(state)
        if t < best_tot:
            best_tot, best_state, best_path = t, state, list(path)
            since = 0
        else:
            since += 1
            stalls += 1
            if stalls % p.grow_every == 0:
                cap += p.grow
        if since >= p.patience:
            if p.restart == "best":
                state, path = best_state, list(best_path)
            else:
                state, path = start, []
            since = 0
            cap = max(p.cap0 + stalls * p.grow // p.grow_every, maxrel(state))
            continue
        base_state, base_path = state, path
        state, path, hit = kick_walk(state, path, cap, rng,
                                     p.kick + stalls % 8, p.slack)
        kicks += 1
        if hit:
            full = _complete(start, state, path)
            if full is not None:
                return full, 2, dict(attempts=attempts, kicks=kicks, cap=cap)
        if state is base_state:
            state, path = base_state, base_path
    return None, best_tot, dict(attempts=attempts, kicks=kicks, cap=cap)
