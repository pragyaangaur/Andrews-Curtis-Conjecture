"""greedy_cap: direction B's method (a) for the shared harness.

Greedy reduction of total relator length under a cap on the single longest
relator. One trajectory at a time, no frontier and no beam.

* descent: steepest decrease of total relator length over the 14 moves of
  ac-r2-v1, with a random tie-break among equally short successors, and every
  successor whose longest relator exceeds the cap is discarded;
* stall: when no move decreases the total, the trajectory is perturbed by a
  uniform random walk of KICK moves that also respects the cap and may not
  raise the total by more than SLACK;
* cap growth: each stalled descent raises the cap by GROW;
* restart: after PATIENCE stalled descents without an improvement the
  trajectory jumps back to the best state seen and keeps going.

A reachable state of total relator length 2 is a signed permutation of
(x, y), so it is finished with the published canonicalization suffix.
"""

GENS = (1, -1, 2, -2)
MOVES = tuple(range(14))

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

CAP0 = 6
GROW = 1
KICK = 20
SLACK = 2
PATIENCE = 4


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


def total(state):
    return len(state[0]) + len(state[1])


def maxrel(state):
    a, b = len(state[0]), len(state[1])
    return a if a > b else b


def descend(state, path, cap, rng):
    while True:
        tot = total(state)
        best_t = None
        best = []
        for m in MOVES:
            ns = apply(state, m)
            if maxrel(ns) > cap:
                continue
            t = total(ns)
            if best_t is None or t < best_t:
                best_t = t
                best = [(m, ns)]
            elif t == best_t:
                best.append((m, ns))
        if best_t is None or best_t >= tot:
            return state, path, False
        m, ns = best[0] if len(best) == 1 else best[rng.randrange(len(best))]
        path.append(m)
        state = ns
        if total(state) == 2:
            return state, path, True


def kick_walk(state, path, cap, rng, steps, slack):
    bound = total(state) + slack
    last = None
    for _ in range(steps):
        n = 0
        pick = None
        for m in MOVES:
            if m == last:
                continue
            ns = apply(state, m)
            if maxrel(ns) <= cap and total(ns) <= bound:
                n += 1
                if rng.randrange(n) == 0:
                    pick = (m, ns)
        if pick is None:
            return state, path, False
        last = pick[0]
        path.append(last)
        state = pick[1]
        if total(state) == 2:
            return state, path, True
    return state, path, False


def finish(state, path):
    suf = SUFFIX.get(state)
    if suf is None:
        return None
    return path + list(suf)


def solve(ctx):
    rng = ctx.rng
    start = (tuple(ctx.r0), tuple(ctx.r1))
    state, path = start, []
    best_state, best_path, best_tot = start, [], total(start)
    cap = max(CAP0, maxrel(start))
    stalls = 0
    since = 0
    while not ctx.out_of_time():
        state, path, hit = descend(state, path, cap, rng)
        if hit:
            out = finish(state, path)
            if out is not None:
                return out
        t = total(state)
        if t < best_tot:
            best_tot, best_state, best_path = t, state, list(path)
            since = 0
        else:
            since += 1
            stalls += 1
            cap += GROW
        if since >= PATIENCE:
            state, path = best_state, list(best_path)
            since = 0
            continue
        state, path, hit = kick_walk(state, path, cap, rng, KICK, SLACK)
        if hit:
            out = finish(state, path)
            if out is not None:
                return out
    return None


METHOD = {
    "name": "greedy_cap",
    "kind": "search",
    "description": ("greedy descent on total relator length under a growing "
                    "cap on the longest relator, random restarts from the best "
                    "state, kick walk of %d moves on every stall" % KICK),
    "solve": solve,
}
