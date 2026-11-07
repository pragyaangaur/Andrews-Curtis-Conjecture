"""Build the near-miss worklist: ids where we are close to the best known length.

Scoring gives a full point only for a path strictly shorter than best_length, so
the worklist is ordered by how many moves we need to remove, and then by k_teams,
because beating an id that a single team holds costs that team its only claim
while beating one that fifty teams hold is worth the same to us either way.

Writes:
  runs/work/close5.tsv   ids within 5 moves, ordered
  runs/work/close20.tsv  ids within 20 moves, ordered
  runs/work/all_gap.tsv  every held id with its gap
and prints the distribution.
"""
import csv
import os
import sys


def load(path, prefix):
    out = {}
    with open(path) as f:
        for r in csv.DictReader(f, delimiter="\t"):
            bl = r["best_length"].strip()
            kt = r["k_teams"].strip()
            out[r["id"]] = (None if bl in ("", "None") else int(bl),
                            int(kt) if kt.isdigit() else 0)
    return out


def main():
    ours_ac = {}
    for line in open("runs/best.tsv"):
        p = line.rstrip("\n").split("\t")
        if len(p) == 5 and p[0] != "id":
            ours_ac[p[0]] = int(p[1])
    tac = load("runs/leaderboard/targets_ac.tsv", "ac-")
    tst = load("runs/leaderboard/targets_stable.tsv", "sac-")

    os.makedirs("runs/work", exist_ok=True)
    for tag, ours, targets, shift in (
            ("ac", ours_ac, tac, 0),
            ("stable", {"sac-" + c.split("-")[1]: v for c, v in ours_ac.items()}, tst, 2)):
        rows = []
        for cid, ln in ours.items():
            tid = cid if tag == "ac" else cid
            if tid not in targets:
                continue
            bl, kt = targets[tid]
            if bl is None:
                continue
            ourlen = ln + shift
            if ourlen > bl:
                rows.append((ourlen - bl, kt, cid, ourlen, bl))
        rows.sort(key=lambda r: (r[0], r[1], r[2]))
        with open("runs/work/all_gap_%s.tsv" % tag, "w") as f:
            f.write("gap\tk_teams\tid\tour_length\tbest_length\ttarget\n")
            for gap, kt, cid, ol, bl in rows:
                f.write("%d\t%d\t%s\t%d\t%d\t%d\n" % (gap, kt, cid, ol, bl, bl - 1))
        for lim in (5, 20):
            sel = [r for r in rows if r[0] <= lim]
            with open("runs/work/close%d_%s.tsv" % (lim, tag), "w") as f:
                f.write("gap\tk_teams\tid\tour_length\tbest_length\ttarget\n")
                for gap, kt, cid, ol, bl in sel:
                    f.write("%d\t%d\t%s\t%d\t%d\t%d\n" % (gap, kt, cid, ol, bl, bl - 1))
            print("%-7s within %2d moves: %d ids" % (tag, lim, len(sel)))
        dist = {}
        for gap, _, _, _, _ in rows:
            b = ("1-5" if gap <= 5 else "6-20" if gap <= 20 else "21-50" if gap <= 50
                 else "51-100" if gap <= 100 else ">100")
            dist[b] = dist.get(b, 0) + 1
        print("%-7s gap distribution: %s" % (tag, {k: dist[k] for k in ("1-5", "6-20", "21-50", "51-100", ">100") if k in dist}))
    return 0


if __name__ == "__main__":
    sys.exit(main())
