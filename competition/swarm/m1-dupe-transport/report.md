# Independent pass: symmetry classes, duplicate audit, and free solutions by path transport (direction d8, member m1)

**Verdict:** every path we already claim replays exactly, the scored pool contains no duplicate presentation and only 64 symmetry-duplicate pairs, and the 32-element transport symmetry of `ac-r2-v1` converts 44 presentations that `runs/best.tsv` does not solve into **44 solutions the official verifier accepts (exit 0, 44/44 ok)**, for 3.3 s of CPU and no search at all.

No file in `runs/`, `results/`, `submission/`, `acc/`, `lean/` or `notes/` was modified. Nothing was uploaded and no git command was run. My move implementation (`acmoves.py`) and my search (`transport.py`, `final.py`) were written from `upstream/competition/tools/verifier/README.md`; `acc/engine.c`, `acc/engine.py`, `acc/greedy.py`, `acc/shorten.py` and every compiled `acc/engine*` binary were not read, called or imported.

## What the symmetry is

The AC problem is to reach the exact ordered target `(x, y)`. Every one of the 14 moves is a formula in the letters `+-x, +-y` together with the two relator slots. A signed permutation of the generators therefore sends a legal move to a legal move: only the conjugation ids change (6<->8, 7<->9, 10<->12, 11<->13 under `x<->y`; and 6<->7, 10<->11, 8<->9, 12<->13 under `x -> x^-1`). A relator inversion is literally the move 0 or 1. So for each transform `tau = (signed permutation, invert r0?, invert r1?)` there are 32 of them, and a path `P -> (x,y)` becomes a path `tau(P) -> tau(x,y)`, which the published canonicalization table completes to `(x,y)`:

| final state | extra moves to reach `(x,y)` |
|---|---|
| (x,y) | 0 |
| (x,y^-1) | 1 |
| (x^-1,y) | 1 |
| (x^-1,y^-1) | 2 |
| (y^-1,x) | 4 |
| (y,x^-1) | 4 |
| (y^-1,x^-1) | 4 |
| (y,x) | 5 |

A relator inversion adds one move each, so every transform costs at most 7 moves.

## Measured numbers

**Implementation cross-check.** My move implementation reproduces the published training example exactly: `ms-train-0160` with `[6,4,2,9,1,4,1]` reaches `((1,),(2,))` with work 46 and peak total relator length 12, matching `upstream/competition/examples/training_424.json`.

**Our own paths.** Replaying every row of two snapshots of `runs/best.tsv` with my own code: 295/295 and 341/341 rows reach exactly `((1,),(2,))`, the `length` column equals the number of moves in `path`, work stays below 5,000,000 and the total relator length below 10,000. Zero failures.

**Data pipeline.** `data/scored.in` matches the official manifest's `ac-*` challenges for all 10,115 ids: 0 mismatches in relator words, 0 in id set. The 10,115 ids are unique and the 10,115 presentations are pairwise distinct, so there is **no exact duplicate presentation** in the scored pool and no free solution from plain duplication.

**Symmetry classes.** Under the 32 transforms the 10,115 presentations fall into 10,051 orbits: 9,987 singletons and 64 orbits of size 2, none larger. For all 64 pairs both members have the same solved status, so the symmetry alone yields no free solution; the orbit structure does show that the pool is not symmetry-redundant beyond those 64 pairs.

**Stale sample file.** `runs/unsolved.in` has 9,893 lines, which is 10,115 - 222: it is a snapshot from when `runs/best.tsv` had 222 rows. It disagrees with `data/scored.in` on 0 presentations, and 73 ids solved since then are still listed there as unsolved. Anyone sampling from it is re-solving known work.

**Transport correctness.** 295 paths x 32 transforms = 9,440 transported paths, and 60 paths x 32 transforms in both directions = 3,840, all reach `((1,),(2,))`. 469,920 synthetic one-extra-move attachments also replay. Zero failures.

**Yield.** For every scored presentation Q I looked for a transform `tau` such that `tau(Q)` is a state some solved path visits, or one legal move from such a state. On the 295-row snapshot: 19 ids sit exactly on a solved path and 14 more within one move, 33 candidates. On the 341-row snapshot: 28 and 44. Every candidate was replayed with my own code and then checked by the official verifier. The pass costs 3.3 s and under 90 MB.

## Official verifier

```
PYTHONPATH=../../../upstream/competition/tools python3 -m verifier \
  --manifest ../../../upstream/competition/tools/verifier/data/manifest.json \
  --submission solutions.txt --pretty
```

Exit code 0, `accepted: true`, 44 results, 44 `ok: true`, 0 failures, path lengths 70 to 1293, largest `work` 23591, every receipt carries a `certificate_hash`. Total moves across the 44 new solutions: 16795.

Share of these ids also present in the live `runs/best.tsv` at 14:49 UTC (341 rows): **0**. Share of these ids among the 550 `tight.open` Miller-Schupp ids of `data/ms_hits_tight.json`: **0**, so this mechanism does not reach the hard core.

## Provenance of each new solution

`source[k]` is the state at index k of that id's path in `runs/best.tsv`; `inv` is the move taken to get back onto that path (-1 means the transform of the new presentation is exactly `source[k]`); `tau` is the transform used. The new path is `tau^-1` of (`inv`, then `source[k:]`).

```
id          length  source     k    inv  tau                    snapshot
ac-09776        70  ac-00331    59   11  Tau((1, -2),1,-1)     295
ac-04308        85  ac-00170   317    7  Tau((2, -1),1,1)      295
ac-09910        90  ac-00331    39   11  Tau((1, -2),1,-1)     295
ac-03696       101  ac-02665     4    8  Tau((1, 2),1,1)       295
ac-04193       102  ac-01120    25   12  Tau((-1, 2),1,-1)     295
ac-03853       105  ac-01784     4    1  Tau((1, 2),1,1)       295
ac-00974       118  ac-05327   113    9  Tau((1, -2),1,1)      341
ac-04121       119  ac-02637    21    1  Tau((2, 1),-1,1)      295
ac-07091       144  ac-05086   251   12  Tau((-2, 1),1,1)      295
ac-07068       146  ac-05086   250    4  Tau((-2, 1),1,-1)     295
ac-00286       163  ac-05275    40    7  Tau((-2, -1),1,-1)    341
ac-09070       166  ac-05275    36    1  Tau((-2, -1),1,1)     341
ac-08323       167  ac-05326    88    7  Tau((2, -1),-1,1)     341
ac-03919       174  ac-05326    81    8  Tau((2, -1),1,-1)     341
ac-05406       174  ac-05275    28    0  Tau((-2, 1),1,1)      341
ac-04416       176  ac-05326    79    8  Tau((2, -1),1,-1)     341
ac-08651       185  ac-05326    71   13  Tau((2, 1),-1,1)      341
ac-09717       187  ac-05326    68    1  Tau((2, 1),1,1)       341
ac-09327       190  ac-05326    65    1  Tau((2, 1),1,1)       341
ac-00828       193  ac-05326    62    1  Tau((2, 1),1,1)       341
ac-00513       196  ac-05326    59    1  Tau((2, 1),1,1)       341
ac-07031       209  ac-05326    46    1  Tau((2, 1),1,1)       341
ac-04282       216  ac-05326    40    8  Tau((2, 1),1,-1)      341
ac-04353       353  ac-07749    26   13  Tau((2, 1),1,-1)      295
ac-06818       369  ac-05160   320   13  Tau((1, -2),-1,1)     295
ac-05613       375  ac-05160   313    0  Tau((1, 2),1,-1)      295
ac-03246       379  ac-05222   549   -1  Tau((-2, -1),1,1)     295
ac-06903       381  ac-02770   684    7  Tau((2, -1),1,-1)     341
ac-06236       397  ac-02770   668    0  Tau((2, -1),1,-1)     341
ac-10095       473  ac-00121   524   12  Tau((1, 2),-1,1)      295
ac-08581       577  ac-00049   418    7  Tau((-1, -2),-1,-1)   295
ac-06975       582  ac-02784   176    0  Tau((2, 1),1,-1)      341
ac-08275       587  ac-00147   761   12  Tau((-1, 2),1,-1)     295
ac-03254       606  ac-00147   742    9  Tau((-1, -2),1,1)     295
ac-09835       624  ac-00204   848   13  Tau((1, -2),-1,-1)    341
ac-03402       640  ac-05160    49    0  Tau((1, -2),1,-1)     295
ac-04276       654  ac-02784   105    8  Tau((2, 1),-1,-1)     341
ac-07215       724  ac-00267   417   11  Tau((2, -1),1,-1)     341
ac-09883       762  ac-00204   708    6  Tau((1, 2),1,-1)      341
ac-09177       776  ac-02587   322   -1  Tau((1, 2),1,1)       295
ac-04769       857  ac-00195   357    1  Tau((1, 2),1,1)       341
ac-03364       926  ac-00028   445    0  Tau((1, -2),1,1)      295
ac-00766       984  ac-02770    82   13  Tau((2, 1),1,-1)      341
ac-08364      1293  ac-00174   217    1  Tau((1, -2),1,1)      295
```

## Verified paths, machine-readable

The 23 solutions of at most 250 moves are inline below; all 44 are in `solutions.txt`, in exactly the format the official verifier accepts.

```text
ac-09776: [1, 11, 5, 12, 12, 5, 1, 8, 13, 13, 11, 5, 1, 12, 5, 1, 10, 5, 11, 12, 5, 1, 12, 5, 1, 12, 5, 1, 12, 5, 1, 12, 5, 1, 12, 5, 1, 12, 5, 1, 12, 5, 1, 8, 10, 13, 13, 13, 4, 13, 13, 4, 13, 5, 12, 12, 5, 12, 12, 3, 8, 13, 4, 2, 2, 2, 2, 0, 3, 1]
ac-04308: [8, 10, 4, 9, 1, 6, 8, 11, 12, 10, 8, 4, 3, 1, 7, 9, 6, 11, 3, 13, 10, 0, 2, 1, 6, 5, 9, 7, 13, 4, 0, 10, 12, 3, 0, 1, 4, 9, 10, 12, 4, 7, 12, 5, 8, 12, 10, 5, 6, 10, 13, 5, 9, 7, 4, 1, 10, 12, 4, 1, 9, 4, 10, 4, 12, 0, 7, 10, 12, 3, 9, 7, 5, 13, 11, 4, 6, 2, 4, 4, 2, 2, 5, 2, 8]
ac-09910: [1, 11, 5, 1, 8, 11, 5, 1, 12, 5, 1, 10, 5, 11, 12, 5, 1, 12, 5, 9, 12, 10, 5, 12, 12, 5, 1, 8, 13, 13, 11, 5, 1, 12, 5, 1, 10, 5, 11, 12, 5, 1, 12, 5, 1, 12, 5, 1, 12, 5, 1, 12, 5, 1, 12, 5, 1, 12, 5, 1, 12, 5, 1, 8, 10, 13, 13, 13, 4, 13, 13, 4, 13, 5, 12, 12, 5, 12, 12, 3, 8, 13, 4, 2, 2, 2, 2, 0, 3, 1]
ac-03696: [8, 11, 11, 11, 4, 13, 10, 4, 1, 11, 4, 1, 13, 4, 1, 10, 4, 11, 13, 4, 1, 13, 4, 13, 10, 4, 8, 11, 4, 6, 12, 10, 5, 13, 5, 12, 10, 5, 12, 10, 5, 1, 9, 12, 5, 11, 12, 5, 13, 5, 7, 11, 12, 4, 13, 13, 4, 10, 4, 10, 12, 5, 12, 12, 5, 6, 12, 5, 13, 5, 7, 11, 12, 4, 8, 13, 4, 1, 13, 4, 1, 13, 4, 1, 13, 4, 8, 13, 4, 6, 12, 10, 3, 9, 4, 2, 2, 2, 2, 2, 1]
ac-04193: [1, 12, 10, 10, 10, 5, 8, 11, 11, 11, 13, 4, 1, 13, 4, 1, 10, 4, 11, 13, 4, 1, 13, 4, 13, 10, 4, 8, 11, 4, 6, 12, 10, 5, 13, 5, 12, 10, 5, 12, 10, 5, 1, 9, 12, 5, 11, 12, 5, 13, 5, 7, 11, 12, 4, 13, 13, 4, 10, 4, 10, 12, 5, 12, 12, 5, 6, 12, 5, 13, 5, 7, 11, 12, 4, 8, 13, 4, 1, 13, 4, 1, 13, 4, 1, 13, 4, 8, 13, 4, 0, 9, 2, 9, 5, 3, 3, 3, 3, 3, 1, 0]
ac-03853: [1, 11, 5, 12, 12, 5, 13, 13, 11, 5, 8, 11, 12, 5, 1, 12, 5, 1, 12, 5, 1, 10, 5, 11, 12, 5, 1, 12, 5, 12, 10, 5, 9, 11, 5, 6, 13, 10, 4, 12, 4, 13, 10, 4, 13, 10, 4, 1, 8, 13, 4, 11, 13, 4, 12, 4, 7, 11, 13, 5, 12, 12, 5, 10, 5, 10, 13, 4, 13, 13, 4, 6, 13, 4, 12, 4, 7, 11, 13, 5, 9, 12, 5, 1, 12, 5, 1, 12, 5, 1, 12, 5, 9, 12, 5, 8, 2, 8, 5, 3, 3, 3, 3, 3, 0]
ac-00974: [8, 4, 13, 10, 13, 4, 9, 6, 12, 11, 12, 5, 7, 11, 9, 3, 6, 10, 12, 2, 5, 1, 7, 4, 6, 9, 2, 0, 8, 2, 9, 6, 2, 0, 6, 10, 13, 3, 8, 7, 3, 8, 7, 3, 6, 9, 6, 9, 2, 0, 9, 9, 6, 11, 3, 7, 8, 3, 1, 8, 2, 0, 10, 2, 0, 6, 8, 7, 8, 13, 2, 8, 1, 5, 9, 2, 9, 13, 13, 10, 3, 1, 5, 10, 13, 5, 1, 6, 10, 13, 2, 9, 12, 11, 12, 4, 0, 8, 13, 10, 2, 7, 13, 11, 4, 6, 13, 10, 3, 8, 4, 2, 2, 2, 2, 2, 1, 1]
ac-04121: [0, 1, 11, 4, 12, 12, 4, 6, 12, 4, 11, 12, 4, 7, 11, 12, 5, 8, 10, 5, 11, 13, 5, 1, 13, 5, 1, 13, 5, 1, 13, 5, 13, 10, 5, 1, 11, 5, 1, 13, 5, 1, 9, 10, 5, 10, 12, 12, 4, 12, 12, 4, 8, 12, 12, 11, 5, 1, 13, 5, 1, 10, 5, 11, 13, 5, 1, 13, 5, 1, 13, 5, 1, 13, 5, 1, 13, 5, 1, 13, 5, 1, 13, 5, 1, 13, 5, 1, 9, 10, 12, 12, 12, 4, 12, 12, 4, 12, 5, 13, 13, 5, 13, 13, 3, 9, 2, 5, 5, 10, 5, 5, 5, 5, 0, 2, 5, 2, 8]
ac-07091: [11, 8, 11, 11, 5, 9, 6, 10, 4, 8, 7, 10, 10, 12, 12, 11, 4, 13, 13, 4, 6, 13, 4, 11, 4, 7, 11, 13, 5, 10, 5, 0, 1, 9, 9, 11, 12, 10, 4, 1, 8, 11, 4, 1, 12, 4, 1, 12, 4, 1, 12, 4, 1, 8, 10, 4, 10, 4, 1, 9, 9, 11, 11, 12, 10, 4, 1, 8, 11, 4, 1, 12, 4, 1, 12, 4, 1, 12, 4, 1, 8, 10, 4, 10, 13, 5, 13, 13, 5, 6, 13, 5, 7, 11, 13, 4, 0, 9, 10, 5, 11, 12, 5, 1, 12, 5, 1, 12, 5, 1, 12, 5, 1, 12, 5, 1, 12, 5, 1, 12, 5, 1, 12, 5, 9, 12, 5, 0, 8, 8, 13, 2, 9, 3, 5, 5, 5, 5, 5, 5, 3, 4, 3, 10]
ac-07068: [1, 4, 1, 8, 11, 11, 5, 9, 6, 10, 4, 8, 7, 10, 10, 12, 12, 11, 4, 13, 13, 4, 6, 13, 4, 11, 4, 7, 11, 13, 5, 10, 5, 0, 1, 9, 9, 11, 12, 10, 4, 1, 8, 11, 4, 1, 12, 4, 1, 12, 4, 1, 12, 4, 1, 8, 10, 4, 10, 4, 1, 9, 9, 11, 11, 12, 10, 4, 1, 8, 11, 4, 1, 12, 4, 1, 12, 4, 1, 12, 4, 1, 8, 10, 4, 10, 13, 5, 13, 13, 5, 6, 13, 5, 7, 11, 13, 4, 0, 9, 10, 5, 11, 12, 5, 1, 12, 5, 1, 12, 5, 1, 12, 5, 1, 12, 5, 1, 12, 5, 1, 12, 5, 1, 12, 5, 9, 12, 5, 0, 8, 8, 13, 2, 9, 3, 5, 5, 5, 5, 5, 5, 3, 4, 3, 10]
ac-00286: [1, 8, 4, 8, 11, 13, 4, 1, 13, 4, 13, 0, 1, 8, 6, 9, 13, 7, 2, 6, 8, 7, 2, 12, 10, 3, 7, 9, 11, 3, 0, 1, 9, 6, 8, 13, 10, 3, 0, 8, 8, 7, 13, 11, 9, 12, 5, 9, 9, 7, 2, 1, 8, 4, 9, 2, 6, 9, 12, 10, 3, 6, 8, 10, 3, 1, 8, 11, 2, 6, 8, 2, 6, 8, 2, 9, 7, 9, 11, 13, 3, 0, 7, 9, 9, 10, 2, 0, 8, 11, 3, 1, 9, 2, 0, 10, 2, 1, 6, 9, 7, 9, 11, 3, 0, 9, 10, 3, 0, 8, 6, 2, 0, 7, 12, 9, 5, 8, 8, 12, 2, 12, 10, 3, 1, 5, 10, 12, 5, 1, 6, 10, 12, 2, 8, 13, 11, 13, 4, 9, 0, 12, 10, 2, 12, 4, 11, 9, 7, 12, 2, 8, 3, 5, 5, 5, 5, 5, 5, 2, 0, 4, 3]
ac-09070: [1, 12, 4, 8, 10, 4, 8, 11, 13, 4, 1, 13, 4, 13, 0, 1, 8, 6, 9, 13, 7, 2, 6, 8, 7, 2, 12, 10, 3, 7, 9, 11, 3, 0, 1, 9, 6, 8, 13, 10, 3, 0, 8, 8, 7, 13, 11, 9, 12, 5, 9, 9, 7, 2, 1, 8, 4, 9, 2, 6, 9, 12, 10, 3, 6, 8, 10, 3, 1, 8, 11, 2, 6, 8, 2, 6, 8, 2, 9, 7, 9, 11, 13, 3, 0, 7, 9, 9, 10, 2, 0, 8, 11, 3, 1, 9, 2, 0, 10, 2, 1, 6, 9, 7, 9, 11, 3, 0, 9, 10, 3, 0, 8, 6, 2, 0, 7, 12, 9, 5, 8, 8, 12, 2, 12, 10, 3, 1, 5, 10, 12, 5, 1, 6, 10, 12, 2, 8, 13, 11, 13, 4, 9, 0, 12, 10, 2, 12, 4, 11, 9, 7, 12, 2, 8, 3, 5, 5, 5, 5, 5, 5, 2, 0, 4, 3]
ac-08323: [0, 8, 11, 4, 1, 12, 4, 12, 1, 8, 8, 10, 13, 3, 8, 7, 8, 3, 0, 12, 3, 8, 7, 8, 3, 0, 1, 13, 10, 4, 3, 1, 5, 0, 7, 8, 5, 7, 8, 4, 9, 6, 10, 12, 11, 5, 10, 13, 11, 12, 4, 1, 9, 12, 12, 5, 1, 8, 13, 8, 3, 8, 6, 12, 5, 7, 9, 11, 4, 8, 10, 2, 7, 8, 2, 0, 9, 2, 0, 7, 11, 12, 3, 1, 9, 2, 9, 6, 2, 9, 6, 2, 1, 9, 6, 9, 9, 2, 0, 8, 8, 7, 10, 3, 6, 9, 3, 9, 3, 0, 11, 3, 0, 7, 9, 6, 9, 12, 3, 9, 5, 8, 2, 8, 12, 12, 11, 3, 1, 5, 11, 12, 5, 1, 7, 11, 12, 2, 8, 13, 10, 13, 4, 0, 9, 12, 11, 2, 12, 4, 10, 9, 6, 12, 2, 8, 3, 5, 5, 5, 5, 5, 5, 2, 5, 2, 8]
ac-03919: [1, 6, 0, 10, 5, 1, 7, 8, 13, 11, 4, 1, 12, 4, 12, 1, 8, 8, 10, 13, 3, 8, 7, 8, 3, 0, 12, 3, 8, 7, 8, 3, 0, 1, 13, 10, 4, 3, 1, 5, 0, 7, 8, 5, 7, 8, 4, 9, 6, 10, 12, 11, 5, 10, 13, 11, 12, 4, 1, 9, 12, 12, 5, 1, 8, 13, 8, 3, 8, 6, 12, 5, 7, 9, 11, 4, 8, 10, 2, 7, 8, 2, 0, 9, 2, 0, 7, 11, 12, 3, 1, 9, 2, 9, 6, 2, 9, 6, 2, 1, 9, 6, 9, 9, 2, 0, 8, 8, 7, 10, 3, 6, 9, 3, 9, 3, 0, 11, 3, 0, 7, 9, 6, 9, 12, 3, 9, 5, 8, 2, 8, 12, 12, 11, 3, 1, 5, 11, 12, 5, 1, 7, 11, 12, 2, 8, 13, 10, 13, 4, 0, 9, 12, 11, 2, 12, 4, 10, 9, 6, 12, 2, 8, 3, 5, 5, 5, 5, 5, 5, 2, 5, 2, 8]
ac-05406: [0, 6, 8, 8, 12, 12, 5, 7, 11, 13, 4, 9, 10, 4, 9, 11, 12, 4, 1, 12, 4, 12, 0, 1, 9, 6, 8, 12, 7, 2, 6, 9, 7, 2, 13, 10, 3, 7, 8, 11, 3, 0, 1, 8, 6, 9, 12, 10, 3, 0, 9, 9, 7, 12, 11, 8, 13, 5, 8, 8, 7, 2, 1, 9, 4, 8, 2, 6, 8, 13, 10, 3, 6, 9, 10, 3, 1, 9, 11, 2, 6, 9, 2, 6, 9, 2, 8, 7, 8, 11, 12, 3, 0, 7, 8, 8, 10, 2, 0, 9, 11, 3, 1, 8, 2, 0, 10, 2, 1, 6, 8, 7, 8, 11, 3, 0, 8, 10, 3, 0, 9, 6, 2, 0, 7, 13, 8, 5, 9, 9, 13, 2, 13, 10, 3, 1, 5, 10, 13, 5, 1, 6, 10, 13, 2, 9, 12, 11, 12, 4, 8, 0, 13, 10, 2, 13, 4, 11, 8, 7, 13, 2, 9, 3, 5, 5, 5, 5, 5, 5, 3, 4, 3, 10]
ac-04416: [1, 6, 10, 4, 0, 10, 5, 1, 7, 8, 13, 11, 4, 1, 12, 4, 12, 1, 8, 8, 10, 13, 3, 8, 7, 8, 3, 0, 12, 3, 8, 7, 8, 3, 0, 1, 13, 10, 4, 3, 1, 5, 0, 7, 8, 5, 7, 8, 4, 9, 6, 10, 12, 11, 5, 10, 13, 11, 12, 4, 1, 9, 12, 12, 5, 1, 8, 13, 8, 3, 8, 6, 12, 5, 7, 9, 11, 4, 8, 10, 2, 7, 8, 2, 0, 9, 2, 0, 7, 11, 12, 3, 1, 9, 2, 9, 6, 2, 9, 6, 2, 1, 9, 6, 9, 9, 2, 0, 8, 8, 7, 10, 3, 6, 9, 3, 9, 3, 0, 11, 3, 0, 7, 9, 6, 9, 12, 3, 9, 5, 8, 2, 8, 12, 12, 11, 3, 1, 5, 11, 12, 5, 1, 7, 11, 12, 2, 8, 13, 10, 13, 4, 0, 9, 12, 11, 2, 12, 4, 10, 9, 6, 12, 2, 8, 3, 5, 5, 5, 5, 5, 5, 2, 5, 2, 8]
ac-08651: [0, 11, 8, 8, 8, 11, 13, 5, 6, 12, 10, 4, 0, 10, 5, 1, 7, 9, 12, 11, 4, 1, 13, 4, 13, 1, 9, 9, 10, 12, 3, 9, 7, 9, 3, 0, 13, 3, 9, 7, 9, 3, 0, 1, 12, 10, 4, 3, 1, 5, 0, 7, 9, 5, 7, 9, 4, 8, 6, 10, 13, 11, 5, 10, 12, 11, 13, 4, 1, 8, 13, 13, 5, 1, 9, 12, 9, 3, 9, 6, 13, 5, 7, 8, 11, 4, 9, 10, 2, 7, 9, 2, 0, 8, 2, 0, 7, 11, 13, 3, 1, 8, 2, 8, 6, 2, 8, 6, 2, 1, 8, 6, 8, 8, 2, 0, 9, 9, 7, 10, 3, 6, 8, 3, 8, 3, 0, 11, 3, 0, 7, 8, 6, 8, 13, 3, 8, 5, 9, 2, 9, 13, 13, 11, 3, 1, 5, 11, 13, 5, 1, 7, 11, 13, 2, 9, 12, 10, 12, 4, 0, 8, 13, 11, 2, 13, 4, 10, 8, 6, 13, 2, 9, 3, 5, 5, 5, 5, 5, 5, 0, 2, 5, 2, 8]
ac-09717: [1, 4, 0, 1, 8, 8, 8, 11, 13, 5, 6, 12, 10, 4, 0, 10, 5, 1, 7, 9, 12, 11, 4, 1, 13, 4, 13, 1, 9, 9, 10, 12, 3, 9, 7, 9, 3, 0, 13, 3, 9, 7, 9, 3, 0, 1, 12, 10, 4, 3, 1, 5, 0, 7, 9, 5, 7, 9, 4, 8, 6, 10, 13, 11, 5, 10, 12, 11, 13, 4, 1, 8, 13, 13, 5, 1, 9, 12, 9, 3, 9, 6, 13, 5, 7, 8, 11, 4, 9, 10, 2, 7, 9, 2, 0, 8, 2, 0, 7, 11, 13, 3, 1, 8, 2, 8, 6, 2, 8, 6, 2, 1, 8, 6, 8, 8, 2, 0, 9, 9, 7, 10, 3, 6, 8, 3, 8, 3, 0, 11, 3, 0, 7, 8, 6, 8, 13, 3, 8, 5, 9, 2, 9, 13, 13, 11, 3, 1, 5, 11, 13, 5, 1, 7, 11, 13, 2, 9, 12, 10, 12, 4, 0, 8, 13, 11, 2, 13, 4, 10, 8, 6, 13, 2, 9, 3, 5, 5, 5, 5, 5, 5, 0, 2, 5, 2, 8]
ac-09327: [1, 12, 4, 10, 4, 0, 1, 8, 8, 8, 11, 13, 5, 6, 12, 10, 4, 0, 10, 5, 1, 7, 9, 12, 11, 4, 1, 13, 4, 13, 1, 9, 9, 10, 12, 3, 9, 7, 9, 3, 0, 13, 3, 9, 7, 9, 3, 0, 1, 12, 10, 4, 3, 1, 5, 0, 7, 9, 5, 7, 9, 4, 8, 6, 10, 13, 11, 5, 10, 12, 11, 13, 4, 1, 8, 13, 13, 5, 1, 9, 12, 9, 3, 9, 6, 13, 5, 7, 8, 11, 4, 9, 10, 2, 7, 9, 2, 0, 8, 2, 0, 7, 11, 13, 3, 1, 8, 2, 8, 6, 2, 8, 6, 2, 1, 8, 6, 8, 8, 2, 0, 9, 9, 7, 10, 3, 6, 8, 3, 8, 3, 0, 11, 3, 0, 7, 8, 6, 8, 13, 3, 8, 5, 9, 2, 9, 13, 13, 11, 3, 1, 5, 11, 13, 5, 1, 7, 11, 13, 2, 9, 12, 10, 12, 4, 0, 8, 13, 11, 2, 13, 4, 10, 8, 6, 13, 2, 9, 3, 5, 5, 5, 5, 5, 5, 0, 2, 5, 2, 8]
ac-00828: [1, 12, 11, 5, 12, 4, 10, 4, 0, 1, 8, 8, 8, 11, 13, 5, 6, 12, 10, 4, 0, 10, 5, 1, 7, 9, 12, 11, 4, 1, 13, 4, 13, 1, 9, 9, 10, 12, 3, 9, 7, 9, 3, 0, 13, 3, 9, 7, 9, 3, 0, 1, 12, 10, 4, 3, 1, 5, 0, 7, 9, 5, 7, 9, 4, 8, 6, 10, 13, 11, 5, 10, 12, 11, 13, 4, 1, 8, 13, 13, 5, 1, 9, 12, 9, 3, 9, 6, 13, 5, 7, 8, 11, 4, 9, 10, 2, 7, 9, 2, 0, 8, 2, 0, 7, 11, 13, 3, 1, 8, 2, 8, 6, 2, 8, 6, 2, 1, 8, 6, 8, 8, 2, 0, 9, 9, 7, 10, 3, 6, 8, 3, 8, 3, 0, 11, 3, 0, 7, 8, 6, 8, 13, 3, 8, 5, 9, 2, 9, 13, 13, 11, 3, 1, 5, 11, 13, 5, 1, 7, 11, 13, 2, 9, 12, 10, 12, 4, 0, 8, 13, 11, 2, 13, 4, 10, 8, 6, 13, 2, 9, 3, 5, 5, 5, 5, 5, 5, 0, 2, 5, 2, 8]
ac-00513: [1, 12, 4, 10, 12, 11, 5, 12, 4, 10, 4, 0, 1, 8, 8, 8, 11, 13, 5, 6, 12, 10, 4, 0, 10, 5, 1, 7, 9, 12, 11, 4, 1, 13, 4, 13, 1, 9, 9, 10, 12, 3, 9, 7, 9, 3, 0, 13, 3, 9, 7, 9, 3, 0, 1, 12, 10, 4, 3, 1, 5, 0, 7, 9, 5, 7, 9, 4, 8, 6, 10, 13, 11, 5, 10, 12, 11, 13, 4, 1, 8, 13, 13, 5, 1, 9, 12, 9, 3, 9, 6, 13, 5, 7, 8, 11, 4, 9, 10, 2, 7, 9, 2, 0, 8, 2, 0, 7, 11, 13, 3, 1, 8, 2, 8, 6, 2, 8, 6, 2, 1, 8, 6, 8, 8, 2, 0, 9, 9, 7, 10, 3, 6, 8, 3, 8, 3, 0, 11, 3, 0, 7, 8, 6, 8, 13, 3, 8, 5, 9, 2, 9, 13, 13, 11, 3, 1, 5, 11, 13, 5, 1, 7, 11, 13, 2, 9, 12, 10, 12, 4, 0, 8, 13, 11, 2, 13, 4, 10, 8, 6, 13, 2, 9, 3, 5, 5, 5, 5, 5, 5, 0, 2, 5, 2, 8]
ac-07031: [1, 12, 4, 6, 13, 10, 13, 13, 5, 7, 11, 12, 4, 10, 12, 4, 10, 12, 11, 5, 12, 4, 10, 4, 0, 1, 8, 8, 8, 11, 13, 5, 6, 12, 10, 4, 0, 10, 5, 1, 7, 9, 12, 11, 4, 1, 13, 4, 13, 1, 9, 9, 10, 12, 3, 9, 7, 9, 3, 0, 13, 3, 9, 7, 9, 3, 0, 1, 12, 10, 4, 3, 1, 5, 0, 7, 9, 5, 7, 9, 4, 8, 6, 10, 13, 11, 5, 10, 12, 11, 13, 4, 1, 8, 13, 13, 5, 1, 9, 12, 9, 3, 9, 6, 13, 5, 7, 8, 11, 4, 9, 10, 2, 7, 9, 2, 0, 8, 2, 0, 7, 11, 13, 3, 1, 8, 2, 8, 6, 2, 8, 6, 2, 1, 8, 6, 8, 8, 2, 0, 9, 9, 7, 10, 3, 6, 8, 3, 8, 3, 0, 11, 3, 0, 7, 8, 6, 8, 13, 3, 8, 5, 9, 2, 9, 13, 13, 11, 3, 1, 5, 11, 13, 5, 1, 7, 11, 13, 2, 9, 12, 10, 12, 4, 0, 8, 13, 11, 2, 13, 4, 10, 8, 6, 13, 2, 9, 3, 5, 5, 5, 5, 5, 5, 0, 2, 5, 2, 8]
ac-04282: [1, 6, 12, 12, 12, 5, 7, 11, 12, 4, 6, 13, 10, 13, 13, 5, 7, 11, 12, 4, 10, 12, 4, 10, 12, 11, 5, 12, 4, 10, 4, 0, 1, 8, 8, 8, 11, 13, 5, 6, 12, 10, 4, 0, 10, 5, 1, 7, 9, 12, 11, 4, 1, 13, 4, 13, 1, 9, 9, 10, 12, 3, 9, 7, 9, 3, 0, 13, 3, 9, 7, 9, 3, 0, 1, 12, 10, 4, 3, 1, 5, 0, 7, 9, 5, 7, 9, 4, 8, 6, 10, 13, 11, 5, 10, 12, 11, 13, 4, 1, 8, 13, 13, 5, 1, 9, 12, 9, 3, 9, 6, 13, 5, 7, 8, 11, 4, 9, 10, 2, 7, 9, 2, 0, 8, 2, 0, 7, 11, 13, 3, 1, 8, 2, 8, 6, 2, 8, 6, 2, 1, 8, 6, 8, 8, 2, 0, 9, 9, 7, 10, 3, 6, 8, 3, 8, 3, 0, 11, 3, 0, 7, 8, 6, 8, 13, 3, 8, 5, 9, 2, 9, 13, 13, 11, 3, 1, 5, 11, 13, 5, 1, 7, 11, 13, 2, 9, 12, 10, 12, 4, 0, 8, 13, 11, 2, 13, 4, 10, 8, 6, 13, 2, 9, 3, 5, 5, 5, 5, 5, 5, 0, 2, 5, 2, 8]
```

## Commands run

| command | exit |
|---|---|
| `cd upstream && PYTHONPATH=competition/tools python3 -m verifier --manifest competition/examples/training_manifest.json --submission competition/examples/sample_submission.txt` | 0, `accepted: true`, both sample rows ok |
| `python3` replay of every row of the 295-row and 341-row snapshots of `runs/best.tsv` with `acmoves.py` | 0, 0 failures |
| `python3 dupes.py` (duplicate audit, 32-transform orbits, on-path attachment) | 0, 19 candidates |
| `python3 attach.py` (one-extra-move attachment, suffix cap 200) | 0, 10 candidates |
| `python3 final.py snap_1449.tsv` (both tables, uncapped) | 0, 44 candidates |
| `PYTHONPATH=... python3 -m verifier --manifest ... --submission solutions.txt --pretty` | 0, 44/44 ok |

Two earlier attempts failed and are not part of the result: one run was killed after 900 s because a wrong candidate path had no length cut-off, and one run was OOM-killed at the same place. `acmoves.check` now stops at the verifier's own limits (10,000 letters, 5,000,000 work), which removes both.

## Two traps worth passing on

1. **Do not hash words over `+-1, +-2` with Python's `hash`.** `hash(-1) == hash(-2)`, so integer tuples that differ only by swapping `-1` and `-2` collide and a state index built on `hash(state)` silently returns wrong entries. My first attachment pass reported 2 correct attachments out of 241 for exactly this reason; an injective byte key fixed it and the same pass then returned 44 out of 44.
2. **Transport direction.** `tau.transport(p)` maps a path `X -> (x,y)` to a path `tau(X) -> tau(x,y)`. If you look up `tau(Q)` and find it on a path, the solution for Q is `tau^-1.transport(...)`, not `tau.transport(...)`. The two agree only when `tau` is an involution, which is why the mistake is easy to miss.

## The single most useful thing here

Every solved path is a renewable source of free solutions: mapping each state of a solved path, its 32 symmetry images and one extra move onto the pool turned 44 currently-unsolved ids into verifier-confirmed solutions in 3.3 s with no search, so this pass should be re-run on every new snapshot of `runs/best.tsv`.
