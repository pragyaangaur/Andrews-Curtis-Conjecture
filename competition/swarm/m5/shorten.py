"""Path shortening for ac-r2-v1.  Own BFS, own move implementation (ac.py).

Passes:
  1. loop removal: cut the segment between two occurrences of the same state
     (exact, no search; endpoints unchanged).
  2. window repair: replace the moves between states[i] and states[i+w] by a
     strictly shorter sequence found by a bounded bidirectional BFS between
     those two endpoints (both balls computed here).
  3. commutation: two moves that act on disjoint relator indices and read
     nothing the other writes may be swapped.  Bubble such a move leftwards so
     that an inverse pair becomes adjacent, then drop it.
"""
import ac

MOVES = tuple(range(14))
NBR = {}


def nbrs(st):
    v = NBR.get(st)
    if v is None:
        v = [(ac.apply(st, m), m) for m in MOVES]
        NBR[st] = v
    return v


def ball_dist(st, depth):
    """depth-limited BFS ball: dict state -> (dist, move tuple from st)."""
    out = {st: (0, ())}
    layer = [st]
    for d in range(1, depth + 1):
        nl = []
        for s in layer:
            for t, m in nbrs(s):
                if t not in out:
                    out[t] = (d, out[s][1] + (m,))
                    nl.append(t)
        layer = nl
        if not layer:
            break
    return out


def states_of(start, path):
    s = start
    out = [s]
    for m in path:
        s = ac.apply(s, m)
        out.append(s)
    return out


def loop_remove(start, path):
    ss = states_of(start, path)
    st_states = [ss[0]]
    st_moves = []
    pos = {ss[0]: 0}
    for i, m in enumerate(path):
        s = ss[i + 1]
        st_moves.append(m)
        st_states.append(s)
        p = pos.get(s)
        if p is None:
            pos[s] = len(st_states) - 1
        else:
            while len(st_states) - 1 > p:
                del pos[st_states[-1]]
                st_states.pop()
                st_moves.pop()
    return st_states, st_moves


def invert_path(q):
    return tuple(ac.INV[m] for m in reversed(q))


def best_route(u, v, cap_a, cap_b):
    """Shortest route u -> v found by two bounded BFS balls (exact up to
    cap_a + cap_b).  Returns a move tuple or None."""
    F = ball_dist(u, cap_a)
    B = ball_dist(v, cap_b)
    best = None
    for x, (du, pu) in F.items():
        bd = B.get(x)
        if bd is not None and du + bd[0] < cap_a + cap_b:
            if best is None or du + bd[0] < best[0]:
                best = (du + bd[0], pu + invert_path(bd[1]))
    if best is None:
        return None
    return best[1]


def window_repair(start, path, w=4, max_passes=12):
    """Replace a w-move segment by a strictly shorter route when a bounded
    bidirectional BFS between its endpoints finds one.  Returns (states, moves)."""
    states, moves = loop_remove(start, path)
    a = w // 2
    b = w - a
    for _ in range(max_passes):
        changed = False
        i = 0
        while i + w <= len(moves):
            u = states[i]
            v = states[i + w]
            r = best_route(u, v, a, b)
            if r is not None and len(r) < w:
                moves = moves[:i] + list(r) + moves[i + w:]
                states = states_of(start, moves)
                changed = True
                i = max(0, i - w)
            else:
                i += 1
        if not changed:
            break
    states, moves = loop_remove(start, moves)
    return states, moves


def commute(start, states, moves):
    """Bubble a move past a predecessor it commutes with when that creates an
    adjacent inverse pair; drop such pairs.  Returns (states, moves)."""
    mv = list(moves)
    changed = True
    while changed:
        changed = False
        i = 0
        while i + 1 < len(mv):
            if mv[i + 1] == ac.INV[mv[i]]:
                del mv[i:i + 2]
                changed = True
                if i:
                    i -= 1
                continue
            i += 1
        for j in range(1, len(mv)):
            a, b = mv[j - 1], mv[j]
            if (ac.READ[a] & ac.TOUCHED[b]) or (ac.READ[b] & ac.TOUCHED[a]):
                continue
            cand = mv[:j - 1] + [b, a] + mv[j + 1:]
            k = j - 1
            if k > 0 and cand[k] == ac.INV[cand[k - 1]]:
                del cand[k - 1:k + 1]
                mv = cand
                changed = True
                break
            if k + 2 < len(cand) and cand[k + 2] == ac.INV[cand[k + 1]]:
                del cand[k:k + 2]
                mv = cand
                changed = True
                break
    return states_of(start, mv), mv
