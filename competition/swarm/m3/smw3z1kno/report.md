# Direction C, member m3, swarm smw3z1kno: the plain deep beam on the remainder

**Verdict.** The plain fourteen-move beam at width 200, depth 6400 and score `4*total+abelianised` took 85 verified paths for 42,060 CPU s over the 5,822 scored ids that had no path in `runs/best.tsv` when I started, at 495 CPU s per id taken; 18 of the 85 are on ids that the shared table still does not hold and 3 more are strictly shorter than what it now holds, and the same beam took 0 of 666 Miller-Schupp ids, so it is not the instrument for the ids that are worth a full point.

## 1. What was run

The engine is `beam.c`, my own C program written from the fourteen move rows of `upstream/competition/tools/verifier/README.md`. A state is the ordered pair of freely reduced relators, a move is one of the fourteen ids of `ac-r2-v1`, free reduction is the single left fold the verifier specifies, and the score is `4*(|r0|+|r1|) + |ab(r0)|_1 + |ab(r1)|_1`. The beam keeps the best 200 states per level, drops a state that the run already generated through a 32 bit fingerprint in an open addressing table of 33.5 million slots, and breaks ties on the low byte of the state hash. A generated state that is a signed permutation of `(x,y)` ends the search, and the published shortest suffix from the canonicalization table is appended so the path lands exactly on `[[1],[2]]`. Every path is replayed by the same move function before it is written and each line is flushed, so a killed run resumes from `--skip-existing` plus `--done`.

The move table was checked against the official verifier before any measurement was believed. 8 training ids were solved and all 8 replayed with `ok: true` and exit code 0 against `upstream/competition/examples/training_manifest.json`.

Two stages ran on the same pool, which is `data/scored.in` minus the 4,293 ids held by `runs/best.tsv` at 20:02 UTC on 5 November. Stage 1 is the direction as written, width 200 and depth 6400. Stage 2 is the extension to depth 12800 on 1,667 of the stage 1 failures, and it exists to measure whether going deeper pays.

## 2. Coverage and cost

| stage | ids attempted | ids solved | CPU s | CPU s per id | CPU s per id taken |
|---|---:|---:|---:|---:|---:|
| depth 6400, width 200 | 5,822 | 66 | 27,447 | 4.66 | 416 |
| depth 12800, width 200 | 1,667 | 19 | 14,612 | 8.77 | 769 |
| both | 7,489 | 85 | 42,060 | 5.62 | 495 |

Every one of the 5,822 ids received a completed depth 6400 attempt. 17 ids hit the per-process wall clock during the sweep and were re-run to completion afterwards in 61 CPU s with no further success, so the stage 1 row is a full sweep of the pool and not a sample of it. The six ids that hit the wall clock in stage 2 were left out of that stage. The stage 1 CPU column also carries 112 CPU s of repeated work on ids that two calls both touched.

The 85 paths have length 144 at the minimum, 4,241 at the median and 12,574 at the maximum. Peak total relator length is 53 at the maximum and work is 261,151 at the maximum, which is 5.2 percent of the 5,000,000 work limit, so the paths are far inside every verifier limit.

## 3. The ids taken, by what the shared table holds now

`runs/best.tsv` grew from 4,293 to 6,215 ids while I was running, because other members' results were ingested. 18 of my 85 are still absent from it, so they are new coverage as of the 03:32 UTC snapshot of 6 November. 3 more are present with a longer path than mine, so a strictly shorter record is available on them. The other 64 were filled in concurrently by other members and my longer path adds nothing there.

Absent from `runs/best.tsv`, so new:

| id | stage depth | path length | peak total | CPU s |
|---|---:|---:|---:|---:|
| ac-00235 | 6400 | 5900 | 27 | 3.6049 |
| ac-00365 | 12800 | 7720 | 29 | 4.5027 |
| ac-00535 | 6400 | 4858 | 34 | 2.9948 |
| ac-01049 | 12800 | 8504 | 29 | 5.4883 |
| ac-01094 | 6400 | 4601 | 31 | 2.7424 |
| ac-01551 | 6400 | 2230 | 38 | 1.3101 |
| ac-02221 | 6400 | 3434 | 30 | 2.4200 |
| ac-02859 | 12800 | 11494 | 27 | 6.7283 |
| ac-03287 | 6400 | 5518 | 30 | 4.3826 |
| ac-03343 | 6400 | 6043 | 32 | 4.6261 |
| ac-03360 | 6400 | 2771 | 53 | 2.0359 |
| ac-03866 | 6400 | 6394 | 46 | 4.1610 |
| ac-04149 | 6400 | 3614 | 25 | 2.1840 |
| ac-08058 | 6400 | 1749 | 32 | 1.0723 |
| ac-08834 | 6400 | 4562 | 36 | 2.8884 |
| ac-09247 | 6400 | 2585 | 29 | 1.6930 |
| ac-09626 | 6400 | 1256 | 31 | 0.7781 |
| ac-10080 | 6400 | 1035 | 33 | 0.6062 |

Present in `runs/best.tsv` with a longer path than mine, so a shorter record is available:

| id | stage depth | my length | table length | CPU s |
|---|---:|---:|---:|---:|
| ac-04487 | 6400 | 1304 | 1595 | 0.7073 |
| ac-08456 | 6400 | 3738 | 5683 | 2.4980 |
| ac-09922 | 6400 | 2902 | 7416 | 2.0271 |

The full table, all 85 ids with family, stage, length, CPU s, peak total, work, states generated and the table state at check time, is `table.tsv`.

## 4. What the sweep establishes, including three negative results

**Miller-Schupp is out of reach for this engine.** 0 paths in 550 attempts on the `ms-open` set, 0 in 30 `ms-uncertified` and 0 in 86 `ms-swap-copy`, which is 666 attempts and about 2,750 CPU s for nothing. The 95 percent upper bound on the rate over the 550 open ids is 0.54 percent. Those ids are the ones where a point cannot be shared with another team, and a path there is worth far more than a path on a draw id, so the plain beam should not be pointed at them again. They need the guided state to state search that direction D describes.

**The earlier 4.2 percent figure does not reproduce.** The plain beam took 66 of the 5,150 draw ids in stage 1, which is 1.28 percent, with a 95 percent interval of 1.0 to 1.6 percent. The earlier measurement of 4.2 percent came from 120 ids and 5 hits, and at a true rate of 1.28 percent the chance of 5 or more hits in 120 ids is 2 percent, so that sample was a lucky one. The honest cost of this engine is about 416 CPU s per id taken, not the 95 CPU s that the earlier sample suggested.

**Going deeper pays less per second but still pays.** The extension from depth 6400 to depth 12800 took 19 of 1,667 failures, which is 1.14 percent, for 8.77 CPU s per id. That is 769 CPU s per new id against 416 at depth 6400, so the extension is about 1.9 times as expensive per id. It is worth running as a second stage once the shallow sweep is complete, and it is not a substitute for the shallow sweep, because the same 42,000 CPU s spent only at depth 12800 would have covered 4,800 ids instead of 7,500.

One more observation that matters for scheduling. The stage 1 hit rate is not uniform along the id order. In quarters of the first pass it was 1.31, 1.48, 0.79 and 0.17 percent, and the two bands that were attempted last gave 1.3 and 2.1 percent, so the low quarter was noise. At a rate near 1.3 percent a 200 id sample carries an uncertainty of about plus or minus 0.8 percent, and no band of the pool should be written off on a sample of that size. The per id cost is flat at 4.7 CPU s whatever the id, so a full sweep is the only way to know what the pool is worth.

## 5. The commands, with exit codes

All commands were run from `.ultramath/smw3z1kno/m3/` unless the verifier line says otherwise. `pool_d.in` holds the 5,156 pool ids of the draw and ak families, `remain6400.in` the 1,242 of them that were unattempted after the fourth call, `fail6400.in` the 3,871 failures of the stage 1 sweep and `todo17.in` the 17 ids that hit the wall clock.

| command | exit | what it gives |
|---|---:|---|
| `gcc -O3 -march=native -o beam beam.c` | 0 | the search binary, 30 KB |
| `./beam --in tr8.in --out t1.tsv --width 200 --depth 100` | 0 | 8 of 8 training ids solved, lengths 6 to 12 |
| `PYTHONPATH=upstream/competition/tools python3 -m verifier --manifest upstream/competition/examples/training_manifest.json --submission v/tr8.txt` | 0 | `accepted: true`, 8 of 8 `ok`, the check that my move table matches the spec |
| `./beam --in pool.in --out out$k.tsv --shard $k --of 2 --width 200 --depth 6400 --skip-existing --max-seconds 2850`, k=0,1 | 0 | call 1, 403 ids, 6 paths, 1,765 CPU s |
| `./beam --in pool_v.in --out out$k.tsv --shard $k --of 2 --width 200 --depth 6400 --skip-existing --max-seconds 2820`, k=0,1 | 0 | call 2, the 666 Miller-Schupp ids, 0 paths, 2,779 CPU s |
| `./beam --in pool_d.in --out out$k.tsv --done alldone.tsv --shard $k --of 2 --width 200 --depth 6400 --skip-existing --max-seconds 3250`, k=0,1 | 0 | call 3, 686 ids, 8 paths |
| `./beam --in pool_d.in --out out$k.tsv --done alldone.tsv --shard $k --of 3 --width 200 --depth 6400 --skip-existing --max-seconds 3300`, k=0,1,2 | 0 | call 4, 1,077 ids, 18 paths |
| same with `--max-seconds 2600` | 0 | call 5, 1,736 ids, 10 paths |
| `./beam --in remain6400.in --out out$k.tsv --shard $k --of 3 --width 200 --depth 6400 --skip-existing --max-seconds 3250`, k=0,1,2 | 0 | call 6, 451 ids, 6 paths |
| same with `--done alldone.tsv` | 0 | call 7, 791 ids, 17 paths, which completes the pool |
| `./beam --in fail6400.in --out outd$k.tsv --shard $k --of 3 --width 200 --depth 12800 --max-states 67108864 --skip-existing --max-seconds 1700`, k=0,1,2 | 0 | stage 2 probe, 81 ids, 0 paths, 817 CPU s |
| same with `--max-seconds 3100` | 0 | stage 2, 809 more ids, 9 paths |
| same with `--done alld.tsv --max-seconds 2300` | 0 | stage 2, 777 more ids, 10 paths |
| `./beam --in todo17.in --out out17.tsv --width 200 --depth 6400` | 0 | the 17 wall clock ids re-run to completion, 0 solved, 61 CPU s |
| `python3 verify.py` | 0 | after each batch, `chunk NN ids=M exit=0` and `verified ok: M of M` every time |
| `PYTHONPATH=upstream/competition/tools python3 -m verifier --manifest upstream/competition/tools/verifier/data/manifest.json --submission .ultramath/smw3z1kno/m3/paths_ac.submission.txt` | 0 | `accepted: true`, 85 results, 85 `ok`, 0 failures |

The last line is the whole claim in one command. 85 paths in one file, all accepted, exit 0. The receipt is `final_verdict.json`. The maximum length in that file is 12,574 moves and the maximum work is 261,151, both far inside the 100,000 and 5,000,000 limits, and 85 lines is inside the 500 line limit.

## 6. The merge file

`paths_ac.submission.txt` holds all 85 paths, one `id: [moves]` line each, sorted by id, and it is exactly the file the verifier command above replayed. Drop any line whose id you already hold with a shorter path. The 18 rows of the first table are the ones that are worth a full point if no team has them, and the 3 rows of the second table are the ones where my path beats the table.

## 7. What I would do with another eight hours

I would stop sweeping with this engine and spend the time on the two things the sweep showed to be worth more. The first is a second engine whose dedup is the cyclic class of each relator rather than the exact word, since an earlier canonical best-first took 1,267 ids at 7 CPU s per id on a similar pool, which is twenty times what the plain beam now returns per CPU second. The second is a guided search between the two specific states of the 550 Miller-Schupp open ids, because the sweep puts the plain beam below 0.54 percent there and each of those ids is a point no other team can share. If both were unavailable I would run the shallow sweep again on whatever the pool has become after the ingest, since the pool moved by 2,000 ids under me during this run and the 64 ids I lost to concurrent ingest show that the table grows faster than one engine can cover it.
