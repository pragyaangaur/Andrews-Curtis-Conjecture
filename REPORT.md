# Report, 4 November 2026

This is the day one report of the week that runs from 4 to 11 November 2026. It replaces the earlier report because the method changed and the numbers changed with it.

## 1. Benchmark table

The shared instrument is `bench/run.py`, which writes a row only when the official verifier accepts the path, so a method cannot flatter itself. Full detail is in `bench/RESULTS.md`.

| method | training ids solved | median length | hard sample solved | seconds per id |
|---|---:|---:|---:|---:|
| published baseline | 424 of 424 | 26 | not applicable | not applicable |
| S-move beam, width 60, depth 40 | 424 of 424 | 32 | not measured | 0.002 |
| S-move beam, width 200, depth 60 | not measured | not measured | 17.8 percent | 0.3 |
| S-move beam, width 200, depth 120 | not measured | not measured | 24 percent | 1.7 |
| best-first with admissible f | 353 of 424 | 13 | 0 of 200 | 2 |
| greedy with a growing cap | 389 of 424 | 165 | see member report | 20 |
| S-move greedy | 296 of 424 | 32 | 0.2 percent | 0.0002 |

The move set is the lever. Greedy and a beam over the same S-move differ by a factor of ninety in solve rate, and the S-move beam beats the plain beam over the fourteen competition moves by about three times at a third of the cost.

## 2. Coverage and length

Coverage at the start of the day was 1,354 ids of 10,115 on both tracks. Coverage at the end of the day is 3,426 ids, which is 28.7 percent, with 32 proved optimal. Median path length is 249 moves, down from 416.

The length histogram over solved ids is 77 ids at 8 to 19 moves, 26 at 20 to 39, 148 at 40 to 79, 826 at 80 to 159, 1,373 at 160 to 399 and 966 at 400 or more.

Two things are true at once here and both should be stated. Coverage more than doubled in a day, which is real progress. Length is still far behind, and because points go only to the unique shortest path, most of those 2,903 entries will not score against a competitor who searches harder for length.

## 3. Proven optimal

Thirty-two ids carry a path proved optimal. Ten were proved by our own meet-in-the-middle search, and an independent member re-proved all ten with its own move implementation and its own bidirectional balls and agreed with every one. The remaining twenty-two were proved by that member's extended run at radii six and seven and are recorded with the machine-readable certificate. No optimality claim has been accepted on assertion alone.

## 4. Miller-Schupp

None of the 550 open Miller-Schupp ids is solved. Two independent members measured the floor under different searches and agreed that the smallest total relator length reachable is about 18 to 18.5 from a start near 20.5, and one of them checked that the minimum is reached at depth five or six and never beaten at depth eight. The honest reading is that these ids are not width-limited and that ordinary search, however wide, will not open them.

## 5. Lean

Toolchain Lean 4.33.1, commit 819816b2e0a3bf405af45ae5c7af2491d8f5bee6. Checked with `lean <file>` and not with lake. The axiom audit, verbatim:

```
'AC.upd_self' depends on axioms: [propext]
'AC.upd_other' depends on axioms: [propext]
'AC.step_rev' depends on axioms: [propext, Quot.sound]
'AC.reachable_symm' depends on axioms: [propext, Quot.sound]
'AC.reachable_trans' depends on axioms: [propext, Quot.sound]
'AC.reachable_equivalence' depends on axioms: [propext, Quot.sound]
'AC.reachable_mul_inv' depends on axioms: [propext, Quot.sound]
```

Three theorems in the verifier file also use `Classical.choice`, and the audit for those is per theorem in `lean/CheckLemma2.lean`. There is no `sorry`, no added axiom and no `native_decide`.

## 6. Is the proof entry ready

No. Four things are missing. The converse direction, that every published move at rank two is a finite sequence of verifier moves for an arbitrary conjugating word, is argued in prose and not formalised. The m4 length bound is not formalised in Lean at all. The toolchain pinned by the competition is v4.29.1 and only 4.33.1 was available. And the entry has no public commit hash because no repository exists. The text is in `submission/proof_track.md`.

## 7. Bugs found

The two that cost the most today both came from the S-move port. Conjugation by the first letter of a word rotates it right and not left, so my cyclic reduction loop never terminated and the program segfaulted; the fix is to conjugate by the inverse of the first letter. Then the canonical form rotated a word before cyclically reducing it, which can create a letter next to its inverse across the wrap point, and ten percent of expansions disagreed with the direct computation; the fix is to cyclically reduce first and rotate second. After both fixes the expansion agrees with the direct computation on 3,524 random cases with no mismatch.

A fourth bug was in the global splice. Its move engine wrote the reduced word into a fixed 96-letter buffer without checking the result length, and a recorded path of 1,037 moves grows intermediate relators past that, so the program segfaulted as soon as the table contained one long path. The buffer is now 512 letters and an overflowing move stops that walk cleanly while keeping the edges already added, which are still legitimate graph edges. After that fix the splice improved 1,969 paths and removed 155,722 moves in one pass, and a second pass removed a further 8,487 before the third pass found nothing.

A third bug was in the merge tool: it read result files that were still being appended to, so its read loop never reached the end and it hung for ten minutes at a time. It now reads only as many bytes as existed when the file was opened.

A fifth bug is the most serious of the day and a referee found it. Our engine caps every relator at 128 letters and silently truncates beyond that, so it can emit a path whose intermediate relators grow past the competition's 10,000-letter total limit while the engine believes it reached the target. Ninety-nine such rows were sitting in `runs/best.tsv`. They were never in a submission, because the part builder replays every line with the official verifier and rejects what fails, but the headline count was inflated by them. The table is now filtered by the official verifier itself in `acc/clean_best.py`, which drops any row the official tool rejects and prints what it dropped. The count went from 2,948 to 2,943. Two rows failed with `E_NOT_TARGET` and the rest with `E_LENGTH_LIMIT`.

Earlier bugs that are still relevant: the backward path reversal, the leak on the success path that killed two long runs, the silent relator length cap, the generator swap over-match in the family reconstruction, and the merge that dropped optimality flags on equal length.

## 8. Push plan

`submission/PUSH_PLAN.md` lists what goes private and what goes public. Nothing new needs to stay private that was not already listed, except that `bench/` now contains result files naming solved ids and must stay private together with `runs/`, and `swarm/` must stay private because it contains paths.

## 9. The three most promising things to do before 30 November

The first is shortening, and it is worth more than coverage now. The S-move beam produces long paths and window repair at w=8 has already taken five to twelve percent off long paths when it was tried at w=6 to 8. With a median of 352 moves and 1,277 paths over 400 moves, a systematic window repair pass at w=8, then w=10, then w=12 is the cheapest source of points available.

The second is the S-move beam at a larger budget. Depth 120 already gave 24 percent against 17.8 percent at depth 60 on the same sample, and depth still helps, so a deeper pass over the remaining 7,212 unsolved ids is the obvious way to reach the leaders' coverage of about 5,700.

The third is to make the S-move search produce short paths in the first place, by scoring it on length rather than only on reachability, and by keeping the best path found at any depth rather than the first that reaches the goal.
