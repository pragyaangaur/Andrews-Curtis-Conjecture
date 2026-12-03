"""Resumable sweep of the S-move beam over ids that are still unsolved."""
import argparse
import json
import os
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import sm_lib as L

ROOT = "/workspace/nucleus/work/projects/p-412f6dd3641848eaad4bbd59bf746fae/repo"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True)
    ap.add_argument("--paths", required=True)
    ap.add_argument("--wall", type=float, default=1500.0)
    ap.add_argument("--timecap", type=float, default=30.0)
    ap.add_argument("--width", type=int, default=256)
    ap.add_argument("--slack", type=int, default=16)
    ap.add_argument("--budget", type=int, default=200)
    ap.add_argument("--per-state", type=int, default=14)
    ap.add_argument("--maxtotal", type=int, default=400)
    a = ap.parse_args()

    man = json.load(open(ROOT + "/upstream/competition/tools/verifier/data/manifest.json"))
    ch = {c["challenge_id"]: c for c in man["challenges"]}
    unsolved = [ln.split("\t")[0] for ln in open(ROOT + "/runs/unsolved.in") if ln.strip()]
    best = set(ln.split("\t")[0] for ln in open(ROOT + "/runs/best.tsv"))
    mine = set()
    if os.path.exists(a.out):
        for ln in open(a.out):
            mine.add(ln.split("\t")[0])
    todo = [i for i in unsolved if i not in best and i not in mine]
    print("todo", len(todo), flush=True)
    fh = open(a.out, "a")
    pfh = open(a.paths, "a")
    t0 = time.time()
    n = 0
    for cid in todo:
        if time.time() - t0 > a.wall:
            break
        rel = ch[cid]["initial_relators"]
        st = L.loads(rel)
        t1 = time.time()
        params, fin = L.beam2(st, width=a.width, budget=a.budget,
                              per_state=a.per_state, slack=a.slack,
                              maxtotal=a.maxtotal,
                              deadline=t1 + a.timecap)
        dt = time.time() - t1
        total = sum(len(w) for w in fin)
        solved = L.is_goal(fin)
        fh.write("%s\t%s\t%.3f\t%d\t%d\n" % (cid, "yes" if solved else "no", dt,
                                             len(params), total))
        fh.flush()
        if solved:
            pfh.write(json.dumps({"id": cid, "params": [list(p) for p in params]}) + "\n")
            pfh.flush()
            print("SOLVED", cid, "s_moves", len(params), "%.1fs" % dt, flush=True)
        n += 1
        if n % 25 == 0:
            print("%d done %.0fs" % (n, time.time() - t0), flush=True)
    fh.close()
    pfh.close()
    print("finished %d ids in %.0fs" % (n, time.time() - t0))


if __name__ == "__main__":
    main()
