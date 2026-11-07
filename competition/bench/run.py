#!/usr/bin/env python3
"""Shared measurement harness for the AC discovery search.

One entry point. It takes a method name, an id list, a CPU budget and a seed,
runs the method on every id under that budget, replays every returned path with
the official verifier core, and appends one fixed-format row per id to a CSV:

    method,id,solved,seconds,path_length

`solved` is 1 only when the official verifier accepts the returned path.
`seconds` is CPU time (user + sys) of the child process that ran the method.
`path_length` is the number of ac-r2-v1 move ids, 0 when unsolved.

Subcommands
    run      run a method over an id list and append rows
    summary  read a result CSV and print solve rate, median length, CPU seconds
    ids      regenerate an id list from its documented recipe

A method is a Python file `bench/methods/<name>.py` (or any path passed to
--method) holding a dict

    METHOD = {
        "name": "greedy_restart",
        "kind": "search",                  # free text, for grouping
        "description": "...",
        "solve": solve,                    # see below
    }

and `solve(ctx)` returns a list of move ids that ends exactly on [[1], [2]], or
None on failure. `ctx` carries

    ctx.id        challenge id
    ctx.r0        tuple of ints, first relator, freely reduced
    ctx.r1        tuple of ints, second relator, freely reduced
    ctx.budget    the per-id CPU budget in seconds (float)
    ctx.deadline  time.monotonic() value of the hard kill
    ctx.rng       random.Random seeded from (seed, id), reproducible
    ctx.elapsed()          CPU seconds used so far
    ctx.remaining()        CPU seconds left before the soft deadline
    ctx.out_of_time()      True once the soft deadline has passed

The method should poll ctx.out_of_time() and return what it has. The harness
never trusts a returned path: it replays it, and a path that fails is recorded
as solved = 0 with the reason in the diagnostics file.

Standard library only. Run `python3 bench/run.py ids sample200 --stdout` to see
the sampling recipe, and `python3 bench/check.py` to self-test.
"""

from __future__ import annotations

import argparse
import importlib.util
import json
import os
import random
import resource
import sys
import time
from pathlib import Path

BENCH_DIR = Path(__file__).resolve().parent

CSV_HEADER = "method,id,solved,seconds,path_length"
MOVE_SPEC = "ac-r2-v1"
NUM_MOVES = 14

#: Verifier limits, identical for the scored manifest and the training manifest.
OFFICIAL_LIMITS = {
    "max_path_length": 100000,
    "max_total_relator_length": 10000,
    "max_work": 5000000,
}


# --------------------------------------------------------------------------
# locating the project root and the official data
# --------------------------------------------------------------------------

def find_root() -> Path:
    """Project root, found by walking up for the official verifier manifest."""
    want = Path("upstream/competition/tools/verifier/data/manifest.json")
    starts = []
    if os.environ.get("AC_ROOT"):
        starts.append(Path(os.environ["AC_ROOT"]))
    starts.append(Path.cwd())
    starts.append(BENCH_DIR)
    for base in starts:
        base = base.resolve()
        for p in [base, *base.parents]:
            if (p / want).is_file():
                return p
    raise SystemExit(
        "cannot find the project root (no upstream/competition/tools/verifier/"
        "data/manifest.json above the working directory); set AC_ROOT")


ROOT = find_root()
OFFICIAL_TOOLS = ROOT / "upstream/competition/tools"
MANIFEST = OFFICIAL_TOOLS / "verifier/data/manifest.json"
TRAINING_JSON = ROOT / "upstream/competition/examples/training_424.json"
TRAINING_MANIFEST = ROOT / "upstream/competition/examples/training_manifest.json"

if str(OFFICIAL_TOOLS) not in sys.path:
    sys.path.insert(0, str(OFFICIAL_TOOLS))

from verifier import core as official_core  # noqa: E402


# --------------------------------------------------------------------------
# problems and replay
# --------------------------------------------------------------------------

def load_problems(which=("ac", "train")) -> dict:
    """id -> challenge dict with initial_relators, target_relators, move spec."""
    out = {}
    if "ac" in which:
        man = json.loads(MANIFEST.read_text())
        for ch in man["challenges"]:
            if ch["move_spec_version"] != MOVE_SPEC:
                continue
            if ch.get("scored", True) is False:
                continue
            out[ch["challenge_id"]] = {
                "challenge_id": ch["challenge_id"],
                "initial_relators": ch["initial_relators"],
                "target_relators": ch["target_relators"],
                "move_spec_version": ch["move_spec_version"],
            }
    if "train" in which:
        tr = json.loads(TRAINING_JSON.read_text())
        for inst in tr["instances"]:
            out[inst["training_id"]] = {
                "challenge_id": inst["training_id"],
                "initial_relators": inst["initial_relators"],
                "target_relators": inst["target_relators"],
                "move_spec_version": inst["move_spec_version"],
            }
    return out


def replay(problem: dict, moves) -> dict:
    """Replay with the official verifier core. Returns its result dict."""
    return official_core.verify(problem, moves, MOVE_SPEC, OFFICIAL_LIMITS)


# --------------------------------------------------------------------------
# id lists
# --------------------------------------------------------------------------

def read_ids(path) -> list:
    ids = []
    for line in Path(path).read_text().splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        ids.append(line.split()[0])
    return ids


def read_in_file(path) -> dict:
    """data/*.in: id<TAB>comma list<TAB>comma list."""
    out = {}
    for line in Path(path).read_text().splitlines():
        if not line.strip() or line.startswith("#"):
            continue
        parts = line.split("\t")
        rels = [tuple(int(x) for x in p.split(",") if x) for p in parts[1:3]]
        out[parts[0]] = tuple(rels)
    return out


def draw_sample(ids, n: int, seed: int) -> list:
    """Partial Fisher-Yates over the sorted population, random.Random(seed).

    The recipe, so that it can be reproduced in any language: sort the unique
    ids; with a Mersenne Twister seeded by `seed`, for i = 0 .. n-1 draw
    j uniformly from [i, len(population)), swap positions i and j; return the
    first n entries, sorted.
    """
    pop = sorted(set(ids))
    rng = random.Random(seed)
    for i in range(n):
        j = rng.randrange(i, len(pop))
        pop[i], pop[j] = pop[j], pop[i]
    return sorted(pop[:n])


# --------------------------------------------------------------------------
# methods
# --------------------------------------------------------------------------

def _solve_none(ctx):
    return None


_PUBLISHED_CACHE = {}


def _solve_published(ctx):
    if not _PUBLISHED_CACHE:
        tr = json.loads(TRAINING_JSON.read_text())
        for inst in tr["instances"]:
            _PUBLISHED_CACHE[inst["training_id"]] = list(inst["moves"])
    return _PUBLISHED_CACHE.get(ctx.id)


BUILTINS = {
    "none": {
        "name": "none",
        "kind": "control",
        "description": "returns no path; the zero-solve control row",
        "solve": _solve_none,
    },
    "published": {
        "name": "published",
        "kind": "baseline",
        "description": "the published training path for ms-train-* ids, None "
                       "elsewhere; the published training baseline",
        "solve": _solve_published,
    },
}


def load_method(spec: str) -> dict:
    if spec in BUILTINS:
        return dict(BUILTINS[spec])
    p = Path(spec)
    if p.suffix == ".py" and p.is_file():
        path = p.resolve()
    else:
        path = (BENCH_DIR / "methods" / (spec + ".py")).resolve()
        if not path.is_file():
            known = sorted(set(BUILTINS) |
                           {q.stem for q in (BENCH_DIR / "methods").glob("*.py")})
            raise SystemExit(f"no method {spec!r}; known methods: {', '.join(known)}")
    modname = "bench_method_" + path.stem
    m = importlib.util.spec_from_file_location(modname, path)
    mod = importlib.util.module_from_spec(m)
    sys.modules[modname] = mod
    m.loader.exec_module(mod)
    if not hasattr(mod, "METHOD"):
        raise SystemExit(f"{path} has no METHOD dict")
    meth = dict(mod.METHOD)
    meth.setdefault("name", path.stem)
    meth.setdefault("kind", "")
    meth.setdefault("description", "")
    if not callable(meth.get("solve")):
        raise SystemExit(f"{path}: METHOD['solve'] is not callable")
    meth["source"] = str(path)
    return meth


# --------------------------------------------------------------------------
# execution, one forked child per id
# --------------------------------------------------------------------------

class Ctx:
    __slots__ = ("id", "r0", "r1", "budget", "deadline", "rng", "_t0")

    def __init__(self, pid, r0, r1, budget, deadline, rng):
        self.id = pid
        self.r0 = r0
        self.r1 = r1
        self.budget = budget
        self.deadline = deadline
        self.rng = rng
        self._t0 = time.process_time()

    def elapsed(self):
        return time.process_time() - self._t0

    def remaining(self):
        return self.budget - self.elapsed()

    def out_of_time(self):
        return self.remaining() <= 0.0 or time.monotonic() > self.deadline

    def __repr__(self):
        return f"<ctx {self.id} budget={self.budget}>"


def seed_for(seed: int, pid: str) -> int:
    h = 1469598103934665603
    for ch in pid.encode():
        h = ((h ^ ch) * 1099511628211) & ((1 << 64) - 1)
    return (h ^ ((seed & ((1 << 64) - 1)) * 0x9E3779B97F4A7C15)) & ((1 << 64) - 1)


def _child(solve, ctx, conn):
    try:
        res = solve(ctx)
        if res is None:
            conn.send(("no_path", None))
        elif isinstance(res, (list, tuple)):
            conn.send(("ok", [int(x) for x in res]))
        else:
            conn.send(("bad_return", f"returned {type(res).__name__}, want list or None"))
    except BaseException as exc:  # noqa: BLE001 - the harness must survive
        import traceback
        conn.send(("raised", f"{type(exc).__name__}: {exc}\n" + traceback.format_exc()[-1500:]))
    finally:
        conn.close()


def run_one(meth: dict, pid: str, problem: dict, budget: float, seed: int,
            hard_factor: float = 3.0, hard_slack: float = 2.0) -> dict:
    """Run one method on one id in a forked child, killed after the hard limit."""
    import multiprocessing as mp

    r0 = tuple(problem["initial_relators"][0])
    r1 = tuple(problem["initial_relators"][1])
    ctx = Ctx(pid, r0, r1, budget, time.monotonic() + hard_factor * budget + hard_slack,
              random.Random(seed_for(seed, pid)))
    mctx = mp.get_context("fork")
    recv, send = mctx.Pipe(duplex=False)
    before = resource.getrusage(resource.RUSAGE_CHILDREN)
    proc = mctx.Process(target=_child, args=(meth["solve"], ctx, send))
    t_wall = time.monotonic()
    proc.start()
    send.close()
    status, payload = "killed", "no result and no timeout"
    timed_out = False
    if recv.poll(hard_factor * budget + hard_slack):
        try:
            status, payload = recv.recv()
        except EOFError:
            status, payload = "killed", "child exited without sending a result"
    else:
        timed_out = True
        status, payload = "timeout", "exceeded the hard wall limit"
    proc.join(timeout=1.0)
    if proc.is_alive():
        proc.terminate()
        proc.join(timeout=5.0)
        if proc.is_alive():
            proc.kill()
            proc.join()
    recv.close()
    after = resource.getrusage(resource.RUSAGE_CHILDREN)
    cpu = (after.ru_utime - before.ru_utime) + (after.ru_stime - before.ru_stime)

    out = {"id": pid, "seconds": round(cpu, 3), "wall": round(time.monotonic() - t_wall, 3),
           "solved": 0, "path_length": 0, "status": status, "timed_out": timed_out,
           "detail": "", "path": None}
    if status == "no_path":
        return out
    if status != "ok":
        out["detail"] = payload if isinstance(payload, str) else str(payload)
        return out
    res = replay(problem, payload)
    if res.get("ok"):
        out["solved"] = 1
        out["path_length"] = res["length"]
        out["path"] = payload
        out["status"] = "solved"
    else:
        out["status"] = "unverified"
        out["detail"] = json.dumps({k: v for k, v in res.items() if k != "certificate_hash"})
    return out


# --------------------------------------------------------------------------
# result files
# --------------------------------------------------------------------------

def ensure_header(path: Path):
    path.parent.mkdir(parents=True, exist_ok=True)
    if not path.exists() or path.stat().st_size == 0:
        path.write_text(CSV_HEADER + "\n")


def append_row(path: Path, method: str, row: dict):
    line = "%s,%s,%d,%.3f,%d\n" % (method, row["id"], row["solved"],
                                   row["seconds"], row["path_length"])
    fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_APPEND, 0o644)
    try:
        os.write(fd, line.encode())
    finally:
        os.close(fd)


def read_done(path: Path, method: str) -> set:
    done = set()
    if not path.exists():
        return done
    for line in path.read_text().splitlines():
        line = line.strip()
        if not line or line.startswith("method,"):
            continue
        p = line.split(",")
        if len(p) >= 2 and p[0] == method:
            done.add(p[1])
    return done


def read_result_file(path: Path) -> list:
    rows = []
    if not path.exists():
        return rows
    for line in path.read_text().splitlines():
        line = line.strip()
        if not line or line.startswith("method,"):
            continue
        p = line.split(",")
        if len(p) < 5:
            raise SystemExit(f"{path}: malformed row {line!r}")
        rows.append({"method": p[0], "id": p[1], "solved": int(p[2]),
                     "seconds": float(p[3]), "path_length": int(p[4])})
    return rows


def append_paths(path: Path, method: str, rows):
    """Write solved paths as a TSV with the runs/best.tsv column layout."""
    path.parent.mkdir(parents=True, exist_ok=True)
    new = not path.exists() or path.stat().st_size == 0
    with path.open("a") as fh:
        if new:
            fh.write("id\tlength\tmethod\tproven_optimal\tpath\n")
        for r in rows:
            if r.get("solved") and r.get("path") is not None:
                fh.write("%s\t%d\t%s\tno\t%s\n" % (r["id"], r["path_length"],
                                                   method, json.dumps(r["path"])))


# --------------------------------------------------------------------------
# statistics
# --------------------------------------------------------------------------

def median(xs):
    if not xs:
        return 0.0
    s = sorted(xs)
    n = len(s)
    return s[n // 2] if n % 2 else 0.5 * (s[n // 2 - 1] + s[n // 2])


def summarise(rows, expected=None) -> dict:
    n = expected if expected is not None else len(rows)
    solved = [r for r in rows if r["solved"]]
    lengths = [r["path_length"] for r in solved]
    secs = [r["seconds"] for r in rows]
    return {
        "attempts": len(rows),
        "expected": n,
        "solved": len(solved),
        "solve_rate": (len(solved) / n) if n else 0.0,
        "median_length": median(lengths),
        "mean_length": (sum(lengths) / len(lengths)) if lengths else 0.0,
        "min_length": min(lengths) if lengths else 0,
        "max_length": max(lengths) if lengths else 0,
        "total_cpu": round(sum(secs), 1),
        "median_cpu": round(median(secs), 3),
        "cpu_per_solved": round(sum(secs) / len(solved), 3) if solved else 0.0,
    }


def format_summary(s: dict) -> str:
    return ("attempts=%(attempts)d/%(expected)d solved=%(solved)d "
            "rate=%(solve_rate).3f median_len=%(median_length)g "
            "mean_len=%(mean_length).1f range=[%(min_length)d,%(max_length)d] "
            "cpu=%(total_cpu).1fs median_cpu=%(median_cpu).3fs "
            "cpu_per_solved=%(cpu_per_solved).3fs" % s)


# --------------------------------------------------------------------------
# subcommands
# --------------------------------------------------------------------------

def cmd_run(a) -> int:
    meth = load_method(a.method)
    name = a.as_method or meth["name"]
    ids = read_ids(a.ids)
    if a.limit:
        ids = ids[:a.limit]
    need = tuple(sorted({"train" if pid.startswith("ms-train-") else "ac" for pid in ids}))
    problems = load_problems(need)
    missing = [i for i in ids if i not in problems]
    if missing:
        raise SystemExit(f"{len(missing)} ids not in the manifests, first: {missing[:5]}")

    out = Path(a.out)
    ensure_header(out)
    diag = Path(a.diag) if a.diag else out.with_suffix(".diag.jsonl")
    todo = ids if a.no_resume else [i for i in ids if i not in read_done(out, name)]
    print(f"# method={name} kind={meth.get('kind','')} budget={a.budget}s seed={a.seed} "
          f"ids={len(ids)} todo={len(todo)} jobs={a.jobs}", file=sys.stderr)
    if not todo:
        print("# nothing to do: every row is already present", file=sys.stderr)
        return 0

    t0 = time.time()
    acc = []

    def handle(res):
        append_row(out, name, res)
        diag.parent.mkdir(parents=True, exist_ok=True)
        rec = {k: v for k, v in res.items() if k != "path"}
        rec.update({"method": name, "budget": a.budget, "seed": a.seed})
        with diag.open("a") as fh:
            fh.write(json.dumps(rec) + "\n")
        acc.append(res)
        if res["solved"]:
            append_paths(Path(a.paths), name, [res])
        if res["status"] == "unverified":
            print(f"# WARNING {res['id']}: the verifier rejects the returned path: "
                  f"{res['detail']}", file=sys.stderr)
        if a.verbose:
            print(f"  {res['id']:<16} {res['status']:<11} len={res['path_length']:<5} "
                  f"cpu={res['seconds']:.3f}s", file=sys.stderr)

    if a.jobs <= 1:
        for pid in todo:
            handle(run_one(meth, pid, problems[pid], a.budget, a.seed, a.hard_factor))
    else:
        # A private pool of non-daemonic workers: a daemonic pool worker cannot
        # fork the per-id child, and the per-id child is what enforces the budget.
        import multiprocessing as mp
        from queue import Empty
        mctx = mp.get_context("fork")
        q = mctx.Queue()
        chunks = [todo[i::a.jobs] for i in range(a.jobs)]
        procs = [mctx.Process(target=_chunk_worker,
                              args=(meth, c, problems, a.budget, a.seed, a.hard_factor, q))
                 for c in chunks if c]
        for p in procs:
            p.start()
        wall_cap = (a.hard_factor * a.budget + 5.0) * max(len(c) for c in chunks) + 30.0
        stop = time.monotonic() + wall_cap
        got = 0
        while got < len(todo) and time.monotonic() < stop:
            try:
                handle(q.get(timeout=max(1.0, stop - time.monotonic())))
                got += 1
            except Empty:
                break
        for p in procs:
            p.join(timeout=5.0)
            if p.is_alive():
                p.terminate()
                p.join(timeout=5.0)
        q.close()
        if got < len(todo):
            print(f"# WARNING only {got} of {len(todo)} results came back; "
                  f"re-run to resume the rest", file=sys.stderr)
    print(f"# ran {len(acc)} ids in {time.time() - t0:.1f}s wall", file=sys.stderr)
    print(format_summary(summarise(acc)), file=sys.stderr)
    return 0


def _chunk_worker(meth, chunk, problems, budget, seed, hard_factor, q):
    for pid in chunk:
        q.put(run_one(meth, pid, problems[pid], budget, seed, hard_factor))


# --------------------------------------------------------------------------
# merge gate: re-verify a path file with the official verifier
# --------------------------------------------------------------------------

def load_path_rows(path: Path) -> list:
    """Read a path file in runs/best.tsv layout, or `id<TAB>[moves]`."""
    out = []
    for i, line in enumerate(path.read_text().splitlines()):
        if not line.strip() or line.startswith("#"):
            continue
        if i == 0 and line.startswith("id\t"):
            continue
        parts = line.split("\t")
        if len(parts) >= 5:
            out.append({"id": parts[0], "length": int(parts[1]), "method": parts[2],
                        "proven_optimal": parts[3], "path": json.loads(parts[4])})
        elif len(parts) == 2:
            moves = json.loads(parts[1])
            out.append({"id": parts[0], "length": len(moves), "method": "",
                        "proven_optimal": "", "path": moves})
        else:
            raise SystemExit(f"{path}:{i+1}: not a paths TSV row: {line[:80]!r}")
    return out


def cmd_verify(a) -> int:
    rows = load_path_rows(Path(a.paths))
    need = tuple(sorted({"train" if r["id"].startswith("ms-train-") else "ac"
                         for r in rows}))
    problems = load_problems(need) if need else {}
    ok = 0
    bad = []
    for r in rows:
        prob = problems.get(r["id"])
        if prob is None:
            bad.append((r["id"], "not in the manifests"))
            continue
        res = replay(prob, r["path"])
        if not res.get("ok"):
            bad.append((r["id"], {k: v for k, v in res.items() if k != "certificate_hash"}))
        elif res["length"] != r["length"]:
            bad.append((r["id"], f"length column {r['length']} but replay gives {res['length']}"))
        else:
            ok += 1
    print(f"verified {ok} of {len(rows)} paths from {a.paths}")
    for pid, why in bad[:20]:
        print(f"  FAIL {pid}: {why}")
    if len(bad) > 20:
        print(f"  ... and {len(bad) - 20} more")
    return 0 if not bad else 1


def cmd_summary(a) -> int:
    rows = read_result_file(Path(a.out))
    ids = read_ids(a.ids) if a.ids else None
    methods = a.method or sorted({r["method"] for r in rows})
    for m in methods:
        sel = [r for r in rows if r["method"] == m]
        if ids is not None:
            keep = set(ids)
            sel = [r for r in sel if r["id"] in keep]
            if not sel and not a.method:
                continue
            if a.fill:
                have = {r["id"] for r in sel}
                for pid in ids:
                    if pid not in have:
                        sel.append({"method": m, "id": pid, "solved": 0,
                                    "seconds": 0.0, "path_length": 0})
        if not sel:
            continue
        print(f"{m:<22} " + format_summary(summarise(sel, len(ids) if ids else None)))
    return 0


def cmd_ids(a) -> int:
    if a.what == "sample200":
        unsolved = [line.split("\t")[0] for line in
                    (ROOT / "runs/unsolved.in").read_text().splitlines() if line.strip()]
        got = draw_sample(unsolved, 200, 20261104)
        population = "runs/unsolved.in"
    elif a.what == "train424":
        tr = json.loads(TRAINING_JSON.read_text())
        got = [inst["training_id"] for inst in tr["instances"]]
        population = "upstream/competition/examples/training_424.json"
    else:
        raise SystemExit("unknown id list")
    text = "\n".join(got) + "\n"
    if a.stdout:
        sys.stdout.write(text)
        return 0
    dest = BENCH_DIR / (a.what + ".txt")
    dest.write_text(text)
    print(f"wrote {dest} ({len(got)} ids)", file=sys.stderr)

    # Freeze the list with the one intrinsic covariate per id, so that a later
    # change to runs/unsolved.in or runs/best.tsv is visible as a difference
    # instead of silently moving the benchmark.
    rels = {}
    rels.update(read_in_file(ROOT / "data/scored.in"))
    rels.update(read_in_file(ROOT / "data/train.in"))
    frozen = dest.with_name(a.what + "_frozen.csv")
    lines = ["# frozen from %s at the time this list was made" % population,
             "id,total_initial_relator_length"]
    for pid in got:
        r = rels.get(pid)
        lines.append("%s,%d" % (pid, sum(len(w) for w in r) if r else -1))
    frozen.write_text("\n".join(lines) + "\n")
    print(f"wrote {frozen}", file=sys.stderr)
    return 0


def main(argv=None) -> int:
    p = argparse.ArgumentParser(description="shared AC benchmark harness")
    sub = p.add_subparsers(dest="cmd", required=True)

    r = sub.add_parser("run", help="run a method over an id list")
    r.add_argument("--method", required=True)
    r.add_argument("--as-method", default=None,
                   help="name written in the CSV (default METHOD['name'])")
    r.add_argument("--ids", required=True)
    r.add_argument("--budget", type=float, default=5.0,
                   help="per-id CPU budget in seconds (default 5)")
    r.add_argument("--seed", type=int, default=0)
    r.add_argument("--out", required=True, help="result CSV, appended")
    r.add_argument("--paths", default=None,
                   help="TSV of solved paths, runs/best.tsv column layout")
    r.add_argument("--diag", default=None, help="JSONL diagnostics")
    r.add_argument("--jobs", type=int, default=1)
    r.add_argument("--limit", type=int, default=0)
    r.add_argument("--hard-factor", type=float, default=3.0,
                   help="hard wall kill at budget*this + 2s")
    r.add_argument("--no-resume", action="store_true")
    r.add_argument("--verbose", action="store_true")
    r.set_defaults(func=cmd_run)

    s = sub.add_parser("summary", help="solve rate, median length, CPU seconds")
    s.add_argument("--out", required=True)
    s.add_argument("--ids", default=None)
    s.add_argument("--method", action="append", default=None)
    s.add_argument("--fill", action="store_true",
                   help="count ids with no row as unsolved attempts")
    s.set_defaults(func=cmd_summary)

    i = sub.add_parser("ids", help="regenerate an id list")
    i.add_argument("what", choices=["sample200", "train424"])
    i.add_argument("--stdout", action="store_true")
    i.set_defaults(func=cmd_ids)

    v = sub.add_parser("verify", help="re-verify a paths TSV as a merge gate")
    v.add_argument("--paths", required=True)
    v.set_defaults(func=cmd_verify)

    a = p.parse_args(argv)
    return a.func(a)


if __name__ == "__main__":
    sys.exit(main())
