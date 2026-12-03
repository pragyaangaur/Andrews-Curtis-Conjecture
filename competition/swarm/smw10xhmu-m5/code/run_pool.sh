#!/bin/bash
# usage: run_all.sh <ids file> <tmax> <depth> <cap> <outprefix> [parallel]
set -u
IDS=$1; TMAX=$2; DEPTH=$3; CAP=$4; OUT=$5; PAR=${6:-2}
runone() {
  M=$1; P=$2; L=$3; LAB=$4
  python3 search.py --mode "$M" --lam "$L" --label "$LAB" --ids "$IDS" --reps 100000 \
      --depth "$DEPTH" --cap "$CAP" --tmax "$TMAX" --policy "$P" \
      --out "${OUT}_${LAB}.tsv" 2>/dev/null
}
export -f runone
export IDS TMAX DEPTH CAP OUT
printf '%s\n' \
  "policy policy_all.npz 0 policyall" \
  "policy policy424.npz 0 policy424" \
  "heurn policy_all.npz 0 heurn" \
  | xargs -P "$PAR" -L 1 bash -c 'runone $0 $1 $2 $3'
echo done
