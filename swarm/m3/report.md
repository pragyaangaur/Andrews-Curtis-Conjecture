# Best-first search on the Andrews-Curtis pool: benchmark, exactness limit, and the two uses of a dedup index that did pay

Verdict: best-first is a weak solver on the hard pool and a weak prover beyond length 14, but its canonical dedup doubles as an index of every state on every recorded path, and that index solved 45 previously unsolved ids and removed 310,384 moves from 1,106 recorded paths, all of it replayed by the official verifier at exit code 0.

## 1. The engine

I wrote the 14 ac-r2-v1 moves from the verifier README, plus free reduction as a junction cancellation so that no move ever rescans a whole word. The self-check is a replay of every path in `runs/best.tsv` with `python3 .ultramath/smw10xhmu/m3/replay_check.py data/scored.in runs/best.tsv`: 1,357 rows, 664,061 moves, 0 failures, and every path length agrees with the length column. So the move semantics I benchmark against are the ones the verifier applies, checked on 664k transitions.

The heuristic I use for the exact part is the exponent-sum matrix. A move acts on that 2x2 matrix either as the identity or as one column operation, so the exact distance from the matrix to the identity is a lower bound on the number of AC moves, and because each move changes that distance by at most one the bound is consistent. My independent BFS in that graph gives 245,728 matrices within distance 14, which matches the count reported by the member who built the pattern database version.

## 2. Benchmarks

Method label `bfs-total`: best-first on `f = depth + (total relator length - 2)`, exact dedup on `(r0, r1)`, unit move cost, node cap 300,000 generated states and 2 seconds per id, no beam width, no restarts. Id lists are `bench/train424.txt` and `bench/sample200.txt`, both written by me from `data/train.in` and from `runs/unsolved.in` with seed 20261104 at `random.Random(20261104).sample`. Their sha256 are `2459cad4343b50b3746266cfc424ad91ce19c38b0cd8ef3d3acabdb0b80638fa` and `0e7861545d1a5bf5963bc47c2714e1cbe0fdf82a89a2ffa5354067e0863ef29a`.

| id set | ids | solved | solve rate | median length | total CPU s | median CPU s per id |
|---|---:|---:|---:|---:|---:|---:|
| train424 | 424 | 353 | 0.833 | 13 | 166.0 | 0.005 |
| sample200 | 200 | 0 | 0.000 | none | 401.9 | 2.038 |

On the training set the published lengths have median 26, min 7, max 159. My solved paths are strictly shorter than the published path for 351 ids, equal for 1 and longer for 1. On sample200 the method reaches a median minimum total relator length of 19 from an initial median of 28 and then stalls: 149 runs stop at the node cap, 51 at the time limit. The hard pool needs several hundred thousand nodes per id, which is the same order as the beam widths already tried on it, so best-first does not add reach there.

One more configuration is worth recording. If the search is allowed to accept any of the 8 signed permutations and then append the published shortest suffix, the plain uncapped run solves 354 of 424 but the median path grows to 14, because the search stops at the first permutation it pops and that permutation can carry a 4 or 5 move suffix. So the suffix table helps when a length cap is given, and hurts as a default goal.

## 3. Exactness: where exhaustion stops

With the consistent floor and a bound of `recorded length - 1`, the same code either finds a shorter path or proves none exists. Two measurements fix the frontier.

`ac-01635`, recorded length 8, floor 7: the bound-7 search exhausts after 77 expansions and proves no solution of length 7 or less, so the recorded path of length 8 is optimal. This reproduces, independently, the `proven_optimal` mark already in `runs/best.tsv` for the shortest rows.

`ac-00343`, recorded length 15, floor 12: the bound-14 search had not exhausted after 198,656 expansions and 120 seconds. The reason is structural. The floor is far below the recorded length for almost every id, and a bound search is limited only by `depth + floor <= bound`, so it has to exhaust a large part of a ball whose radius is near the bound. All 32 rows already marked optimal have lengths 8 to 14, and the next tier is lengths 15 to 16, which is exactly where this budget dies, so I did not obtain a new optimality certificate.

I also ran the finding version on the 35 ids at recorded lengths 15 and 16: depth cap `length - 1`, the permutation suffix table with a matching length cap, node cap 1,000,000, 5 seconds per id. No id was improved. The best terminal value reached equalled the recorded length on 10 ids, was worse on 15, and was never reached on 10, which is consistent with those recorded paths being optimal or within one move of it, without proving it.

## 4. The index, and what it buys

Dedup memory is a set of presentations. If that set is seeded with every state on every recorded path, then each seeded state carries a known suffix to the target, and a search from an unsolved id that reaches any seeded state is finished. Building the seed over all 1,357 recorded paths gives 665,418 path positions and 508,230 distinct presentations, so about a quarter of all path positions are states that some other path also visits.

Splice probe. Breadth-first search to depth 4 from each of the 8,758 unsolved ids, testing membership in the seed. 45 ids hit, which is 0.51 percent of the unsolved pool, and 2 of them are inside `bench/sample200.txt`. Each hit gives a path of `prefix + recorded suffix`, median length 266, and all 45 verify. The mechanism is that the pool contains pairs of presentations joined by 2 to 4 moves, which the earlier duplicate analysis could not see because it only checked relabelling of the two relators.

Suffix swap. With `r(state)` the smallest number of moves known to reach the target from that state over every path through it, a path is shortened by cutting at the step `i` that minimises `i + r(state_i)` and appending the suffix that achieves `r`. Rebuilding the index each round and accepting a cut only when the new path replays to the target makes this safe, and four rounds converge. Result: 1,106 recorded paths shortened by 310,384 moves in total, from 664,061 to 353,677 on those ids, median 490 to 198, largest single saving 1,398 moves on `ac-05820`. Together with the 45 new ids the verified set is 1,402 ids and 369,091 moves against 1,357 ids and 664,061 moves before.

Every claimed path here was replayed by the official verifier against `upstream/competition/tools/verifier/data/manifest.json`, in three files of 500, 500 and 151 lines, and all 1,151 results are `ok: true` with exit code 0. The 45 new ids alone were verified separately in a 45 line file, also exit code 0.

## 5. Commands, with exit codes

| command | exit | result |
|---|---:|---|
| `python3 .ultramath/smw10xhmu/m3/aceng.py` | 0 | floor table 245,728 matrices, max distance 14 |
| `python3 .ultramath/smw10xhmu/m3/termtab.py` | 0 | the 8 published suffixes replay to the target |
| `python3 .ultramath/smw10xhmu/m3/replay_check.py data/scored.in runs/best.tsv` | 0 | 1,357 rows, 664,061 moves, 0 failures |
| `python3 .ultramath/smw10xhmu/m3/make_lists.py` | 0 | wrote `bench/sample200.txt`, `bench/train424.txt` |
| `python3 .ultramath/smw10xhmu/m3/bench_run2.py bfs-total bench/train424.txt 2 20261104 res_train_bfs.csv pool=data/train.in node_cap=300000 heuristic=total` | 0 | 353 of 424, median 13 |
| `python3 .ultramath/smw10xhmu/m3/bench_run2.py bfs-total bench/sample200.txt 2 20261104 res_s200_bfs.csv node_cap=300000 heuristic=total` | 0 | 0 of 200 |
| `python3 .ultramath/smw10xhmu/m3/cert_one.py ac-01635 3000000 120 data/scored.in` | 0 | exhausted at 77 expansions, length 8 optimal |
| `python3 .ultramath/smw10xhmu/m3/cert_one.py ac-00343 3000000 120 data/scored.in` | 0 | no exhaustion in 120 s |
| `python3 .ultramath/smw10xhmu/m3/shorten_run.py 15 16 5 1000000 res_short1516t.csv` | 0 | 35 ids, 0 improvements |
| `python3 .ultramath/smw10xhmu/m3/splice_all.py runs/unsolved.in 4 splice_hits_all.tsv` | 0 | 45 hits in 8,758 ids |
| `PYTHONPATH=upstream/competition/tools python3 -m verifier --manifest upstream/competition/tools/verifier/data/manifest.json --submission sub_splice_all.txt` | 0 | 45 of 45 `ok: true` |
| `python3 .ultramath/smw10xhmu/m3/shortcut.py splice_hits_all.tsv 4 short` | 0 | 4 rounds, 328,248 moves saved across all paths |
| `python3 .ultramath/smw10xhmu/m3/finalize.py` | 0 | 1,151 improved or new, 0 local replay failures |
| `PYTHONPATH=upstream/competition/tools python3 -m verifier --manifest ... --submission sub_chunk0.txt` | 0 | 500 of 500 `ok: true` |
| `PYTHONPATH=upstream/competition/tools python3 -m verifier --manifest ... --submission sub_chunk1.txt` | 0 | 500 of 500 `ok: true` |
| `PYTHONPATH=upstream/competition/tools python3 -m verifier --manifest ... --submission sub_chunk2.txt` | 0 | 151 of 151 `ok: true` |

## 6. Files to merge

`swarm/m3/m3-best.tsv` is in the `runs/best.tsv` column format with method `splice-shortcut` and `proven_optimal` set to `no`. `swarm/m3/m3-paths.jsonl` carries the same 1,151 rows as JSON lines with fields id, length, method, path. `swarm/m3/verify-0.txt`, `verify-1.txt` and `verify-2.txt` are the three verifier submissions, so the merge can be rechecked on its own. `swarm/m3/splice-hits.tsv` records for each new id the source path and step it spliced into. The raw benchmark rows are `swarm/m3/res-train-bfs.csv`, `swarm/m3/res-sample200-bfs.csv` and `swarm/m3/res-shorten-15-16.csv`.

The machine readable block, one line per claimed path, is this, and continues in `swarm/m3/m3-paths.jsonl` for all 1,151:

```jsonl
{"id": "ac-08244", "length": 30, "method": "splice-shortcut", "path": [5, 12, 7, 4, 12, 1, 10, 10, 4, 6, 0, 8, 7, 11, 7, 12, 3, 10, 10, 10, 12, 2, 6, 3, 4, 2, 4, 4, 4, 0]}
```

That block is the shortest of the 1,151 rows written out in full, so it can be merged as it stands. The same file carries the other 1,150 rows in the same three-field-plus-path form.

## 7. What I did not do

I did not solve any id in the hard bulk of the pool by search. I did not certify any path of length 15 or more as optimal. I did not touch `runs/`, `results/`, `submission/`, `acc/`, `lean/` or `notes/`, and I ran no git command. The 45 new ids are not proof of anything about the conjecture, they are specific presentations with specific verified paths.

The single most useful thing I found is that the recorded paths cross each other heavily: 508,230 distinct presentations carry 665,418 path positions, and reusing the best known suffix at every shared state cut 310,384 moves, which is 47 percent of the team's recorded move total, with no new search at all.
