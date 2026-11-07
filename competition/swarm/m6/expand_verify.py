"""Turn S-move sequences into ac-r2-v1 paths, expand, and check them.

Writes a submission file and a TSV of (id, s_moves, path_length, work).
Replays every path with the official verifier core and enforces the same
limits the official verifier enforces."""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, "/workspace/nucleus/work/projects/p-412f6dd3641848eaad4bbd59bf746fae/repo/upstream/competition/tools")
from verifier.core import apply_move as OFF_APPLY, free_reduce as OFF_FR

import sm_expand as E
from sm_core import free_reduce, enc

ROOT = "/workspace/nucleus/work/projects/p-412f6dd3641848eaad4bbd59bf746fae/repo"
LIMITS = {"max_path_length": 100000, "max_total_relator_length": 10000,
          "max_work": 5000000}


_CACHE = {}


def _load():
    if not _CACHE:
        man = json.load(open(ROOT + "/upstream/competition/tools/verifier/data/manifest.json"))
        for c in man["challenges"]:
            _CACHE[c["challenge_id"]] = c["initial_relators"]
        tr = json.load(open(ROOT + "/upstream/competition/examples/training_424.json"))
        for i in tr["instances"]:
            _CACHE[i["training_id"]] = i["initial_relators"]
    return _CACHE


def relators_of(cid):
    r = _load().get(cid)
    if r is None:
        raise SystemExit("unknown %r" % cid)
    return r


def to_tuple(w):
    m = (1, -1, 2, -2)
    return tuple(m[b] for b in w)


def check(cid, rel, path):
    """Official-core replay with the official limits."""
    st = (tuple(rel[0]), tuple(rel[1]))
    work = sum(len(w) for w in st)
    for k, mid in enumerate(path):
        if len(path) > LIMITS["max_path_length"]:
            return ("E_PATH_TOO_LONG", k, work)
        if not isinstance(mid, int) or not (0 <= mid <= 13):
            return ("E_BAD_MOVE_ID", k, work)
        st = OFF_APPLY(st, mid)
        tot = sum(len(w) for w in st)
        if tot > LIMITS["max_total_relator_length"]:
            return ("E_LENGTH_LIMIT", k, work)
        work += tot
        if work > LIMITS["max_work"]:
            return ("E_WORK_BUDGET", k, work)
    if st != ((1,), (2,)):
        return ("E_NOT_TARGET", None, work)
    return (None, None, work)


def main():
    src = sys.argv[1]
    out_sub = sys.argv[2]
    out_tsv = sys.argv[3]
    rows = []
    lines = []
    bad = 0
    for ln in open(src):
        rec = json.loads(ln)
        cid = rec["id"]
        rel = relators_of(cid)
        params = [tuple(p) for p in rec["params"]]
        path = E.full_path(rel, params)
        if path is None:
            rows.append((cid, len(params), -1, -1, "NO_GOAL"))
            bad += 1
            continue
        code, k, work = check(cid, rel, path)
        if code is not None:
            rows.append((cid, len(params), len(path), work, code))
            bad += 1
            continue
        rows.append((cid, len(params), len(path), work, "ok"))
        lines.append("%s: %s\n" % (cid, json.dumps(path)))
    with open(out_sub, "w") as f:
        f.writelines(lines)
    with open(out_tsv, "w") as f:
        for r in rows:
            f.write("%s\t%d\t%d\t%d\t%s\n" % r)
    print("expanded %d, failed %d" % (len(rows) - bad, bad))


if __name__ == "__main__":
    main()
