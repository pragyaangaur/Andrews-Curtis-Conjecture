#!/usr/bin/env python3
"""Self-test for the shared harness and for both fixed id lists.

    python3 bench/check.py            # all checks, exit 0 means everything held

Checks, in order
  1  bench/sample200.txt is exactly the documented draw from runs/unsolved.in
  2  bench/sample200.txt is 200 unique ids, every one unsolved at the time of
     writing, every one present in data/scored.in and in the official manifest
  3  bench/train424.txt is exactly the 424 training ids, and data/train.in
     agrees with training_424.json on every initial relator
  4  all 424 published training paths replay with the official verifier, and
     their work, peak length and certificate hash match the published record
  5  the official verifier CLI accepts a submission built from those 424 paths
     with exit code 0
  6  the harness records solved = 1 for a good path and solved = 0 for a
     truncated one, on both id sets
"""

import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

BENCH = Path(__file__).resolve().parent
sys.path.insert(0, str(BENCH))

import run as H  # noqa: E402

FAILS = []


def check(name, cond, detail=""):
    if cond:
        print(f"  ok    {name}")
    else:
        print(f"  FAIL  {name}  {detail}")
        FAILS.append(name)


def main() -> int:
    root = H.ROOT
    print(f"root = {root}")

    print("\n[1] sample200 reproduces from its recipe")
    unsolved = [ln.split("\t")[0] for ln in
                (root / "runs/unsolved.in").read_text().splitlines() if ln.strip()]
    again = H.draw_sample(unsolved, 200, 20261104)
    have = H.read_ids(BENCH / "sample200.txt")
    check("regenerated sample equals bench/sample200.txt", again == have,
          f"first difference at {next((i for i, (a, b) in enumerate(zip(again, have)) if a != b), None)}")
    check("sample200 has 200 ids", len(have) == 200, f"got {len(have)}")
    check("sample200 ids are unique", len(set(have)) == len(have))

    print("\n[2] sample200 is a frozen subset of the unsolved scored pool")
    check("every sample id is in runs/unsolved.in", set(have) <= set(unsolved))
    best = {ln.split("\t")[0] for ln in
            (root / "runs/best.tsv").read_text().splitlines()[1:] if ln.strip()}
    newly = sorted(set(have) & best)
    if newly:
        print(f"  WARN  {len(newly)} sample ids are now solved in runs/best.tsv: {newly[:5]}")
        print("        the list is frozen on purpose, so keep using it, but a solve")
        print("        rate measured against it no longer starts from zero")
    else:
        print("  ok    no sample id is solved in runs/best.tsv, so the floor is zero")
    scored = {ln.split("\t")[0] for ln in
              (root / "data/scored.in").read_text().splitlines() if ln.strip()}
    check("every sample id is in data/scored.in", set(have) <= scored)
    frozen = BENCH / "sample200_frozen.csv"
    check("bench/sample200_frozen.csv exists", frozen.is_file())
    if frozen.is_file():
        frows = [ln.split(",") for ln in frozen.read_text().splitlines()
                 if ln.strip() and not ln.startswith("#") and not ln.startswith("id,")]
        check("the frozen file records exactly these 200 ids",
              [r[0] for r in frows] == have, f"{len(frows)} rows")
        scored_in = H.read_in_file(root / "data/scored.in")
        want = [(i, sum(len(w) for w in scored_in[i]) if i in scored_in else -1) for i in have]
        check("the frozen total relator lengths match the manifest",
              [(r[0], int(r[1])) for r in frows] == want)
    scored_in = H.read_in_file(root / "data/scored.in")
    man = json.loads(H.MANIFEST.read_text())
    ac = {c["challenge_id"]: tuple(tuple(r) for r in c["initial_relators"])
          for c in man["challenges"] if c["move_spec_version"] == H.MOVE_SPEC}
    check("data/scored.in and the manifest agree on the id set", set(scored_in) == set(ac),
          f"{len(set(scored_in) ^ set(ac))} ids differ")
    mism = [i for i in ac if tuple(scored_in.get(i, ())) != ac[i]]
    check("data/scored.in and the manifest agree on every relator", not mism,
          f"{len(mism)} ids differ, first {mism[:3]}")
    check("unsolved and best partition the scored pool",
          set(unsolved).isdisjoint(best) and (set(unsolved) | best) == scored)

    print("\n[3] train424 is the published training set")
    tr = json.loads(H.TRAINING_JSON.read_text())
    tid = [inst["training_id"] for inst in tr["instances"]]
    have_t = H.read_ids(BENCH / "train424.txt")
    check("bench/train424.txt equals the training json ids", have_t == tid)
    check("train424 has 424 ids", len(have_t) == 424)
    tin = H.read_in_file(root / "data/train.in")
    check("data/train.in has the same ids", set(tin) == set(tid))
    bad = [inst["training_id"] for inst in tr["instances"]
           if tuple(tuple(r) for r in inst["initial_relators"]) != tin.get(inst["training_id"])]
    check("data/train.in relators equal training_424.json", not bad, str(bad[:3]))

    print("\n[4] all 424 published paths replay and match the published record")
    probs = H.load_problems(("train",))
    ok = 0
    bad = []
    for inst in tr["instances"]:
        res = H.replay(probs[inst["training_id"]], inst["moves"])
        good = (res.get("ok") and res["length"] == inst["length"]
                and res["work"] == inst["work"]
                and res["peak_total_relator_length"] == inst["peak_total_relator_length"]
                and res["certificate_hash"] == inst["certificate_hash"])
        if good:
            ok += 1
        else:
            bad.append((inst["training_id"], res))
    check("424 of 424 published training paths replay", ok == 424,
          f"{424 - ok} failed, first {bad[:2]}")

    lens = sorted(i["length"] for i in tr["instances"])
    med = lens[len(lens) // 2]
    check("published training median length is 26", med == 26, f"got {med}")
    check("published training min 7, max 159", (lens[0], lens[-1]) == (7, 159))

    print("\n[5] the official verifier CLI accepts those 424 paths")
    tmp = Path(tempfile.mkdtemp(prefix="benchcheck-", dir=str(BENCH)))
    try:
        sub = tmp / "training.txt"
        sub.write_text("\n".join(
            "%s: %s" % (i["training_id"], json.dumps(i["moves"])) for i in tr["instances"]) + "\n")
        env = dict(__import__("os").environ)
        env["PYTHONPATH"] = str(H.OFFICIAL_TOOLS)
        p = subprocess.run(
            [sys.executable, "-m", "verifier",
             "--manifest", str(H.TRAINING_MANIFEST),
             "--submission", str(sub)],
            cwd=str(root / "upstream"), capture_output=True, text=True, env=env)
        check("official CLI exit code 0", p.returncode == 0,
              f"exit {p.returncode}: {p.stdout[-400:]} {p.stderr[-400:]}")
        rec = json.loads(p.stdout)
        check("official CLI accepted the file", rec.get("accepted") is True)
        check("official CLI reports 424 ok", rec.get("counts", {}).get("ok") == 424
              or sum(1 for r in rec.get("results", []) if r.get("ok")) == 424)
    finally:
        shutil.rmtree(tmp, ignore_errors=True)

    print("\n[6] the harness round trip")
    tmp = Path(tempfile.mkdtemp(prefix="benchrun-", dir=str(BENCH)))
    try:
        ids3 = BENCH / "sample200.txt"
        list3 = tmp / "ids3.txt"
        list3.write_text("\n".join(H.read_ids(ids3)[:3]) + "\n")
        out = tmp / "res.csv"
        paths = tmp / "paths.tsv"
        for meth, expect in (("none", 0), ("published", 0)):
            p = subprocess.run(
                [sys.executable, str(BENCH / "run.py"), "run", "--method", meth,
                 "--ids", str(list3), "--budget", "1", "--out", str(out),
                 "--paths", str(paths), "--no-resume"],
                capture_output=True, text=True)
            check(f"run.py run --method {meth} on sample200 exits 0", p.returncode == 0,
                  p.stderr[-300:])
        rows = H.read_result_file(out)
        check("three rows from each method", len(rows) == 6, f"got {len(rows)}")
        check("control method solves nothing",
              all(r["solved"] == 0 for r in rows if r["method"] == "none"))

        tlist = tmp / "t3.txt"
        tlist.write_text("\n".join(tid[:3]) + "\n")
        out2 = tmp / "res2.csv"
        p = subprocess.run(
            [sys.executable, str(BENCH / "run.py"), "run", "--method", "published",
             "--ids", str(tlist), "--budget", "1", "--out", str(out2),
             "--paths", str(tmp / "p2.tsv"), "--no-resume"],
            capture_output=True, text=True)
        check("run.py run --method published on train424 exits 0", p.returncode == 0,
              p.stderr[-300:])
        rows2 = H.read_result_file(out2)
        check("published method solves all 3 training ids",
              sum(r["solved"] for r in rows2) == 3, str(rows2))

        # a truncated path must be recorded as unsolved, not silently dropped
        bogus = tmp / "bogus.py"
        bogus.write_text(
            "METHOD = {'name': 'bogus', 'solve': lambda ctx: [0, 1]}\n")
        out3 = tmp / "res3.csv"
        p = subprocess.run(
            [sys.executable, str(BENCH / "run.py"), "run", "--method", str(bogus),
             "--ids", str(tlist), "--budget", "1", "--out", str(out3), "--no-resume"],
            capture_output=True, text=True)
        rows3 = H.read_result_file(out3)
        check("a rejected path is recorded as solved 0", all(r["solved"] == 0 for r in rows3),
              str(rows3))
        check("the rejection is warned about on stderr", "WARNING" in p.stderr)
        diag = H.read_result_file(out3)
        check("the run still exits 0", p.returncode == 0, p.stderr[-300:])
    finally:
        shutil.rmtree(tmp, ignore_errors=True)

    print()
    if FAILS:
        print(f"FAILED {len(FAILS)} check(s): {FAILS}")
        return 1
    print("all checks passed")
    return 0


if __name__ == "__main__":
    sys.exit(main())
