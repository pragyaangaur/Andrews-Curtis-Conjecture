"""Benchmark runner: greedy or beam over ACSolverX S-moves.

Writes one TSV row per id: method, id, solved, seconds, path_length, extra.
Also writes the S-move parameter sequence of every solved id to a jsonl so
the elementary expansion and the official verifier check can be done later.
"""
import argparse
import json
import os
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import sm_lib as L

ROOT = "/workspace/nucleus/work/projects/p-412f6dd3641848eaad4bbd59bf746fae/repo"


def load_manifest():
    p = ROOT + "/upstream/competition/tools/verifier/data/manifest.json"
    m = json.load(open(p))
    return {c["challenge_id"]: c for c in m["challenges"]}


def load_training():
    p = ROOT + "/upstream/competition/examples/training_424.json"
    d = json.load(open(p))
    return {i["training_id"]: i for i in d["instances"]}


def resolve(ids):
    man = load_manifest()
    tr = load_training()
    out = []
    for cid in ids:
        if cid in man:
            out.append((cid, man[cid]["initial_relators"], man[cid].get("length")))
        elif cid in tr:
            out.append((cid, tr[cid]["initial_relators"], tr[cid]["length"]))
        else:
            raise SystemExit("unknown id %r" % cid)
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--method", default="greedy")
    ap.add_argument("--ids-file", required=True)
    ap.add_argument("--ids-dir", default="_selftest")
    ap.add_argument("--budget", type=int, default=200)
    ap.add_argument("--width", type=int, default=32)
    ap.add_argument("--per-state", type=int, default=8)
    ap.add_argument("--slack", type=int, default=6)
    ap.add_argument("--maxtotal", type=int, default=400)
    ap.add_argument("--limit", type=int, default=0)
    ap.add_argument("--timecap", type=float, default=0.0,
                    help="per-id wall clock cap in seconds")
    ap.add_argument("--out", required=True)
    ap.add_argument("--paths", default="")
    a = ap.parse_args()

    ids = [ln.strip() for ln in open(a.ids_file) if ln.strip()]
    if a.limit:
        ids = ids[:a.limit]
    items = resolve(ids)
    mode = "a" if os.path.exists(a.out) else "w"
    fh = open(a.out, mode)
    pfh = open(a.paths, "w") if a.paths else None
    t_all = time.time()
    done = set()
    if mode == "a":
        for ln in open(a.out):
            done.add(ln.split("\t")[1])
    for n, (cid, rel, pub) in enumerate(items):
        if cid in done:
            continue
        st = L.loads(rel)
        dl = time.time() + a.timecap if a.timecap > 0 else None
        t0 = time.time()
        if a.method == "greedy":
            params, states = L.greedy(st, budget=a.budget, maxtotal=a.maxtotal,
                                      deadline=dl)
        elif a.method == "beam":
            params, finst = L.beam2(st, width=a.width, budget=a.budget,
                                    per_state=a.per_state, slack=a.slack,
                                    maxtotal=a.maxtotal, deadline=dl)
            states = [finst]
        else:
            params, states = L.beam(st, width=a.width, budget=a.budget,
                                    per_state=a.per_state, maxtotal=a.maxtotal,
                                    deadline=dl)
        dt = time.time() - t0
        fin = states[-1]
        total = sum(len(w) for w in fin)
        letters = sorted(w for w in fin if len(w) == 1)
        solved = (total == 2 and len(letters) == 2 and letters[0] != letters[1])
        fh.write("%s\t%s\t%s\t%.3f\t%d\t%d\t%d\n" % (
            a.method, cid, "yes" if solved else "no", dt, 0 if not solved else -1,
            len(params), total))
        fh.flush()
        if solved and pfh:
            pfh.write(json.dumps({"id": cid, "params": params,
                                  "s_moves": len(params)}) + "\n")
            pfh.flush()
        if n % 25 == 0:
            sys.stderr.write("%d/%d %.1fs\n" % (n, len(items), time.time() - t_all))
            sys.stderr.flush()
    fh.close()
    if pfh:
        pfh.close()
    print("total %.1fs" % (time.time() - t_all))


if __name__ == "__main__":
    main()
