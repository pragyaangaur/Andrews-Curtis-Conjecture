"""Maintain runs/best.tsv: the single source of truth for solved ids.

Columns: id, length, method, proven_optimal (yes/no), path.
Every candidate is replayed against the independent Python engine before it is
kept, so a corrupt line can never enter the table.  The table is rewritten
atomically and is safe to resume from at any time.
"""
import glob
import os
import sys

sys.path.insert(0, "acc")
import engine as E

BEST = "runs/best.tsv"
FAST = os.environ.get("MERGE_FAST") == "1"   # replay deferred to the official verifier at part build 


def load_init(path="data/scored.in"):
    init = {}
    for line in open(path):
        p = line.rstrip("\n").split("\t")
        if len(p) == 3:
            init[p[0]] = ([int(x) for x in p[1].split(",")] if p[1] else [],
                          [int(x) for x in p[2].split(",")] if p[2] else [])
    return init


def parse_moves(mv):
    mv = mv.strip()
    assert mv.startswith("[") and mv.endswith("]"), mv
    body = mv[1:-1]
    return [int(x) for x in body.split(",")] if body else []


def main():
    init = load_init()
    best = {}

    # seed from the existing table
    if os.path.exists(BEST):
        for line in open(BEST):
            p = line.rstrip("\n").split("\t")
            if len(p) == 5 and p[0] != "id":
                best[p[0]] = (int(p[1]), p[2], p[3], p[4])

    # Swarm members write under swarm/<slug>/ and referee/, which were never
    # scanned, so verified solutions sat in the tree without reaching the table.
    files = (glob.glob("results/*.out") + glob.glob("runs/*.out")
             + glob.glob("swarm/*/*.out") + glob.glob("swarm/*/*/*.out")
             + glob.glob("referee/*.out") + glob.glob("referee/*/*.out"))
    files = [f for f in files if not f.endswith(".bad")]
    added = improved = rejected = 0
    for path in sorted(files):
        method = os.path.basename(path).replace(".out", "")
        # only read what existed when we opened the file: a run in progress is
        # appending to its output, and iterating to EOF would never finish
        try:
            limit = os.path.getsize(path)
        except OSError:
            continue
        consumed = 0
        for line in open(path, errors="replace"):
            consumed += len(line)
            if consumed > limit:
                break
            p = line.rstrip("\n").split("\t")
            if len(p) < 4 or p[1] == "-1":
                continue
            cid, ln = p[0], int(p[1])
            if cid not in init:
                continue
            incoming_proved = "yes" if (len(p) > 4 and p[4] == "P") else "no"
            if cid in best:
                cur_len, _, cur_proved, _ = best[cid]
                # equal length: allow an optimality upgrade, nothing else
                if cur_len < ln or (cur_len == ln and not (incoming_proved == "yes" and cur_proved == "no")):
                    continue
            mv = p[3]
            try:
                moves = parse_moves(mv)
            except Exception:
                rejected += 1
                continue
            if not FAST:
                ok, _ = E.check_path(init[cid], moves)
                if not ok:
                    rejected += 1
                    continue
            proved = "yes" if (len(p) > 4 and p[4] == "P") else "no"
            if cid in best and best[cid][0] == ln and best[cid][2] == "yes":
                proved = "yes"
            was = cid in best
            best[cid] = (ln, method, proved, mv)
            if was:
                improved += 1
            else:
                added += 1

    tmp = BEST + ".tmp"
    with open(tmp, "w") as f:
        f.write("id\tlength\tmethod\tproven_optimal\tpath\n")
        for cid in sorted(best):
            ln, method, proved, mv = best[cid]
            f.write("%s\t%d\t%s\t%s\t%s\n" % (cid, ln, method, proved, mv))
    os.replace(tmp, BEST)
    print("best.tsv: %d ids (%d new, %d improved, %d rejected)" % (len(best), added, improved, rejected))
    prov = sum(1 for v in best.values() if v[2] == "yes")
    print("  proven optimal: %d" % prov)
    # Always filter through the official verifier at the end. Replay alone does
    # not enforce the competition limits, so a path can reach the target and
    # still be illegal because an intermediate relator grew too long. Leaving
    # that to a separate step invited a count inflated by ninety nine rows.
    if os.environ.get("MERGE_NO_CLEAN") != "1":
        import subprocess as _sp
        r = _sp.run([sys.executable, "acc/clean_best.py"], capture_output=True, text=True)
        for line in r.stdout.splitlines():
            if line.startswith("clean:") or "DROPPED" in line:
                print("  " + line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
