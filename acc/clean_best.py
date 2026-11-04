"""Filter runs/best.tsv through the official verifier.

`merge_best` validates a path by replaying it, but replay alone does not enforce
the competition's limits. In particular a path can leave the target reached and
still be illegal because an intermediate relator grew past 10,000 letters, and
our own engine silently caps relators at 128 letters, so it can produce such a
path without noticing.

This script therefore treats the official verifier as the filter: it writes the
whole table out in chunks of 500 lines, runs the official tool on each chunk,
and keeps only the ids whose row comes back `ok: true`. Anything dropped is
listed so that it can be looked at rather than disappearing.
"""
import json
import os
import subprocess
import sys

TOOLS = "upstream/competition/tools"
MANIFEST = TOOLS + "/verifier/data/manifest.json"
CHUNK = 500


def verify(path):
    env = dict(os.environ)
    env["PYTHONPATH"] = TOOLS
    p = subprocess.run([sys.executable, "-m", "verifier", "--manifest", MANIFEST,
                        "--submission", path], capture_output=True, text=True, env=env)
    try:
        return p.returncode, json.loads(p.stdout)
    except Exception:
        return p.returncode, None


def main():
    rows = []
    for line in open("runs/best.tsv"):
        p = line.rstrip("\n").split("\t")
        if len(p) < 5 or p[0] == "id":
            continue
        rows.append(p)
    ok = set()
    dropped = []
    for i in range(0, len(rows), CHUNK):
        part = rows[i:i + CHUNK]
        path = ".scratch/clean_%03d.txt" % (i // CHUNK)
        with open(path, "w") as f:
            for p in part:
                f.write("%s: %s\n" % (p[0], p[4]))
        rc, d = verify(path)
        if d is None:
            print("verifier could not parse chunk", i // CHUNK)
            return 1
        for r in d["results"]:
            if r.get("ok"):
                ok.add(r["challenge_id"])
            else:
                dropped.append((r["challenge_id"], r.get("code"), r.get("move_index")))
        print("chunk %2d: %d rows, %d ok" % (i // CHUNK, len(part),
                                             sum(1 for r in d["results"] if r.get("ok"))))
    kept = [p for p in rows if p[0] in ok]
    tmp = "runs/best.tsv.tmp"
    with open(tmp, "w") as f:
        f.write("id\tlength\tmethod\tproven_optimal\tpath\n")
        for p in kept:
            f.write("\t".join(p) + "\n")
    os.replace(tmp, "runs/best.tsv")
    print("clean: kept %d of %d, dropped %d" % (len(kept), len(rows), len(dropped)))
    for cid, code, idx in dropped:
        print("  DROPPED %s %s at move %s" % (cid, code, idx))
    return 0


if __name__ == "__main__":
    sys.exit(main())
