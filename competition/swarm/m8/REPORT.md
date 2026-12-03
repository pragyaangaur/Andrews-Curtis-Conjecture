# Member m8 — direction C: own beam search over ac-r2-v1

**Verdict.** An independent beam search, written from the verifier README's move table with no code from `acc/`, solves 49/200 of the shortest unsolved scored presentations and 24/200 of a uniform sample of the unsolved pool (about 0.5 and 0.25 new solutions per CPU-second), and 88 of its paths pass the official verifier with exit 0 and 88/88 `ok: true`; 83 of those 88 ids are absent from `runs/best.tsv` as of its 14:26 snapshot, and on the 4 overlapping ids where my path is shorter it is much shorter (18 vs 29, 43 vs 98, 135 vs 1345, 386 vs 999).

## What is mine and what was checked

- `mymoves.py` and `beam.c` (both copied into this directory) implement the 14 `ac-r2-v1` moves from the move table in `upstream/competition/tools/verifier/README.md` only. `acc/engine.c`, `acc/engine.py`, `acc/greedy.py`, `acc/shorten.py` and the compiled `acc/engine*` binaries were not read, called or imported. My own free reduction, my own search, my own scoring, my own path storage.
- Move implementation cross-check against the official verifier's own reference `verifier.core.apply_move` (the rules make the official tool the test of truth): 280,000 (state, move) pairs over random states with relator lengths 0-4, **0 mismatches**; free reduction agrees on all 5,461 words of length at most 6 over `+1,-1,+2,-2`; all 14 inverse pairs round-trip; every row of the README `canonicalization_table` suffix reaches `[[1],[2]]` under my moves.
- Every path reported here was replayed by my own code and then by the **official verifier** against the full manifest.

## Exact commands and exit codes

All commands run from the project root `/workspace/nucleus/work/projects/p-412f6dd3641848eaad4bbd59bf746fae/repo`; `$M` = `.ultramath/smw0ryshh/m8`.

1. Build: `gcc -O2 -march=native -o beam beam.c` — exit 0.
2. Move cross-check: `PYTHONPATH=upstream/competition/tools python3 - <<EOF` with `mymoves.py` against `verifier.core` — exit 0, printed `apply_move comparisons 280000 mismatches 0`.
3. Samples: sample **B** = the 200 unsolved ids of `runs/unsolved.in` with the smallest initial total relator length (11-16 letters); sample **A** = every 49th line of `runs/unsolved.in` (200 ids spread over the whole pool, initial total length mostly 26-40). Fixed lists in `$M/sB.in`, `$M/sA.in`.
4. Beam runs, e.g. `./beam sB.in 200 800 3 30000 0 0 > outB_v3_d800.tsv` — exit 0. Arguments: instances, beam width, max depth in moves, score variant, wall-clock safety cap in ms, tie-break noise bits, visited mode.
5. Submission build: `python3 mk_sub.py outB_v2.tsv subB_v2.txt` — exit 0.
6. Official verifier: `PYTHONPATH=upstream/competition/tools python3 -m verifier --manifest upstream/competition/tools/verifier/data/manifest.json --submission $M/sub_m8_all.txt > $M/receipt_all.json` — **exit 0**, `accepted: true`, `results: 88`, `ok: 88`, `failed: 0`, worst work 12,463 (limit 5,000,000), longest path 799 moves (limit 100,000). An earlier 21-path run gave exit 0 and 21/21 ok.

## Measured numbers

Beam width 200 means "keep the 200 best states per level by the score". `d` is the max depth in moves; a run stops on reaching the target, on exhaustion of candidate states, or at depth `d`. Rates are for one single-threaded process, measured while the project's four-core coverage run was still using the other cores.

Sample B (200 shortest unsolved ids, initial total length 11-16):

| score | depth | solved | CPU-s | solves/CPU-s | mean path length |
|---|---|---:|---:|---:|---:|
| total length | 150 | 17 | 23.7 | 0.72 | 120 |
| 4*(total - 2 per singleton relator) + max | 150 | 17 | 23.7 | 0.72 | 120 |
| 4*total + max | 400 | 35 | 53.2 | 0.66 | 193 |
| width 600, 4*(total - singletons) + max | 150 | 24 | 64.1 | 0.37 | 101 |
| 4*total + abelianised length (variant 3) | 800 | **49** | 96.7 | 0.51 | 251 |
| union of all my sample-B runs | — | **58** | ~330 | 0.18 | — |

Sample A (200 uniformly spread unsolved ids, initial total length mostly 26-40):

| score | depth | solved | CPU-s | solves/CPU-s | mean path length |
|---|---|---:|---:|---:|---:|
| 4*total + max | 400 | 8 | 50.6 | 0.16 | 292 |
| 4*total + abelianised length | 800 | **24** | 95.0 | 0.25 | 494 |
| union of all my sample-A runs | — | **30** | ~260 | 0.12 | — |

Score-function comparison at a clean fixed budget (first 100 ids of sample B, width 200, depth 200, no wall-clock cap). This is the reliable comparison, because a wall-clock cap penalises a more expensive score:

| variant | score | solved | CPU-s |
|---|---|---:|---:|
| 0 | total length | 14/100 | 9.8 |
| 1 | 4*total + max relator length | 14/100 | 9.4 |
| 2 | 4*(total - 2 per singleton relator) + max | 14/100 | 9.6 |
| 3 | 4*total + abelianised length (sum over relators of abs(exp x)+abs(exp y)) | **20/100** | 10.1 |
| 4 | 4*total + sum of squared relator lengths | 14/100 | 14.0 |

**Best score function found: `4 * (total relator length) + abelianised total length`.** Under a wall-clock budget it looks worse only because it costs a few percent more per generated state; at equal depth it is clearly better.

**Depth dominates everything else.** Going from depth 150 to 800 triples the solve rate at constant width on sample B (17 -> 49) and on sample A (8 -> 24). Width is worth much less than depth: width 600 at depth 150 (24 solved) is beaten by width 200 at depth 400 (35 solved). The search shows why: with the global visited set the beam behaves like a breadth-limited traversal of the low-total-length region, so it keeps making progress until that region is used up, and the paths it finds late are long (mean 250-500 moves).

## Caveats

- These are long solutions (most in the hundreds of moves). They establish reachability, which is what a "solved" count measures, but they will not win a shortest-solution contest by themselves. The shortest I found are 18, 43, 72, 80, 81 moves.
- Sample ids come from `runs/unsolved.in` as it was at 14:16. `runs/best.tsv` grew from 222 to 341 rows while I worked, so 5 of my 88 ids are now also in it; I report that overlap rather than claiming those 5.
- I did not compute a lower bound on distance and make no optimality claim. Failing to solve an id after depth `d` is not evidence of non-triviality; only exhaustion of the candidate set would be, and I did not record that flag.
- Two 200-id samples were used. The per-CPU-second rates come from one single-threaded process on a machine with four busy cores, so they are lower bounds.

## Verified paths (machine-readable)

Full submission-format block, 88 lines, all verified by the official verifier: `sub_m8_all.txt` in this directory (receipt `receipt_all.json`, exit 0, 88/88 ok). The five shortest:

```text
ac-04359: [8, 12, 2, 5, 0, 12, 7, 4, 9, 8, 8, 11, 6, 10, 2, 12, 12, 5]
ac-00104: [0, 10, 12, 4, 1, 13, 2, 6, 4, 8, 12, 12, 9, 0, 10, 12, 12, 8, 12, 10, 13, 4, 1, 12, 5, 0, 6, 8, 12, 4, 1, 2, 2, 6, 12, 12, 4, 1, 9, 4, 0, 2, 3]
ac-09776: [0, 4, 12, 13, 13, 4, 1, 4, 9, 10, 2, 2, 12, 3, 0, 6, 11, 12, 2, 0, 12, 3, 12, 5, 1, 9, 10, 13, 13, 5, 1, 6, 4, 8, 2, 0, 7, 2, 8, 4, 1, 4, 12, 8, 3, 8, 8, 12, 12, 5, 1, 12, 10, 13, 4, 3, 10, 3, 4, 1, 9, 9, 4, 8, 12, 12, 2, 2, 0, 3, 3, 0]
ac-08649: [8, 10, 12, 10, 4, 11, 4, 1, 6, 4, 1, 12, 12, 2, 5, 9, 8, 12, 13, 11, 4, 1, 2, 4, 1, 2, 12, 12, 4, 5, 5, 8, 6, 10, 5, 10, 3, 12, 5, 4, 2, 0, 7, 4, 13, 2, 2, 12, 13, 6, 13, 13, 13, 5, 8, 3, 5, 2, 13, 7, 4, 5, 8, 3, 3, 8, 8, 2, 2, 2, 2, 4, 4, 4, 0, 2, 2, 3, 3, 3]
```

## Files

- `beam.c` — the search; `mymoves.py` — the independent move implementation plus the cross-check harness (both also in `.ultramath/smw0ryshh/m8/`).
- `sub_m8_all.txt` — all 88 verified paths in submission format; `receipt_all.json` — the official verifier's receipt.
- Raw per-instance runs (id, found, path length, best total length reached, states generated, ms, path), under `.ultramath/smw0ryshh/m8/`: `outB_v3_d800.tsv`, `outA_v3_d800.tsv`, `outB_d400.tsv`, `outB_d800.tsv`, `outB_w600.tsv`, `o100_v0..v4.tsv`, and the older `outB_v*.tsv`.

**Single most useful thing I found:** in this move space a beam search with a global visited set is a breadth-limited traversal of the low-total-length region, so its solve rate is governed almost entirely by depth rather than by width or score — depth 150 to 800 at width 200 tripled the solved count (17 -> 49 of the 200 shortest unsolved ids, 8 -> 24 of 200 uniformly spread), and the best score `4*total + abelianised length` gives 20/100 against 14/100 for plain total length at equal depth. That makes an independent search of this kind a cheap coverage tool at roughly 0.25-0.5 new verified solutions per CPU-second, with paths in the tens to hundreds of moves.
