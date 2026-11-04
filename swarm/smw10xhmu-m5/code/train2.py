"""Fit the structured move policy and the state value model, with a split by
training instance so that the held-out score is honest."""
import numpy as np

np.random.seed(0)
d = np.load("trans.npz")
F, T, Y, R, G, S, I = (d["F"], d["T"].astype(np.int64), d["Y"].astype(np.int64),
                       d["R"], d["G"], d["S"], d["I"])
N, NC, NF = F.shape
TRAIN_IDS = ["ms-train-%04d" % k for k in range(1, 425)]
holdout_inst = set(k for k in range(424) if k % 5 == 0)

is_train = G == 0
inst_train = is_train & np.array([i not in holdout_inst for i in I])
inst_hold = is_train & ~np.array([i not in holdout_inst for i in I])
is_best = G == 1
print("rows: train424-in-split", inst_train.sum(), "heldout", inst_hold.sum(),
      "best.tsv", is_best.sum())


def fit_policy(mask, epochs=500, lr=0.05, l2=1e-3, seed=0):
    rng = np.random.default_rng(seed)
    Fs, Ts, Ys = F[mask], T[mask], Y[mask]
    mu = Fs.reshape(-1, NF).mean(0)
    sd = Fs.reshape(-1, NF).std(0) + 1e-6
    X = ((Fs - mu) / sd).astype(np.float64)
    W = np.zeros((3, NF))
    b = np.zeros(3)
    n = len(Ys)
    mW = np.zeros_like(W); vW = np.zeros_like(W)
    mb = np.zeros_like(b); vb = np.zeros_like(b)
    b1, b2, eps = 0.9, 0.999, 1e-8
    for e in range(1, epochs + 1):
        sc = np.einsum("nkf,nkf->nk", X, W[Ts]) + b[Ts]
        sc = sc - sc.max(1, keepdims=True)
        p = np.exp(sc)
        p /= p.sum(1, keepdims=True)
        oh = np.zeros_like(p)
        oh[np.arange(n), Ys] = 1.0
        dl = (p - oh) / n
        gW = np.stack([np.einsum("nk,nkf->f", dl * (Ts == t), X) for t in range(3)])
        gb = np.stack([(dl * (Ts == t)).sum() for t in range(3)])
        gW += l2 * W
        for (m_, v_, g_) in ((mW, vW, gW), (mb, vb, gb)):
            m_ *= b1; m_ += (1 - b1) * g_
            v_ *= b2; v_ += (1 - b2) * g_ * g_
        cW = mW / (1 - b1 ** e); vWc = vW / (1 - b2 ** e)
        cb = mb / (1 - b1 ** e); vbc = vb / (1 - b2 ** e)
        W -= lr * cW / (np.sqrt(vWc) + eps)
        b -= lr * cb / (np.sqrt(vbc) + eps)
    return W, b, mu, sd


def policy_stats(Fs, Ts, Ys, W, b, mu, sd):
    X = (Fs - mu) / sd
    sc = np.einsum("nkf,nkf->nk", X, W[Ts]) + b[Ts]
    sc = sc - sc.max(1, keepdims=True)
    p = np.exp(sc); p /= p.sum(1, keepdims=True)
    n = len(Ys)
    top3 = np.argsort(-sc, 1)[:, :3]
    in3 = (top3 == Ys[:, None]).any(1)
    return (float((sc.argmax(1) == Ys).mean()), float(in3.mean()),
            float(-np.log(p[np.arange(n), Ys] + 1e-12).mean()))


def fit_value(mask, lam=1.0):
    X = S[mask]; y = np.log1p(R[mask])
    mu = X.mean(0); sd = X.std(0) + 1e-6
    Xs = (X - mu) / sd
    w = np.linalg.solve(Xs.T @ Xs + lam * np.eye(NF), Xs.T @ (y - y.mean()))
    return w, y.mean(), mu, sd, Xs, y


if __name__ == "__main__":
    # model used for the benchmark: trained on the in-split instances only, so
    # that the 85 held-out instances give an honest number.
    W, b, mu, sd = fit_policy(inst_train)
    print("held-out instances, top1/top3/nll:",
          policy_stats(F[inst_hold], T[inst_hold], Y[inst_hold], W, b, mu, sd))
    np.savez("policy_split.npz", W=W, b=b, Wn=np.stack([mu, sd]))

    # model trained on all 424 instances, for the full train424 benchmark
    W2, b2, mu2, sd2 = fit_policy(is_train, epochs=500, seed=1)
    print("all-424 in-sample, top1/top3/nll:",
          policy_stats(F[is_train], T[is_train], Y[is_train], W2, b2, mu2, sd2))
    np.savez("policy424.npz", W=W2, b=b2, Wn=np.stack([mu2, sd2]))

    # model trained on all data, for the pool benchmark
    W3, b3, mu3, sd3 = fit_policy(np.ones(N, bool), epochs=250, seed=2)
    print("all data, in-sample, top1/top3/nll:",
          policy_stats(F, T, Y, W3, b3, mu3, sd3))
    np.savez("policy_all.npz", W=W3, b=b3, Wn=np.stack([mu3, sd3]))

    w, c, vmu, vsd, Xs, y = fit_value(is_train)
    pred = Xs @ w + c
    print("value on training_424 in-sample R2", float(1 - (y - pred).var() / y.var()))
    w2, c2, vmu2, vsd2, Xs2, y2 = fit_value(inst_train)
    pr2 = Xs2 @ w2 + c2
    Xh = (S[inst_hold] - vmu2) / vsd2
    yh = np.log1p(R[inst_hold])
    prh = Xh @ w2 + c2
    print("value held-out R2", float(1 - (yh - prh).var() / yh.var()),
          "in-sample", float(1 - (y2 - pr2).var() / y2.var()))
    np.savez("value424.npz", w=w2, c=c2, mu=vmu2, sd=vsd2)
    np.savez("value_split.npz", w=w2, c=c2, mu=vmu2, sd=vsd2)
