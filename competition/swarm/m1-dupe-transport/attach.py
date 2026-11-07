"""Direction d8, step 2.

(a) For each transform orbit of size 2 in the scored pool, is the solved status
    of its two members the same?  (Mixed would be a free solution.)
(b) Short attachment: for every unsolved scored id, is some image under the 32
    transforms a state on a known solved path whose remaining suffix is at most
    CAP moves, or one ac-r2-v1 move away from such a state?  Every hit is a
    complete solution of length <= CAP + 8 with no move-graph search, and is
    replayed with acmoves.py.
(c) Consistency of runs/unsolved.in with runs/best.tsv and data/scored.in.

Unbuffered prints on purpose: a kill loses buffered stdout.
"""

import resource
import struct
import sys
import time

import acmoves as A
import transport as T

ROOT = "../../../"
CAP = 200

INV_MOVE = {0: 0, 1: 1, 2: 3, 3: 2, 4: 5, 5: 4, 6: 7, 7: 6,
            8: 9, 9: 8, 10: 11, 11: 10, 12: 13, 13: 12}


def rss():
    return resource.getrusage(resource.RUSAGE_SELF).ru_maxrss // 1024


def skey(state):
    """Exact hashable key for a state.

    Deliberately not hash(state): Python has hash(-1) == hash(-2), so integer
    word tuples over the letters +-1, +-2 collide systematically.  Letters map
    to 0..3 and lengths are length-prefixed, so this key is injective.
    """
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
        path = [int(x) for x in f[4].strip("[]").split(",") if x.strip()]
        out.append({"id": f[0], "length": int(f[1]), "path": path})
    return out


def main():
    t0 = time.time()
    sc = A.load(ROOT + "data/scored.in")
    solved = load_rows("best_snapshot_1425.tsv")
    solved_ids = {r["id"] for r in solved}
    paths = {r["id"]: r["path"] for r in solved}
    print("snapshot best_snapshot_1425.tsv: %d rows; scored ids %d; RSS %d MB"
          % (len(solved), len(sc), rss()), flush=True)

    unsolved = A.load(ROOT + "runs/unsolved.in")
    expect = set(sc) - solved_ids
    print("unsolved.in lines %d | scored minus snapshot %d | symmetric diff %d"
          % (len(unsolved), len(expect), len(expect ^ set(unsolved))), flush=True)
    print("unsolved.in rows disagreeing with scored.in: %d"
          % sum(1 for k in unsolved if k in sc and unsolved[k] != sc[k]), flush=True)

    # ---- (a)
    key_of = {}
    orbits = {}
    for cid, pres in sc.items():
        k = min(tau.apply(pres) for tau in T.ALL_TAUS)
        key_of[cid] = k
        orbits.setdefault(k, []).append(cid)
    pairs = sorted(v for v in orbits.values() if len(v) == 2)
    same = sum(1 for a, b in pairs if (a in solved_ids) == (b in solved_ids))
    mixed = [(a, b) for a, b in pairs if (a in solved_ids) != (b in solved_ids)]
    print("transform orbits: %d total, %d of size 2, %d singletons, mixed pairs %d %s"
          % (len(orbits), len(pairs),
             sum(1 for v in orbits.values() if len(v) == 1), len(mixed), mixed[:5]),
          flush=True)
    print("PART A done %.1fs RSS %d MB" % (time.time() - t0, rss()), flush=True)
    del key_of, orbits

    # ---- (b) index of path states (best = largest k), and short-suffix extension
    base = {}      # digest -> (src, k)  with k as large as possible
    nex = 0
    for r in solved:
        s = sc[r["id"]]
        p = r["path"]
        L = len(p)
        for k in range(L + 1):
            h = skey(s)
            cur = base.get(h)
            if cur is None or k > cur[1]:
                base[h] = (r["id"], k)
            if L - k <= CAP:
                nex += 1
            if k < L:
                s = A.apply_move(s, p[k])
    print("base index %d keys, %d short-suffix states, %.1fs RSS %d MB"
          % (len(base), nex, time.time() - t0, rss()), flush=True)

    ext = {}       # digest -> (src, k, inverse move) for short-suffix states
    for r in solved:
        s = sc[r["id"]]
        p = r["path"]
        L = len(p)
        k0 = max(0, L - CAP)
        for k in range(k0):
            s = A.apply_move(s, p[k])
        for k in range(k0, L + 1):
            for m in range(14):
                h = skey(A.apply_move(s, m))
                cur = ext.get(h)
                if cur is None or k > cur[1]:
                    ext[h] = (r["id"], k, INV_MOVE[m])
            if k < L:
                s = A.apply_move(s, p[k])
    print("short extension %d keys, %.1fs RSS %d MB"
          % (len(ext), time.time() - t0, rss()), flush=True)

    found = []
    for cid, pres in sc.items():
        if cid in solved_ids:
            continue
        best = None
        for tau in T.ALL_TAUS:
            q = tau.apply(pres)
            cost = len(T.SUFFIX[tau.spar]) + (tau.e0 < 0) + (tau.e1 < 0)
            for table, extra in ((base, 0), (ext, 1)):
                got = table.get(skey(q))
                if got is None:
                    continue
                src, k = got[0], got[1]
                im = got[2] if extra else -1
                total = cost + extra + (len(paths[src]) - k)
                if total > CAP + 8:
                    continue
                if best is None or total < best[0]:
                    best = (total, tau, src, k, im)
        if best is not None:
            found.append((cid, best))
    print("candidates within %d: %d (%.1fs) RSS %d MB"
          % (CAP + 8, len(found), time.time() - t0, rss()), flush=True)

    out, bad = [], []
    for cid, (total, tau, src, k, im) in found:
        suf = paths[src][k:]
        p = ([im] if im >= 0 else []) + suf
        # tau(pres) is the indexed state, so pres = tau^-1(state)
        cand = tau.inverse().transport(p)
        ok, fin, work, mx = A.check(sc[cid], cand)
        if ok and work <= 5000000 and mx <= 10000:
            out.append((cid, cand, tau, src, k, im, work))
        else:
            bad.append((cid, ok, len(cand)))
    out.sort(key=lambda x: len(x[1]))
    print("attachments replaying to the target: %d (rejected %d) RSS %d MB"
          % (len(out), len(bad), rss()), flush=True)
    for cid, cand, tau, src, k, im, work in out:
        print("  %s len=%d from %s[%d] pre-move=%s tau=%r work=%d"
              % (cid, len(cand), src, k, im, tau, work), flush=True)
    with open("attach_solutions.txt", "w") as f:
        for cid, cand, tau, src, k, im, work in out:
            f.write("%s: [%s]\n" % (cid, ", ".join(str(m) for m in cand)))
    with open("attach_detail.tsv", "w") as f:
        f.write("id\tlength\tsource\tstate_index\tinverse_move\ttau\twork\n")
        for cid, cand, tau, src, k, im, work in out:
            f.write("%s\t%d\t%s\t%d\t%d\t%r\t%d\n"
                    % (cid, len(cand), src, k, im, tau, work))
    print("done %.1fs RSS %d MB" % (time.time() - t0, rss()), flush=True)


if __name__ == "__main__":
    main()
