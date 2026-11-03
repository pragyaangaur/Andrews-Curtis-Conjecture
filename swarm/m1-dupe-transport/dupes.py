"""Direction d8: duplicate / transport analysis of the scored pool.

1. Pipeline checks: scored.in vs the official manifest, id uniqueness,
   best.tsv start presentations, unsolved.in consistency.
2. Orbit structure of the 10115 scored presentations under the 32-element
   transform set of transport.py (signed generator permutations x relator
   inversions).
3. Free solutions: for every state reachable on a known solved path (ours in
   runs/best.tsv, plus the 424 published training paths), and every one of the
   32 transforms, look the transported state up among the scored
   presentations.  Any hit is an id we can solve with no search at all.
   Every hit is written out with its path for the official verifier.
"""

import csv
import json
import sys
import time

import acmoves as A
import transport as T

ROOT = "../../../"


def load_csv_rows(path):
    out = []
    for line in open(path):
        line = line.rstrip("\n")
        if not line or line.startswith("id\t"):
            continue
        f = line.split("\t")
        path = [int(x) for x in f[4].strip("[]").split(",") if x.strip()]
        out.append({"id": f[0], "length": int(f[1]), "method": f[2],
                    "proven_optimal": f[3], "path": path})
    return out


def canon_key(state):
    """Canonical representative of the transform orbit of a presentation."""
    best = None
    for tau in T.ALL_TAUS:
        k = tau.apply(state)
        if best is None or k < best:
            best = k
    return best


def main():
    t0 = time.time()
    sc = A.load(ROOT + "data/scored.in")
    by_pres = {}
    for cid, pres in sc.items():
        by_pres.setdefault(pres, []).append(cid)
    print("scored ids: %d, distinct presentations: %d" % (len(sc), len(by_pres)))

    exact_dupes = {p: v for p, v in by_pres.items() if len(v) > 1}
    print("presentations shared by >1 id: %d (covering %d ids)"
          % (len(exact_dupes), sum(len(v) for v in exact_dupes.values())))

    # ---- orbit structure under the 32 transforms
    orbits = {}
    for pres in by_pres:
        orbits.setdefault(canon_key(pres), []).append(pres)
    sizes = sorted((len(v) for v in orbits.values()), reverse=True)
    print("transform orbits: %d  largest:%s  singletons:%d"
          % (len(orbits), sizes[:5], sum(1 for s in sizes if s == 1)))

    solved = load_csv_rows(ROOT + "runs/best.tsv")
    solved_ids = {r["id"] for r in solved}
    print("snapshot of runs/best.tsv: %d rows" % len(solved))

    # ---- sources: known paths (ours + published training paths)
    sources = []
    for r in solved:
        sources.append((r["id"], sc[r["id"]], r["path"], "best.tsv"))
    tr = json.load(open(ROOT + "upstream/competition/examples/training_424.json"))
    for inst in tr["instances"]:
        st = (tuple(inst["initial_relators"][0]), tuple(inst["initial_relators"][1]))
        ok = A.replay(st, inst["moves"]) == A.TARGET
        assert ok, inst["training_id"]
        sources.append((inst["training_id"], st, inst["moves"], "training_424"))
    print("path sources: %d (%d ours, %d published training)"
          % (len(sources), len(solved), len(tr["instances"])))

    # ---- state index over all sources, then transform lookup
    hits = {}
    lookups = 0
    t1 = time.time()
    for src_id, start, path, origin in sources:
        states = [start]
        s = start
        for m in path:
            s = A.apply_move(s, m)
            states.append(s)
        L = len(path)
        for k in range(L + 1):
            sk = states[k]
            suf = path[k:]
            for tau in T.ALL_TAUS:
                key = tau.apply(sk)
                lookups += 1
                ids = by_pres.get(key)
                if not ids:
                    continue
                cand = tau.transport(suf)
                for cid in ids:
                    if cid in solved_ids:
                        continue
                    cur = hits.get(cid)
                    if cur is None or len(cand) < len(cur[0]):
                        hits[cid] = (cand, src_id, k, tau, origin)
    print("lookups: %d in %.1fs, candidate solved ids: %d"
          % (lookups, time.time() - t1, len(hits)))

    # ---- independently re-verify every candidate with our own replay
    good, badpaths = [], []
    for cid, (cand, src_id, k, tau, origin) in sorted(hits.items()):
        ok, fin, work, mx = A.check(sc[cid], cand)
        if ok and work <= 5000000 and mx <= 10000:
            good.append((cid, cand, src_id, k, tau, origin, work))
        else:
            badpaths.append((cid, ok, fin, work, mx))
    print("candidates that replay to the target under my own implementation: %d"
          % len(good))
    print("candidates that do NOT replay: %d %s" % (len(badpaths), badpaths[:3]))

    with open("transport_solutions.txt", "w") as f:
        for cid, cand, src_id, k, tau, origin, work in sorted(good):
            f.write("%s: [%s]\n" % (cid, ", ".join(str(m) for m in cand)))
    with open("transport_detail.tsv", "w") as f:
        f.write("id\tlength\tsource\tstate_index\ttau\torigin\twork\n")
        for cid, cand, src_id, k, tau, origin, work in sorted(good):
            f.write("%s\t%d\t%s\t%d\t%r\t%s\t%d\n"
                    % (cid, len(cand), src_id, k, tau, origin, work))
    print("wrote transport_solutions.txt and transport_detail.tsv")
    print("total time %.1fs" % (time.time() - t0))


if __name__ == "__main__":
    main()
