"""Direction d8 final pass.

Every scored presentation Q has 32 transform images tau(Q) (signed generator
permutation x relator inversion).  If tau(Q) is a state that a known solved path
visits, or one ac-r2-v1 move from such a state, then Q has a complete solution
with no move-graph search:

    Q --(tau^-1 of [inverse move] ++ path[k:])--> (x, y)

This script collects every such Q against a fixed snapshot of runs/best.tsv,
replays each candidate with my own implementation, then runs the official
verifier on the whole batch and reports its exit code and per-id ok flags.
"""

import json
import struct
import subprocess
import sys
import time

import acmoves as A
import transport as T

ROOT = "../../../"
SNAP = sys.argv[1] if len(sys.argv) > 1 else "best_snapshot_1425.tsv"
INV_MOVE = {0: 0, 1: 1, 2: 3, 3: 2, 4: 5, 5: 4, 6: 7, 7: 6,
            8: 9, 9: 8, 10: 11, 11: 10, 12: 13, 13: 12}


def skey(state):
    r0, r1 = state
    return (struct.pack("<I", len(r0)) + bytes(a + 2 for a in r0) +
            struct.pack("<I", len(r1)) + bytes(b + 2 for b in r1))


def load_rows(path):
    out = []
    for line in open(path):
        line = line.rstrip("\n")
        if not line or line.startswith("id\t"):
            continue
        f = line.split("\t")
        out.append({"id": f[0], "length": int(f[1]),
                    "path": [int(x) for x in f[4].strip("[]").split(",") if x.strip()]})
    return out


def main():
    t0 = time.time()
    sc = A.load(ROOT + "data/scored.in")
    solved = load_rows(SNAP)
    solved_ids = {r["id"] for r in solved}
    paths = {r["id"]: r["path"] for r in solved}
    print("snapshot %s: %d rows, %d scored ids" % (SNAP, len(solved), len(sc)))

    base, ext = {}, {}
    for r in solved:
        s = sc[r["id"]]
        p = r["path"]
        L = len(p)
        for k in range(L + 1):
            h = skey(s)
            cur = base.get(h)
            if cur is None or k > cur[1]:
                base[h] = (r["id"], k)
            for m in range(14):
                h2 = skey(A.apply_move(s, m))
                cur = ext.get(h2)
                if cur is None or k > cur[1]:
                    ext[h2] = (r["id"], k, INV_MOVE[m])
            if k < L:
                s = A.apply_move(s, p[k])
    print("index: %d path states, %d one-move neighbours (%.1fs)"
          % (len(base), len(ext), time.time() - t0))

    found = []
    near0 = near1 = 0
    for cid, pres in sc.items():
        if cid in solved_ids:
            continue
        best = None
        hit0 = hit1 = False
        for tau in T.ALL_TAUS:
            q = skey(tau.apply(pres))
            cost = tau.cost()
            got = base.get(q)
            if got is not None:
                hit0 = True
                total = cost + len(paths[got[0]]) - got[1]
                if best is None or total < best[0]:
                    best = (total, tau, got[0], got[1], -1)
            got = ext.get(q)
            if got is not None:
                hit1 = True
                total = cost + 1 + len(paths[got[0]]) - got[1]
                if best is None or total < best[0]:
                    best = (total, tau, got[0], got[1], got[2])
        near0 += hit0
        near1 += hit0 or hit1
        if best is not None:
            found.append((cid, best))
    print("unsolved ids with an image on a solved path: %d; also within one move: %d"
          % (near0, near1))

    good, bad = [], []
    for cid, (total, tau, src, k, im) in found:
        suf = paths[src][k:]
        p = ([im] if im >= 0 else []) + suf
        cand = tau.inverse().transport(p)
        ok, fin, work, mx = A.check(sc[cid], cand)
        if ok:
            good.append((cid, cand, tau, src, k, im, work))
        else:
            bad.append((cid, len(cand)))
    good.sort(key=lambda x: len(x[1]))
    print("candidates %d, my replay ok %d, rejected %d (%.1fs)"
          % (len(found), len(good), len(bad), time.time() - t0))

    with open("solutions.txt", "w") as f:
        f.write("# solutions transported from solved paths of %s\n" % SNAP)
        for cid, cand, tau, src, k, im, work in good:
            f.write("%s: [%s]\n" % (cid, ", ".join(str(m) for m in cand)))
    with open("solutions_detail.tsv", "w") as f:
        f.write("id\tlength\tsource\tstate_index\tinverse_move\ttau\twork\n")
        for cid, cand, tau, src, k, im, work in good:
            f.write("%s\t%d\t%s\t%d\t%d\t%r\t%d\n"
                    % (cid, len(cand), src, k, im, tau, work))

    lens = sorted(len(g[1]) for g in good)
    print("lengths: min %d, quartiles %s, max %d"
          % (lens[0], [lens[len(lens) * i // 4] for i in (1, 2, 3)], lens[-1]))
    print("ids with length <= 200: %s"
          % [cid for cid, c, *_ in good if len(c) <= 200])
    print("wrote solutions.txt, solutions_detail.tsv (%.1fs)" % (time.time() - t0))

    cmd = [sys.executable, "-m", "verifier",
           "--manifest", "competition/tools/verifier/data/manifest.json",
           "--submission", "../../../.ultramath/smw0ryshh/m1/solutions.txt"]
    r = subprocess.run(cmd, cwd=ROOT + "upstream", capture_output=True, text=True,
                       env={"PYTHONPATH": "competition/tools", "PATH": "/usr/bin:/bin"})
    print("official verifier exit code: %d" % r.returncode)
    print(r.stdout[:400])
    if r.stderr:
        print("stderr:", r.stderr[:300])


if __name__ == "__main__":
    main()
