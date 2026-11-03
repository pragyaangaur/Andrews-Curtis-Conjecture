# m6 — Miller–Schupp reachability measurement (direction G)

Verdict: the 550 open Miller–Schupp scored ids are not blocked by search width — on a 60 id sample the smallest total relator length my searches ever reach is a mean of 18.05 letters against a target of 3 (12% off the initial 20.5), 21 of 60 ids admit no reduction at all even after 50000 cheapest-first pop-ups, an exhaustive complete ball to 6 effective moves (13k–23k states) shows 26 of 60 with zero reduction, and pushing 5 instances to depth 8 (up to 435k states) never improves on the depth 5–6 minimum; 549 of the 550 are distinct up to relabelling, none is equivalent to an already solved id, and none was solved.

## What I built (own code, written from the spec only)

`acabst.py`, `search.py`, `bfs.py` in this directory. I did not read, import or run `acc/engine.c`, `acc/engine.py`, `acc/greedy.py`, `acc/shorten.py` or any `acc/engine*` binary. The move table, free reduction and the canonicalisation suffixes come from `upstream/competition/tools/verifier/README.md` and `upstream/competition/rules/discovery.md`.

The engine is a quotient of the AC graph that is exact for relator lengths:

1. Conjugation (moves 6–13) acts trivially on the *circular* word of a relator, so it can be factored out. Free reduction on a circle is a well defined operation, so the class of a relator under conjugation is its cyclically reduced word modulo rotation, and I canonicalise it to the lexicographically least rotation.
2. Multiplication r0 ← r0·r1^±1 acts on classes: the class of the new r0 is the circular reduction of (class of r0)·(class of r1)^±1, which does not depend on which starting points were chosen, because rotating either factor only rotates the product.
3. Hence the abstract graph has 6 effective moves (2 inversions, 4 multiplications) on pairs of circular words, and every abstract edge lifts to a real AC path: rotate each relator with single letter conjugations (cost = number of letters rotated, all length preserving), apply the AC move, rotate back. Inversion commutes with cyclic reduction, so the lift is total.

Two consequences I use. (a) A breadth first search in the abstract graph is a *complete* search of the reachable classes, so "no state in the depth d ball has total relator length below X" is an exhaustive statement, not a heuristic one; it covers every real AC path whose effective (non-conjugation) move count is ≤ d, of any real length. (b) The abstract state count is much smaller than the real one, which is what makes the balls affordable: measured on `ac-09008` and `ac-05053` with my own 14 move BFS, the real ball has 15, 160, 1550 states at depth 1, 2, 3 while the abstract ball has 7, 38, 189, and at depth 4 14476 against 928, a factor 15.6.

The lift is checked end to end by my own replay and then by the official verifier; a training instance and five scored instances are verified below.

## Commands run, with exit codes

Data cross-check against the official manifest (my own script):

```
python3 -c '...'          # compare data/ms.in and data/scored.in with manifest.json
EXIT=0   # ms.in: 819 ids, 0 mismatches; scored.in relator 0: 0 mismatches; all 550 tight.open are scored challenges
```

Exhaustive depth 6 ball on the 60 id sample (`swarm/m6/ids60.txt`, seed 11 from `tight.open`):

```
timeout 600 python3 swarm/m6/bfs.py --idfile swarm/m6/ids60.txt --depth 6 --cap 300000 --out swarm/m6/ms_bfs60.tsv --paths swarm/m6/ms_paths_bfs.txt
EXIT=0     # 60/60 instances, 50.9 s wall, 19.7 s user, 0 solved
```

Deep balls (depth 8, cap 900000) on 5 ids, written to `swarm/m6/deep_profiles.tsv`:

```
python3 swarm/m6/deep.py ac-09008 ac-05053 ac-01226 ac-08225 ac-08317
EXIT=0     # ac-09008 37 s, ac-08225 25 s, ac-01226 32 s, ac-05053 28 s, ac-08317 ~40 s
```

Solve attempt on the 8 shortest ids of `runs/unsolved.in` (abstract best-first search, heuristic = total length, 60000 expansions):

```
python3 swarm/m6/solve_small.py swarm/m6/small_unsolved.txt
EXIT=0     # 5 of 8 solved, 9.4 s total
```

Official verifier on the five paths I found for scored ids:

```
PYTHONPATH=upstream/competition/tools python3 -m verifier --manifest upstream/competition/tools/verifier/data/manifest.json --submission swarm/m6/bonus_sub.txt --pretty
EXIT=0     # accepted: true, 5 results, all ok: true, lengths 30, 67, 74, 71, 209
```

Official verifier on my lifted path for the training instance:

```
PYTHONPATH=upstream/competition/tools python3 -m verifier --manifest upstream/competition/examples/training_manifest.json --submission swarm/m6/t_train.txt --pretty
EXIT=0     # accepted: true, 1 result, ok: true, length 17, work 124
```

My own replay also reproduces the published training solution `ms-train-0160: [6, 4, 2, 9, 1, 4, 1]` step for step and ends exactly at `[[1],[2]]`, which is a second independent check of the move table.

## Measurements

Sample: 60 ids drawn with `random.Random(11).shuffle` from `tight.open` (550 ids), exhaustive abstract ball to depth 6.

| quantity | value |
|---|---|
| ids | 60 |
| initial total relator length | 14–25, median 21, sum 1232 |
| ball size at depth 6 | 13099–23057, mean 20299 |
| best total relator length in the whole ball | median 19, sum 1139 (−7.5% of 1232) |
| mean reduction | 1.55 letters |
| ids with zero reduction at depth 6 | 26 / 60 |
| depth at which the minimum is first reached | 0:26, 1:5, 2:3, 3:4, 4:5, 5:8, 6:9 |
| smallest single relator length | initial 6:6, 7:25, 8:29 → reached 5:1, 6:12, 7:27, 8:20 |
| ids where the smallest relator got shorter | 16 / 60 |
| solved | 0 / 60 |
| CPU | 50.8 s wall for all 60 (single process, on a 4 core VM already running the coverage sweep) |

So after exhaustively enumerating every reachable state within 6 effective moves, the median instance still sits at 19 letters against a target of 3.

Deep balls, `deep_profiles.tsv`, cumulative minimum total relator length by depth:

| id | L0 | ball at depth 8 | min total reached | first at depth | min single |
|---|---|---|---|---|---|
| ac-09008 | 25 | 423447 | 19 | 6 | 7 |
| ac-08317 | 21 | 432887 | 15 | 6 | 6 |
| ac-05053 | 21 | 418741 | 16 | 5 | 7 |
| ac-08225 | 24 | 289811 | 20 | 5 | 7 |
| ac-01226 | 23 | 435505 | 19 | 1 | 8 |

The point of the table is the flat right hand side: for all five instances the minimum is reached by depth 5 or 6 and is never beaten through depth 8, i.e. through 300k–435k distinct reachable states. The ball is still growing by a factor ~4.5 per level at depth 8, so this is not the search running out of states: the reachable length has converged while the reachable set is still expanding. That is the shape of a wall, not of a narrow bottleneck.

Structural facts over all 550 `tight.open` ids (cheap, exact):

- every one of the 550 is a scored challenge in the official manifest, and `data/ms.in` agrees with the manifest exactly (0 mismatches over all 819 of its ids);
- every relator of every one of the 550 is already cyclically reduced, so no free shortening by conjugation is available at step 1;
- the abelianised relation matrix has determinant +1 for 285 and −1 for 265, so the obligatory unimodularity is satisfied for all and gives no obstruction and no help;
- initial smallest relator length: 5 for 10 ids, 6 for 48, 7 for 158, 8 for 334;
- initial total relator length: 14 for 6 ids up to 25 for 84 ids.

Which of the 550 are the same problem up to relabelling (canonical form = smallest over the 8 signed generator permutations × 2 relator orders, each relator already reduced to its circular class, so conjugation and rotation are quotiented out too):

- 549 distinct classes among the 550. The only duplicate pair is `ac-00413` and `ac-02089`. The relabelling is (x,y) -> (y,x^-1) together with a swap of the two relators: `ac-00413` has relators `(-2,-2,-2,-1,2,2,1)` and `(-2,-1,-1,-1,2,1,1)`, `ac-02089` has `(-2,-2,-2,-1,2,2,1)` and `(-2,-1,-1,2,1,1,1)`, and the map sends one onto the other exactly. That map sends the target `(x,y)` to `(y,x^-1)`, whose canonicalisation suffix is `[3,4,3,10]`, so a path of length L for one gives a path of length L+4 for the other. No path exists for either at the time of writing, so this is unused.
- Over all 819 `ms.in` ids there are 781 classes, i.e. 38 duplicated pairs.
- No id of the 550 is relabel-equivalent to any of the 222 solved ids in `runs/best.tsv`. There is no free win from the solved set.

Combined with the balls this says the 550 are genuinely 549 distinct hard problems, not one problem in many costumes.

## Second measurement: minimum total length reached by a length-first search

The depth balls bound the number of effective moves; a search ordered by total relator length bounds something else, the total length of the intermediate states it is willing to pay for. `swarm/m6/pb.py` is a priority queue ordered by total relator length, budget 50000 pops per id, run on the same 60 ids (`swarm/m6/pb60.tsv`, `swarm/m6/pb60.log`):

```
timeout 900 python3 swarm/m6/pb.py --idfile swarm/m6/ids60.txt --budget 50000 --out swarm/m6/pb60.tsv
EXIT=0     # 60/60 instances, 176 s total, 3.0M pops, 13.3M distinct abstract states, 0 solved
```

| quantity | value |
|---|---|
| initial total relator length | sum 1232, mean 20.5 |
| smallest total reached | sum 1083, mean 18.05, median 18, minimum 13 |
| reduction | 12.1% of the initial length, mean 2.48 letters |
| ids with zero reduction | 21 / 60 |
| best single relator length reached | 5:5, 6:15, 7:23, 8:17 ids |
| ids where the smallest relator got shorter | 21 / 60 |
| shortest remaining distance to the target of 3 | mean 15.1 |
| solved | 0 / 60 |
| states explored | 13.3M distinct states in 176 s (single process) |

Histogram of the smallest total relator length reached (out of 60): 13:2, 14:4, 15:9, 16:4, 17:11, 18:1, 19:14, 20:2, 21:5, 22:1, 23:5, 24:1, 25:1.

Two things stand out. First, 21 of the 60 ids cannot be reduced by a single letter even after exploring 50000 cheapest states, i.e. roughly 220k distinct reachable states each: for those the total length is not merely hard to reduce, it does not move. Second, the length-first search beats the exhaustive depth 6 ball on 29 of the 60 ids, which shows the balls are depth limited and the search is length limited; neither finds a way below ~60% of the initial length. No instance of the 550 came under 13 letters against a target of 3.

## Bonus: the same engine solves small scored ids

An abstract best-first search (priority = total relator length) with 60000 expansions solved 5 of the 8 shortest ids of `runs/unsolved.in`, in 9.4 s total. The paths are long because my lift pads them with the conjugation moves needed to re-canonicalise, so these lengths are an upper bound on a competitive path, not a good length: the abstract depths were 10, 20, 20, 19, 50 moves and the lifted real lengths 30, 67, 74, 71, 209. All five are accepted by the official verifier (receipt above). For comparison, `runs/best.tsv` at the time of writing lists `ac-04359` at 29 and `ac-00104` at 98, so my 67 for `ac-00104` would improve that record; `ac-00974`, `ac-04308` and `ac-00286` were not in `runs/best.tsv` at all.

## Verified paths (machine readable)

`swarm/m6/bonus_sub.txt`, ready to merge (all `ok: true` under the official verifier, exit 0):

```
ac-04359: [0, 4, 12, 10, 1, 12, 11, 13, 2, 6, 6, 9, 5, 12, 10, 13, 11, 0, 6, 3, 8, 7, 8, 7, 9, 4, 2, 4, 0, 1]
ac-00104: [1, 10, 5, 12, 1, 10, 10, 12, 11, 11, 5, 12, 5, 12, 5, 12, 10, 13, 10, 10, 1, 11, 11, 5, 12, 10, 5, 12, 10, 5, 12, 10, 0, 2, 6, 9, 1, 10, 2, 7, 8, 6, 9, 3, 8, 8, 8, 6, 4, 12, 12, 12, 10, 12, 3, 7, 9, 9, 3, 7, 5, 5, 0, 2, 5, 2, 8]
ac-00974: [3, 8, 6, 8, 7, 3, 8, 8, 8, 7, 9, 9, 6, 0, 7, 3, 8, 8, 2, 6, 6, 9, 7, 3, 8, 8, 8, 6, 9, 0, 7, 3, 8, 8, 7, 5, 12, 5, 12, 5, 12, 10, 13, 2, 8, 6, 0, 8, 7, 9, 4, 10, 10, 13, 3, 8, 6, 9, 7, 1, 10, 5, 12, 11, 12, 11, 13, 2, 4, 2, 2, 0, 4, 3]
ac-04308: [0, 6, 1, 10, 3, 8, 7, 7, 9, 4, 12, 10, 10, 1, 12, 11, 13, 4, 12, 10, 13, 10, 10, 1, 11, 11, 4, 12, 10, 10, 10, 2, 6, 9, 1, 10, 2, 7, 8, 6, 9, 3, 8, 6, 2, 7, 8, 6, 9, 3, 8, 6, 2, 7, 7, 9, 4, 12, 10, 12, 10, 3, 7, 5, 3, 7, 0, 2, 5, 2, 8]
ac-00286: [0, 6, 5, 12, 12, 10, 12, 11, 0, 7, 5, 12, 12, 12, 12, 10, 10, 3, 8, 8, 8, 7, 0, 8, 6, 6, 6, 3, 8, 8, 7, 7, 0, 6, 6, 3, 8, 7, 0, 6, 8, 8, 7, 3, 8, 8, 6, 9, 6, 3, 8, 8, 7, 7, 7, 9, 1, 11, 11, 13, 3, 6, 9, 9, 9, 0, 6, 8, 7, 4, 10, 13, 13, 13, 11, 0, 6, 9, 7, 5, 12, 12, 10, 13, 11, 13, 5, 12, 12, 10, 13, 1, 11, 5, 12, 10, 12, 10, 13, 11, 5, 12, 12, 10, 12, 11, 13, 10, 0, 6, 8, 7, 1, 11, 3, 8, 6, 8, 7, 9, 9, 6, 0, 7, 3, 8, 6, 9, 9, 1, 10, 3, 8, 8, 7, 1, 11, 3, 8, 6, 9, 9, 7, 9, 9, 5, 12, 12, 10, 13, 3, 8, 7, 9, 5, 12, 11, 13, 4, 10, 12, 11, 13, 5, 12, 10, 13, 13, 0, 6, 2, 8, 3, 7, 7, 9, 0, 6, 2, 8, 6, 2, 8, 3, 7, 7, 9, 0, 6, 4, 11, 11, 13, 10, 5, 12, 12, 10, 2, 8, 8, 6, 8, 5, 11, 13, 5, 11, 3]
```

Training instance, checked against the training manifest (exit 0):

```
ms-train-0160: [9, 9, 13, 0, 6, 5, 12, 2, 8, 3, 7, 5, 0, 2, 5, 2, 8]
```

## What I could not do

- I did not solve any of the 550. The best total length I can certify reachable for a sampled MS id is 13 (`ac-06672` with L0 15 and `ac-08038` with L0 16, from the length-first search; 15 for `ac-08317` exhaustively to depth 8), against a target of 3, so I have no path at all for these and cannot bound their length from above.
- The exhaustiveness is over *effective* moves: passing through conjugation is free in my ball, but a real path that spends 40 conjugation moves and 6 effective moves is covered, while one that needs 9 effective moves is not. Depth 9 is ~2M states per instance, which I did not spend given the 4 cores are busy with the coverage sweep.
- The relabelling analysis covers signed generator permutations and relator order only. A general automorphism of the free group would merge more ids; I did not attempt one.

Most useful single thing: the circular-word quotient (conjugation and rotation factored out exactly, 6 effective moves instead of 14) is both cheap and complete, and measuring in it says the 550 MS ids do not lack search width — the reachable total length bottoms out around 60–70% of the initial value and then stops moving out to 400k states, with 21–26 of 60 showing no gain at all — so more beam width or better A* scoring will not open these, while the same quotient solved 5 of the 8 shortest unsolved scored ids in under 10 s and gives fresh verified paths.