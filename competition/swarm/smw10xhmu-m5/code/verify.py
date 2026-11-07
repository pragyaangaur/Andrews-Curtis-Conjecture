"""Build submission files from found paths and run the official verifier."""
import glob
import json
import os
import subprocess
import sys

ROOT = "../../.."


def collect(files, which):
    seen = {}
    for f in files:
        for line in open(f):
            c = line.rstrip("\n").split("\t")
            if len(c) < 2:
                continue
            cid, moves = c[0], json.loads(c[1])
            if which == "train" and not cid.startswith("ms-train"):
                continue
            if which == "scored" and not cid.startswith("ac-"):
                continue
            if cid not in seen or len(moves) < len(seen[cid]):
                seen[cid] = moves
    return seen


def main():
    files = sys.argv[1:]
    out = {}
    for which, manifest, name in (
            ("train", ROOT + "/upstream/competition/examples/training_manifest.json",
             "sub_train.txt"),
            ("scored", ROOT + "/upstream/competition/tools/verifier/data/manifest.json",
             "sub_scored.txt")):
        seen = collect(files, which)
        if not seen:
            continue
        ids = sorted(seen)
        with open(name, "w") as f:
            for cid in ids[:499]:
                f.write("%s: %s\n" % (cid, json.dumps(seen[cid])))
        env = dict(os.environ)
        env["PYTHONPATH"] = ROOT + "/upstream/competition/tools"
        r = subprocess.run([sys.executable, "-m", "verifier", "--manifest", manifest,
                            "--submission", name],
                           capture_output=True, text=True, env=env)
        print("%s: %d ids, verifier exit %d" % (name, len(ids), r.returncode))
        print(r.stdout[-400:])
        print(r.stderr[-400:])
        out[which] = (len(ids), r.returncode)
    return out


main()
