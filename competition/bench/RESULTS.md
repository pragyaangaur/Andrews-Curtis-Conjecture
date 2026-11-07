# Benchmark results

The shared instrument is `bench/run.py`, which runs one method over a fixed id list under a per-id CPU budget and appends a row only when the official verifier accepts the path. The two fixed lists are `bench/sample200.txt`, two hundred ids drawn uniformly from the unsolved set at the start of the week, and `bench/train424.txt`, the 424 published training presentations.

## Summary on the 424 training ids

The published paths on this set have median length 26. Any method below that beats the published baseline on length, and the solve rate says how much of the set is reachable at all.

| method | solved | median length | budget per id | source |
|---|---:|---:|---|---|
| published paths | 424 | 26 | not applicable | organisers |
| S-move beam, width 60, depth 40 | 424 | 32 | 2 ms | this session |
| best-first, f = depth + total length, admissible | 353 | 13 | 2 s | member m3 |
| greedy with restarts and growing cap | 371 | 160 | 0.5 s | member m2 |
| greedy with restarts and growing cap | 383 | 165 | 5 s | member m2 |
| greedy with restarts and growing cap | 389 | 165 | 20 s | member m2 |

## Summary on the hard sample of 200

| method | solved | note | source |
|---|---:|---|---|
| deep beam over the 14 moves, width 200, depth 1200 | about 11 percent at the time it was measured | this was the best method before today | this session, earlier |
| S-move beam, width 200, depth 60 | 17.8 percent on a 500-id hard sample | 0.3 s per id | this session |
| S-move beam, width 200, depth 120 | 24 percent on the same 500-id sample | 1.7 s per id | this session |
| S-move greedy | 0.2 percent | stops at the first local minimum | this session |
| best-first with admissible f | 0 of 200 | exhaustive within the cap | member m3 |
| greedy with growing cap | see report | | member m2 |

## What the numbers say

The move set is the lever, not the budget. Greedy over S-moves and a beam over S-moves use the same move and differ by a factor of ninety in solve rate, so the canonicalisation that the S-move performs, namely storing every relator as its least cyclic rotation, is what makes the search work. The gap between the S-move beam and the plain deep beam on the same hard ids is roughly a factor of three at a third of the cost per id.

Depth beats width, which two members found independently. Going from depth 800 to depth 1600 still helped, and narrowing the width from 200 to 100 cost more than it saved.

Length and coverage pull in opposite directions. The method with the best median length on the training set, best-first with an admissible heuristic, solves nothing on the hard sample, and the method with the best coverage produces a median of 352 moves on the scored pool. Both matter, because points go only to the unique shortest path.

## Tricks the leaders probably use

The canonicalisation is the first, and it is cheap. The second is the certificate route: public certificates are equivalences as well as trivialisations, so a certificate that bridges two scored ids is worth two entries, and one that reaches a state we can already solve is worth one more. The third is symmetry transport across relabelling, which we measured and found nearly worthless on this pool because the duplicate classes come from relator order rather than from free relabelling. The fourth is that conjugation costs one move per letter rotated, so any search that treats a rotation as free will produce a path that expands to something much longer than advertised.
