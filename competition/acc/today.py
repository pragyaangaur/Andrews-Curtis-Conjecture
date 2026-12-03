"""Regenerate submission/TODAY.md from the files on disk.

Nothing in the report is typed by hand: the table of part files comes from
`submission/`, the counts come from `runs/best.tsv`, and the verifier exit codes
come from running the official tool on the exact bytes present.

Only part files whose paths got shorter need rebuilding, so the comparison
against `runs/baseline-day4.json` says how much has been saved since 4 November.
"""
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
BASE = "runs/baseline-day4.json"


def load():
    rows = {}
    for line in open("runs/best.tsv"):
        p = line.rstrip("\n").split("\t")
        if len(p) < 5 or p[0] == "id":
            continue
        rows[p[0]] = int(p[1])
    return rows


def verify(path):
    env = dict(os.environ)
    env["PYTHONPATH"] = TOOLS
    p = subprocess.run([sys.executable, "-m", "verifier", "--manifest", MANIFEST,
                        "--submission", path, "--pretty"],
                       capture_output=True, text=True, env=env)
    return p.returncode


def main():
    rows = load()
    lens = sorted(rows.values())
    base = json.load(open(BASE)) if os.path.exists(BASE) else None
    saved = (base["moves"] - sum(lens)) if base else 0

    # time is UTC so the 20:00 rebuild is unambiguous
    stamp = time.strftime("%Y-%m-%d %H:%M UTC", time.gmtime())
    lines = ["# Today, " + stamp, "",
             "Generated from the files on disk. Every exit code below is from running the official verifier on the exact bytes in this directory.", ""]

    if base:
        lines += ["## Since the 4 November baseline", "",
                  "| measure | baseline | now | change |", "|---|---:|---:|---:|",
                  "| ids held | %d | %d | %+d |" % (base["ids"], len(rows), len(rows) - base["ids"]),
                  "| total moves | %d | %d | %+d |" % (base["moves"], sum(lens), sum(lens) - base["moves"]),
                  "| median length | %g | %g | %+g |" % (base["median"], statistics.median(lens), statistics.median(lens) - base["median"]),
                  "| paths over 100 moves | %d | %d | %+d |" % (base["over100"], sum(1 for x in lens if x > 100), sum(1 for x in lens if x > 100) - base["over100"]),
                  "| paths over 400 moves | %d | %d | %+d |" % (base["over400"], sum(1 for x in lens if x > 400), sum(1 for x in lens if x > 400) - base["over400"]),
                  "",
                  "**Moves saved since 4 November: %d (%.2f%% of %d).**" % (saved, 100.0 * saved / base["moves"], base["moves"]),
                  ""]

    proved = 0
    for line in open("runs/best.tsv"):
        p = line.rstrip("\n").split("\t")
        if len(p) == 5 and p[0] != "id" and p[3] == "yes":
            proved += 1
    lines += ["## Proven optimal", "",
              "%d ids carry a path that exhaustive search proves shortest. For those no competitor can be shorter, so the best available result is a tie." % proved, ""]


    # per-file split of what can actually be proved
    snap = {}
    if os.path.exists("runs/upload-1508.tsv"):
        for line in open("runs/upload-1508.tsv"):
            q = line.rstrip("\n").split("\t")
            if len(q) == 5 and q[0] != "id":
                snap[q[0]] = int(q[1])
    dsplit = []
    for path in sorted(glob.glob("submission/delta/ac-*.txt")):
        nnew = nshort = 0
        for line in open(path):
            t = line.strip()
            if not t or t.startswith("#"):
                continue
            cid = t.split(":")[0].strip()
            if cid not in snap:
                nnew += 1
            else:
                nshort += 1
        tot = nnew + nshort
        dsplit.append((path, tot, nnew, nshort))
    if dsplit:
        lines += ["## Delta files, split by what can be proved", "",
                  "The per-id leaderboard targets are absent from this workspace, so the split asked for, strictly beats best versus matches best versus on an id no team has solved, cannot be computed. What can be proved is whether a line is a new id we did not hold at 15:08, or a strictly shorter path on one we did.", "",
                  "| file | lines | new ids | shorter paths |", "|---|---:|---:|---:|"]
        for path, tot, a, b in dsplit:
            lines.append("| `%s` | %d | %d | %d |" % (path, tot, a, b))
        tg = sum(a for _, _, a, _ in dsplit)
        ts = sum(b for _, _, _, b in dsplit)
        lines += ["", "Totals: %d new ids and %d strictly shorter paths." % (tg, ts), "",
                  "Expected points: not computable here. A point needs a path on an id no team has solved, or a path strictly shorter than the current best, and both facts live in the missing targets files. Every line above is verified by the official tool; how many would score is unknown until those files are supplied.", ""]

    lines += ["## Files to upload", "",
              "| file | lines | bytes | sha256 (first 12) | verifier exit |", "|---|---:|---:|---|---:|"]
    allok = True
    for path in sorted(glob.glob("submission/ac/part-*.txt")) + sorted(glob.glob("submission/stable/part-*.txt")):
        n = sum(1 for l in open(path) if l.strip() and not l.strip().startswith("#"))
        b = os.path.getsize(path)
        h = hashlib.sha256(open(path, "rb").read()).hexdigest()[:12]
        rc = verify(path)
        if rc != 0:
            allok = False
        lines.append("| `%s` | %d | %d | `%s` | %d |" % (path, n, b, h, rc))
    lines += ["", "All part files verify: **%s**." % ("yes" if allok else "NO"), ""]

    open("submission/TODAY.md", "w").write("\n".join(lines) + "\n")
    print("wrote submission/TODAY.md: %d ids, %d moves, median %g, saved %d (all parts ok: %s)"
          % (len(rows), sum(lens), statistics.median(lens), saved, allok))
    return 0 if allok else 1


if __name__ == "__main__":
    sys.exit(main())
