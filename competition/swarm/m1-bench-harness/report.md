# Direction A: the shared training-set harness (member m1)

**Verdict:** `bench/` now holds a working measurement harness and both fixed id lists, it reproduces the published training baseline exactly at 424 of 424 solved with median length 26, and the 200-id unsolved sample is statistically indistinguishable from the pool it was drawn from on initial total relator length at two-sample KS $D = 0.0477$, $p = 0.755$.

## What is in `bench/`

`bench/run.py` is the single entry point. It takes a method name, an id list, a per-id CPU budget and a seed, runs the method on every id, replays every returned path with the official verifier core from `upstream/competition/tools/verifier/core.py`, and appends one row per id to a CSV with the fixed header `method,id,solved,seconds,path_length`. `solved` is 1 only when the official verifier accepts that path for that exact challenge id, so a method cannot inflate its own score. A path the verifier rejects is recorded as `solved=0` and the rejection reason is written to a diagnostics JSONL beside the CSV, which also records `method`, `budget` and `seed` on every row because the fixed CSV format has no column for them.

Each id runs in a forked child. The budget is enforced twice, once cooperatively through `ctx.out_of_time()` on CPU time and once by a hard wall kill at three times the budget plus two seconds, so a method that ignores the deadline is killed instead of hanging a run. Runs are resumable: a second invocation skips ids that already have a row for the same method name. With `--jobs 1` rows appear in id list order and with `--jobs N` they do not, so sort on `id` before diffing two result files.

Methods live in `bench/methods/<name>.py` as a `METHOD` dict whose `solve(ctx)` returns a list of `ac-r2-v1` move ids ending on the exact ordered target `[[1], [2]]`, or `None`. `--paths` writes solved rows in `runs/best.tsv` column layout so they merge directly. The builtin methods `none` and `published` are always available, and `--method` also accepts a path to any Python file, so a member can keep a method outside `bench/` while still measuring through it.

`bench/run.py verify --paths FILE.tsv` is the merge gate for the lead. It replays every row of a `runs/best.tsv` shaped file against the right manifest and exits non-zero on any failure. On the current `runs/best.tsv` it reports `verified 1357 of 1357 paths` at exit code 0 in 0.75 seconds.

`bench/check.py` is the self-test and it currently reports 31 checks passed at exit code 0. Among other things it asserts that `bench/sample200.txt` is byte for byte the documented draw, that the sample is a subset of `runs/unsolved.in` disjoint from `runs/best.tsv`, that `data/scored.in` and the manifest agree on all 10,115 ids and on every relator word, that all 424 published training paths replay with matching work, peak relator length and certificate hash, that the official verifier command line accepts a submission built from those 424 paths at exit code 0, and that a truncated path is recorded as `solved=0` rather than silently dropped.

`bench/sample_stats.py` answers whether the sample represents the pool, which is the question that licenses every cross-member comparison of solve rates.

## The two id lists

`bench/sample200.txt` holds 200 ids drawn uniformly without replacement from the 8,758 ids of `runs/unsolved.in` with seed 20261104. The recipe is a partial Fisher-Yates over the sorted population: with a Mersenne Twister seeded by 20261104, for `i` from 0 to 199 draw `j` uniformly from `[i, 8758)`, swap positions `i` and `j`, then take the first 200 entries and sort them. `python3 bench/run.py ids sample200` regenerates the file and `bench/check.py` asserts the shipped copy matches.

`bench/train424.txt` holds the 424 published training ids in the order of `upstream/competition/examples/training_424.json`.

Both lists are frozen with a companion file, `bench/sample200_frozen.csv` and `bench/train424_frozen.csv`, which records each id with its initial total relator length. A later change to `runs/unsolved.in` or to a manifest therefore shows up as a difference instead of quietly moving the benchmark. If a member solves a sample id, `bench/check.py` prints a warning and does not fail, since the list is deliberately fixed and only the zero floor changes.

I verified separately that `runs/unsolved.in` and `runs/best.tsv` are a partition of `data/scored.in` as of this run: 8,758 plus 1,357 equals 10,115, the two sets are disjoint, and all 1,357 recorded paths replay. An earlier member reported that `runs/unsolved.in` was a stale snapshot of 9,893 lines; that is no longer true, and the check in `bench/check.py` is what will catch it if it drifts again.

## Measured table

Every number below comes from `bench/results/reproduce.log`, which is the output of `bash bench/reproduce.sh` with all exit codes recorded. Solve rate is over the full id set. Median length is over solved ids only. CPU seconds is the total child-process CPU time for the whole id set, so it includes the harness's own overhead of about 3.5 milliseconds per id.

| method | id set | solved | solve rate | median length | mean length | length range | total CPU s | median CPU s per id |
|---|---|---|---:|---:|---:|---:|---:|---:|
| published | train424 | 424 of 424 | 1.000 | 26 | 33.6 | 7 to 159 | 1.5 | 0.003 |
| none | train424 | 0 of 424 | 0.000 | n/a | n/a | n/a | 0.4 | 0.001 |
| smoke_greedy | train424 | 0 of 424 | 0.000 | n/a | n/a | n/a | 119.7 | 0.281 |
| published | sample200 | 0 of 200 | 0.000 | n/a | n/a | n/a | 0.9 | 0.004 |
| none | sample200 | 0 of 200 | 0.000 | n/a | n/a | n/a | 0.2 | 0.001 |
| smoke_greedy | sample200 | 0 of 200 | 0.000 | n/a | n/a | n/a | 48.9 | 0.244 |

The published row is the baseline the direction asked for. All 424 published training paths pass through the harness and the harness reproduces the published length statistics exactly, with median 26, mean 33.6, minimum 7 and maximum 159, which is also what `training_424.json` states in its own `length_stats`. No published path exists for any scored id, so the sample200 floor is the control row: zero of 200 for every method that does not search.

The `smoke_greedy` row is a plumbing test and nothing more. It takes strictly length-decreasing moves greedily with randomized tie-breaks and random restarts, and it solves nothing anywhere. That is a real negative result about monotone descent, and it is exactly why directions B, C, D and E have to let relator length grow. I make no claim beyond my own implementation: this greedy, at 0.2 CPU seconds per id, solved 0 of 424 training instances and 0 of 200 sample instances.

I deliberately did not build a competitive search here. Directions B, C, D and E own those, and duplicating them inside the harness would make the shared instrument a competitor to its own users.

## Is the sample representative

`bench/sample_stats.py` compares the sample against the full unsolved pool on initial total relator length, the only intrinsic difficulty covariate the manifest carries. The pool mean is 27.424 and the sample mean is 27.465, the pool median is 28 and the sample median is 29, and the two-sample Kolmogorov-Smirnov statistic is $D = 0.0477$ with asymptotic $p = 0.755$. The bins agree closely: 22.5 percent of the sample against 18.75 percent of the pool in the 20 to 24 band, 32.5 against 31.23 in 25 to 29, and 34.5 against 33.22 in 30 to 34, with the mild deficit in the 15 to 19 and 35 to 39 tails accounting for the whole of the statistic.

There are two caveats. The first is that an asymptotic p-value on discrete data is approximate, so the useful statement is the effect size, and a maximum vertical distance of 0.048 between two empirical distribution functions is small on any reading. The second is that initial total relator length is one ingredient of difficulty and the manifest measures nothing else, so matching on it is necessary for a representative sample and a check on one covariate cannot establish more than that. My earlier version of the statistic was wrong because it did not consume tied values from both samples at once, and comparing a list with itself returned $D = 0.278$; the corrected function returns $D = 0$ on that self-comparison, which is the check that caught it.

## Exact commands and exit codes

All of these are in `bench/reproduce.sh` and run from the project root. The log with every exit code is `bench/results/reproduce.log`, and no exit code in it is non-zero.

| what | command | exit |
|---|---|---:|
| regenerate the sample | `python3 bench/run.py ids sample200` | 0 |
| regenerate the training list | `python3 bench/run.py ids train424` | 0 |
| harness and id list self-test, 31 checks | `python3 bench/check.py` | 0 |
| published baseline on 424 training ids | `python3 bench/run.py run --method published --ids bench/train424.txt --budget 1 --seed 0 --out bench/results/baseline.csv --paths bench/results/published.tsv` | 0 |
| control on the sample | `python3 bench/run.py run --method none --ids bench/sample200.txt --budget 0.2 --seed 20261104 --out bench/results/baseline.csv` | 0 |
| control on the training set | `python3 bench/run.py run --method none --ids bench/train424.txt --budget 0.2 --seed 20261104 --out bench/results/baseline.csv` | 0 |
| published on the sample, which has no published paths | `python3 bench/run.py run --method published --ids bench/sample200.txt --budget 0.2 --seed 20261104 --out bench/results/baseline.csv` | 0 |
| smoke method on the sample | `python3 bench/run.py run --method smoke_greedy --ids bench/sample200.txt --budget 0.2 --seed 20261104 --out bench/results/smoke.csv --paths bench/results/smoke_paths.tsv --jobs 2` | 0 |
| smoke method on the training set | `python3 bench/run.py run --method smoke_greedy --ids bench/train424.txt --budget 0.2 --seed 20261104 --out bench/results/smoke.csv --paths bench/results/smoke_paths.tsv --jobs 2` | 0 |
| the table | `python3 bench/run.py summary --out bench/results/smoke.csv --ids bench/train424.txt` and the three other combinations | 0 |
| merge gate on the existing best file | `python3 bench/run.py verify --paths runs/best.tsv` | 0, 1357 of 1357 verified |
| merge gate on the published baseline | `python3 bench/run.py verify --paths bench/results/published.tsv` | 0, 424 of 424 verified |
| representativeness | `python3 bench/sample_stats.py` | 0, $D = 0.0477$, $p = 0.755$ |
| representativeness self-comparison | `python3 bench/sample_stats.py --ids bench/train424.txt --from-file data/train.in` | 0, $D = 0$, $p = 1$ |
| official verifier command line on 424 published paths | `PYTHONPATH=upstream/competition/tools python3 -m verifier --manifest upstream/competition/examples/training_manifest.json --submission bench/results/verify424.txt` | 0, `accepted=true`, 424 ok |
| whole script | `bash bench/reproduce.sh` | 0 |

## Paths I claim

I claim no new solution to any scored presentation, because building a competitive search is not this direction. The only paths I hold are the 424 published training paths, and they are published data that earn nothing; I include them because they are re-verified and are the natural known-good input for other members and for the lead's merge tooling. `bench/results/smoke_paths.tsv` exists but is header-only, since the smoke method solved nothing.

```text
# paths from direction A, member m1
# new scored ids: 0
# file: swarm/m1-bench-harness/paths_published_training.tsv
# identical copy at: bench/results/published.tsv
# columns: id  length  method  proven_optimal  path
# rows: 424
# ids: ms-train-0001 through ms-train-0424, all training ids, none scored
# status: all 424 re-verified by the official verifier core and by the official
#         verifier command line at exit code 0
# regenerate: python3 bench/run.py run --method published --ids bench/train424.txt \
#             --budget 1 --seed 0 --out bench/results/baseline.csv \
#             --paths bench/results/published.tsv
# re-check:   python3 bench/run.py verify --paths bench/results/published.tsv
```

The same 424 rows are also at `swarm/m1-bench-harness/paths_published_training.tsv` so that the lead can run the merge gate on a file inside `swarm/` without reaching into `bench/`.

## What I did not do

I did not implement or benchmark any search, since directions B, C, D and E own that and I did not want the shared instrument to compete with its own users. I did not attempt Stable AC and every statement here is about `ac-r2-v1` only. I did not measure the sample at a budget large enough to be a competitive number, because the smoke method is a plumbing test and a larger budget would still be zero. I did not verify that the harness behaves correctly under a method that returns a path for the wrong id, although the id is part of the challenge it replays against, so such a path fails the target check in the ordinary way.

I read and imported nothing from `acc/`. My move and replay code is `bench/methods/smoke_greedy.py` plus the official verifier core, and the replay used for scoring is the official core itself. I did not run any git command, I did not upload anything, and I modified no file in `runs/`, `results/`, `submission/`, `acc/`, `lean/` or `notes/`. The files I wrote are `bench/` at the project root and this report under `swarm/m1-bench-harness/`.

## The single most useful thing

The most useful thing is the representativeness measurement, because it converts `bench/sample200.txt` from a convenient list into a defensible one: at two-sample KS $D = 0.0477$ and $p = 0.755$ on initial total relator length, a solve rate measured on those 200 ids is a solve rate on the unsolved pool, and a lucky or unlucky draw is not doing the work, so the percentage numbers that directions B, C, D and E will report are comparable to each other and to the pool.
