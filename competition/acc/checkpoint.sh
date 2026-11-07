#!/bin/bash
# Rebuild the submission end to end from whatever is on disk.
#
# Order matters: merge any finished output into runs/best.tsv (which re-runs the
# official verifier on every path), rebuild the part files from the table, build
# scoring-only deltas, then regenerate the two receipts from the files as they
# now stand.  Every step is idempotent, so running this twice in a row is safe.
set -euo pipefail
cd "$(dirname "$0")/.."

export MERGE_FAST=1

echo "== merge        $(date -u)"
python3 acc/merge_best.py

echo "== parts        $(date -u)"
python3 acc/build_parts.py

echo "== delta        $(date -u)"
python3 acc/delta2.py

echo "== receipts     $(date -u)"
python3 acc/verify_md.py

echo "== today        $(date -u)"
python3 acc/today2.py

echo "== table"
wc -l runs/best.tsv
echo "== delta files"
ls -1 submission/delta | wc -l
echo "== checkpoint done $(date -u)"
