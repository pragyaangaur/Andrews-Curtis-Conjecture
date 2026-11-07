# ACC-Discovery-Private

This is the private working repository for an entry to the Andrews-Curtis Conjecture Challenge of the SAIR Foundation and Caltech. It holds the solution paths, the submission files and the full report, so it must stay private until the competition deadline of 30 November 2026, end of day Anywhere on Earth. The public repository Andrews-Curtis-Swarm holds the code, the Lean proofs and the paper, with no paths and no list of solved ids.

## Layout

`runs/best.tsv` is the single source of truth. It has one verified path per solved id, with its length, the method that found it and whether the length is proven optimal. `submission/ac/` and `submission/stable/` hold the part files for upload, at most 500 lines each, and `submission/VERIFY.md` holds the official verifier output for each part file. `submission/UPLOAD_PLAN.md` and `submission/UPLOAD_LOG.md` track what has been uploaded.

`acc/` holds the search engine and the scripts that merge, shorten and package paths. `swarm/` holds the independent checks and searches, one folder per member, and `referee/` holds the referee reports, including the disjoint-ball proofs that 32 lengths are optimal. `lean/` holds the Lean 4 proofs against the official `AC.lean`, `paper/` holds the paper, `notes/` holds the literature dossier and `data/` holds the per-id profile of the scored pool. `REPORT.md` is the full report of the run.

The official repository is expected at `upstream/` and is not tracked here. Clone it from github.com/SAIRcompetition/Andrews-Curtis.

## Checking a part file

```
PYTHONPATH=upstream/competition/tools python3 -m verifier --manifest upstream/competition/tools/verifier/data/manifest.json --submission submission/ac/part-01.txt --pretty
```

An exit code of 0 means every line replayed to its target.

## Publishing

`submission/PUSH_PLAN.md` lists which files may be made public and when. After 1 December 2026 the paths can be released as a public benchmark.
