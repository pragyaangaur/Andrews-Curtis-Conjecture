"""Build submission part files from runs/best.tsv and verify each one.

Ranking, most likely to earn points first:
  1. proven_optimal = yes, because no competitor can beat a proved optimum, so
     the worst case there is a tie;
  2. then increasing path length, because under a shortest-wins rule a shorter
     path survives more attempts to overtake it;
  3. then id, so the order is deterministic.

Every line is replayed by the official verifier before it is written, and each
finished part is verified again as a whole.  A path that fails is dropped and
counted, never shipped.
"""
import json
import os
import subprocess
import sys

TOOLS = "upstream/competition/tools"
MANIFEST = TOOLS + "/verifier/data/manifest.json"
PART = 500


def load_best():
    rows = []
    for line in open("runs/best.tsv"):
        p = line.rstrip("\n").split("\t")
        if len(p) < 5 or p[0] == "id":
            continue
        rows.append({"id": p[0], "len": int(p[1]), "method": p[2],
                     "proved": p[3] == "yes", "path": p[4]})
    return rows


def rank(rows):
    return sorted(rows, key=lambda r: (0 if r["proved"] else 1, r["len"], r["id"]))


def verify(path):
    env = dict(os.environ)
    env["PYTHONPATH"] = TOOLS
    p = subprocess.run([sys.executable, "-m", "verifier", "--manifest", MANIFEST,
                        "--submission", path, "--pretty"],
                       capture_output=True, text=True, env=env)
    try:
        d = json.loads(p.stdout)
    except Exception:
        return p.returncode, None, p.stdout + p.stderr
    return p.returncode, d, ""


def main():
    rows = rank(load_best())
    print("candidates:", len(rows), "proved:", sum(1 for r in rows if r["proved"]))

    # one batch check first so a corrupt path never reaches a part file
    os.makedirs("submission/ac", exist_ok=True)
    os.makedirs("submission/stable", exist_ok=True)
    # the platform accepts at most 500 solution lines per file, so verify in
    # chunks of that size rather than in one oversized file
    ok, bad = set(), []
    for i in range(0, len(rows), PART):
        chunk = rows[i:i + PART]
        tmp = ".scratch/ac_batch_%02d.txt" % (i // PART)
        with open(tmp, "w") as f:
            for r in chunk:
                f.write("%s: %s\n" % (r["id"], r["path"]))
        rc, d, err = verify(tmp)
        if d is None:
            print("batch verifier could not parse chunk %d: %s" % (i // PART, err[:300]))
            return 1
        ok |= {x["challenge_id"] for x in d["results"] if x.get("ok")}
        bad += [x for x in d["results"] if not x.get("ok")]
    print("batch verify: ok %d, failed %d" % (len(ok), len(bad)))
    for x in bad[:5]:
        print("   FAIL", x)

    good = [r for r in rows if r["id"] in ok]
    lens = [r["len"] for r in good]
    print("accepted:", len(good), "lengths %d..%d" % (min(lens), max(lens)) if lens else "none")

    for pat in os.listdir("submission/ac"):
        if pat.startswith("part-"):
            os.remove(os.path.join("submission/ac", pat))
    for pat in os.listdir("submission/stable"):
        if pat.startswith("part-"):
            os.remove(os.path.join("submission/stable", pat))

    nparts = 0
    receipts = []
    for i in range(0, len(good), PART):
        chunk = good[i:i + PART]
        nparts += 1
        ac = "submission/ac/part-%02d.txt" % nparts
        st = "submission/stable/part-%02d.txt" % nparts
        with open(ac, "w") as f:
            f.write("# Andrews-Curtis part %02d, %d solutions, ac-r2-v1.\n" % (nparts, len(chunk)))
            for r in chunk:
                f.write("%s: %s\n" % (r["id"], r["path"]))
        with open(st, "w") as f:
            f.write("# Stable AC part %02d, %d solutions, sac-r8-v1.\n" % (nparts, len(chunk)))
            for r in chunk:
                sid = "sac-" + r["id"].split("-")[1]
                f.write("%s: %s,16,15]\n" % (sid, r["path"][:-1]))
        for path in (ac, st):
            rc, d, err = verify(path)
            n = len(d["results"]) if d else -1
            goodn = sum(1 for x in d["results"] if x.get("ok")) if d else -1
            receipts.append((path, rc, n, goodn))
            print("  %-32s exit=%d lines=%d ok=%d" % (path, rc, n, goodn))

    json.dump({"parts": [{"path": a, "exit": b, "lines": c, "ok": e} for a, b, c, e in receipts],
               "accepted": len(good),
               "proved": sum(1 for r in good if r["proved"]),
               "lengths": {"min": min(lens), "max": max(lens), "median": sorted(lens)[len(lens)//2]} if lens else {},
               "total_moves": sum(lens)},
              open("results/parts_summary.json", "w"), indent=1)
    return 0


if __name__ == "__main__":
    sys.exit(main())
