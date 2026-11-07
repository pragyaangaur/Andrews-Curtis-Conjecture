"""Build delta part files: ids that are new, or shorter than at the 15:08 upload.

Every file is verified with the official verifier before it is reported. The
expected-point accounting needs the per-id leaderboard targets, which are absent
from this workspace; when present they are used, and when absent the report says
so instead of guessing.
"""
import glob
import json
import os
import subprocess
import sys

TOOLS = "upstream/competition/tools"
MANIFEST = TOOLS + "/verifier/data/manifest.json"
SNAP = "runs/upload-1508.tsv"
TARGETS_AC = "runs/leaderboard/targets_ac.tsv"
TARGETS_ST = "runs/leaderboard/targets_stable.tsv"
PART = 500
MAXBYTES = 7000000   # hard cap well under the platform limit of 10,000,000 bytes


def verify(path):
    env = dict(os.environ)
    env["PYTHONPATH"] = TOOLS
    p = subprocess.run([sys.executable, "-m", "verifier", "--manifest", MANIFEST,
                        "--submission", path], capture_output=True, text=True, env=env)
    try:
        d = json.loads(p.stdout)
    except Exception:
        return p.returncode, None
    return p.returncode, d


def load_targets(path):
    """best_length and k_teams per id, if the leaderboard snapshot is present."""
    out = {}
    if not os.path.exists(path):
        return None
    with open(path) as f:
        head = f.readline().rstrip("\n").split("\t")
        idx = {k: i for i, k in enumerate(head)}
        for line in f:
            p = line.rstrip("\n").split("\t")
            if len(p) <= max(idx.get("best_length", 0), idx.get("k_teams", 0)):
                continue
            bl = p[idx["best_length"]]
            kt = p[idx["k_teams"]]
            cid = p[0]
            out[cid] = (None if bl in ("None", "", "NA") else int(bl),
                        int(kt) if kt not in ("None", "", "NA") else None)
    return out


def main():
    snap = {}
    for line in open(SNAP):
        p = line.rstrip("\n").split("\t")
        if len(p) == 5 and p[0] != "id":
            snap[p[0]] = int(p[1])

    rows = []
    for line in open("runs/best.tsv"):
        p = line.rstrip("\n").split("\t")
        if len(p) < 5 or p[0] == "id":
            continue
        cid, ln = p[0], int(p[1])
        if cid not in snap:
            rows.append((cid, ln, "new", p[4]))
        elif ln < snap[cid]:
            rows.append((cid, ln, "shorter", p[4]))
    print("delta candidates: %d (%d new, %d shorter)"
          % (len(rows), sum(1 for r in rows if r[2] == "new"), sum(1 for r in rows if r[2] == "shorter")))

    for pat in glob.glob("submission/delta/*.txt"):
        os.remove(pat)

    rows.sort(key=lambda r: (r[1], r[0]))
    # split so that no file exceeds MAXBYTES, because long paths make a
    # 500-line file much larger than the line count suggests
    chunks = []
    cur, curbytes = [], 0
    for r in rows:
        size = len(r[0]) + len(r[3]) + 4
        if cur and (len(cur) >= PART or curbytes + size > MAXBYTES):
            chunks.append(cur)
            cur, curbytes = [], 0
        cur.append(r)
        curbytes += size
    if cur:
        chunks.append(cur)
    receipts = []
    for ci, chunk in enumerate(chunks):
        i = ci * PART
        n = i // PART + 1
        ac = "submission/delta/ac-%02d.txt" % n
        st = "submission/delta/stable-%02d.txt" % n
        with open(ac, "w") as f:
            f.write("# AC delta %02d, %d lines, new or shorter than the 15:08 upload.\n" % (n, len(chunk)))
            for cid, ln, why, path in chunk:
                f.write("%s: %s\n" % (cid, path))
        with open(st, "w") as f:
            f.write("# Stable AC delta %02d, %d lines.\n" % (n, len(chunk)))
            for cid, ln, why, path in chunk:
                sid = "sac-" + cid.split("-")[1]
                f.write("%s: %s,16,15]\n" % (sid, path[:-1]))
        for path in (ac, st):
            rc, d = verify(path)
            nres = len(d["results"]) if d else -1
            ok = sum(1 for x in d["results"] if x.get("ok")) if d else -1
            receipts.append((path, rc, nres, ok))
            print("  %-34s exit=%d lines=%d ok=%d" % (path, rc, nres, ok))

    # expected point accounting, only if the leaderboard snapshot exists
    tac = load_targets(TARGETS_AC)
    tst = load_targets(TARGETS_ST)
    ac_rows = [r for r in rows if r[0].startswith("ac-")]
    if tac is None:
        print("\nleaderboard targets missing: %s" % TARGETS_AC)
        print("cannot count beats, matches or unsolved-by-anyone, so no expected points are claimed.")
        ac_stats = {"missing": True}
    else:
        beat = match = uns = 0
        pts = 0.0
        for cid, ln, why, path in ac_rows:
            bl, kt = tac.get(cid, (None, None))
            if bl is None:
                uns += 1
                pts += 1.0
            elif ln < bl:
                beat += 1
                pts += 1.0
            elif ln == bl:
                match += 1
        ac_stats = {"beat": beat, "match": match, "unsolved": uns, "points": round(pts, 3)}
        print("AC delta: beat %d, match %d, unsolved-by-anyone %d, expected points %g"
              % (beat, match, uns, pts))
    json.dump({"rows": len(rows), "receipts": receipts, "ac": ac_stats},
              open("results/delta_summary.json", "w"), indent=1)
    return 0


if __name__ == "__main__":
    sys.exit(main())
