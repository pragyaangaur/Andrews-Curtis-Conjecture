# Today, 4 November 2026

## Files to upload

Twelve files, six on each track, each at most 500 solution lines and each verified at exit code 0 on its exact bytes. Receipts are in `submission/VERIFY.md`.

| track | files | solution lines |
|---|---|---|
| AC | `submission/ac/part-01.txt` to `part-06.txt` | 500, 500, 500, 500, 500, 316 |
| Stable AC | `submission/stable/part-01.txt` to `part-06.txt` | 500, 500, 500, 500, 500, 316 |

Twelve uploads against a limit of forty per UTC day. Order matters and the parts are already in the right order: the thirty-two proved-optimal ids come first, then increasing path length.

## What changed since this morning

Coverage went from 1,357 ids to 3,426 of 10,115 on both tracks. The cause is one method, not more compute. The S-move, which is the primitive used by the Caltech solver, rotates both relators freely, multiplies, cyclically reduces and then stores the relator as its lexicographically least rotation. That canonicalisation means two presentations that differ only by conjugation are the same search state, so a beam over these moves explores genuinely different presentations instead of rotations of one. On a fixed sample of 500 hard unsolved ids the old beam solved about five percent and the S-move beam solved seventeen percent at a third of the time per id. On the 424 training ids it solves all of them in under a second.

Public certificates were also replayed. Twenty-one new scored ids and thirty-five shorter paths came from that, at no search cost.

## What is running

Eight members are still working the first benchmark of the week: deepest-beam and best-first comparisons, greedy with a growing cap, a learned move policy, the second public solver, the Miller-Schupp group, wider-window shortening and an exactness run that produces provable move counts.

## What to watch

Paths are still long. The median is 249 moves and 974 paths are over 400. Since points go only to the unique shortest path, the near-term gain is in shortening, not in more coverage, and the shortening group is the one to watch tomorrow.
