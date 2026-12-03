#!/usr/bin/env bash
# Reproduce every number in this direction's report, in order, with exit codes.
# Run from the project root as: bash .ultramath/smw10xhmu/m1/bench/reproduce.sh
# or from this directory as:  bash bench/reproduce.sh
# Nothing is uploaded, no git command is run, and no file outside bench/ is written.
#
# The two smoke_greedy runs cost about four minutes of one core the first time.
# Result rows are appended and resumed, so a second run of this script is fast:
# the harness reports "nothing to do" for ids already recorded.

set -u
HERE=$(cd "$(dirname "$0")" && pwd)
ROOT=$HERE
while [ ! -d "$ROOT/upstream/competition" ]; do
  ROOT=$(dirname "$ROOT")
  if [ "$ROOT" = "/" ]; then echo "cannot find the project root" >&2; exit 1; fi
done
cd "$ROOT" || exit 1
B=${HERE#"$ROOT"/}

run() {
  echo "\$ $*"
  "$@"
  echo "exit=$?"
  echo
}

echo "# project root: $PWD"
echo "# python: $(python3 -V 2>&1)"
echo

echo "## M1 regenerate both id lists"
run python3 "$B/run.py" ids sample200
run python3 "$B/run.py" ids train424

echo "## M2 harness and id list self-test"
run python3 "$B/check.py"

echo "## M3 published training baseline: all 424 published paths through the harness"
run python3 "$B/run.py" run --method published --ids "$B/train424.txt" --budget 1 \
    --seed 0 --out "$B/results/baseline.csv" --paths "$B/results/published.tsv"

echo "## M4 no published path exists for a scored id, so the sample floor is the control"
run python3 "$B/run.py" run --method none --ids "$B/sample200.txt" --budget 0.2 \
    --seed 20261104 --out "$B/results/baseline.csv"
run python3 "$B/run.py" run --method published --ids "$B/sample200.txt" --budget 0.2 \
    --seed 20261104 --out "$B/results/baseline.csv"
run python3 "$B/run.py" run --method none --ids "$B/train424.txt" --budget 0.2 \
    --seed 20261104 --out "$B/results/baseline.csv"

echo "## M5 smoke method on the sample, two workers"
run python3 "$B/run.py" run --method smoke_greedy --ids "$B/sample200.txt" --budget 0.2 \
    --seed 20261104 --out "$B/results/smoke.csv" --paths "$B/results/smoke_paths.tsv" --jobs 2

echo "## M6 smoke method on the training set, two workers"
run python3 "$B/run.py" run --method smoke_greedy --ids "$B/train424.txt" --budget 0.2 \
    --seed 20261104 --out "$B/results/smoke.csv" --paths "$B/results/smoke_paths.tsv" --jobs 2

echo "## M7 the three tables"
run python3 "$B/run.py" summary --out "$B/results/baseline.csv" --ids "$B/train424.txt"
run python3 "$B/run.py" summary --out "$B/results/baseline.csv" --ids "$B/sample200.txt"
run python3 "$B/run.py" summary --out "$B/results/smoke.csv" --ids "$B/train424.txt"
run python3 "$B/run.py" summary --out "$B/results/smoke.csv" --ids "$B/sample200.txt"

echo "## M8 merge gate: every path currently in runs/best.tsv, re-verified"
run python3 "$B/run.py" verify --paths runs/best.tsv

echo "## M9 is the sample representative of the pool it came from"
run python3 "$B/sample_stats.py"
run python3 "$B/sample_stats.py" --ids "$B/train424.txt" --from-file data/train.in

echo "## M10 the official verifier CLI on the 424 published paths"
TMPD=$B/results/verify424.txt
python3 - "$TMPD" <<'PY'
import json, sys
tr = json.load(open("upstream/competition/examples/training_424.json"))
with open(sys.argv[1], "w") as fh:
    for i in tr["instances"]:
        fh.write("%s: %s\n" % (i["training_id"], json.dumps(i["moves"])))
PY
PYTHONPATH=upstream/competition/tools python3 -m verifier \
    --manifest upstream/competition/examples/training_manifest.json \
    --submission "$TMPD" > "$B/results/verify424.json"
echo "official verifier exit=$?"
python3 - "$B/results/verify424.json" <<'PY'
import json, sys
d = json.load(open(sys.argv[1]))
print("accepted=%s ok=%d of %d" % (d.get("accepted"), sum(1 for r in d.get("results", []) if r.get("ok")), len(d.get("results", []))))
PY
echo
echo "## done"
