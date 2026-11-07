"""Extract (state, chosen move) transitions from known good paths."""
import json
import sys

import numpy as np

sys.path.insert(0, ".")
import ac
import feat

ROOT = "../../.."


def path_states(init, moves):
    s = (tuple(init[0]), tuple(init[1]))
    yield s
    for m in moves:
        s = ac.apply_move(s, m)
        yield s


def collect(init, moves, every_early, every_late, keep_early, F, T, Y, R, S):
    sts = list(path_states(init, moves))
    L = len(moves)
    for i in range(L):
        if i < keep_early:
            if i % every_early:
                continue
        elif i % every_late:
            continue
        s = sts[i]
        S.append(feat.state_feats(s).astype(np.float32))
        cand = feat.succ(s)
        for j, (ns, a, b, f, t) in enumerate(cand):
            F.append(f.astype(np.float32))
            T.append(t)
        Y.append(moves[i])
        R.append(L - i)


def main():
    F, T, Y, R, G, I, S = [], [], [], [], [], [], []
    d = json.load(open(ROOT + "/upstream/competition/examples/training_424.json"))
    insts = d["instances"]
    for k, inst in enumerate(insts):
        init = inst["initial_relators"]
        n0 = len(Y)
        collect(init, inst["moves"], 1, 4, 10 ** 9, F, T, Y, R, S)
        G.extend([0] * (len(Y) - n0))
        I.extend([k] * (len(Y) - n0))
    print("training_424 transitions", len(Y))

    pool = {}
    for line in open(ROOT + "/data/scored.in"):
        a = line.split("\t")
        if len(a) >= 3:
            pool[a[0]] = ([int(x) for x in a[1].split(",") if x],
                          [int(x) for x in a[2].split(",") if x])
    n0 = len(Y)
    bn = 0
    with open(ROOT + "/runs/best.tsv") as f:
        next(f)
        for line in f:
            cols = line.rstrip("\n").split("\t")
            if len(cols) < 5:
                continue
            cid = cols[0]
            if cid not in pool:
                continue
            moves = json.loads(cols[4])
            collect(pool[cid], moves, 1, 25, 30, F, T, Y, R, S)
            G.extend([1] * (len(Y) - n0))
            bn += 1
            I.extend([-bn] * (len(Y) - n0))
            n0 = len(Y)
    print("total transitions", len(Y))

    S = np.asarray(S, dtype=np.float32).reshape(-1, feat.NF)
    F = np.asarray(F, dtype=np.float32).reshape(-1, 14, feat.NF)
    T = np.asarray(T, dtype=np.int8).reshape(-1, 14)
    Y = np.asarray(Y, dtype=np.int8)
    R = np.asarray(R, dtype=np.float32)
    G = np.asarray(G, dtype=np.int8)
    print("F", F.shape, "chosen-move histogram", np.bincount(Y, minlength=14).tolist())
    I = np.asarray(I, dtype=np.int32)
    np.savez_compressed("trans.npz", F=F, T=T, Y=Y, R=R, G=G, S=S, I=I)
    print("saved trans.npz")


main()
