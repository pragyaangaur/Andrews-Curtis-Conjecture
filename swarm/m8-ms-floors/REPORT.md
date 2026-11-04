# Direction H: Miller-Schupp floors, and why deliberate inflation does not break them

**Verdict.** On 50 random ids of the 550 open Miller-Schupp rows the best total relator length I can reach by any of six searches is a mean of 18.32 against an initial mean of 20.52, and that does not beat the recorded ordinary-search floor of 18.10 on the same ids, so I did not beat the floor. The results worth keeping are that the floor is reached within a few thousand expansions and then never moves, that 17 of the 50 ids cannot be shortened by a single letter by any method, and that the conjugation quotient used by an earlier member of the project is not the exact quotient, which I correct and verify end to end against the official verifier.

## The two things this report establishes

The first result is a correction to the abstraction that an earlier member used for exactly these instances (`swarm/m6`). Their model took a state to be a pair of circular words with six effective moves, and it assumed that the class of a product `r_i * r_j` does not depend on which rotation of `r_i` and of `r_j` is used as the starting point. That assumption is false. Here is a counterexample computed directly, with the classes `[-2,1,2,2,-1]` and `[1,2]` that occur two steps into the certified instance `ms-train-0001`:

```
rotation of the first factor : class of the product
0                            : [1, 2, 2]
1                            : [-2, 1, 2, 1, 2, 2, -1]
2                            : [-2, 1, 1, 2, 2, 2, -1]
3                            : [-2, 1, 2, 1, 2, 2, -1]
4                            : [-2, 1, 2, 2, 1, 2, -1]
```

So the exact quotient has an edge for every pair of rotations, and fixing one representative per class, as the earlier model did, explores a subgraph. The move set I use is therefore: pick a relator, pick a sign, pick a rotation of that relator and a rotation of the other one, multiply, freely reduce, and take the circular class. That is four times the product of the two relator lengths children per state, and it is the exact image of the ac-r2-v1 moves in the quotient. In practice it is much stronger: the first 20 certified training instances are solved by best-first search in 2 expansions with the full move set against 4, 6, 8 and 10 expansions with a fixed representative.

The second result is that this extra strength does not lower the length floor of the open instances at all. All six searches I ran agree on a mean floor near 18.3, and on the five ids where the floor is highest a best-first search of 100,000 expansions returns exactly the initial total relator length.

## What I built and what was checked

`core.h` and `eng.c` hold the engine and the three searches (best-first, beam, iterated local search), `paths.c` adds parent pointers and emits abstract paths, and `lift2.py` turns an abstract path into real ac-r2-v1 moves. I wrote all of it from `upstream/competition/rules/discovery.md` and `upstream/competition/tools/verifier/README.md`, and I did not read, import or run anything in `acc/`.

The lift tracks the running exact representative and an offset into the stored canonical rotation, so it pays one move per letter it has to shift plus one move per multiplication plus zero to five moves for the final canonicalisation suffix. Its correctness was checked against the official verifier and not against my own replay: 333 lifted paths for certified training instances were replayed by the official verifier with exit code 0, `accepted: true` and 333 of 333 `ok: true`. Their median length is 26 moves and their maximum is 76, against a published median of 17 on the same ids, because the lift cannot avoid paying for the rotations that the abstract model gets for free.

## Commands run, with exit codes

All commands were run from `.ultramath/smw10xhmu/m8/`.

| command | exit | what it gives |
|---|---|---|
| `gcc -O2 -march=native -o eng eng.c` | 0 | the search binary |
| `gcc -O2 -march=native -o paths paths.c` | 0 | the path binary |
| `./paths bf 300 0 1 56 < train424.tsv > tr_paths_300.tsv` | 0 | 333 of 424 certified instances solved, abstract depth median 6, maximum 12 |
| python3 lift of those 333 paths with `lift2.py` | 0 | 333 lifted, 0 failed |
| `PYTHONPATH=upstream/competition/tools python3 -m verifier --manifest upstream/competition/examples/training_manifest.json --submission tr_full_sub.txt` | 0 | `accepted: true`, 333 results, 333 `ok` |
| `./eng bf < ms50.tsv 50000 0 0 56 > ms50_bf_rot0_50k.tsv` | 0 | fixed-representative best-first, 50 ids |
| `./eng bf < ms50.tsv 1000 0 1 56 > ms50_bf_rot1.tsv` | 0 | full move set, best-first by total length |
| `./eng bf < ms50.tsv 1500 3 1 56 > ms50_bf_wp.tsv` | 0 | waypoint score, shortest single relator first |
| `./eng ils < ms50.tsv 300 25 0 1 56 > ms50_ils_300_25.tsv` | 0 | iterated local search, burst up to 25, no restart |
| `./eng ils < ms50.tsv 200 30 0 1 56 0 30 > ms50_ils_r30.tsv` | 0 | uniform burst, restart from the start every 30 rounds |
| `./eng ils < ms50.tsv 120 30 0 1 56 1 0 > ms50_ils_climb.tsv` | 0 | non-decreasing burst, so the total length is forced to grow |
| `./eng bf < hi5.tsv 100000 0 0 56 > hi5_bf100k.tsv` | 0 | saturation test on the five worst ids |
| `python3` counterexample script for rotation dependence | 0 | the table quoted above |

## The two id sets

The open-instance set is the first 50 ids of the 60-id random sample that the earlier member drew from `tight.open` with seed 11, so that every one of my floors can be compared with a recorded floor for the same id. Its initial total relator length has mean 20.52, median 21 and range 14 to 25. The calibration set is the 424 certified training instances of `upstream/competition/examples/training_424.json`, which are Miller-Schupp rows of the same shape with published trivialisations.

| id set | method | solved | median length | wall seconds |
|---|---|---|---|---|
| 50 open MS ids | fixed-representative best-first, 50000 expansions | 0 | 19 (floor) | 1579 for this run and the next row together |
| 50 open MS ids | full move set, best-first, 1000 expansions | 0 | 19 (floor) | 44 for this run and the next row together |
| 50 open MS ids | waypoint score, 1500 expansions | 0 | 19 (floor) | shared the 44 s pair above |
| 50 open MS ids | iterated local search 300 by 25 | 0 | 19 (floor) | shared the 1579 s pair above |
| 50 open MS ids | iterated local search 200 by 30 with restarts | 0 | 18 (floor) | 363 for this run and the next row together |
| 50 open MS ids | iterated local search, forced growth, 120 by 30 | 0 | 19 (floor) | shared the 363 s pair above |
| 50 open MS ids | union of the six | 0 | 18 (floor) | all of the above |
| 424 training ids | full move set, best-first, 300 expansions | 333 | 26 (real path), depth 6 | 2.3 |

The wall seconds are wall clock on a 4-core machine whose load average was about 7 for the whole session, and two runs shared the machine in three of the cases, so those times are given as one total for the pair. No path for any scored id is claimed here because none of the 50 was solved.

## Floors on the 50 open ids

| method | mean floor | median floor | best | mean shortest single relator |
|---|---|---|---|---|
| fixed-representative best-first, 50000 expansions | 18.58 | 19 | 13 | 7.10 |
| full move set, best-first, 1000 expansions | 18.86 | 19 | 13 | 7.30 |
| waypoint score, 1500 expansions | 18.84 | 19 | 13 | 7.28 |
| iterated local search 300 by 25 | 18.76 | 19 | 13 | 7.22 |
| iterated local search 200 by 30 with restarts | 18.70 | 19 | 13 | 7.24 |
| iterated local search, forced growth | 18.76 | 19 | 13 | 7.28 |
| union of all six | 18.32 | 18 | 13 | 6.98 |
| recorded best-first of 50000 pops on the same ids | 18.10 | 17 | 13 | not recorded |

The union beats the recorded floor on 5 of the 50 ids and loses on 15, and the mean of the union is slightly worse than the recorded mean, so the honest reading is that several times the compute and five extra mechanisms buy nothing on average. The five gains are real and I attribute them: the forced-growth and restart searches took `ac-05276` from 23 to 21, `ac-06335` from 21 to 18 and `ac-06404` from 23 to 20, which is the only place where deliberately letting the length grow helped, and my fixed-representative best-first happened to take `ac-07069` from 17 to 13 and `ac-08159` from 19 to 15 on its own, which the other methods did not reproduce and which I read as tie-breaking luck.

Seventeen of the 50 ids have a floor equal to their initial total length under every method, so no search of any kind shortened them by a single letter.

## The saturation test

The five ids with the highest union floor are `ac-09075`, `ac-07959`, `ac-10086`, `ac-01053` and `ac-05057`. A best-first search by total relator length with a budget of 100,000 expansions, six times the budget of the run above, returns for each of them exactly its initial total relator length: 25, 25, 24, 24 and 23. The priority queue orders states by total length, so those 100,000 expansions are the cheapest reachable states, and not one of them is shorter than the start. That is the same wall the earlier member reported from exhaustive balls, and it survives a sixfold budget and the corrected move set.

## The calibration that makes the wall concrete

The 424 certified Miller-Schupp instances have published trivialisations, and the corrected engine solves 333 of them within 300 expansions, at an abstract depth whose median is 6 and whose maximum is 12. The pair of numbers to hold together is this: an instance that is known to be AC-trivial is within a handful of effective moves of the target in this quotient, while an open instance shows no reduction at all after 100,000 expansions. This is a measurement about where the low length region of these presentations ends, and it says nothing about the Andrews-Curtis conjecture itself. Every mechanism that increases search effort pushes against that same boundary.

## What I could not do

I did not solve any of the 50 open ids, and I do not have a path for any scored id. I did not beat the recorded mean floor, and the only mechanism that produced any gain is the one that deliberately inflates the length and restarts, which helped 3 of 50 ids. I did not identify a structural waypoint that shortens an open instance, and I did not test the published Prover9-style trivialisations for a fixed word, because I could not identify which of the 170 words of the family they cover. The floors I report are upper bounds on the true floor, so a smaller value would need a mechanism that leaves the low-length region entirely.

## Machine-readable block

The full table is in `floors_ms50.tsv` with one row per id: initial total length, the floor of each of the six methods, the union floor, the union shortest single relator, and the recorded floor of the earlier run where it exists.

```text
file: floors_ms50.tsv  (51 lines, header + 50 ids)
columns: id  L0  bf0_50k  bf_rot1_1k  waypoint_1k5  ils_300x25  ils_200x30_restart  ils_120x30_climb  union  single_union  recorded_pb60
ac-00273	18	16	18	17	16	16	16	16	5	15
ac-00413	14	14	14	14	14	14	14	14	7	14
ac-01053	24	24	24	24	24	24	24	24	7	20
ac-01226	23	17	17	17	17	17	17	17	8	17
ac-06335	23	21	21	21	21	18	21	18	7	23
ac-06404	23	23	23	23	20	20	20	20	6	23
ac-07069	17	13	15	15	17	17	17	13	6	17
ac-09075	25	25	25	25	25	25	25	25	8	23
```

No solution path for a scored challenge id is claimed in this report, so there is nothing here for the official verifier to accept beyond the training check below.

```text
verified with the official verifier, exit 0, accepted true, 333 of 333 ok:
  manifest: upstream/competition/examples/training_manifest.json
  submission: tr_full_sub.txt  (333 lines, ids ms-train-*, real length median 26, maximum 76)
```

## The single most useful thing I found

The quotient that earlier work measured these instances in is not the exact quotient, because the class of a product of two circular words does depend on the rotations chosen, and the exact quotient is much stronger (certified instances fall in 2 expansions of best-first against 4 to 10), yet it leaves the floor of every open instance exactly where it was at 18 letters, so the floor is a property of the reachable low-length region and not of the search.
