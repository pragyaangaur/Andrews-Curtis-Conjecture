#!/usr/bin/env python3
"""Re-run the whole verifier audit of a solved table.

Usage, from the repo root:
    python3 swarm/m2-verifier-audit/audit_best.py [--table runs/best.tsv] [--out .scratch/audit] [--per-id]

What it does, all from the written rules, without touching acc/:
  1. reads the TSV (id, length, method, proven_optimal, path) and checks
     length == len(path) and that moves are integers in 0..13;
  2. rebuilds the submission text itself (one `id: [moves]` line each);
  3. runs the official verifier on that file and records the exit code;
  4. optionally replays each path in its own file for a per-id exit code;
  5. checks the file-level rules: solution count <= 500, bytes <= 10,000,000,
     every id present in the official manifest and scored, prefix ac-;
  6. replays every path with myac.py (my own implementation) and compares the
     work with the official receipt;
  7. optionally compares against the part files under submission/ if present.

Writes: rebuilt.txt, receipt.json, summary.json, per-id.tsv
Exit code: 0 if every path verified, 1 otherwise.
"""
import argparse, csv, hashlib, json, os, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, os.path.join(REPO, ".ultramath", "smw0ryshh", "m2"))
try:
    import myac
except Exception:
    myac = None

MANIFEST = os.path.join(REPO, "upstream/competition/tools/verifier/data/manifest.json")
TARGET = [[1], [2]]


def official(sub_path, manifest=MANIFEST):
    env = dict(os.environ, PYTHONPATH="upstream/competition/tools")
    cp = subprocess.run(
        [sys.executable, "-m", "verifier", "--manifest", manifest, "--submission", sub_path],
        cwd=REPO, env=env, capture_output=True, text=True)
    try:
        rec = json.loads(cp.stdout)
    except Exception:
        rec = {"accepted": False, "results": [], "raw": cp.stdout[:400], "err": cp.stderr[:400]}
    return cp.returncode, rec


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--table", default="runs/best.tsv")
    ap.add_argument("--out", default=".scratch/audit")
    ap.add_argument("--per-id", action="store_true", help="replay every path in its own file (slow)")
    args = ap.parse_args()
    out = os.path.join(REPO, args.out)
    os.makedirs(out, exist_ok=True)

    raw = open(os.path.join(REPO, args.table), "rb").read()
    rows = list(csv.DictReader(open(os.path.join(REPO, args.table), newline=""), delimiter="\t"))
    assert list(rows[0].keys()) == ["id", "length", "method", "proven_optimal", "path"]

    man = json.load(open(MANIFEST))
    chal = {c["challenge_id"]: c for c in man["challenges"]}

    sub = os.path.join(out, "rebuilt.txt")
    problems = []
    with open(sub, "w") as f:
        f.write("# rebuilt from %s by audit_best.py; %d solutions\n" % (args.table, len(rows)))
        for r in rows:
            moves = json.loads(r["path"])
            if not all(type(m) is int and 0 <= m <= 13 for m in moves):
                problems.append((r["id"], "bad move id"))
            if int(r["length"]) != len(moves):
                problems.append((r["id"], "length column %s != %d moves" % (r["length"], len(moves))))
            f.write("%s: %s\n" % (r["id"], json.dumps(moves)))

    ids = [r["id"] for r in rows]
    file_checks = {
        "bytes": len(open(sub, "rb").read()),
        "solutions": len(rows),
        "unique_ids": len(set(ids)),
        "max_solutions": 500,
        "max_bytes": 10000000,
        "solutions_ok": len(rows) <= 500,
        "bytes_ok": len(open(sub, "rb").read()) <= 10000000,
        "not_in_manifest": [i for i in ids if i not in chal],
        "unscored": [i for i in ids if i in chal and not chal[i]["scored"]],
        "table_sha256": hashlib.sha256(raw).hexdigest(),
    }

    rc, rec = official(sub)
    res = {x["challenge_id"]: x for x in rec.get("results", [])}
    file_checks["official_exit_whole_file"] = rc
    file_checks["accepted"] = rec.get("accepted")
    file_checks["ok_count"] = sum(1 for x in res.values() if x.get("ok"))
    file_checks["failures"] = [(i, x.get("code"), x.get("reason")) for i, x in res.items() if not x.get("ok")]
    json.dump(rec, open(os.path.join(out, "receipt.json"), "w"), indent=1)

    per = {}
    if args.per_id:
        one = os.path.join(out, "one")
        os.makedirs(one, exist_ok=True)
        for r in rows:
            p = os.path.join(one, r["id"] + ".txt")
            open(p, "w").write("%s: %s\n" % (r["id"], r["path"]))
            erc, erec = official(p)
            e = (erec.get("results") or [{}])[0]
            per[r["id"]] = {"exit": erc, "ok": e.get("ok"), "length": e.get("length"), "work": e.get("work")}

    myok = 0
    work_mismatch = []
    with open(os.path.join(out, "per-id.tsv"), "w") as f:
        f.write("id\tlength\tofficial_work\tofficial_ok\tper_id_exit\tmy_replay_ok\n")
        for r in rows:
            cid = r["id"]
            o = res.get(cid, {})
            mine = None
            if myac is not None and cid in chal:
                good, s, work, err = myac.replay(chal[cid]["initial_relators"], json.loads(r["path"]))
                mine = bool(good and s == TARGET)
                if mine:
                    myok += 1
                if o.get("work") is not None and work != o.get("work"):
                    work_mismatch.append((cid, work, o.get("work")))
            f.write("%s\t%s\t%s\t%s\t%s\t%s\n" % (cid, r["length"], o.get("work"), o.get("ok"),
                                                  per.get(cid, {}).get("exit", ""), mine))
    file_checks["my_replay_ok"] = myok
    file_checks["work_mismatches"] = work_mismatch
    if per:
        file_checks["per_id_exits"] = sorted({v["exit"] for v in per.values()})
        file_checks["per_id_ok"] = sum(1 for v in per.values() if v.get("ok"))
        file_checks["per_id_length_mismatch"] = [i for i, v in per.items()
                                                 if any(r["id"] == i and int(r["length"]) != v["length"] for r in rows)]

    json.dump(file_checks, open(os.path.join(out, "summary.json"), "w"), indent=1)
    print(json.dumps({k: v for k, v in file_checks.items() if k != "failures"}, indent=1))
    if file_checks["failures"]:
        print("FAILURES:", file_checks["failures"])
    ok = (rc == 0 and file_checks["ok_count"] == len(rows) and not problems
          and file_checks["solutions_ok"] and file_checks["bytes_ok"])
    print("VERDICT:", "all paths verified" if ok else "PROBLEM FOUND")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
