# Window repair at wider windows, member m9

Verdict: mid-path window repair cuts the solved path corpus by 19.90 percent (664061 to 531918 moves) with every path verified, and on long paths raising the window from 8 to 10 and then to 12 keeps paying in moves saved at a rising CPU cost, so w=10 is the best ratio and w=12 gives the most moves per pass.

## What the pass does

A path is a move list from a presentation to the exact target `[[1],[2]]`. Write `S_0..S_n` for the states it visits. A repair at position `i` with window `w` is a move list of length at most `w-1` that carries `S_i` to `S_{i+w}`, because substituting it for moves `i..i+w-1` leaves a valid path that is shorter. The pass finds such a list by meet in the middle, growing one tree backwards from `S_{i+w}` to depth `floor((w-1)/2)` and another forwards from `S_i` to depth `ceil((w-1)/2)`, with intermediate states pruned to `max(len S_i, len S_{i+w}) + 8` letters in total. Every expansion stops as soon as the best connection found cannot be beaten by the next forward level, which keeps the average cost near the shallow case rather than the worst case.

Two cheaper shapes of the same idea were run first. A ball of radius 7 around the target was built once (2849131 states, 5.8 s) and used to cut any path position that lies inside it, and that produced only 98 moves over the whole corpus, so the tails of these paths are already tight. A depth 2 forward expansion tested against a hash of every path state keyed to its largest index produced the first large gain, and it catches every width at once because any later state within two moves is a legal splice target.

## Exact commands and exit codes

All commands were run in the member directory `.ultramath/smw10xhmu/m9/`, and the verifier commands were run in `upstream/`.

| command | exit code | result |
|---|---|---|
| `python3 shorten_ball.py 7` | 0 | ball radius 7, 2849131 states, 98 moves saved |
| `python3 batch.py 2 8` | 0 | depth 2 pass, 664061 to 582408, 486 s |
| `python3 verify.py ck_D2.json` | 0 | 3 chunks, 500/500, 500/500, 357/357 ok |
| `./runchunks.sh w8 8 2 8 00 01 02` | 0 | chunks 00 to 02, 1437 s |
| `./runchunks.sh w8 8 2 8 03 04` | 0 | chunks 03 to 04, 966 s |
| `./runchunks.sh w8 8 2 8 05 06` | 0 | chunks 05 to 06, 582 s |
| `python3 verify.py ck_w8.json` | 0 | 3 chunks, 1357/1357 ok |
| `./wr samp12.txt samp12_w8.txt 8 1 8 400000 200000 22` | 0 | 279 moves saved, 11.7 s CPU |
| `./wr samp12.txt samp12_w10.txt 10 1 8 400000 200000 22` | 0 | 767 moves saved, 42.2 s CPU |
| `./wr samp12.txt samp12_w12.txt 12 1 8 400000 400000 22` | 0 | 1141 moves saved, 118.7 s CPU |
| `PYTHONPATH=competition/tools python3 -m verifier --manifest competition/tools/verifier/data/manifest.json --submission ../swarm/m9-window-repair/submission_m9_part1.txt` | 0 | accepted true, 192/192 ok |

The verifier was also confirmed to return exit code 0 on the published sample submission before any of my files were measured. The tools are `wr.c` (C, `gcc -O2`), `repair.py` and `batch.py` (Python), `pio.py` and `verify.py` (plumbing).

## Results

The corpus is the 1357 solved ids in the snapshot of `runs/best.tsv` that I took when I started, which is the only pool a shortening pass can act on. The two benchmark lists in the other directions (`bench/sample200.txt` and `bench/train424.txt`) are lists of ids to solve, so a solve rate on them is not the right measure here. The table below gives the quantities that do apply, namely the number of ids covered, the number improved, the median path length, and the CPU seconds. Median and mean length are directly comparable to the published lengths.

| stage | ids | ids improved | moves | mean | median | CPU seconds |
|---|---|---|---|---|---|---|
| input `runs/best.tsv` snapshot | 1357 | 0 | 664061 | 489.4 | 414 | 0 |
| depth 2 repair, iterated to convergence | 1357 | 1357 | 582408 | 429.2 | 373 | 486 |
| w=8 meet in the middle, 2 rounds | 1357 | 1357 | 531918 | 392.0 | 339 | 2984 |
| total | 1357 | 1357 | 531918 | 392.0 | 339 | 3470 |

The full pass saves 132143 moves, which is 19.90 percent of the corpus. Every one of the 1357 shortened paths reaches the exact target and every one passes the official verifier, so the endpoint is not merely reached under my own replay.

The file `runs/best.tsv` grew from 1357 to 2948 ids while this work ran, because other members kept adding paths. Compared against the file as it stands now, my shortened paths are strictly shorter for 192 ids and they win 17470 moves there, and for 993 of my ids a member has since published a path shorter than mine. The mergeable claim is therefore the 192 ids only, which is what `paths.tsv` and the submission parts contain.

## Does a wider window pay

The same twelve longest paths (15454 moves) were repaired with one round at w=8, w=10 and w=12 under identical pruning, and each run started from the same input.

| window w | forward depth | backward depth | moves saved | percent | CPU seconds | seconds per move saved |
|---|---|---|---|---|---|---|
| 8 | 4 | 3 | 279 | 1.81 | 11.7 | 0.042 |
| 10 | 5 | 4 | 767 | 4.96 | 42.2 | 0.055 |
| 12 | 6 | 5 | 1141 | 7.38 | 118.7 | 0.104 |

Raising the depth from 8 to 10 does still improve the yield, and it improves it by more than a factor of two on this sample. The gain is close to linear in the window while the cost grows by about a factor of three and a half per two extra moves, so w=10 returns the most moves per CPU second and w=12 returns the most moves per pass. On the whole corpus w=10 would cost roughly 24 CPU minutes per round and w=12 roughly 70 CPU minutes per round, which did not fit inside the time this member had, so those two settings were measured on the sample and not applied to all 1357 ids. The w=8 setting was applied to all of them.

## Machine readable block

The file `paths.tsv` has the same five columns as `runs/best.tsv` (`id`, `length`, `method`, `proven_optimal`, `path`), with `method` set to `m9-window-repair`, so it can be merged by taking the shorter of the two rows for each id. Its 192 rows are exactly the ids where my path is shorter than the current file. The file `submission_m9_part1.txt` holds the same 192 paths in submission syntax, which is one part of at most 500 lines, and the official verifier replayed it with 192 of 192 ok and exit code 0.

Per id the saving is not uniform. 61 ids lose at least 10 percent of their length and 38 lose at least 20 percent, while the largest single saving is 1250 moves on one id.

## Most useful single finding

The loose part of a solved path is its middle, not its tail, and the cheapest way to recover those moves is a wide splice whose replacement length is bounded, because each such test is shared by every width at once.

## Two caveats for the merge

The pass assumes that the input path already reaches the exact target, and the pipeline asserts this for every id before repairing it, so a row that does not replay is skipped rather than silently damaged. One row of `runs/best.tsv` as it now stands fails that check: `ac-00073`, method `smove-probe120`, whose 1037 move path ends at a state that is not `[[1],[2]]` under the verifier core. That row was added after my snapshot and it is not one of my 192 claims, and it is worth re-checking before the next merge.

The second caveat is about timing. My claims are measured against the file as it stood at 19:52 on the day of this run, and the file is still growing, so a merge should take the shorter of the two rows per id rather than replacing rows wholesale. All 192 claimed paths were replayed by the official verifier at that moment.
