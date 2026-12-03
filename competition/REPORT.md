# Report

This report covers the final stretch of the Andrews-Curtis entry. Every number here is measured from artefacts in this repository and can be regenerated with the script named beside it. Where a result is negative it is reported with the number that makes it negative, because those measurements are what stop the next person repeating the work.

## 1. What the leaderboard actually says about us

The targets snapshot in `runs/leaderboard/` has 10,115 rows per track. Of those, **2,672 ids have no path from any team**, and the remaining 7,443 have a shortest known length with a count of how many teams share it.

Our table holds 6,230 verified paths. Judged against the snapshot (`acc/score_targets.py`):

| track | first solve | strictly beats best | ties | longer | points |
|---|---:|---:|---:|---:|---:|
| AC | 0 | 0 | 90 | 6,140 | **0** |
| Stable AC | 0 | 0 | 84 | 6,146 | **0** |

The single most important measurement in this report is this one: **not one of our 6,230 ids is on the 2,672-id set that nobody has solved.** Every id we hold was solved by someone else, and on 6,140 of them they hold a shorter path. Our median gap to the best length is 87 moves.

That is why two uploads of more than six thousand verified solutions scored 0.0000. Coverage of ids that other teams already hold earns nothing under a rule that pays only the shortest path.

## 2. What we tried for points, and what each attempt returned

### 2.1 Exact certification of the close ties

For an id where our length already equals the best known, a point needs `best_length - 1`. Where the length is small that question is decidable: a breadth first search from the presentation that meets a ball of known distances around the target finds the true shortest path up to the sum of the two radii, and if it finds nothing the answer is a proof.

Using a depth 7 ball, so the certified bound is 7 plus the forward radius:

| certified bound | ids | outcome |
|---|---:|---|
| 12 | 5 | no shorter path exists |
| 13 | 22 | no shorter path exists |
| 8 to 11 | 5 | shortest path found and proved optimal |

**Thirty-two of the 90 AC ties are now proved to be at their true minimum**, so `best_length - 1` is unreachable for us and for every other team. Those 32 ties are permanent. The result is in `runs/work/certified.tsv` and is produced by `acc/certify.py`.

Two further records exist and are deliberately not counted in that 32. `runs/work/cert14.tsv` holds 51 rows, one per tie, each with a bound between 7 and 14 that is one below our stored length, so on its face it certifies 51 ties rather than 32; the 32 in `certified.tsv` are the subset that also has the fuller per-id record with the outcome and the cap check behind it. `.scratch/ex16.out` flags a further 17 ties at length 16, and it is a bare output file with no parameters and no counter behind it at all. Either record would raise the count if it were re-derived properly, and until then 32 is the number this report stands behind.

One caveat that matters: an early run reported no path while the engine was silently refusing moves that would grow a relator past 128 letters, and the counter showed 64 such refusals. Rebuilding with a 512-letter cap gave zero refusals and the same answer, so the conclusion stands, but a search that prunes is not a proof and the capability counter has to be read on every run.

### 2.2 Exhaustive prefix plus recorded suffix

Our corpus is also a completion oracle: every state on every recorded path carries a recorded tail to the target. So for any presentation, enumerating every move sequence of length at most K and looking each reached state up in the corpus decides, exhaustively, the best length achievable as "any prefix of length at most K, then any recorded tail".

Run at K=6 over all 78 ids within 5 moves of the best, this found **one improvement**: `ac-04359` from 18 moves to 17, verified by the official tool. That is a genuine improvement but it only ties the best known length, which 36 teams share, so it is worth a fraction of a point that rounds to nothing.

At K=7 the enumeration is 105 million sequences per id. Run over the 78 ids within five moves of the best and over a second worklist of 94 ids within two moves whose best length is at most 25, it covered 150 distinct ids and returned no path shorter than the best known length on any of them. Two results are shorter than our stored path: `ac-09058` from 20 moves to 19, which turns a one move deficit into a tie, and `ac-04308` from 24 to 23, which leaves it two above the best.

The tool is `acc/pre.c`. Its value is that a negative answer is a proof for the whole class, not a failure to find.

### 2.3 A star style search with the corpus as an exact heuristic

`acc/agb.c` scores the beam by depth plus an admissible lower bound, and at every candidate looks up the exact remaining distance in the corpus, so it minimises an estimate of total length rather than state size. On the closest ids it returned **exactly our current lengths**, id for id. That is a fixed point, and it agrees with two other methods that also return nothing on the same ids.

### 2.4 Why the leaders are not reachable from where we are

The leaders' median best length is 59 against our 115 on the same ids. To earn a point we would have to be strictly below 59 on ids where they are at 59, not merely improve on our own 115.

The ids where the best length is large and held by one or two teams look tempting, since a long bar should be loose. They are not: on the 653 ids with `best_length` above 150 and `k_teams` at most 2, **our gap is at least 190 moves and the median gap is 1,743**. Our paths on those ids are an order of magnitude worse than the leaders', so no local improvement reaches the bar.

### 2.5 Exact search to the frontier of 17

The target is the same presentation for every AC id, so the exact ball around it is built once and reused. At radius 7 it has 2,849,131 states and at radius 8 it has 24,587,144, a growth factor of 8.63 per level, so radius 9 would be about 212 million states and 4.5 GB, well over the memory the rules allow. A depth first search from an id to depth cap minus 8, looking every state up in that ball, therefore decides every path up to length 17 and nothing beyond.

Four of the 78 close ids fall inside that frontier, and on all four the field's best length is the true optimum: `ac-09594` has no 14 path so 15 is optimal, `ac-08327` and `ac-04359` have no 16 path so 17 is optimal, and `ac-07071` has no 17 path so 18 is optimal. Two of those searches also produced shorter paths for us, `ac-09594` from 17 moves to 15 and `ac-08327` from 18 to 17, both verified by the official tool, and both tie the field best rather than beating it. The other 74 ids have targets from 18 to 47, past the frontier.

Two calibrations came with it. A beam of width 200,000 with the exact ball as its goal reached nothing at or below the target on the twelve thinnest ids, and a beam of width 100,000 whose goal test was the set of states within three moves of the target reproduced the field best exactly on six of twelve test ids, at lengths 15 to 23. The leaders' lengths are what a wide beam finds, so beating them needs a method of a different kind rather than more width.

## 3. Measured dead ends

Every one of these has a number attached, and none should be retried without a new idea.

| method | set | result |
|---|---|---|
| plain beam, width 200, depth 6400 | 5,150 ids with no path from us | 1.28 percent, 416 CPU s per id taken |
| plain beam, depth 12800 | the 1,667 depth-6400 failures | 19 more ids, 1.9 times the cost per id |
| beam at exact goal, width 5000 | 40 ids with best 20 to 35 | **0 found**: a plain beam cannot reach the leaders' lengths at all |
| suffix library sweep, iterated | ids with no path from us | 459, then 173, then 16, then 3, then 2 per pass |
| S-move beam on a rotation-canonical library | ids with no path from us | 1,298 at 0.495 CPU s per id, then 3 to 7 per pass |
| Nielsen transport, outer-class canonical | all ids | cost 8 takes 56; cost 10 takes the same 56; costs 9, 10 and 11 worthless |
| symmetry transport through path states | all ids | 220, orbit closed at cost 8 |
| window repair, depths 2 and 3 | the merged corpus | removes exactly 0 moves |
| window repair, depth 5 | the 25 to 200 move band | 0 improvements |
| global exact with 3-move thickening | all stored paths | saturates; a fourth radius needs 3.6 GB |
| exact BFS on Miller-Schupp chain steps | 32 open ids at n=2 | killed at 1M, 2M and 6M nodes per side |
| target ball as a completion oracle | all ids | 336,477 states at depth 6, 2,849,131 at 7, 24,587,144 at 8; depth 8 exceeds 1 GB |
| endgame tablebase | ids with no path from us | dead for the same reason |
| learned move-policy guidance | ids with no path from us | the run ended without a result |

Two structural facts behind the numbers. The ball around the target grows by a factor of about 8.6 per level, so exact work stops at depth 15 or 16 and no amount of care changes that. And the corpus of 6,230 paths is now a fixed point for beam search, A star, window repair and global splice simultaneously: four independent methods return our current lengths and nothing shorter.

### 3.1 When the residue has to climb, and by how much

There is one theorem about the unsolved set, and it explains the failure of every length-guided method on it. For **2,627 of the 2,672 ids nobody has solved, every `ac-r2-v1` solution must pass through a state whose total relator length is strictly greater than the total relator length of the starting presentation**; on 2,104 of them not a single letter can be removed from the start. For 2,166 the climb is at least five letters and for 1,808 at least seven.

The proof is an exhaustive search of the subgraph bounded by the initial total length, expanding every state once, so a completed search that does not reach `((x),(y))` is a proof rather than a failure. 2,627 searches completed, with a median of 612 states and a maximum of 11,144,936, and 45 ids hit a sixteen million state cap and carry no conclusion. The control is what makes the negative meaningful: the same search at the same bound solves 354 of the 424 published training presentations, so it does find monotone solutions where they exist. The tool is `.ultramath/smw4usnka/m8/src/exh2.c`, and its counts on six ids were reproduced by an independent implementation before it was accepted.

That is why beam search, A star, window repair and every other method that ranks states by total relator length saturate on the residue: the first necessary step is a step that those methods punish.

## 4. What the stable track adds

On 1,737 of our ids the best Stable AC length is shorter than the best AC length plus two, with a median gain of 2 moves, so other teams do get something from the stable move set that we do not. But the gain is small and it is not a shortcut: to earn a point on Stable AC we would need a stable path strictly shorter than the stable best, which is the same problem one move harder.

The one real stable lever is that the stable target is the empty presentation, so a path may stop at any signed permutation. A finish from `(y,x)` costs 2 moves where the published AC suffix costs 5. Measured with the verifier's own move code (`acc/stabledestab.py`), 29 of the 6,230 stored paths do pass through a signed permutation before their final suffix, and stopping there saves 121 stable moves in total; but all 29 are far outside the scoring band, and on the 421 ids whose gap to the stable best is 12 moves or less there is no prefix state that finishes more cheaply than the stored path. So the lever exists and is worth nothing at the lengths where a point is possible.

The same scan replaced an earlier version that replayed paths with the in-house engine and guessed the rank-one tail; that version claimed 1,252 candidates, and the official verifier rejected all 27 that would have scored, every one with `destabilize_precondition` at the inserted move. The engine and the verifier agree on the 14 published moves but the guessed tail was never checked.

The two leaderboards are also not independent on the ids we hold. All 84 stable ties have AC gap zero, so they are a subset of the AC ties, and on those no team has used the stable lever at all; a point there needs the same one move improvement on the AC side. On the 1,737 ids where other teams do gain about two moves from the stable move set, they sit at the AC best while we sit at the AC best plus two, so a stable win there needs a stable path three moves below our current length rather than the one move the AC track asks for.

## 5. Proof Track

Unchanged and complete. Eleven Lean files are in `lean/`, seven of them carry theorems; together they hold 125 theorem declarations, and every file compiles at exit 0 on Lean 4.33.1 with no `sorry`. The `#print axioms` lines already in the tree cover 51 of the 125 names, so for the independent audit a single file importing all seven was assembled and run here: 125 lines, exit 0, of which 48 name `propext`, `Classical.choice` and `Quot.sound`, 44 name `propext` and `Quot.sound`, 29 name `propext` alone and 4 depend on no axiom at all. No line names `sorryAx` or any axiom beyond those three.

Three results are carried in `proof_track/entry.md`:

1. The verifier's move set and the published statement generate the same reachability relation at rank 2. The converse is `lean/Converse.lean`, and it is what makes the ordered target legitimate. One step of that claim is an inspection rather than a theorem: `VStep` is defined in the file as twelve of the fourteen rows plus three step composites for rows 3 and 5, and no Lean statement checks that definition against the published table row by row.
2. The exponent-sum determinant is invariant along any path, so a presentation whose determinant is not plus or minus one admits no trivialisation at any length.
3. The verifier's own free reduction is formalised and bridged: `IntWord.freeReduceInt_map` proves the verifier's integer algorithm is the Lean model, which is the theorem that was missing.

The one disclosed residual is that the competition pins Lean v4.29.1 and a full build on it needs Mathlib, which needs a git fetch that the standing rules forbid. The files are checked on 4.33.1 with the Mathlib already present.

## 6. Bugs found

1. **The delta builder compared AC lengths against stable bests.** Our stable path is the AC path plus two moves, so scoring the AC length against `targets_stable` overstated us by two moves on every id and manufactured 98 phantom wins. Caught by the number being implausible rather than by a test.
2. **The engine pre-allocated sixteen times the frontier.** A depth 7 breadth first search therefore asked for ten gigabytes and was killed. It now grows on demand.
3. **The corpus index stored the index instead of the distance to the goal.** Every start state therefore reported a remaining distance of zero, and an A star run claimed to reach every target at length zero.
4. **The recursive prefix enumerator wrote into a 6,000-element buffer.** The level at depth 4 has 30,758 states, so it corrupted the heap.
5. **A certification run read as a proof while the relator cap was pruning moves.** Sixty-four moves were refused silently and the run reported no path; with the cap raised the answer was the same but the first run had not earned the conclusion.
6. **Stale delta files from the previous round were still in `submission/delta/`.** They would have been uploaded as though they were current. They are now archived in `submission/uploaded-1038/`.
7. **`merge_best` never scanned `swarm/`.** Roughly 1,472 verified solutions sat in the tree and never reached the table.
8. **The early-destabilisation scan guessed its tail instead of searching it.** `acc/earlydestab.py` replayed paths with the in-house engine and then appended a hand-written rank-one finish. It reported 1,252 shorter stable paths and 27 that would have beaten the best known length; the official verifier rejects all 27 at the first inserted destabilise move. `acc/stabledestab.py` redoes it with the verifier's own `apply_move` and finds none that score.
9. **A result file with an extra column is silently worthless.** `merge_best` reads the move list from the fourth column of every `.out` file, while the table it writes has five columns with the path last. A hand-built file that copied the table layout was counted as two rejected rows and dropped, and the only symptom was a tie count that did not move. Check the count after every merge, not just the exit code.

## 7. What is in `submission/`

`submission/TODAY.md` is generated by `acc/today2.py` from the table, the snapshot and a fresh run of the official verifier. It reports the point table above, states plainly that no delta file qualifies for upload, and lists every full part file with its line count, size, hash and verifier exit code.

`submission/delta/` is empty on purpose. Nothing in the table is a first solve or a strict win, so there is nothing worth an upload. `submission/uploaded-1038/` holds the twenty files from the 10:38 round, kept for the record.

The full part files are rebuilt and all verify at exit code 0: 13 AC files and 13 stable files covering 6,230 solutions each.

## 8. The honest summary

Two objectives were set for this stretch. Neither was reached, and the reason is measured rather than guessed.

**First solve on an id nobody holds.** Our table contains none of the 2,672. Every method that was cheap enough to run at scale is now measured dead on that set, and section 3.1 gives the structural reason: on 2,627 of those ids the first necessary step raises the total relator length, which is the quantity every one of those methods treats as its score. The four methods that do not rank states by length were run to their limits: a disk-backed target ball, transport through higher-cost automorphisms, stochastic search with rank changes, and annealing over a different potential. None returned a path.

**Beat the best length on a close id.** The 78 ids within five moves are the whole opportunity, and on them our paths are a fixed point for beam search, A star, window repair, global splice and exhaustive prefix enumeration to depth 7. The 90 ties are a separate set, where a point needs one move below the best; 32 of those are proved impossible and a further 19 carry an older bound that has not been re-derived. Five improvements were found in total. `ac-04359`, `ac-09058`, `ac-09594` and `ac-08327` all reach the best known length exactly, and `ac-04308` goes from 24 moves to 23 and is still two above it.

The scoring rule is what makes this outcome so severe. Being within five moves of the best on 78 ids, and within twenty on 703, earns exactly nothing, while a single id solved first earns a full point. We spent two days on coverage and two on length and the result is zero on both counts, because coverage of solved ids is worth nothing and our length is 1.5 to 2 times the leaders' on almost every id we hold.
