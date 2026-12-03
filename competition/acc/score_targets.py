"""Score the table against the leaderboard targets.

Points come from exactly two places: a path on an id no team has solved, or a
path strictly shorter than the best known. A tie is worth a fraction of a point
shared k ways, which is nearly nothing, so ties are counted separately and
weighted honestly rather than folded into a headline.

Writes results/score.json and prints the breakdown.
"""
import csv
import json
import os
import statistics
import sys

AC = "runs/leaderboard/targets_ac.tsv"
ST = "runs/leaderboard/targets_stable.tsv"


def load_targets(path):
    out = {}
    with open(path) as f:
        for r in csv.DictReader(f, delimiter="\t"):
            bl = r["best_length"].strip()
            kt = r["k_teams"].strip()
            out[r["id"]] = (None if bl in ("", "None") else int(bl),
                            int(kt) if kt.isdigit() else 0)
    return out


def load_ours(path="runs/best.tsv"):
    out = {}
    for line in open(path):
        p = line.rstrip("\n").split("\t")
        if len(p) < 5 or p[0] == "id":
            continue
        out[p[0]] = int(p[1])
    return out


def score(ours, targets, prefix):
    """Return the full breakdown for one track."""
    s = {"unsolved_by_all": 0, "beats": 0, "ties": 0, "loses": 0,
         "points": 0.0, "tie_point_fraction": 0.0,
         "gaps": [], "beat_ids": [], "unsolved_ids": []}
    for cid, ln in ours.items():
        tid = prefix + cid.split("-")[1]
        if tid not in targets:
            continue
        bl, kt = targets[tid]
        if bl is None:
            s["unsolved_by_all"] += 1
            s["points"] += 1.0
            s["unsolved_ids"].append(cid)
        elif ln < bl:
            s["beats"] += 1
            s["points"] += 1.0
            s["beat_ids"].append(cid)
        elif ln == bl:
            s["ties"] += 1
            s["tie_point_fraction"] += 1.0 / max(kt, 1)
        else:
            s["loses"] += 1
            s["gaps"].append(ln - bl)
    return s


def main():
    ours = load_ours()
    tac = load_targets(AC)
    tst = load_targets(ST)
    # our uploaded stable path is the AC path with [16,15] appended, so its
    # length is the AC length plus two. Comparing the AC length against the
    # stable best would overstate us by two moves on every id.
    sac = {("sac-" + c.split("-")[1]): v + 2 for c, v in ours.items()}

    a = score(ours, tac, "ac-")
    b = score(sac, tst, "sac-")
    print("=== AC ===")
    for k in ("unsolved_by_all", "beats", "ties", "loses"):
        print("  %-16s %d" % (k, a[k]))
    print("  full points      %.1f  (plus %.2f from shared ties)" % (a["points"], a["tie_point_fraction"]))
    print("  median gap       %g" % (statistics.median(a["gaps"]) if a["gaps"] else -1))
    print("=== STABLE ===")
    for k in ("unsolved_by_all", "beats", "ties", "loses"):
        print("  %-16s %d" % (k, b[k]))
    print("  full points      %.1f  (plus %.2f from shared ties)" % (b["points"], b["tie_point_fraction"]))

    os.makedirs("results", exist_ok=True)
    json.dump({"ac": {k: v for k, v in a.items() if k != "gaps"},
               "stable": {k: v for k, v in b.items() if k != "gaps"}},
              open("results/score.json", "w"), indent=1)
    print("\nwrote results/score.json")
    return 0


if __name__ == "__main__":
    sys.exit(main())
