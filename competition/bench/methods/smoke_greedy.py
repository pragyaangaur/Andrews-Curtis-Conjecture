"""smoke_greedy: a deliberately weak method, only to exercise the harness.

It takes strictly length-decreasing moves greedily with randomized tie-breaks
and random restarts, and never lets the total relator length grow. It exists so
that `bench/run.py` produces real solved rows on both id lists without depending
on any competitive method. Do not read anything into its numbers.

Direction B owns greedy reduction with restarts and a growing cap. This file
does neither of those things: no cap, no growth, no learned score, no beam.
"""

import random

GENS = (1, -1, 2, -2)
MOVES = tuple(range(14))


def free_reduce(word):
    out = []
    for a in word:
        if out and out[-1] == -a:
            out.pop()
        else:
            out.append(a)
    return tuple(out)


def invert(word):
    return tuple(-a for a in reversed(word))


def apply(state, m):
    r0, r1 = state
    if m == 0:
        return (invert(r0), r1)
    if m == 1:
        return (r0, invert(r1))
    if m == 2:
        return (free_reduce(r0 + r1), r1)
    if m == 3:
        return (free_reduce(r0 + invert(r1)), r1)
    if m == 4:
        return (r0, free_reduce(r1 + r0))
    if m == 5:
        return (r0, free_reduce(r1 + invert(r0)))
    if 6 <= m <= 9:
        g = GENS[m - 6]
        return (free_reduce((g,) + r0 + (-g,)), r1)
    if 10 <= m <= 13:
        g = GENS[m - 10]
        return (r0, free_reduce((g,) + r1 + (-g,)))
    raise ValueError(m)


#: published canonicalization table: final state -> suffix reaching (x, y)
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


def solve(ctx):
    start = (ctx.r0, ctx.r1)
    attempts = 0
    while not ctx.out_of_time():
        attempts += 1
        state = start
        path = []
        while True:
            if state in SUFFIX:
                return path + list(SUFFIX[state])
            tot = len(state[0]) + len(state[1])
            best_tot = None
            best = []
            for m in MOVES:
                ns = apply(state, m)
                t = len(ns[0]) + len(ns[1])
                if t < tot:
                    if best_tot is None or t < best_tot:
                        best_tot, best = t, [(m, ns)]
                    elif t == best_tot:
                        best.append((m, ns))
            if not best:
                break
            m, state = best[ctx.rng.randrange(len(best))]
            path.append(m)
            if len(path) > 600:
                break
    return None


METHOD = {
    "name": "smoke_greedy",
    "kind": "smoke",
    "description": "strictly length-decreasing greedy with random restarts; "
                   "plumbing test only, not a competitive method",
    "solve": solve,
}
