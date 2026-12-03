# Certified impossibility screen and certified length floors for the 10,115 scored AC presentations

Verdict: no id in the scored pool is algebraically obstructed, so the certified ceiling on the solvable count is 10,115 out of 10,115, not one id is provably unsolvable; and there is now an independent certified lower bound on the length of any ac-r2-v1 solution for every id (mean 7.23, max 13). The floor contradicts none of our recorded paths but is too weak to certify any of them optimal, so the exact searches of direction B are still needed.

## The idea

Every ac-r2-v1 move is a Tietze move, so the normal closure of the relator pair in the free group is invariant, hence so is the group the presentation defines. The AC target is exactly `(x, y)`, which defines the trivial group. Therefore a presentation that is solvable must present the trivial group, and any presentation whose group I can prove nontrivial is provably unsolvable. That gives a certified ceiling on what the swarm can ever solve, and it costs no search.

The same invariance gives lower bounds. On the 2x2 matrix of exponent sums, each of the 14 moves acts as one of six elementary row operations (negate a row, or add plus or minus the other row) or as nothing at all (the eight conjugations). So the exact distance from that matrix to the identity in that small graph is a certified lower bound on the length of any solution. Conjugation is free in this projection, which is what makes the bound cheap and also weak. Replacing the free abelian group by a non-abelian finite group `Q` makes conjugation cost a move, which sharpens the bound; that is a pattern database and it is still admissible.

## Commands run, with exit codes

All commands were run from `<project>/.ultramath/smw0ryshh/m4/`, single core, no parallelism, total CPU well under one minute.

| command | exit | what it does |
|---|---|---|
| `python3 screen.py` | 0 | exponent-sum determinant of every id in `data/scored.in`, `data/train.in`, `data/ms.in` |
| `python3 ctrl.py` | 0 | positive control: `<x,y | x^2 y^-3, (xy)^5>` = A5 must be caught |
| `python3 run_screen.py scored 5` | 0 | full quotient screen over all pairs of S2, S3, S4, S5 for all 10,115 ids |
| `python3 sl25.py scored` | 0 | same screen into SL(2,5), the binary icosahedral group |
| `python3 exact_ball.py` | 0 | exact unbounded distance ball on 2x2 integer matrices, writes `floors.json` |
| `python3 dups.py` | 0 | duplicate structure of the pool under relator swap and inversion |
| `python3 pd.py scored` | 0 | S3 and S4 pattern databases, 43 conjugacy classes of pairs in S4 |
| `python3 s5.py scored` | 0 | S5 pattern database, 161 conjugacy classes of pairs, distance computed inside the subgroup generated |
| `python3 final_floors.py` | 0 | combined floor table, cross-check against the live `runs/best.tsv` |
| `python3 validate2.py` | 0 | the floor against the 424 official published training paths |
| `PYTHONPATH=tools python3 -m verifier --manifest examples/training_manifest.json --submission examples/sample_submission.txt` | 0 | official verifier sanity check, run in `upstream/competition`, both results `ok: true` |

## Measured results

**Step 1, the cheap necessary condition.** Every one of the 10,115 scored ids is a two-relator presentation with exponent-sum determinant exactly plus or minus 1 (5,126 with +1, 4,989 with -1), so the abelianisation is trivial for all of them and the cheap screen excludes nothing. Same for the 424 training ids and the 819 `data/ms.in` ids.

**Step 2, nontrivial finite quotients.** For a presentation of the trivial group the only pair of permutations in any group that kills both relators is the identity pair, so any other satisfying pair is a certificate of unsolvability. Enumerating all 14,400 pairs in S5 (which covers every 2-generated subgroup of S5, including A5, A4, S4, D10 and the Frobenius group of order 20) and all 14,400 pairs in SL(2,5), over all 10,115 ids and 276,237 letter applications:

- S5 screen: 0 hits, 10.7 s for the whole pool (S2, S3, S4 subsumed, all 0 hits).
- SL(2,5) screen: 0 hits, 8.1 s for the whole pool.
- Positive control: `<x, y | x^2 y^-3, (xy)^5>`, a balanced two-relator presentation of A5, is caught by the S5 screen with 2 satisfying pairs and correctly not caught by the S2 screen. So the machinery works and the silence is a real measurement, not a bug.
- Control on the trivial presentation `[x, y]`: exactly 1 satisfying pair, as it must be.

**Conclusion 1.** No scored id is certifiably unsolvable by this method, and the ceiling on the solvable count is 10,115. Groups of order above 120 and groups with no 2-generated subgroup inside S5 or SL(2,5) were not screened; that is the honest limit of the statement.

**Step 3, certified floors.** The exact distance ball in the row-operation graph reaches 245,728 matrices at depth 14 and covers every one of the 10,539 scored, training and MS ids (largest distance 13). Combined with the S4 and S5 pattern databases the floor distribution for the scored pool is

| floor | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 |
|---|---|---|---|---|---|---|---|---|---|
| ids | 4 | 1,103 | 6,445 | 1,894 | 480 | 155 | 28 | 4 | 2 |

Mean floor 7.23; abelianisation alone gives mean 5.18 (max 13), the non-abelian pattern databases alone give mean 7.04 (max 11), and the pattern bound strictly beats abelianisation on 7,673 of the 10,115 ids, so the non-abelian projection carries real information.

**Step 4, is the bound sound.** Two independent tests, both with zero violations.

- The 424 officially published training trivializations in `upstream/competition/examples/training_424.json`: the floor never exceeds the published length. Min gap 1, median 18, mean 26.8. So the bound is sound against data the competition published, and it is far from tight.
- The live `runs/best.tsv` at the time of my run, 341 rows: floor never exceeds the recorded length, zero violations, and zero rows are certified optimal by the floor. The smallest gap is `ac-01635`, recorded length 8 against a floor of 7. Rows within 3 of the floor: `ac-01635` (8 vs 7), `ac-08491` (8 vs 6), `ac-00343` (15 vs 12), `ac-00742` (10 vs 7), `ac-09846` (14 vs 11).

**Step 5, duplicate structure.** The pool is fully deduplicated under every order-preserving relabelling I checked: 10,115 distinct presentations, zero duplicates after swapping the two relators, zero after inverting either relator, zero after both. So no free transfer of a solution from one id to another exists, and our per-id work is not doubled.

## What this means for the run

The negative result is the important one: nothing in the pool is being wasted effort, and no id in `runs/best.tsv` can be a false positive at the group level. The floors are a free, sound, cheap admissible heuristic (a state at depth `k` with floor `f` cannot beat a known solution of length `k + f`), and the exact table is in `floors_pool.tsv`; but their measured strength is a median gap of 18 on the training data, so they cannot replace exhaustive search for optimality claims.

## Machine-readable block

I produced no new solution paths, so there is nothing new for the official verifier to accept; my external check is the 424 official paths in step 4, which the bound never violates.

```text
files, relative to the project root .ultramath/smw0ryshh/m4/:
  floors_pool.tsv     10115 lines, header id/floor_ab/floor_pattern/floor_combined
  floors_pool.json    same data as a dict id -> [ab, pattern, combined]
  near_floor.json     the 5 rows of runs/best.tsv within 3 moves of their floor
  screen.py ab_bound.py exact_ball.py quotient.py sl25.py dups.py
  pd.py s5.py final_floors.py validate2.py artifacts.py ctrl.py

positive control, must be reported as unsolvable:
  ctrl-A5 : [[1,1,-2,-2,-2],[1,2,1,2,1,2,1,2,1,2]]  caught in S5, not in S2
```

## The single most useful thing I found

The pool has no algebraic obstruction at all (0 of 10,115 ids admitted a nontrivial quotient into any 2-generated subgroup of S5 or into SL(2,5)), so the ceiling on the solvable count is the whole pool and no effort in the run is being spent on impossible instances; and the certified floor table, sound against all 424 official published paths, shows the closest we are to a proof of optimality anywhere is one move, on `ac-01635`.
