"""Parameter sweep for the greedy solver.

  python3 sweep.py --ids train424.txt --budget 1.0 --procs 2 --configs cfg.json

cfg.json is a JSON list of {"name": ..., "params": {...}}.  Prints one row
per config: name, solved, median path length over solved ids, mean seconds,
total CPU seconds.
"""

import argparse
import json
import multiprocessing as mp
import statistics
import time

import data
import greedy
from ac import TARGET, apply_move


def _work(job):
    rid, state, budget, seed, params = job
    t0 = time.time()
    path, best_total, stats = greedy.solve(state, budget, params, seed)
    return (rid, path, time.time() - t0, best_total)


def run(ids, states, params, budget, procs, seed=1000):
    jobs = [(rid, states[rid], budget, seed + k, params)
            for k, rid in enumerate(ids)]
    rows = []
    ctx = mp.get_context("fork")
    with ctx.Pool(procs) as pool:
        for res in pool.imap_unordered(_work, jobs, 1):
            rows.append(res)
    solved = [r for r in rows if r[1] is not None]
    lens = [len(r[1]) for r in solved]
    secs = [r[2] for r in rows]
    return dict(n=len(rows), solved=len(solved),
                med_len=(statistics.median(lens) if lens else 0),
                med_sec=(statistics.median(secs) if secs else 0),
                cpu=sum(secs))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--ids", default="train424.txt")
    ap.add_argument("--budget", type=float, default=1.0)
    ap.add_argument("--procs", type=int, default=2)
    ap.add_argument("--configs", required=True)
    args = ap.parse_args()

    with open(args.ids) as fh:
        ids = [ln.strip() for ln in fh if ln.strip()]
    scored = data.load_scored()
    training = data.load_training()
    states = {}
    for rid in ids:
        states[rid] = scored[rid] if rid in scored else training[rid][0]

    with open(args.configs) as fh:
        configs = json.load(fh)
    print("%-28s %6s %8s %8s %9s" % ("config", "solved", "med_len", "med_sec", "cpu_s"))
    for cfg in configs:
        params = greedy.Params(**cfg.get("params", {}))
        t0 = time.time()
        r = run(ids, states, params, args.budget, args.procs)
        print("%-28s %6d %8s %8.3f %9.1f   wall %.1f"
              % (cfg["name"], r["solved"], r["med_len"], r["med_sec"], r["cpu"],
                 time.time() - t0), flush=True)


if __name__ == "__main__":
    main()
