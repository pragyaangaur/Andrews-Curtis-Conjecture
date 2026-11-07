# bench: the shared measurement harness

`bench/run.py` is the one entry point everything else measures through. It takes a method name, an id list, a CPU budget and a seed, runs the method on every id in the list under that budget, replays every returned path with the official verifier core, and appends one row per id to a CSV file. Nothing in `bench/` imports `acc/`, and no file outside `bench/` is written.

## The two fixed id lists

| file | ids | what it is |
|---|---:|---|
| `bench/sample200.txt` | 200 | a uniform random sample without replacement from `runs/unsolved.in` at the time of writing, seed 20261104 |
| `bench/train424.txt` | 424 | the 424 published training ids, in the order of `upstream/competition/examples/training_424.json` |

The sampling recipe is explicit so that it can be checked or reproduced in any language. Sort the unique ids of `runs/unsolved.in`. Seed a Mersenne Twister with 20261104. For `i` from 0 to 199, draw `j` uniformly from `[i, 8758)`, swap positions `i` and `j`. Take the first 200 entries, sorted. `python3 bench/run.py ids sample200` regenerates the file and `python3 bench/check.py` asserts that the shipped copy is byte for byte the result.

`bench/sample200.txt` is representative of the unsolved pool on the one intrinsic covariate the manifest carries, the initial total relator length. Pool mean 27.424, sample mean 27.465, two-sample Kolmogorov-Smirnov `D = 0.0477` with asymptotic `p = 0.755`. Run `python3 bench/sample_stats.py` to recompute.

Both lists are frozen. `bench/sample200_frozen.csv` and `bench/train424_frozen.csv` record each id with its initial total relator length, so a later change to `runs/unsolved.in` or to the manifests shows up as a difference instead of quietly moving the benchmark. If a member solves a sample id, `bench/check.py` prints a warning rather than failing, because the list stays fixed and only the zero floor changes.

## The result format

Every run appends rows to a CSV with a fixed header:

```
method,id,solved,seconds,path_length
```

`solved` is 1 only when the official verifier accepts the returned path for that exact challenge id. `seconds` is CPU time, user plus system, of the child process that ran the method, so it does not include the fork or the replay. `path_length` is the number of `ac-r2-v1` move ids in the verified path, and 0 when the id is unsolved. A path that the verifier rejects is recorded as `solved=0` and the rejection reason goes to the diagnostics JSONL beside the CSV; the harness never silently drops a row.

Runs are resumable. A second invocation skips ids that already have a row for the same method name, so an interrupted run continues where it stopped. Pass `--no-resume` to force a re-run.

The CSV has no budget or seed column, so the diagnostics JSONL written beside it records `method`, `budget` and `seed` on every row along with the status, wall time and any rejection reason. Two rows from different budgets are not comparable, and the diagnostics file is how you tell them apart.

With `--jobs 1` rows appear in id list order. With `--jobs N` the order depends on which worker finishes first, so sort on the `id` column before comparing two files.

## Writing a method

Put a file in `bench/methods/<name>.py` with a `METHOD` dict:

```python
def solve(ctx):
    # ctx.id, ctx.r0, ctx.r1 are the starting presentation
    # ctx.budget is the CPU budget in seconds, ctx.rng is a seeded Random
    while not ctx.out_of_time():
        ...
    return None                  # or a list of move ids ending on [[1], [2]]
```

```python
METHOD = {
    "name": "greedy_restart",
    "kind": "search",
    "description": "greedy reduction with random restarts",
    "solve": solve,
}
```

The returned list must end on the exact ordered target `[[1], [2]]`, so include the canonicalization suffix when you stop on a signed permutation. The harness replays whatever you return, and only a path that verifies counts.

Then:

```sh
python3 bench/run.py run --method greedy_restart \
    --ids bench/sample200.txt --budget 5 --seed 20261104 \
    --out bench/results/greedy.csv --paths bench/results/greedy_paths.tsv
```

`--paths` writes solved paths as a TSV with the same five columns as `runs/best.tsv`, so rows can be merged directly. `--method` also accepts a path to any Python file, and the builtin names `none` and `published` are always available.

Each id runs in a forked child with a hard wall kill at three times the budget plus two seconds, so a method that ignores `ctx.out_of_time()` is killed rather than allowed to hang the run. The budget is enforced on CPU time through `ctx.out_of_time()` and on wall time through the kill.

## Reading results

```sh
python3 bench/run.py summary --out bench/results/greedy.csv --ids bench/sample200.txt
```

prints solve rate, median and mean length over solved ids, total CPU seconds, median CPU seconds per id and CPU seconds per solved id. `--fill` counts ids with no row as unsolved attempts.

## The merge gate

```sh
python3 bench/run.py verify --paths <file.tsv>
```

replays every path in a `runs/best.tsv` shaped file against the right manifest and exits non-zero on the first failure it reports. Use it on a candidate file before merging anything into `runs/best.tsv`. On the current `runs/best.tsv` it reports `verified 1357 of 1357` in under a second.

## Measured overhead

Forking the child, loading the manifests and replaying the path costs about 3.5 milliseconds of CPU per id, measured as 1.5 seconds of total CPU for 424 ids with a method that returns instantly. A run of 200 ids therefore has a floor of roughly 0.7 seconds of CPU independent of the method, and the manifests cost about 0.4 seconds of wall time to parse once per invocation.
