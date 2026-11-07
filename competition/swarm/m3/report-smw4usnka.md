# Stable corpus, close5_stable list: no point earned, one stable optimum pinned exactly

Verdict: I earned 0 points. I verified 336 stable certificates with the official verifier at exit code 0, and 9 of them tie the best known length while none is strictly shorter than the best, so none of them scores. The one hard new fact is exact: the stable optimum of sac-00894 is 15, which equals the best known length, so its target of 14 is impossible. The lever I registered, stabilisation, is measurably worthless near the goal, and I say so with the numbers in section 4.

## 1. Object and direction

I held direction d5: the stable corpus of the 78 close5_stable ids, with stabilisation as the lever, on the theory that a fresh generator lets a chain of relators telescope in a number of moves proportional to the number of relators. The measurement killed that theory in the only regime that matters, which is the last 8 moves before the empty presentation, and it also failed on the hard unsolved instances. What survived is an exact tool that nobody in the swarm was using: a complete ball of every state within 8 moves of the empty presentation. That ball gives every rank-2 state its exact stable distance, and it turns any recorded path into a shorter certificate by cutting the path at its closest approach to the goal and appending the ball witness.

## 2. The exact ball from the empty presentation

The ball is a backward breadth-first search from the empty presentation over the 257-row stable move set, up to rank 8. The engineering trap is the predecessor of a destabilising step. A rank k+1 predecessor of a rank k state inserts the unit relator (g) at any relator index i, with every letter at or above g shifted up by one, so there are k+1 insertion positions and up to k+1 choices of g. Building the predecessor as "apply the stabilise move" is wrong, because stabilise appends the new relator at the end, and a witness reconstructed that way raises max_rank_exceeded at rank 8. My first version had that bug and the check in this paragraph is what caught it.

Checks. Radius 8 gives 1,179,429 states in 14 s and 332 MB. The eight signed permutations of (x, y) receive distances 2, 2, 3, 3, 3, 4, 4, 4, which is exactly the published `canonicalization_table` of the stable move spec. Every state of the complete AC ball of radius r appears in the stable ball of radius r+2 with stable distance equal to its AC distance plus 2, for r up to 4, which cross-validates the two constructions against each other.

## 3. The stable target is looser than the AC target, and the looseness is already priced in

A state whose two relators are single signed letters costs 2, 2, 3, 3, 3, 4, 4 or 4 to empty depending on the pattern, while the AC canonicalisation cost to the exact pair (x, y) runs 0, 1, 1, 2, 4, 4, 4, 5. The largest saving is therefore 3 moves, and it happens exactly when a path lands on ((y), (x)). Measured on the leaderboard: our stable length equals our AC length plus 2 on all 78 close5_stable rows with 0 exceptions, and best_stable equals best_ac plus 2 on 65 of the 78 rows. The whole field is submitting an AC path followed by [16, 15], so the stable track has been treated as the AC track plus a constant. The bar is still one move below best_stable, and for the 65 rows that means one move below best_ac plus 2, so a saving of 2 or 3 real moves is needed. The loose target alone does not produce a point on any of the 78.

## 4. Stabilisation is worthless in the last 8 moves

Of the 607,020 rank-2 states inside the radius-8 ball, none has a shortest stable path that uses move 14. The reason is visible in the skeleton: a solution from rank 2 pays exactly two destabilisations, and one stabilisation forces a third destabilisation as well, so stabilisation costs two moves before it does any work, and in the last 8 moves it never wins those two back. The same conclusion shows up in the corpus sweep of section 8, where not one of the shortened certificates uses move 14.

## 5. The 78 close ids, one row each

The columns are the target (best_stable - 1), our recorded stable length, the best stable length on the leaderboard, the best length from the tail cut of our own recorded path against the ball, the best length from a width-400 beam with the ball as its exit, the best of those, and the verdict.

| id | target | our stable | best stable | tail cut | beam | best found | verdict |
|---|---:|---:|---:|---:|---:|---:|---|
| sac-05668 | 24 | 26 | 25 | 26 | 25 | 25 | above target |
| sac-02661 | 27 | 29 | 28 | 29 | 29 | 29 | above target |
| sac-03644 | 33 | 35 | 34 | 35 | 35 | 35 | above target |
| sac-05091 | 25 | 27 | 26 | 27 | 26 | 26 | above target |
| sac-03448 | 16 | 18 | 17 | 18 | 17 | 17 | above target |
| sac-05697 | 30 | 32 | 31 | 32 | None | 32 | above target |
| sac-00705 | 18 | 20 | 19 | 20 | 19 | 19 | above target |
| sac-08449 | 29 | 31 | 30 | 31 | 31 | 31 | above target |
| sac-09230 | 27 | 29 | 28 | 29 | None | 29 | above target |
| sac-10115 | 23 | 25 | 24 | 25 | 25 | 25 | above target |
| sac-08587 | 26 | 28 | 27 | 27 | 28 | 27 | above target |
| sac-08702 | 27 | 29 | 28 | 29 | None | 29 | above target |
| sac-00894 | 14 | 16 | 15 | 16 | 15 | 15 | above target |
| sac-05229 | 25 | 27 | 26 | 27 | None | 27 | above target |
| sac-00521 | 21 | 23 | 22 | 23 | None | 23 | above target |
| sac-09058 | 20 | 22 | 21 | 22 | 21 | 21 | above target |
| sac-08327 | 18 | 20 | 19 | 20 | None | 20 | above target |
| sac-04359 | 18 | 20 | 19 | 20 | None | 20 | above target |
| sac-06644 | 33 | 36 | 34 | 35 | None | 35 | above target |
| sac-02092 | 49 | 52 | 50 | 52 | None | 52 | above target |
| sac-07084 | 31 | 34 | 32 | 33 | 35 | 33 | above target |
| sac-01561 | 35 | 38 | 36 | 38 | 38 | 38 | above target |
| sac-06592 | 31 | 34 | 32 | 34 | None | 34 | above target |
| sac-01404 | 32 | 35 | 33 | 35 | None | 35 | above target |
| sac-03945 | 29 | 32 | 30 | 32 | 32 | 32 | above target |
| sac-08244 | 25 | 28 | 26 | 28 | None | 28 | above target |
| sac-02998 | 26 | 29 | 27 | 28 | None | 28 | above target |
| sac-05466 | 34 | 37 | 35 | 37 | None | 37 | above target |
| sac-10024 | 28 | 31 | 29 | 31 | None | 31 | above target |
| sac-07886 | 27 | 30 | 28 | 30 | None | 30 | above target |
| sac-02061 | 34 | 37 | 35 | 37 | None | 37 | above target |
| sac-06225 | 18 | 21 | 19 | 20 | 19 | 19 | above target |
| sac-03446 | 23 | 26 | 24 | 24 | None | 24 | above target |
| sac-09594 | 16 | 19 | 17 | 19 | None | 19 | above target |
| sac-07492 | 36 | 40 | 37 | 40 | None | 40 | above target |
| sac-04278 | 35 | 39 | 36 | 39 | 44 | 39 | above target |
| sac-03588 | 36 | 40 | 37 | 40 | None | 40 | above target |
| sac-07673 | 31 | 35 | 32 | 35 | 34 | 34 | above target |
| sac-03779 | 36 | 40 | 37 | 40 | None | 40 | above target |
| sac-04308 | 22 | 26 | 23 | 26 | None | 26 | above target |
| sac-04615 | 29 | 33 | 30 | 33 | None | 33 | above target |
| sac-07358 | 31 | 35 | 32 | 35 | None | 35 | above target |
| sac-09663 | 34 | 38 | 35 | 37 | None | 37 | above target |
| sac-02632 | 31 | 35 | 32 | 35 | None | 35 | above target |
| sac-07071 | 19 | 23 | 20 | 23 | None | 23 | above target |
| sac-04908 | 34 | 39 | 35 | 38 | None | 38 | above target |
| sac-04586 | 39 | 44 | 40 | 44 | None | 44 | above target |
| sac-04256 | 40 | 45 | 41 | 45 | None | 45 | above target |
| sac-03080 | 33 | 38 | 34 | 38 | None | 38 | above target |
| sac-06186 | 39 | 44 | 40 | 44 | None | 44 | above target |
| sac-00851 | 39 | 44 | 40 | 44 | None | 44 | above target |
| sac-07705 | 38 | 43 | 39 | 43 | None | 43 | above target |
| sac-08646 | 32 | 37 | 33 | 37 | None | 37 | above target |
| sac-01019 | 45 | 50 | 46 | 49 | None | 49 | above target |
| sac-06478 | 35 | 40 | 36 | 40 | None | 40 | above target |
| sac-00276 | 40 | 45 | 41 | 45 | None | 45 | above target |
| sac-08756 | 32 | 37 | 33 | 37 | 67 | 37 | above target |
| sac-05653 | 29 | 34 | 30 | 34 | None | 34 | above target |
| sac-09729 | 46 | 51 | 47 | 50 | None | 50 | above target |
| sac-03389 | 26 | 31 | 27 | 31 | None | 31 | above target |
| sac-04037 | 32 | 37 | 33 | 37 | None | 37 | above target |
| sac-05703 | 27 | 32 | 28 | 32 | None | 32 | above target |
| sac-09077 | 29 | 34 | 30 | 34 | None | 34 | above target |
| sac-05935 | 44 | 50 | 45 | 50 | None | 50 | above target |
| sac-04286 | 34 | 40 | 35 | 40 | None | 40 | above target |
| sac-00878 | 34 | 40 | 35 | 40 | None | 40 | above target |
| sac-05731 | 37 | 43 | 38 | 43 | None | 43 | above target |
| sac-04049 | 40 | 46 | 41 | 46 | None | 46 | above target |
| sac-05262 | 43 | 49 | 44 | 49 | 57 | 49 | above target |
| sac-09259 | 37 | 43 | 38 | 43 | None | 43 | above target |
| sac-01744 | 33 | 39 | 34 | 39 | None | 39 | above target |
| sac-05740 | 39 | 45 | 40 | 45 | None | 45 | above target |
| sac-00163 | 37 | 43 | 38 | 43 | None | 43 | above target |
| sac-08506 | 35 | 41 | 36 | 41 | None | 41 | above target |
| sac-02784 | 32 | 38 | 33 | 38 | None | 38 | above target |
| sac-05630 | 30 | 36 | 31 | 36 | None | 36 | above target |
| sac-08143 | 33 | 39 | 34 | 39 | None | 39 | above target |
| sac-01929 | 34 | 40 | 35 | 40 | None | 40 | above target |
| sac-03795 | 24 | 30 | 25 | 28 | None | 28 | above target |

That is 79 rows because close5_stable.tsv carries 79 data rows for 78 distinct ids; sac-06225 appears twice with the same numbers. The distance from best found to best known is: 9 ids at best+0, 14 ids at best+1, 13 ids at best+2, 13 ids at best+3, 15 ids at best+4, 15 ids at best+5. The 9 ties are the only rows where my work reaches the best known length, and since the target is one below the best known length, a tie earns nothing.

## 6. Exactness where it is affordable: every cap up to 14

For a cap T I can decide existence exactly when T is at most 14. The forward side is the complete ball of the start state to depth T - 8, the backward side is the complete ball at radius 8, and a state in both with g + d <= T is a certificate. At T = 14 the forward side is 6 levels and about 1.2 million states.

sac-00894: there is no stable trivialisation of length 14 or less, and this path of length 15 reaches the empty presentation, so its stable optimum is exactly 15. The best known length is 15, so the target of 14 is impossible and no team can score on that id without finding 14, which does not exist.

```
sac-00894: [1, 4, 10, 4, 10, 5, 0, 6, 2, 4, 4, 4, 4, 15, 15]  # reaches_target=no, length 15, proven optimal for the stable target
```

The same decision procedure, run on the 11 unsolved instances whose total relator length is at most 14, finds no stable trivialisation of length 14 or less for any of them. Those 11 are sac-00399, sac-00413, sac-02089, sac-02842, sac-03467, sac-04376, sac-05932, sac-06279, sac-06556, sac-06945 and sac-08126.

## 7. The unsolved set is a plateau, and stabilisation does not break it

The 2,672 ids that no team has solved have total relator length with median 24, against 29 for the solved pool, so they are the short hard family instances rather than the big ones. A width-300 beam over the 14 relator moves on the 24 shortest of them ran 200 levels and never came within 8 moves of the empty presentation, and on sac-00399 the best total relator length stayed at its starting value of 13 for 30 levels while the beam produced about 1,900 new states per level. The same test in the stabilised rank-3 move set, where destabilise deletes a whole relator once it is a single positive letter, also failed to reach the ball on a sample of six. These instances need a long detour, and any method whose score is the total relator length will stall at the start, which is consistent with the literature where the longest published trivialisation of one Miller-Schupp instance has 8,634 moves.

## 8. Every recorded path in the tree, replayed

I replayed recorded paths from runs/, swarm/, acc/ and results/ against the radius-8 ball and kept the best stable certificate per id. 260,657 lines were scanned, 553 distinct paths were short enough to matter and were replayed, and 336 ids produced a certificate. None of the 336 is below its target and 82 exactly tie the best known length, so there is no free win sitting in our recorded outputs. The tail cut alone (without the corpus) improved 1,144 of our 6,230 recorded paths in the stable metric, by up to 197 moves on ac-08314, which says our recorded paths overshoot near the goal but says nothing about the bar.

## 9. The certificates

All 336 are in `.ultramath/smw4usnka/m3/sub_final.txt` in `id: [moves]` form and all 336 return `ok: true` from the official verifier at exit code 0. The 9 that tie the best known length are below, each with the verdict in a comment column.

```
sac-05668: [5, 6, 8, 7, 4, 12, 12, 12, 2, 7, 13, 3, 12, 11, 12, 1, 5, 6, 2, 6, 5, 3, 3, 15, 15]  # reaches_target=no, length 25, best known 25
sac-05091: [8, 11, 8, 13, 6, 5, 12, 10, 12, 9, 7, 9, 7, 10, 5, 9, 6, 2, 8, 3, 8, 6, 4, 4, 15, 15]  # reaches_target=no, length 26, best known 26
sac-03448: [1, 4, 10, 13, 4, 10, 5, 0, 6, 2, 4, 4, 4, 4, 4, 15, 15]  # reaches_target=no, length 17, best known 17
sac-00705: [5, 12, 10, 13, 11, 0, 2, 12, 11, 13, 2, 0, 6, 5, 1, 6, 5, 15, 15]  # reaches_target=no, length 19, best known 19
sac-08587: [5, 12, 12, 12, 0, 7, 4, 6, 4, 12, 2, 6, 0, 2, 12, 2, 12, 2, 6, 3, 0, 12, 4, 2, 2, 15, 15]  # reaches_target=no, length 27, best known 27
sac-00894: [1, 4, 10, 4, 10, 5, 0, 6, 2, 4, 4, 4, 4, 15, 15]  # reaches_target=no, length 15, best known 15
sac-09058: [7, 4, 3, 12, 12, 2, 6, 1, 13, 4, 0, 3, 3, 3, 3, 3, 3, 3, 3, 15, 15]  # reaches_target=no, length 21, best known 21
sac-06225: [6, 1, 12, 5, 13, 5, 11, 8, 11, 2, 11, 5, 3, 3, 3, 3, 3, 15, 15]  # reaches_target=no, length 19, best known 19
sac-03446: [5, 1, 4, 12, 12, 12, 11, 11, 2, 5, 10, 0, 8, 8, 8, 5, 12, 2, 2, 4, 4, 4, 15, 15]  # reaches_target=no, length 24, best known 24
```

## 10. Commands and exit codes

| command | exit | result |
|---|---:|---|
| `python3 eng.py` | 0 | AC ball radius 6 is 336,477 states, stable ball radius 8 is 1,179,429 states |
| `python3 shortcut.py 8` | 0 | 1,144 of 6,230 recorded paths strictly improved in the stable metric, 0 below target, 2 ties |
| `python3 scan_runs.py runs swarm acc results` | 0 | 260,657 lines, 553 replays, 336 candidate ids, 0 points, 82 ties |
| `python3 exact6.py T=14 sac-00894` | 0 | no stable path of length 14 or less, so the stable optimum is 15 |
| `python3 exact6.py T=14` plus the 11 shortest unsolved ids | 0 | no stable path of length 14 or less for any of the 11 |
| `python3 unsolved_stable.py 300 20 200 short` | 0 | 0 of 24 shortest unsolved ids solved at width 300 over 200 levels |
| `python3 rank3.py` plus six unsolved ids | 0 | 0 hits in the stabilised rank-3 move set |
| `python3 close5_pass.py 400 18 60 close5_stable.tsv` | 0 | 0 of 79 rows reach the target, 9 tie the best known length |
| `python3 beam.py w=400 l=60 t=30 sac-00894 ...` | 0 | reproduces best_stable exactly on the five shortest close ids |
| `PYTHONPATH=upstream/competition/tools python3 -m verifier --manifest upstream/competition/tools/verifier/data/manifest.json --submission sub_final.txt` | 0 | 336 of 336 `ok: true` |

## 11. Points, and eight more hours

Points earned: 0. Nine ties with the best known length are worth approximately nothing, and one impossible target (sac-00894) is now off the board for every team.

With another eight hours I would stop treating the close lists as a shortening problem, because the evidence here says the short close ids are at the optimum (proved for sac-00894) and the medium close ids sit at best_stable = best_ac + 2 where the bar is the AC record, which my searches do not beat. I would spend the time on the unsolved pool with a method that is allowed to grow the presentation a long way before it shrinks, for example a beam that carries a random walk with occasional long detours and scores on the arriving value of a family invariant rather than on the total relator length, and I would run it on the 550 Miller-Schupp instances that are open at freeze, where a single verified path is a full point and no length has to be beaten.
