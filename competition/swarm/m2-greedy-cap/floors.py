"""Record, per id, the lowest total relator length the greedy trajectory reaches.

  python3 floors.py <ids file> <budget> <procs> <out.tsv>

Writes id<TAB>solved<TAB>best_total<TAB>path_length<TAB>seconds, sorted by id.
The best_total column is the search's own floor: the smallest value of
len(r0)+len(r1) seen at any point of the trajectory, including kick walks.
"""

import multiprocessing as mp
import statistics
import sys
import time

import data
import greedy


def _work(job):
    rid, st, budget, seed = job
    t0 = time.time()
    path, best_total, stats = greedy.solve(st, budget, greedy.Params(kick=20), seed)
    return (rid, path is not None, best_total, len(path) if path else 0,
            time.time() - t0)


def main():
    ids_file, budget, procs, out = (sys.argv[1], float(sys.argv[2]),
                                    int(sys.argv[3]), sys.argv[4])
    with open(ids_file) as fh:
        ids = [ln.strip() for ln in fh if ln.strip()]
    scored = data.load_scored()
    tr = data.load_training()
    states = {r: (scored[r] if r in scored else tr[r][0]) for r in ids}
    jobs = [(r, states[r], budget, 20261104 + k) for k, r in enumerate(ids)]
    rows = []
    with mp.get_context("fork").Pool(procs) as pool:
        for res in pool.imap_unordered(_work, jobs, 1):
            rows.append(res)
    rows.sort()
    with open(out, "w") as fh:
        fh.write("id\tsolved\tbest_total\tpath_length\tseconds\n")
        for rid, ok, bt, pl, secs in rows:
            fh.write("%s\t%d\t%d\t%d\t%.3f\n" % (rid, 1 if ok else 0, bt, pl, secs))
    floors = [r[2] for r in rows if not r[1]]
    print("n=%d solved=%d" % (len(rows), sum(1 for r in rows if r[1])))
    if floors:
        print("floor over unsolved: min=%d median=%g mean=%.2f max=%d"
              % (min(floors), statistics.median(floors),
                 statistics.mean(floors), max(floors)))


if __name__ == "__main__":
    main()
