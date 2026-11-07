# Direction F — Stable AC (sac-r8-v1), member m7

Verdict: my own sac-r8-v1 implementation is fully conformant (18/18 golden vectors, move table identical to the published spec), every AC solution we hold converts to an officially verified Stable AC solution at AC length + 2 (295/295 ok, exit 0, two of them provably optimal at length 10), and no pool presentation is within stable distance 9 of the empty presentation; my own stable-space search solved 0 of 99 ids that are not in runs/best.tsv and was not measurably stronger than the same search restricted to AC moves. The stable move set adds no solving power I can measure — what it does add is 295 leaderboard entries for free.

## 1. My implementation is independent and conformant

I wrote the 257 moves from the written description in upstream/competition/tools/verifier/README.md (no acc/ file was read, called, imported or copied), with free reduction as a single left fold, applicability including the destabilisation precondition (single positive letter, absent from every other relator) and the renumbering of generators above the deleted one. My code is .ultramath/smw0ryshh/m7/sac.py.

Two independent checks:

- `python3 .ultramath/smw0ryshh/m7/conform.py` → exit 0, 18 conformance vectors run, 0 failures. All 15 stable vectors of data/golden_vectors.json pass, including the 6 accepted stable paths, the 3 `E_NOT_TARGET` cases, the 6 `E_MOVE_NOT_APPLICABLE` cases with their `reason` and `move_index`, and `E_BAD_MOVE_ID` for move 257. `peak_total_relator_length` and `work` match the published expected values exactly on every accepted vector, and the 3 rank-2 (`ac-r2-v1`) accepted vectors also replay to exactly `((1,),(2,))` with the published work and peak, which pins moves 0–13.
- The move table I constructed from the description is identical, field by field, to data/stable_move_spec.json (257 rows, including every `inverse` field). That is asserted in the same script.
- `PYTHONPATH=upstream/competition/tools python3 -m verifier --golden upstream/competition/tools/verifier/data/golden_vectors.json` → exit 0 (the official verifier agrees with its own vectors in this checkout).

## 2. Every AC solution we hold is a Stable AC solution at +2, verified 295/295

Because the empty presentation is reached from `((1,),(2,))` in 2 stable moves, any AC path can be extended. I replayed all rows of runs/best.tsv with my own rank-2 replay: all 295 reach exactly `((1,),(2,))` (independent of the official tool, and independent of acc/). The shortest stable finish from that state is 2 moves; my BFS returns `[15,15]`, and `[16,15]` works too.

Commands and exit codes:

```
python3 .ultramath/smw0ryshh/m7/pipeline.py                     # exit 0
PYTHONPATH=upstream/competition/tools python3 -m verifier \
  --manifest upstream/competition/tools/verifier/data/manifest.json \
  --submission .ultramath/smw0ryshh/m7/sac_pipeline.txt          # exit 0
```

`pipeline.py` builds the file from the snapshot runs/best.tsv sha256 bf9b0b9c3bddce9b1ae68ec6c20541ece1e16f0a9fe4512e669ebdcddfd79c39 (295 data rows, mtime 14:23; the file is still growing under the full-pool run, so this is a snapshot). The submission is also copied to swarm/m7-stable-ac/sac_from_best_snapshot.txt, sha256 0794f85c3eabd428ec3541271ceea65d81c882aa23c07e6a424c9181e793943b.

Official receipt: `accepted: true`, 295 results, 295 `ok: true`, 0 failures, exit code 0. Lengths 10 to 1510, total 63354 moves, largest `work` 28001. File rules: 295 lines (limit 500), 214458 bytes (limit 10 MB), every id present in the manifest, no repeated id.

Practical consequence: 295 Stable AC challenges can be entered at zero search cost, with the exact same presentations we already solved on the AC track. Any further AC path the team produces converts the same way; the only work is appending two moves.

## 3. Can a stable search solve what the ordinary search cannot?

Two searches of my own (both in .ultramath/smw0ryshh/m7/: search.py is a randomised hill climb with sideways/escape moves, restarts and a tabu of the last inverse; beam.py is a beam search). Each runs in two modes with identical code: `ac` = moves 0–13 only, goal exactly `((1,),(2,))`; `stable` = all 257 moves, rank ≤ 8, goal `[]`. Same seeds, same budget, same restarts.

Sample A, 99 ids that are known solvable (every third row of the snapshot):

| mode | solved | CPU |
|---|---|---|
| ac | 27/99 | 5.7 s |
| stable | 30/99 | 7.3 s |

Paired table: 27 solved by both, 3 stable-only, 0 ac-only, 69 by neither. Three discordant pairs all in one direction is not significant (McNemar, p ≈ 0.25), and all three ids already have shorter AC solutions in runs/best.tsv. Where both solved, stable length equals ac length 5 times, is +2 13 times (the trivial finish), and the rest is noise between two independently random runs (deltas from −194 to +64), not a metric effect. So this says my search is a real solver (it re-solves 30 % of the known set in 0.07 s per id), not that stable space is stronger.

Sample B, 99 ids NOT in runs/best.tsv (every 100th line of runs/unsolved.in, none in the snapshot), 12 restarts per id per mode:

| mode | solved | CPU | smallest total relator length reached (min / q1 / median / q3) |
|---|---|---|---|
| ac | 0/99 | 8.0 s | 13 / 17 / 20 / 24 |
| stable | 0/99 | 12.3 s | 13 / 17 / 20 / 24 |

Initial total relator length on that sample: min 15, median 29, max 39. So the search closes about a third of the total length and stops, identically in both modes, and reaches the goal on none of them. The only metrics that differ are artefacts: the smallest single relator length reached is median 8 in ac mode and median 1 in stable mode, because at rank ≥ 3 the stabilised generator is itself a length-1 relator — that is not progress, and I report it so nobody mistakes it for one.

Answer to the question asked: **no**, not at this budget. Every stable solution I found is either an AC solution plus 2 or a longer greedy path, and 0 of 99 unsolved presentations was solved in either space. A stronger search could in principle differ, but the ceiling above shows how far mine gets.

## 4. Length: exact stable distances, and what shortening is possible

The stable move graph is undirected (every move has its inverse in the spec; stabilise and destabilise are mutual inverses when applicable), so a BFS from the empty presentation gives exact stable distances. `python3 .ultramath/smw0ryshh/m7/ball.py 7` (exit 0) reaches 304166 states in about 2.5 s (per depth: 1, 2, 11, 105, 1170, 16532, 286344). Two measurements from it:

- 0 of the 10115 scored presentations lie within stable distance 7 of the empty presentation. Extending this exhaustively: for every scored presentation I took the exact ball of radius 7 and intersected it with a forward expansion of depth 2 using all 257 moves (so paths may stabilise on the first or second move), which decides "stable distance ≤ 9" exactly. Result: 0 of 10115 have stable distance ≤ 9, in 14.4 s. So every pool presentation is at stable distance at least 10, shallow stable balls add nothing, and any stable solution of length 10 is provably optimal.
- That bound certifies two of my paths as optimal: sac-01635 and sac-08491 are solved in 10 stable moves below, and no shorter stable path exists.
- Using it as an exact end-game: for each of the 295 paths I truncated up to 7 trailing moves and replaced the remainder by the exact shortest stable finish. That saved 2 moves on exactly 1 id (ac-04359 / sac-04359: 31 → 29, truncate the last 6 AC moves, 6-move exact finish). Total saving over the whole set: 2 moves. So AC + 2 is essentially the best stable length reachable from our current paths, and the stable metric is *not* systematically cheaper than AC + 2 for these.

One genuine metric difference, which I checked with my own BFS rather than the published table: on `(y,x)` the stable distance to the empty presentation is 2 (`[15,15]`) while the AC distance to `(x,y)` is 5 (`[0,2,5,2,8]`), because the AC endpoint is an ordered pair and the stable endpoint is the empty presentation. That is the whole of the systematic difference, and it is bounded by the published canonicalisation table (at most 3 moves on these instances), which is why section 2 gives +2 rather than more.

## 5. Machine-readable summary

```
# exact commands, exit codes
python3 .ultramath/smw0ryshh/m7/conform.py                                         -> 0  (18 vectors, 0 failures)
python3 .ultramath/smw0ryshh/m7/pipeline.py                                        -> 0  (295 stable paths, all replay ok)
PYTHONPATH=upstream/competition/tools python3 -m verifier --manifest upstream/competition/tools/verifier/data/manifest.json --submission .ultramath/smw0ryshh/m7/sac_pipeline.txt -> 0 (accepted, 295/295 ok)
python3 .ultramath/smw0ryshh/m7/ball.py 7                                          -> 0  (304166 exact distances <= 7)
python3 .ultramath/smw0ryshh/m7/experiment.py                                      -> 0  (solved sample, both modes)
python3 .ultramath/smw0ryshh/m7/exp100.py                                          -> 0  (99 unsolved ids, both modes)
PYTHONPATH=upstream/competition/tools python3 -m verifier --golden upstream/competition/tools/verifier/data/golden_vectors.json -> 0

# verified stable paths: 295 lines, all ok by the official verifier.
# two of them are provably optimal (lower bound 10 from the exhaustive check above):
sac-01635: [5, 12, 5, 1, 4, 0, 3, 3, 15, 15]
sac-08491: [7, 4, 12, 12, 3, 1, 5, 5, 15, 15]
# the one that beats AC+2 by 2 moves: ac path minus its last 6 moves plus a 6-move exact stable finish
sac-04359: 29 moves, see swarm/m7-stable-ac/sac_from_best_snapshot.txt
submission sha256 0794f85c3eabd428ec3541271ceea65d81c882aa23c07e6a424c9181e793943b
snapshot runs/best.tsv sha256 bf9b0b9c3bddce9b1ae68ec6c20541ece1e16f0a9fe4512e669ebdcddfd79c39, 295 rows
```

What I did not do: I did not attempt to solve the open MS-1190 instances in stable space, and I did not build a stable search strong enough to beat AC + 2 on instances where the AC path is already near-optimal. A full stable search at rank 8 with a real heuristic is a much bigger project than this budget.

Most useful thing I found: every AC solution converts to a verified Stable AC solution at exactly +2 moves with two appended moves, so the 295 ids we have solved are 295 Stable AC leaderboard entries immediately, at zero search cost, and the conversion is exact and repeatable for every new id.
