# Log

## 4 November 2026

Coverage at the start of the day was 1,354 ids on both tracks, of which 32 are proved optimal, with a median path length of 416 moves. Coverage at the end of the day is 1,357 ids with the same 32 proved optimal.

Methods running: the S-move port, and the ten-member benchmark of greedy, best-first, deep beam, learned guide, ACSolverX supermove, the second public solver, the Miller-Schupp group, wider-window shortening and certificate replay.

Failures worth recording. The first S-move implementation segfaulted because conjugation by the first letter rotates a word right and not left, so the cyclic reduction loop never terminated. The second version disagreed with the direct computation on ten percent of expansions because the canonical form rotated a freely reduced word, which can create a letter adjacent to its inverse at the wrap point; the fix is to cyclically reduce before rotating. After both fixes the expansion agrees with the direct computation on 3,524 random cases.

Greedy over S-moves solves 296 of 424 training ids in 0.1 seconds and 1 of 500 hard unsolved ids. The asymmetry says the move set is right and the search over it is wrong.

Plan for the next day: a beam over S-moves with a restricted successor set, the benchmark table in `bench/RESULTS.md`, and the Lean converse proof.

## 4 November 2026, end of day

Coverage rose from 1,354 ids to 3,426 of 10,115 on both tracks, with 32 proved optimal. Median path length fell from 416 to 216 moves, and the length histogram is 77 ids at 8 to 19 moves, 26 at 20 to 39, 146 at 40 to 79, 823 at 80 to 159, 1,326 at 160 to 399 and 545 at 400 or more.

What worked: the S-move port, which canonicalises each relator to its least cyclic rotation and so collapses the conjugation freedom, took coverage on a hard 500-id sample from about five percent to seventeen percent and solved all 424 training ids in under a second. Replaying the public certificate artifact gave twenty-one new ids and thirty-five shorter paths for no search at all.

What failed: greedy descent over S-moves solves 296 of 424 training ids and one of 500 hard ids, so the move set is right and pure descent is wrong. My first two S-move implementations were both broken, one by a rotation direction error and one by canonicalising before cyclically reducing.

Plan for tomorrow: shorter paths, not more ids. Window repair at w=8, then re-solve long paths with the S-move beam, and extend the optimality certificates to length 15.
