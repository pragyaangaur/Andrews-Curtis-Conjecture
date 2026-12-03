"""Turn transport sweep hits into submission lines, with an exact replay check.

For a hit (id U, outer class w with images (px,py), stored state s = (a, b) on
a verified path with suffix q at offset k) the constructed move list is

    p0        single-letter conjugations taking U[0] to w^-1(a)
    p1        single-letter conjugations taking U[1] to w^-1(b)
    tr(q)     q with each letter replaced by w^-1, a path from w^-1(s) to
              w^-1(x, y) = (sx, sy)
    w         the move sequence of w itself applied from the basis (sx, sy),
              which lands on (x, y) because w^-1 o w is the identity

Every part is checked by replaying the whole list against the target.
"""
import sys, time, statistics
sys.path.insert(0, '.')
import core

R = sys.argv[1]
HITS = sys.argv[2]
BALL = sys.argv[3]
OUT = sys.argv[4]
MAXTRY = int(sys.argv[5]) if len(sys.argv) > 5 else 60

sc = core.load_pres(R + '/data/scored.in')
rows = core.load_best(R + '/runs/best.tsv')

GIMG = {0: ((1,2),(2,)), 1: ((1,-2),(2,)), 2: ((1,),(2,1)), 3: ((1,),(2,-1)),
        4: ((-1,),(2,)), 5: ((1,),(-2,))}
GNAME = {0:'A', 1:'Ai', 2:'B', 3:'Bi', 4:'I', 5:'J'}
INVNAME = {'A':'Ai', 'Ai':'A', 'B':'Bi', 'Bi':'B', 'I':'I', 'J':'J'}
GENBYNAME = {v: k for k, v in GNAME.items()}
GMOVES = {0:(2,), 1:(3,), 2:(4,), 3:(5,), 4:(0,), 5:(1,)}
LETCONJ = {1: 6, -1: 7, 2: 8, -2: 9}
LETCONJ2 = {1: 10, -1: 11, 2: 12, -2: 13}
ML = {6: 1, 7: -1, 8: 2, 9: -2, 10: 1, 11: -1, 12: 2, 13: -2}

ball = []
for line in open(BALL):
    f = line.rstrip('\n').split('\t')
    ball.append((int(f[0]), f[1],
                 tuple(int(v) for v in f[2].split(',') if v),
                 tuple(int(v) for v in f[3].split(',') if v)))


def sub(w, px, py):
    out = []
    for a in w:
        img = px if abs(a) == 1 else py
        if a > 0:
            out.extend(img)
        else:
            out.extend(-x for x in reversed(img))
    return core.freduce(tuple(out))


def sinv(word):
    """images of the inverse of the outer class given by its generator word"""
    s = ((1,), (2,))
    for c in reversed(word):
        gi = GIMG[GENBYNAME[INVNAME[GNAME[int(c)]]]]
        s = (sub(s[0], gi[0], gi[1]), sub(s[1], gi[0], gi[1]))
    return s


def word_moves(word):
    """move list realising the outer class w on a basis: rightmost letter first,
    because applying generator g to a state psi gives psi o g"""
    return [m for c in reversed(word) for m in GMOVES[int(c)]]


def transport(moves, sx, sy):
    out = []
    for m in moves:
        if m < 6:
            out.append(m); continue
        slot = 0 if m < 10 else 1
        letter = ML[m]
        img = sx if abs(letter) == 1 else sy
        if letter < 0:
            img = core.inv(img)
        tab = LETCONJ if slot == 0 else LETCONJ2
        for c in reversed(img):
            out.append(tab[c])
    return out


def strip_core(w):
    front = []; a = 0; b = len(w) - 1
    while b > a and w[a] == -w[b]:
        front.append(w[a]); a += 1; b -= 1
    return tuple(front), tuple(w[a:b+1])


def conj_path(w, target, slot):
    """single-letter conjugations taking w to target.

    w = f1 c1 f1^-1 and target = f2 c2 f2^-1 with c1, c2 cyclically reduced.
    c2 must be a rotation of c1, say c2 = r^-1 c1 r with r = c1[:rot].  Then
    conjugating by g = f2 r^-1 f1^-1 sends w to target.  Conjugating a word by
    a word g applies the letters of g from the last to the first, because
    conjugating by a then by b is conjugation by b a.
    """
    tab = LETCONJ if slot == 0 else LETCONJ2
    if w == target:
        return []
    f1, c1 = strip_core(w); f2, c2 = strip_core(target)
    if len(c1) != len(c2):
        return None
    if not c1:
        g = f2 + core.inv(f1)
        return [tab[x] for x in reversed(g)]
    n = len(c1); rot = None
    for k in range(n):
        if c2 == c1[k:] + c1[:k]:
            rot = k; break
    if rot is None:
        return None
    r = c1[:rot]
    g = f2 + core.inv(r) + core.inv(f1)
    return [tab[x] for x in reversed(g)]


hits = {}
badlines = 0
for line in open(HITS):
    f = line.rstrip('\n').split('\t')
    try:
        if len(f) < 8:
            raise ValueError
        pre = tuple(int(v) for v in f[8].split(',') if v) if len(f) > 8 else ()
        rec = (len(pre), int(f[2]), int(f[1]), int(f[3]), int(f[4]), int(f[5]),
               tuple(int(v) for v in f[6].split(',') if v),
               tuple(int(v) for v in f[7].split(',') if v), pre)
    except ValueError:
        badlines += 1
        continue
    hits.setdefault(f[0], []).append(rec)
print('malformed hit lines skipped:', badlines)
print('ids with a hit', len(hits), 'path rows', len(rows))

t0 = time.time(); made = {}; st = {'sigma': 0, 'conj': 0, 'long': 0}
for cid, hs in hits.items():
    U = sc[cid]
    hs.sort()
    for _plen, cost, b, suf, pi, k, r0, r1, pre in hs[:MAXTRY]:
        U2 = U
        for m in pre:
            U2 = core.apply_move(U2, m)
        _c, word, px, py = ball[b]
        sx, sy = sinv(word)
        if sub(px, sx, sy) != (1,) or sub(py, sx, sy) != (2,):
            st['sigma'] += 1; continue
        S = (sub(r0, sx, sy), sub(r1, sx, sy))
        p0 = conj_path(U2[0], S[0], 0)
        p1 = conj_path(U2[1], S[1], 1)
        if p0 is None or p1 is None:
            st['conj'] += 1; continue
        tr = transport(rows[pi][1][k:], sx, sy)
        F = word_moves(word)
        chk = (sx, sy)
        for m in F:
            chk = core.apply_move(chk, m)
        if chk != ((1,), (2,)):
            st['sigma'] += 1; continue
        full = list(pre) + p0 + p1 + tr + F
        if len(full) > 99000:
            st['long'] += 1; continue
        cur = made.get(cid)
        if cur is None or len(full) < len(cur):
            made[cid] = full

print('constructed', len(made), st, '%.1fs' % (time.time() - t0))
ok = []; bad = []
for cid, full in sorted(made.items()):
    g, fin, work, mx = core.check(sc[cid], full)
    if g and work <= 5000000 and mx <= 10000:
        ok.append((cid, full, work, mx))
    else:
        bad.append((cid, g, work, mx, len(full)))
print('replay ok', len(ok), 'bad', len(bad))
if bad:
    print('first bad', bad[:3])
with open(OUT, 'w') as f:
    for cid, full, work, mx in ok:
        f.write('%s: [%s]\n' % (cid, ', '.join(map(str, full))))
if ok:
    print('median len', statistics.median(len(p) for _, p, _, _ in ok),
          'max', max(len(p) for _, p, _, _ in ok))
    print('max work', max(w for _, _, w, _ in ok), 'max total relator len', max(m for _, _, _, m in ok))
