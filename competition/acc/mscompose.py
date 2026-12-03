"""Compose a full scored path for a Miller-Schupp id from three pieces.

  conv        scored stored state  -> classical Q(n, w)      (m8, ms607.tsv)
  M           classical Q(n, w)    -> training state of (1,w) (eng pair output)
  certified   training state (1,w) -> the AC target           (training_424.json)

The result is a competition path from the scored presentation to (x, y), checked
move by move against the official core before it is written.
"""
import json
import sys

sys.path.insert(0, "upstream/competition/tools")
from verifier import core

ROOT = "upstream/competition/examples/training_424.json"


def load():
    rows = {}
    for l in open(".ultramath/smw3oz0yy/m8/work/ms607.tsv"):
        p = l.rstrip("\n").split("\t")
        if p[0] == "id":
            continue
        rows[p[0]] = {"status": p[1], "n": int(p[3]), "w": p[4],
                      "conv": p[7], "c0": p[8], "c1": p[9], "s0": p[10], "s1": p[11]}
    return rows


def training_paths():
    out = {}
    for inst in json.load(open(ROOT))["instances"]:
        out[(inst["n"], " ".join(str(x) for x in inst["w_vector"]))] = inst["moves"]
    return out


def main():
    eng = sys.argv[1] if len(sys.argv) > 1 else "runs/ms32_d20.txt"
    ms = load()
    tp = training_paths()
    steps = {}
    for l in open(eng):
        p = l.rstrip("\n").split("\t")
        if len(p) < 6 or p[1] in ("-1", "-2", "-3", "NEEDFIELDS", "PARSE"):
            continue
        mv = [int(x) for x in p[5].split()] if p[5].strip() else []
        steps[p[0]] = mv
    print("engine steps available:", len(steps))

    good, bad = [], 0
    for cid, mv in steps.items():
        r = ms[cid]
        key = (1, r["w"])
        if key not in tp:
            bad += 1
            continue
        conv = [int(x) for x in r["conv"].split(",")] if r["conv"] else []
        full = conv + mv + list(tp[key])
        s = ((int(x) for x in r["s0"].split(",")), )
        s = (tuple(int(x) for x in r["s0"].split(",") if x != ""),
             tuple(int(x) for x in r["s1"].split(",") if x != ""))
        for m in full:
            s = core.apply_move(s, m)
        if s == ((1,), (2,)):
            good.append((cid, r["status"], full))
        else:
            bad += 1
            print("  compose failed:", cid, r["status"], "final", s[:1])
    print("composed and verified: %d, failed: %d" % (len(good), bad))
    op = [g for g in good if g[1] == "open"]
    print("  of which open-set ids:", len(op))
    with open("runs/ms_composed.out", "w") as f:
        for cid, status, full in good:
            f.write("%s\t%d\t0\t[%s]\t-\t%s\n" % (cid, len(full), ",".join(map(str, full)), status))
    return 0


if __name__ == "__main__":
    sys.exit(main())
