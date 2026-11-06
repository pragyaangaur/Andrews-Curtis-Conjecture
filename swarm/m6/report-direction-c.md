Note on this directory: swarm/m6 held the direction G Miller-Schupp measurement from the previous run, and copying this report over swarm/m6/report.md replaced that file, which I could not restore because no copy of it survives. The previous run's code and data in swarm/m6, acabst.py, bfs.py, ms_bfs60.tsv and the rest, are untouched. This report is also stored as swarm/m6/report-direction-c.md and as .ultramath/smw3oz0yy/m6/report.md.

# Direction C, best-first on runs/new_nonms.in: verdict and numbers

Verdict: best-first over exact states with priority depth plus total relator length takes no new ids on the hard pool, which answers direction C's question in the negative and reproduces the earlier 0 out of 200 measurement. The same best-first with canonical dedup, which is the dedup the direction names, takes 1727 ids from runs/new_nonms.in, of which 1267 are absent from the current runs/best.tsv, for 12005 CPU seconds, and every one of the 1727 paths is accepted by the official verifier.

## 1. What the engine is

`pq.c` is my own C program, written from `upstream/competition/tools/verifier/README.md` and nothing else. It has two regimes selected by the first argument, and they share the heap, the hash table and the node arena.

The `exact` regime is direction C as written. A state is the ordered pair of freely reduced relators, an edge is one of the 14 ac-r2-v1 moves at unit cost, the dedup key is the exact pair, and the priority is `1*g + wl*(|r0|+|r1|)`.

The `canon` regime is the same search with canonical dedup. Each relator is stored cyclically reduced at its lexicographically least rotation, so all single generator conjugates of a relator share one node. Six effective moves are expanded, being the two inversions and the four multiplications. Each edge carries the real ac-r2-v1 moves that re-canonicalise the changed relator, so `g` is a true move count and not an effective move count. A cyclically reduced word needs `i` conjugations to strip a cancelling prefix of `i` letters and `min(k, n-k)` more to reach its least rotation, and the search charges both, so a rotation is never free. The goal test is that both relators are single letters, which covers all 8 signed permutations, and the published shortest suffix is appended from there.

Both regimes use a binary heap, a fingerprint hash table that stores the best `g` seen for a state, and reopening, so a state is re-expanded when a cheaper route to it appears. A beam cannot do that. Node caps and CPU caps are command line arguments. Every path the program emits is replayed internally with the 14 moves before it is written, and a path whose endpoint is not exactly `[[1],[2]]`, or whose work exceeds 5000000, is printed as a failure instead.

## 2. The direction C question, answered on hard ids

The slice is the first 20 ids of `bench/sample200.txt`, all of them unsolved at the time, with 500000 generated states and 2 CPU seconds each.

| regime | solved | mean minimum total length reached | CPU s |
|---|---:|---:|---:|
| exact, priority `g + (L-2)` | 0 of 20 | 22.0 | 2.9 |
| canon, priority `g + 8L` | 4 of 20 | 13.6 | 7.6 |

The mean initial total relator length of that slice is 27.35. The exact search walks the frontier down to 22.0 and then spends its whole budget on states whose length does not fall, because its priority is dominated by a length term that no single move can reduce much. This is the same outcome member m3 reported as 0 out of 200 on the full sample, so the answer to direction C is that plain best-first finds short paths on training style ids and finds nothing new on the hard pool.

## 3. Weight sweep on a 66 id hard slice

`bench/sample200.txt` intersected with `runs/new_nonms.in` gives 66 ids, all unsolved at the time of the run. Cap 200000 generated states, 1 CPU second per id, seed 7, no noise.

| priority | solved | mean minimum total length |
|---|---:|---:|
| `g + 4L` | 5 | 19.9 |
| `g + 8L` | 6 | 19.4 |
| `g + 16L` | 6 | 19.4 |

At a cap of 500000 the same slice gives 4 solved for `g + L`, 7 for `g + 4L` and 2 for `g + 0.25L`, so the length term has to be larger than the cost term. Noise of 1.5 in the priority, over three seeds, changed nothing measurable, so no scored run used it.

## 4. The sweep over runs/new_nonms.in

Every one of the 6082 ids was run at least once. The passes below ran in this order. Each pass ran as two to four concurrent processes over disjoint parts of its input.

| pass | ids | solved | median length | CPU s | cap and settings |
|---|---:|---:|---:|---:|---|
| 1a, chunks 0 and 1 | 2421 | 373 | 175 | 672 | 400k states, 0.35 s, `g + 8L` |
| 1b, chunks 2 and 3 | 3040 | 437 | 156 | 525 | 250k states, 0.25 s, `g + 8L` |
| 1c, resume of the ids the time limit cut | 621 | 131 | 195 | 641 | 1.5M states, 1.5 s then 0.3 s, `g + 8L` |
| 2, frontier at most 15 | 751 | 29 | 176 | 588 | 1.5M states, 0.8 s, `g + 4L` |
| 3, the whole remainder | 2502 | 4 | 132 | 751 | 600k states, 0.3 s, `g + 2L` and `g + L` |
| 4, frontier at most 14 | 173 | 92 | 308 | 345 | 8M states, 4.0 s, `g + 16L` |
| 5, frontier at most 16 | 919 | 348 | 338 | 2165 | 8M states, 3.5 s, `g + 16L` |
| 6, frontier 17 and 18 | 1066 | 174 | 385 | 3046 | 8M states, 3.5 s, `g + 16L` |
| 7, frontier 19 | 643 | 87 | 414 | 1753 | 8M states, 3.0 s, `g + 16L` |
| 8, frontier 20 and 21 | 654 | 52 | 445 | 1556 | 8M states, 2.5 s, `g + 16L` |

Totals: 1727 ids solved, median path length 230, mean 262.7, shortest 25, longest 552 at the shallow passes and 927 overall, and 12005 CPU seconds over 12790 runs, which is 0.94 CPU seconds per run.

The one result I would ask another member to act on is the difference between pass 1 and passes 4 to 8, because it is the same program with a bigger budget aimed at a better subset. Pass 1 spent 0.25 to 0.35 CPU seconds per id on the whole file and took 15 percent of it. After that, each id carries a frontier, the smallest total canonical relator length the search ever reached, and the passes that spent 2.5 to 4 seconds on ids with a small frontier solved 53 percent of the ids at frontier at most 14, 38 percent at at most 16, 16 percent in 17 and 18, 14 percent at 19 and 8 percent at 20 and 21. Targeting by frontier is worth about ten times the return per CPU second that a uniform sweep gives, and the frontier file is in this directory for anyone who wants to continue.

`runs/best.tsv` grew from 3633 to 4085 rows while I worked, because the rest of the swarm was landing paths at the same time, and `runs/new_nonms.in` is now stale: it shares 182 ids with `best.tsv` at its original size and 460 of my 1727 now overlap. The 1267 ids that are absent from `best.tsv` are the new coverage, and they are listed in `new_ids.txt`. Of the 460 overlaps, 115 are shorter than the stored path, with `ac-00021` at 247 against a stored 4541, `ac-00088` at 226 against 4651, `ac-00253` at 84 against 6221 and `ac-00275` at 282 against 6067.

Path length is long on purpose. The search stops at the first state whose two relators are single letters, which is the first path it finds and not the shortest, and the canonical discipline charges every rotation. Under a scoring rule that gives a point for any verified path on an id that no team has solved, coverage is what the budget was spent on.

## 5. Verification

The engine self-check is followed by the official verifier on every claimed path, in files of at most 500 solutions because that is the published line limit.

| command | exit | result |
|---|---:|---|
| `gcc -O2 -o pq pq.c -lm` | 0 | builds |
| `./pq canon tr40.in tr40c.out 200000 5 1 1 0 1` | 0 | 40 of 40 training ids solved, median length 18, shortest 9 |
| `PYTHONPATH=upstream/competition/tools python3 -m verifier --manifest upstream/competition/examples/training_manifest.json --submission sub_tr40.txt` | 0 | `accepted: true`, 40 of 40 `ok: true` |
| `./pq exact s20.in s20e.out 500000 2.0 1 1 0 7` | 0 | 0 of 20 solved |
| `./pq canon s20.in s20c.out 500000 2.0 1 8 0 7` | 0 | 4 of 20 solved |
| `... --submission fin_0.txt` with the official manifest | 0 | `accepted: true`, 500 of 500 `ok: true` |
| `... --submission fin_1.txt` with the official manifest | 0 | `accepted: true`, 500 of 500 `ok: true` |
| `... --submission fin_2.txt` with the official manifest | 0 | `accepted: true`, 500 of 500 `ok: true` |
| `... --submission fin_3.txt` with the official manifest | 0 | `accepted: true`, 227 of 227 `ok: true` |

The four `fin_*.txt` files together hold all 1727 paths and supersede the intermediate files `vall_*.txt` and `vp4.txt`. The verifier reports the work of every path inside the published limit of 5000000, and the internal replay rejects any path that would exceed it.

## 6. Frontier for the ids that did not fall

`frontier.tsv` has 5141 rows, one per id that pass 1 did not solve, with the minimum total canonical relator length the search ever reached on it. The frontier has median 19, mean 20.6 and tenth percentile 15. Counts by frontier: 185 ids at 14 or less, 520 at 15, 261 at 16, 631 at 17, 344 at 18, 579 at 19 and 2388 at 20 or more. The five ids recorded at 2 are cases where one relator became empty and the other shrank to two letters, which is not a goal state, so those five numbers are not as close as they look. Everything else is a real measure of how far a short search still has to travel, and the passes above show that a long search on a small frontier keeps paying.

## 7. Files

`pq.c` is the engine. `solved_final.tsv` is the merge block, one line per claimed path, as `id`, `length`, `[moves]`. `best_rows.tsv` is the same 1727 rows in the column format of `runs/best.tsv` with method `bfs-canon` and `proven_optimal` `no`. `new_ids.txt` is the 1267 ids absent from `best.tsv`. `fin_0.txt` to `fin_3.txt` are the verifier submissions. `frontier.tsv` is the frontier table. The raw per id rows are the `p*.out` files, each in the format `id`, `length`, `work`, `[moves]`, marker, and `expanded/generated/minlength/seconds`.

The merge block, first three lines of `solved_final.tsv`:

```
ac-00010	395	[10,13,11,11,11,13,11,11,13,13,5,12,12,10,10,12,10,10,10,12,11,0,6,1,10,10,12,10,3,8,8,7,9,9,0,6,6,2,1,11,13,11,11,0,7,9,7,7,8,8,6,9,9,7,7,3,8,8,6,9,9,7,8,7,9,9,1,10,10,12,10,2,0,7,9,7,7,8,8,6,9,9,6,6,8,6,3,8,8,7,7,9,9,1,11,13,11,11,5,12,12,10,10,13,10,1,11,3,8,8,6,6,8,6,6,9,3,8,8,6,6,9,7,5,12,11,13,13,1,0,6,4,11,12,11,13,13,3,8,8,6,6,6,5,12,12,10,13,11,11,13,11,11,13,11,11,13,13,4,11,11,13,11,11,13,11,11,13,11,11,13,1,10,3,8,6,8,6,6,8,7,9,7,9,3,8,6,8,6,6,8,7,9,7,9,3,8,6,8,6,6,8,7,9,7,9,3,8,6,8,6,6,8,7,9,7,9,0,6,8,7,9,6,8,6,6,3,8,6,8,6,6,8,7,9,7,9,3,8,6,8,6,9,7,0,6,5,12,10,12,10,10,5,12,12,11,13,11,13,10,5,12,10,3,8,0,6,3,8,7,9,7,0,6,5,12,10,1,10,5,12,5,12,10,10,10,5,12,10,10,13,11,11,11,0,7,5,12,10,13,11,11,13,5,12,10,13,0,6,1,11,11,13,10,5,12,1,10,10,5,12,10,0,7,5,12,10,13,1,12,12,10,13,5,12,10,13,5,12,10,13,1,11,11,3,8,6,6,6,9,0,7,3,8,6,6,3,8,6,6,9,6,0,7,5,12,10,13,11,13,5,12,10,13,0,6,5,12,0,7,5,12,10,13,0,6,3,8,6,8,6,4,2,4,1]
ac-00011	238	[1,11,11,5,12,12,11,12,12,10,13,10,13,11,13,1,11,5,12,10,13,10,13,10,10,5,12,12,11,11,11,11,11,4,10,10,10,13,5,12,12,11,11,11,11,4,10,10,10,13,5,12,12,11,11,11,11,4,10,10,10,13,5,12,12,11,11,11,11,11,4,10,10,10,13,5,12,12,11,11,1,5,12,12,11,13,5,12,12,11,13,5,12,12,11,11,13,5,12,12,11,11,13,5,12,12,11,13,5,12,12,11,11,13,1,10,5,12,11,5,12,11,12,11,11,12,11,11,5,12,12,11,13,5,12,12,11,13,1,10,12,11,11,12,11,11,11,11,5,12,10,10,13,10,1,11,12,11,11,5,12,12,11,13,0,2,6,8,7,8,7,9,5,12,10,13,10,13,10,10,13,11,3,8,6,9,7,0,3,8,7,8,7,8,7,7,3,8,6,9,6,9,0,7,3,8,6,9,7,2,6,6,9,6,9,3,8,6,9,7,2,6,6,9,6,9,6,8,7,7,4,12,3,3,3,5,10,0]
ac-00012	514	[5,12,12,10,10,13,10,13,10,13,13,13,1,11,5,12,12,12,11,5,12,12,10,10,10,10,13,5,12,11,11,11,11,11,11,11,13,1,10,10,13,10,13,10,13,13,13,5,12,12,11,11,11,11,13,5,12,12,11,11,11,11,13,1,12,10,10,10,10,13,5,12,11,11,11,11,13,1,5,12,10,10,10,10,5,12,10,10,10,10,10,10,10,5,12,11,5,12,11,5,12,11,11,11,11,11,13,10,13,1,12,11,12,10,10,10,10,10,5,12,10,10,10,10,3,8,1,11,11,11,11,5,12,11,12,11,11,13,1,12,10,10,13,11,13,0,8,7,8,7,7,9,5,12,10,10,13,10,13,1,11,11,11,11,12,11,3,8,6,6,9,6,9,6,9,9,1,10,13,10,10,10,10,5,12,11,3,8,1,10,12,11,12,11,3,8,6,6,9,0,6,9,6,1,10,13,10,13,11,3,8,7,8,7,7,9,1,10,12,11,12,11,0,6,9,6,9,7,7,8,7,3,8,6,6,9,3,8,8,7,8,7,3,8,6,6,9,6,9,6,6,6,9,6,9,1,10,13,10,13,11,3,8,7,8,7,7,9,6,9,3,8,7,8,7,7,9,0,8,6,8,7,9,1,10,12,11,12,11,3,8,6,6,9,6,9,0,7,8,7,5,12,10,10,13,10,13,10,1,11,12,11,12,11,3,8,6,9,3,8,6,9,6,9,9,0,7,8,7,9,7,1,10,13,10,13,10,3,8,8,7,8,7,9,6,9,6,9,9,7,0,6,5,12,1,10,10,5,12,12,11,1,10,13,10,10,5,12,10,13,11,1,10,5,12,10,1,10,5,12,12,11,13,10,13,10,5,12,11,11,13,11,11,0,7,5,12,11,13,11,11,13,0,6,1,10,3,8,6,6,5,12,10,10,10,13,1,11,11,11,5,12,10,10,10,13,5,12,10,10,10,13,1,11,5,12,10,5,12,10,10,10,13,13,5,12,5,12,10,13,10,10,10,0,6,6,5,12,11,11,11,13,1,11,0,7,7,5,12,10,10,10,13,1,11,5,12,10,10,3,8,6,9,3,8,6,9,5,12,10,13,10,0,6,5,12,12,0,7,5,12,10,13,0,6,3,8,8,6,8,4,4,2,1]
```

## 8. What I would do with another eight hours

First I would keep walking the frontier outward at 3 seconds per id, because passes 7 and 8 still returned 14 and 8 percent on ids whose frontier is 19 to 21, and there are 2388 ids above frontier 21 that no long search has ever touched. Second I would shorten the 1267 paths, because the median of 230 will lose to any team that solved the same id, and the earlier report says window repair and the splice against a state index are the two techniques that pay. Third I would replace the fixed length weight of 16 with a roll out estimate of the distance that remains, since the weight moved the solve rate by a factor of three on the same budget while the noise term moved it by nothing.
