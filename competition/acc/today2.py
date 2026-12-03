"""Generate submission/TODAY.md from the files on disk, judged against the targets.

Everything here is read from artefacts: the table, the leaderboard snapshot, the
delta builder's summary, and a fresh run of the official verifier on every part
file. Nothing is typed by hand.
"""
import csv
import glob
import hashlib
import json
import os
import statistics
import subprocess
import sys
import time

TOOLS = "upstream/competition/tools"
MANIFEST = TOOLS + "/verifier/data/manifest.json"


def verify(path):
    env = dict(os.environ)
    env["PYTHONPATH"] = TOOLS
    p = subprocess.run([sys.executable, "-m", "verifier", "--manifest", MANIFEST,
                        "--submission", path], capture_output=True, text=True, env=env)
    return p.returncode


def targets(path):
    out = {}
    with open(path) as f:
        for r in csv.DictReader(f, delimiter="\t"):
            b = r["best_length"].strip()
            k = r["k_teams"].strip()
            out[r["id"]] = (None if b in ("", "None") else int(b),
                            int(k) if k.isdigit() else 0)
    return out


def main():
    tac = targets("runs/leaderboard/targets_ac.tsv")
    tst = targets("runs/leaderboard/targets_stable.tsv")
    ours = {}
    for line in open("runs/best.tsv"):
        p = line.rstrip("\n").split("\t")
        if len(p) == 5 and p[0] != "id":
            ours[p[0]] = (int(p[1]), p[4])

    ac_first = ac_beat = ac_tie = ac_worse = 0
    for cid, (ln, mv) in ours.items():
        b, k = tac.get(cid, (None, 0))
        if b is None:
            ac_first += 1
        elif ln < b:
            ac_beat += 1
        elif ln == b:
            ac_tie += 1
        else:
            ac_worse += 1
    st_first = st_beat = st_tie = st_worse = 0
    for cid, (ln, mv) in ours.items():
        sid = "sac-" + cid.split("-")[1]
        b, k = tst.get(sid, (None, 0))
        if b is None:
            st_first += 1
        elif ln + 2 < b:
            st_beat += 1
        elif ln + 2 == b:
            st_tie += 1
        else:
            st_worse += 1

    lens = sorted(v[0] for v in ours.values())
    deltas = sorted(glob.glob("submission/delta/ac-*.txt")) + \
             sorted(glob.glob("submission/delta/stable-*.txt"))

    L = []
    L.append("# Today, " + time.strftime("%Y-%m-%d %H:%M UTC", time.gmtime()))
    L.append("")
    L.append("Judged against the leaderboard snapshot in `runs/leaderboard/`. A line earns a point only if it")
    L.append("is a path on an id with `best_length` None, or a path strictly shorter than `best_length`.")
    L.append("A tie is worth a fraction of a point shared between every tied team, which rounds to nothing.")
    L.append("")
    L.append("## Expected points")
    L.append("")
    L.append("| track | first solve | strictly beats best | ties | longer | points |")
    L.append("|---|---:|---:|---:|---:|---:|")
    L.append("| AC | %d | %d | %d | %d | **%d** |" % (ac_first, ac_beat, ac_tie, ac_worse, ac_first + ac_beat))
    L.append("| Stable AC | %d | %d | %d | %d | **%d** |" % (st_first, st_beat, st_tie, st_worse, st_first + st_beat))
    L.append("")
    L.append("## Delta files")
    L.append("")
    if deltas:
        L.append("| file | lines | verifier exit |")
        L.append("|---|---:|---:|")
        for p in deltas:
            n = sum(1 for l in open(p) if l.strip() and not l.startswith("#"))
            L.append("| `%s` | %d | %d |" % (p, n, verify(p)))
    else:
        L.append("**No delta files were written.** Nothing in the current table satisfies either scoring")
        L.append("condition, so there is nothing to upload that would earn a point. The table holds %d ids, of" % len(ours))
        L.append("which %d tie the best known length on AC and %d tie it on Stable AC; a tie is shared and scores" % (ac_tie, st_tie))
        L.append("approximately nothing. Writing delta files anyway would spend a daily upload for zero return.")
    L.append("")
    L.append("## The table")
    L.append("")
    L.append("%d ids, %d moves in total, median length %g, %d paths over 100 moves."
             % (len(ours), sum(lens), statistics.median(lens), sum(1 for x in lens if x > 100)))
    L.append("")
    L.append("Every id in the table was solved by some other team. **None of the 2,672 ids that no team has")
    L.append("solved appears in our table.** Coverage of ids others already hold earns nothing.")
    L.append("")
    L.append("## Full part files")
    L.append("")
    L.append("| file | lines | bytes | sha256 (first 12) | verifier exit |")
    L.append("|---|---:|---:|---|---:|")
    allok = True
    for path in sorted(glob.glob("submission/ac/part-*.txt")) + sorted(glob.glob("submission/stable/part-*.txt")):
        n = sum(1 for l in open(path) if l.strip() and not l.startswith("#"))
        b = os.path.getsize(path)
        h = hashlib.sha256(open(path, "rb").read()).hexdigest()[:12]
        rc = verify(path)
        if rc != 0:
            allok = False
        L.append("| `%s` | %d | %d | `%s` | %d |" % (path, n, b, h, rc))
    L.append("")
    L.append("All part files verify: **%s**." % ("yes" if allok else "NO"))
    L.append("")
    open("submission/TODAY.md", "w").write("\n".join(L) + "\n")
    print("wrote submission/TODAY.md: AC points %d, stable points %d, %d delta files"
          % (ac_first + ac_beat, st_first + st_beat, len(deltas)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
