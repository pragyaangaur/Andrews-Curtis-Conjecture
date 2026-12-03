"""Self-check of the S-move expansion against the official verifier core."""
import random
import sys
sys.path.insert(0, "/workspace/nucleus/work/projects/p-412f6dd3641848eaad4bbd59bf746fae/repo/upstream/competition/tools")
from verifier.core import apply_move as OFFICIAL_APPLY, free_reduce as OFFICIAL_FR, invert as OFFICIAL_INV

from sm_core import (enc, dec, invert, least_rot, rot_left, apply_move,
                     cyc_cancel, mul_cyc)
import sm_expand as E
from sm_core import smove


def to_tuple(w):
    m = (1, -1, 2, -2)
    return tuple(m[b] for b in w)


def from_tuple(t):
    return enc(list(t))


def rand_cyc_word(rng, n):
    while True:
        w = bytes(rng.randrange(4) for _ in range(n))
        r = OFFICIAL_FR(tuple(dec(w)))
        if len(r) == n:
            w = from_tuple(r)
            # make cyclically reduced
            from sm_core import cyc_red
            w = cyc_red(w)
            if w and w[0] == (w[-1] ^ 1):
                continue
            return w


def rand_state(rng):
    while True:
        c0 = rand_cyc_word(rng, rng.randrange(1, 9))
        c1 = rand_cyc_word(rng, rng.randrange(1, 9))
        return (c0, c1)


def check_expansion(rng, nsteps, real):
    abst = (least_rot(real[0]), least_rot(real[1]))
    params = []
    st = abst
    for _ in range(nsteps):
        c0, c1 = st
        p = (rng.randrange(2), rng.randrange(2), rng.randrange(max(1, len(c0))),
             rng.randrange(max(1, len(c1))))
        ns, skipped = smove(st, p)
        if skipped:
            continue
        params.append(p)
        st = ns
    path, Rend, abstates = E.expand(real, params, check=True)
    # independent replay with the official implementation
    off = (to_tuple(real[0]), to_tuple(real[1]))
    for mid in path:
        off = OFFICIAL_APPLY(off, mid)
    mine = (from_tuple(off[0]), from_tuple(off[1]))
    assert mine == Rend, (mine, Rend)
    return len(path), params


if __name__ == "__main__":
    rng = random.Random(12345)
    tot_moves = 0
    tot_s = 0
    cases = int(sys.argv[1]) if len(sys.argv) > 1 else 400
    for t in range(cases):
        real = rand_state(rng)
        n, params = check_expansion(rng, rng.randrange(1, 7), real)
        tot_moves += n
        tot_s += len(params)
    print("ok", cases, "cases;", tot_s, "S-moves;", tot_moves, "elementary moves;",
          "%.2f per S-move" % (tot_moves / max(1, tot_s)))
