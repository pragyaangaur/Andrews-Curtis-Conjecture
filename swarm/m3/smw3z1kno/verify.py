#!/usr/bin/env python3
"""Verify every hit in the beam output files with the official verifier.

Reads out*.tsv written by beam (fields: id, status, length, cpu, peak, work,
states, floor, moves), keeps status==1 rows, drops ids already verified in an
earlier batch, writes chunk files of at most 400 lines in the competition
format `id: [moves]`, runs the official verifier on each chunk, and reports the
number of ok results.  Every ok line is copied to verified.txt.
"""
import glob
import json
import os
import subprocess
import sys

REPO = "/workspace/nucleus/work/projects/p-412f6dd3641848eaad4bbd59bf746fae/repo"
HERE = os.path.join(REPO, ".ultramath/smw3z1kno/m3")
VDIR = os.path.join(HERE, "v")
MANIFEST = "upstream/competition/tools/verifier/data/manifest.json"


def hits():
    seen = {}
    for f in sorted(glob.glob(os.path.join(HERE, "out*.tsv"))):
        for line in open(f):
            p = line.rstrip("\n").split("\t")
            if len(p) < 9 or p[1] != "1":
                continue
            seen.setdefault(p[0], p)
    return seen


def already():
    got = set()
    p = os.path.join(HERE, "verified.txt")
    if os.path.exists(p):
        for line in open(p):
            got.add(line.split(":")[0].strip())
    return got


def main():
    os.makedirs(VDIR, exist_ok=True)
    todo = {k: v for k, v in hits().items() if k not in already()}
    if not todo:
        print("nothing new to verify; verified.txt holds %d ids" % len(already()))
        return 0
    ids = sorted(todo)
    nchunk = (len(ids) + 399) // 400
    total_ok = 0
    total_res = 0
    out = open(os.path.join(HERE, "verified.txt"), "a")
    for c in range(nchunk):
        part = ids[c * 400:(c + 1) * 400]
        path = os.path.join(VDIR, "chunk%02d.txt" % c)
        with open(path, "w") as f:
            for i in part:
                f.write("%s: [%s]\n" % (i, todo[i][8]))
        r = subprocess.run(
            [sys.executable, "-m", "verifier", "--manifest", MANIFEST,
             "--submission", path],
            cwd=REPO, capture_output=True, text=True,
            env=dict(os.environ, PYTHONPATH="upstream/competition/tools"))
        print("chunk %02d ids=%d exit=%d" % (c, len(part), r.returncode))
        try:
            rec = json.loads(r.stdout)
        except Exception:
            print(r.stdout[:500], r.stderr[:500])
            continue
        for res in rec.get("results", []):
            total_res += 1
            if res.get("ok"):
                total_ok += 1
                cid = res["challenge_id"]
                out.write("%s: [%s]\n" % (cid, todo[cid][8]))
        if r.returncode != 0:
            print("  nonzero exit; stderr:", r.stderr[:300])
    out.close()
    print("verified ok: %d of %d results this run" % (total_ok, total_res))
    print("verified.txt total ids: %d" % len(already()))
    return 0 if total_ok == total_res else 1


if __name__ == "__main__":
    sys.exit(main())
