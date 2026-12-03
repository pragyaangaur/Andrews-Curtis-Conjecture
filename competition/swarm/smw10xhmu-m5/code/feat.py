"""Cheap state and move features for the two-generator AC state."""
import numpy as np
import ac

NF = 22


def stats(w):
    """(length, cyclic length, exponent sum of x, exponent sum of y)."""
    ax = ay = 0
    for a in w:
        if a == 1:
            ax += 1
        elif a == -1:
            ax -= 1
        elif a == 2:
            ay += 1
        elif a == -2:
            ay -= 1
    c = ac.cyc_reduce(w)
    return (len(w), len(c), ax, ay)


def feats(st0, st1):
    n0, c0, ax0, ay0 = st0
    n1, c1, ax1, ay1 = st1
    tot = n0 + n1
    ab0 = abs(ax0) + abs(ay0)
    ab1 = abs(ax1) + abs(ay1)
    f = np.empty(NF)
    f[0] = n0
    f[1] = n1
    f[2] = tot
    f[3] = tot * tot / 100.0
    f[4] = c0
    f[5] = c1
    f[6] = c0 + c1
    f[7] = 1.0 if n0 == 0 else 0.0
    f[8] = 1.0 if n1 == 0 else 0.0
    f[9] = 1.0 if n0 == 1 else 0.0
    f[10] = 1.0 if n1 == 1 else 0.0
    f[11] = ab0
    f[12] = ab1
    f[13] = ab0 + ab1
    f[14] = max(abs(ax0), abs(ay0))
    f[15] = max(abs(ax1), abs(ay1))
    f[16] = min(n0, n1)
    f[17] = abs(ax0 + ax1) + abs(ay0 + ay1)
    f[18] = 1.0 if (n0 == 0 and n1 == 0) else 0.0
    f[19] = 1.0 if (n0 <= 1 and n1 <= 1) else 0.0
    f[20] = (ab0 * ab0 + ab1 * ab1) / 4.0
    f[21] = 1.0 if (n0 == 0 or n1 == 0) else 0.0
    return f


def state_feats(s):
    return feats(stats(s[0]), stats(s[1]))


TYPES = {"inv": 0, "mul": 1, "conj": 2}


def succ(s):
    """Return list over the 14 moves of (new_state, stats0, stats1, features)."""
    st0 = stats(s[0])
    st1 = stats(s[1])
    out = []
    for m, (which, kind, x) in enumerate(ac.MOVES):
        if which == 0:
            ns = ac.apply_move(s, m)
            nst0 = stats(ns[0])
            out.append((ns, nst0, st1, feats(nst0, st1), TYPES[kind]))
        else:
            ns = ac.apply_move(s, m)
            nst1 = stats(ns[1])
            out.append((ns, st0, nst1, feats(st0, nst1), TYPES[kind]))
    return out


def design(feats_list, types):
    """Rows: shared block (NF), then a per-move-type block (3*NF), then a
    one-hot over the three move types."""
    n = len(feats_list)
    X = np.zeros((n, 4 * NF + 3))
    for i in range(n):
        f = feats_list[i]
        X[i, :NF] = f
        t = types[i]
        X[i, NF + t * NF: NF + (t + 1) * NF] = f
        X[i, 4 * NF + t] = 1.0
    return X
