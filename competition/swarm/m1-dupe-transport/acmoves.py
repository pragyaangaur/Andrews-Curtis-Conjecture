"""My own implementation of ac-r2-v1, written from
upstream/competition/tools/verifier/README.md only.
No code from acc/ is read, called or imported anywhere in this file.
Words are tuples of ints in {1,-1,2,-2}. A state is a pair of words (r0, r1).
"""

TARGET = ((1,), (2,))


def freduce(w):
    """Single left fold: push letters, popping when the next letter is the
    inverse of the stack top."""
    out = []
    for a in w:
        if out and out[-1] == -a:
            out.pop()
        else:
            out.append(a)
    return tuple(out)


def inv(w):
    return tuple(-a for a in reversed(w))


def conj(w, a):
    """a * w * a^-1, then free reduction (the spec reduces after every move)."""
    return freduce((a,) + w + (-a,))


def apply_move(s, m):
    r0, r1 = s
    if m == 0:
        return (inv(r0), r1)
    if m == 1:
        return (r0, inv(r1))
    if m == 2:
        return (freduce(r0 + r1), r1)
    if m == 3:
        return (freduce(r0 + inv(r1)), r1)
    if m == 4:
        return (r0, freduce(r1 + r0))
    if m == 5:
        return (r0, freduce(r1 + inv(r0)))
    if m == 6:
        return (conj(r0, 1), r1)
    if m == 7:
        return (conj(r0, -1), r1)
    if m == 8:
        return (conj(r0, 2), r1)
    if m == 9:
        return (conj(r0, -2), r1)
    if m == 10:
        return (r0, conj(r1, 1))
    if m == 11:
        return (r0, conj(r1, -1))
    if m == 12:
        return (r0, conj(r1, 2))
    if m == 13:
        return (r0, conj(r1, -2))
    raise ValueError("bad move id %r" % (m,))


def replay(start, moves):
    s = (tuple(start[0]), tuple(start[1]))
    for m in moves:
        s = apply_move(s, m)
    return s


MAX_LEN = 10000
MAX_WORK = 5000000


def check(start, moves):
    """Replay with the verifier's limits, bailing out as soon as one is broken.

    Returns (ok, final_state, work, max_total_relator_length); ok is False if a
    limit was exceeded, since such a path is rejected by the official verifier.
    """
    s = (tuple(start[0]), tuple(start[1]))
    work = sum(len(r) for r in s)
    mx = work
    for m in moves:
        s = apply_move(s, m)
        tot = sum(len(r) for r in s)
        work += tot
        if tot > mx:
            mx = tot
        if tot > MAX_LEN or work > MAX_WORK:
            return False, s, work, mx
    return s == TARGET, s, work, mx


def load(path):
    pres = {}
    for line in open(path):
        line = line.rstrip("\n")
        if not line:
            continue
        p = line.split("\t")
        pres[p[0]] = (tuple(int(x) for x in p[1].split(",")),
                      tuple(int(x) for x in p[2].split(",")))
    return pres
