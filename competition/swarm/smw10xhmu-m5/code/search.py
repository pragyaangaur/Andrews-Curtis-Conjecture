"""Restart rollout search over the 14 AC moves.

Modes
  uniform : pick a uniformly random applicable move
  heur    : pick the move minimising 4*total + abelianised length (untrained score)
  policy  : sample a move from the learned structured softmax
  pgreedy : take the argmax of the learned structured softmax
  value   : pick the move whose successor the learned value model likes best
"""
import argparse
import json
import random
import sys
import time

sys.path.insert(0, ".")
import ac

NEG = -10 ** 9


def wstats(w):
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


def fvec(n0, c0, ax0, ay0, n1, c1, ax1, ay1):
    tot = n0 + n1
    ab0 = abs(ax0) + abs(ay0)
    ab1 = abs(ax1) + abs(ay1)
    return (n0, n1, tot, tot * tot / 100.0, c0, c1, c0 + c1,
            1.0 if n0 == 0 else 0.0, 1.0 if n1 == 0 else 0.0,
            1.0 if n0 == 1 else 0.0, 1.0 if n1 == 1 else 0.0,
            ab0, ab1, ab0 + ab1,
            float(max(abs(ax0), abs(ay0))), float(max(abs(ax1), abs(ay1))),
            float(min(n0, n1)),
            float(abs(ax0 + ax1) + abs(ay0 + ay1)),
            1.0 if (n0 == 0 and n1 == 0) else 0.0,
            1.0 if (n0 <= 1 and n1 <= 1) else 0.0,
            (ab0 * ab0 + ab1 * ab1) / 4.0,
            1.0 if (n0 == 0 or n1 == 0) else 0.0)


MOVES = ac.MOVES
TYPES = (0, 0, 1, 1, 1, 1, 2, 2, 2, 2, 2, 2, 2, 2)  # 0 inv, 1 mul, 2 conj


class Model(object):
    def __init__(self, path):
        d = json.load(open(path)) if path.endswith(".json") else None
        import numpy as np
        z = np.load(path)
        self.W = [list(r) for r in z["W"]]
        self.b = [float(x) for x in z["b"]]
        mu, sd = z["Wn"]
        self.mu = [float(x) for x in mu]
        self.sd = [float(x) for x in sd]

    def scores(self, fvs, types):
        out = []
        for f, t in zip(fvs, types):
            w = self.W[t]
            s = self.b[t]
            mu = self.mu
            sd = self.sd
            for i in range(len(f)):
                s += w[i] * (f[i] - mu[i]) / sd[i]
            out.append(s)
        return out


class ValueModel(object):
    def __init__(self, path):
        import numpy as np
        z = np.load(path)
        self.w = [float(x) for x in z["w"]]
        self.c = float(z["c"])
        self.mu = [float(x) for x in z["mu"]]
        self.sd = [float(x) for x in z["sd"]]

    def score(self, f):
        s = self.c
        w = self.w
        mu = self.mu
        sd = self.sd
        for i in range(len(f)):
            s += w[i] * (f[i] - mu[i]) / sd[i]
        return s


def candidates(s, cap):
    """List of (state, fvec, type, tot) for the moves that stay under cap."""
    r0, r1 = s
    st0 = wstats(r0)
    st1 = wstats(r1)
    out = []
    for m in range(14):
        which, kind, x = MOVES[m]
        if which == 0:
            ns = ac.apply_move(s, m)
            a = wstats(ns[0])
            f = fvec(a[0], a[1], a[2], a[3], st1[0], st1[1], st1[2], st1[3])
            tot = a[0] + st1[0]
            out.append((ns, f, TYPES[m], tot))
        else:
            ns = ac.apply_move(s, m)
            a = wstats(ns[1])
            f = fvec(st0[0], st0[1], st0[2], st0[3], a[0], a[1], a[2], a[3])
            tot = st0[0] + a[0]
            out.append((ns, f, TYPES[m], tot))
    return out


FLOOR = [10 ** 6, 10 ** 6]
LAM = [0.0]
TEMP = [1.0]
TOPK = [3]


def rollout(init, mode, model, value, depth, cap, rng, temp=1.0, topk=3, lam=0.0):
    s = (tuple(init[0]), tuple(init[1]))
    FLOOR[0] = min(FLOOR[0], len(s[0]) + len(s[1]))
    FLOOR[1] = min(FLOOR[1], max(len(s[0]), len(s[1])))
    path = []
    seen = set()
    for _ in range(depth):
        tail = ac.finish(s)
        if tail is not None:
            return path + tail
        cand = candidates(s, cap)
        ok = [i for i in range(14) if cand[i][3] <= cap]
        if not ok:
            return None
        if mode == "uniform":
            i = ok[rng.randrange(len(ok))]
        elif mode == "heur":
            i = min(ok, key=lambda i: 4.0 * cand[i][3] + cand[i][1][13])
        elif mode == "heurn":
            noise = 2.5
            i = min(ok, key=lambda i: 4.0 * cand[i][3] + cand[i][1][13]
                    + noise * rng.random() * 4.0)
        elif mode == "hybrid":
            sc = [model.scores([cand[i][1]], (cand[i][2],))[0] for i in ok]
            k = min(TOPK[0], len(ok))
            keep = sorted(range(len(ok)), key=lambda j: -sc[j])[:k]
            i = min((ok[j] for j in keep),
                    key=lambda i: 4.0 * cand[i][3] + cand[i][1][13] + 2.5 * rng.random() * 4.0)
        elif mode == "value":
            i = min(ok, key=lambda i: value.score(cand[i][1]))
        else:
            sc = [model.scores([cand[i][1]], (cand[i][2],))[0]
                  - lam * (4.0 * cand[i][3] + cand[i][1][13]) for i in ok]
            if mode == "pgreedy":
                i = ok[max(range(len(ok)), key=lambda j: sc[j])]
            else:
                m = max(sc)
                ex = [pow(2.718281828459045, (v - m) / temp) for v in sc]
                k = min(topk, len(ok))
                order = sorted(range(len(ok)), key=lambda j: -ex[j])[:k]
                tot = sum(ex[j] for j in order)
                r = rng.random() * tot
                acc = 0.0
                pick = order[0]
                for j in order:
                    acc += ex[j]
                    if r <= acc:
                        pick = j
                        break
                i = ok[pick]
        s = cand[i][0]
        t = len(s[0]) + len(s[1])
        if t < FLOOR[0]:
            FLOOR[0] = t
        m1 = max(len(s[0]), len(s[1]))
        if m1 < FLOOR[1]:
            FLOOR[1] = m1
        path.append(i)
        if len(path) % 50 == 0:
            k = (ac.cyc_reduce(s[0]), ac.cyc_reduce(s[1]))
            if k in seen:
                return None
            seen.add(k)
    tail = ac.finish(s)
    if tail is not None:
        return path + tail
    return None


def run_one(init, mode, model, value, depth, cap, reps, seed, tmax=0.0):
    best = None
    FLOOR[0] = 10 ** 6
    FLOOR[1] = 10 ** 6
    t0 = time.time()
    for r in range(reps):
        if tmax and time.time() - t0 > tmax:
            break
        rng = random.Random(seed * 1000003 + r)
        p = rollout(init, mode, model, value, depth, cap, rng, TEMP[0], 3, LAM[0])
        if p is not None:
            if best is None or len(p) < len(best):
                best = p
            if len(best) <= depth:
                break
    return best, time.time() - t0, FLOOR[0], FLOOR[1]


def load_states():
    pool = {}
    root = "../../.."
    for line in open(root + "/data/scored.in"):
        a = line.split("\t")
        if len(a) >= 3:
            pool[a[0]] = ([int(x) for x in a[1].split(",") if x],
                          [int(x) for x in a[2].split(",") if x])
    d = json.load(open(root + "/upstream/competition/examples/training_424.json"))
    for inst in d["instances"]:
        pool[inst["training_id"]] = inst["initial_relators"]
    return pool


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--mode", default="heur")
    ap.add_argument("--ids", required=True)
    ap.add_argument("--reps", type=int, default=20)
    ap.add_argument("--depth", type=int, default=400)
    ap.add_argument("--cap", type=int, default=200)
    ap.add_argument("--seed", type=int, default=1)
    ap.add_argument("--policy", default="policy424.npz")
    ap.add_argument("--value", default="value424.npz")
    ap.add_argument("--out", required=True)
    ap.add_argument("--n", type=int, default=0)
    ap.add_argument("--temp", type=float, default=1.0)
    ap.add_argument("--tmax", type=float, default=0.0)
    ap.add_argument("--lam", type=float, default=0.0)
    ap.add_argument("--label", default="")
    ap.add_argument("--topk", type=int, default=3)
    a = ap.parse_args()

    pool = load_states()
    ids = [l.strip() for l in open(a.ids) if l.strip()]
    if a.n:
        ids = ids[:a.n]
    LAM[0] = a.lam
    TEMP[0] = a.temp
    TOPK[0] = a.topk
    if a.mode in ("heur", "pgreedy", "value"):
        a.reps = 1
    model = Model(a.policy) if a.mode in ("policy", "pgreedy", "hybrid") else None
    value = ValueModel(a.value) if a.mode == "value" else None
    pout = open(a.out.replace(".tsv", "-paths.txt"), "w")
    aux = a.out.replace(".tsv", "-floor.tsv")
    fa = open(aux, "w")
    fa.write("method\tid\tfloor_total\tfloor_single\tsolved\n")
    with open(a.out, "w") as f:
        f.write("method\tid\tsolved\tseconds\tpath_length\n")
        for k, cid in enumerate(ids):
            p, secs, fl, fs = run_one(pool[cid], a.mode, model, value, a.depth, a.cap, a.reps, a.seed + k, a.tmax)
            lab = a.label or a.mode
            fa.write("%s\t%s\t%d\t%d\t%d\n" % (lab, cid, fl, fs, 1 if p else 0))
            fa.flush()
            if p:
                pout.write("%s\t%s\n" % (cid, json.dumps(p)))
                pout.flush()
            f.write("%s\t%s\t%d\t%.3f\t%d\n" % (lab, cid, 1 if p else 0, secs, len(p) if p else 0))
            f.flush()
            if (k + 1) % 25 == 0:
                print("%d/%d done" % (k + 1, len(ids)), file=sys.stderr)


main()
