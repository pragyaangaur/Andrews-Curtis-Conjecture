"""Build delta files containing only lines that can earn a point.

A line earns a point in exactly two cases:
  * the id has best_length None, so our path is the first anyone has submitted;
  * our length is strictly less than best_length.
Anything else, including a tie and including a new id that some team already
holds more briefly, scores nothing, so it is not shipped. The comparison is made
against the leaderboard snapshot in runs/leaderboard/.

Files are split at 500 solution lines and at 7 MB, because long paths make a
500 line file far larger than the line count suggests. Every file is verified
with the official verifier before it is reported.
"""
import csv
import glob
import hashlib
import json
import os
import subprocess
import sys

TOOLS = "upstream/competition/tools"
MANIFEST = TOOLS + "/verifier/data/manifest.json"
TAC = "runs/leaderboard/targets_ac.tsv"
TST = "runs/leaderboard/targets_stable.tsv"
PART = 500
MAXBYTES = 7000000


def targets(path):
    out = {}
    with open(path) as f:
        for r in csv.DictReader(f, delimiter="\t"):
            b = r["best_length"].strip()
            k = r["k_teams"].strip()
            out[r["id"]] = (None if b in ("", "None") else int(b),
                            int(k) if k.isdigit() else 0)
    return out


def ours():
    out = {}
    for line in open("runs/best.tsv"):
        p = line.rstrip("\n").split("\t")
        if len(p) < 5 or p[0] == "id":
            continue
        out[p[0]] = (int(p[1]), p[4])
    return out


def verify(path):
    env = dict(os.environ)
    env["PYTHONPATH"] = TOOLS
    p = subprocess.run([sys.executable, "-m", "verifier", "--manifest", MANIFEST,
                        "--submission", path], capture_output=True, text=True, env=env)
    try:
        return p.returncode, json.loads(p.stdout)
    except Exception:
        return p.returncode, None


def emit(rows, tag, shift, prefix):
    """rows: (cid, length, moves, kind). Write chunks, verify, return receipts."""
    rows = sorted(rows, key=lambda r: (r[1], r[0]))
    chunks = []
    cur, curbytes = [], 0
    for r in rows:
        size = len(r[0]) + len(r[2]) + 20
        if cur and (len(cur) >= PART or curbytes + size > MAXBYTES):
            chunks.append(cur); cur, curbytes = [], 0
        cur.append(r); curbytes += size
    if cur:
        chunks.append(cur)
    os.makedirs("submission/delta", exist_ok=True)
    # Remove only files this script would have produced. Anything else in the
    # directory belongs to an earlier round and must not be silently deleted.
    import re as _re
    for old in glob.glob("submission/delta/*.txt"):
        if _re.search(r"-%s\d+\.txt$" % tag, old):
            os.remove(old)
    receipts = []
    for n, chunk in enumerate(chunks, 1):
        path = "submission/delta/%s-%s%02d.txt" % (tag, prefix, n)
        with open(path, "w") as f:
            f.write("# %s delta %02d: %d lines, each either a first solve or strictly shorter than the best known.\n"
                    % (tag, n, len(chunk)))
            for cid, ln, mv, kind in chunk:
                sid = cid if kind != "stable" else "sac-" + cid.split("-")[1]
                moves = mv if kind != "stable" else mv[:-1] + ",16,15]"
                f.write("%s: %s\n" % (sid, moves))
        rc, d = verify(path)
        ok = sum(1 for x in d["results"] if x.get("ok")) if d else -1
        ln_ = len(d["results"]) if d else -1
        receipts.append((path, rc, ln_, ok, hashlib.sha256(open(path, "rb").read()).hexdigest()[:12]))
        print("  %-40s exit=%d lines=%d ok=%d" % (path, rc, ln_, ok))
    return receipts, len(rows)


def main():
    if not os.path.exists(TAC):
        print("STOP: %s is missing, so no line can be judged against the best known." % TAC)
        return 1
    tac, tst = targets(TAC), targets(TST)
    mine = ours()

    ac_rows, st_rows = [], []
    stats = {"ac_first": 0, "ac_beats": 0, "ac_ties": 0, "ac_worse": 0,
             "st_first": 0, "st_beats": 0, "st_ties": 0, "st_worse": 0}
    for cid, (ln, mv) in mine.items():
        b, k = tac.get(cid, (None, 0))
        if b is None:
            ac_rows.append((cid, ln, mv, "ac")); stats["ac_first"] += 1
        elif ln < b:
            ac_rows.append((cid, ln, mv, "ac")); stats["ac_beats"] += 1
        elif ln == b:
            stats["ac_ties"] += 1
        else:
            stats["ac_worse"] += 1

        sid = "sac-" + cid.split("-")[1]
        sb, sk = tst.get(sid, (None, 0))
        sl = ln + 2                 # our stable path is the AC path plus [16,15]
        if sb is None:
            st_rows.append((cid, sl, mv, "stable")); stats["st_first"] += 1
        elif sl < sb:
            st_rows.append((cid, sl, mv, "stable")); stats["st_beats"] += 1
        elif sl == sb:
            stats["st_ties"] += 1
        else:
            stats["st_worse"] += 1

    print("AC    : first-solve %d, beats best %d, ties %d, worse %d"
          % (stats["ac_first"], stats["ac_beats"], stats["ac_ties"], stats["ac_worse"]))
    print("Stable: first-solve %d, beats best %d, ties %d, worse %d"
          % (stats["st_first"], stats["st_beats"], stats["st_ties"], stats["st_worse"]))
    pts_ac = stats["ac_first"] + stats["ac_beats"]
    pts_st = stats["st_first"] + stats["st_beats"]
    print("expected points: AC %d, Stable %d, total %d" % (pts_ac, pts_st, pts_ac + pts_st))

    rac, nac = emit(ac_rows, "ac", 0, "ac")
    rst, nst = emit(st_rows, "stable", 2, "stable")
    json.dump({"stats": stats, "points_ac": pts_ac, "points_stable": pts_st,
               "ac_lines": nac, "stable_lines": nst,
               "receipts": rac + rst}, open("results/delta_summary.json", "w"), indent=1)
    print("wrote %d AC lines and %d stable lines" % (nac, nst))
    return 0


if __name__ == "__main__":
    sys.exit(main())
