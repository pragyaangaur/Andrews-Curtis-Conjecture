# Learned move policy for two-generator Andrews-Curtis search

Verdict: a small structured softmax trained on the published training paths solves 242 of the 424 training presentations within 0.2 s each at a median of 30 moves, generalises to held-out presentations at the same rate, and found one new scored id (ac-06586, 81 moves, verified) during a 0.05 s per id sweep of the whole unsolved pool, while it does not beat the untrained score 4*total+ab for descent on the unsolved pool.

Solver id: m5. Move specification: ac-r2-v1. Every path claimed below was replayed with the official verifier against the official manifest or against the training manifest, and both verifier runs left exit code 0.

## 1. What was done

The work follows direction E, with the learning attached to the move distribution instead of to a state score. A structured multinomial logistic model scores the 14 moves available at a state from a 22 dimensional feature vector of the successor, and the weight matrix is indexed by move type (inversion, right multiplication, conjugation). The training signal is the move actually taken at each state of a known path, so the model is a behaviour clone of the published training paths plus the paths in `runs/best.tsv`. A separate ridge regression on log remaining moves gives a value model over the same features. Search is a stochastic restart rollout, so no beam is involved and the comparison against the untrained score is a comparison of two move orderings inside the same search.

Everything above was written from the move table in `upstream/competition/tools/verifier/README.md`. The engine was checked against the published data before any search was run: `python3 check_train.py` replays all 424 published training paths and reports `instances 424 bad 0`, exit code 0. That check found a real bug, because cyclic reduction is not part of the official conjugation move and my first version applied it.

## 2. Exact commands and exit codes

```
python3 check_train.py                                             exit 0   engine reproduces all 424 published paths
python3 mkdata.py                                                  exit 0   424 training ids, 200 id sample (seed 20261104)
python3 mktrans.py                                                 exit 0   78277 (state, chosen move) transitions
python3 train2.py                                                  exit 0   policy and value fits, split by instance
bash run_all.sh sample200.txt 0.5 400 150 runs/s200 2              exit 0   10 methods, 7m23s wall
bash run_all.sh train424.txt 0.2 300 120 runs/tb424 2              exit 0   10 methods, 3m19s wall
bash run_pool.sh unsolved_ids.txt 0.05 400 150 runs/pool 3         exit 0   3 methods over 8758 ids, 14m04s wall
bash run_pool2.sh unsolved_rest.txt 0.2 400 150 runs/p7 4          exit 0   3 methods over 8757 ids, 34m04s wall
PYTHONPATH=upstream/competition/tools python3 -m verifier \
  --manifest upstream/competition/tools/verifier/data/manifest.json \
  --submission submission_scored.txt                               exit 0   accepted true, 1 of 1 ok
PYTHONPATH=upstream/competition/tools python3 -m verifier \
  --manifest upstream/competition/examples/training_manifest.json \
  --submission submission_train.txt                                exit 0   accepted true, 325 of 325 ok
```

The two id sets are `sample200.txt` (200 ids drawn uniformly at random from `runs/unsolved.in` with seed 20261104) and `train424.txt` (the 424 training ids). The budget in every run is a wall clock cap per id, so all methods in a table ran under the same budget. The pool sweeps were run with three or four processes in parallel and the per id seconds in the tables are the sums of the per id timings, which contention inflates; a serial single process timing of the first 50 sample200 ids gave 26.5 s for the learned policy at tmax 0.5, 25.6 s for the randomised untrained score and 26.1 s for uniform choice, so the budget really is 0.5 s per id.

## 3. The learned models

`policy424` is trained on the transitions of all 424 training instances, `policysplit` is trained on 339 of them so that 85 instances are held out, and `policy_all` is trained on the training instances plus the `runs/best.tsv` paths. Two numbers describe the fit. On the 85 held-out instances the policy puts the published move first 41.8 percent of the time and inside its top three 70.8 percent of the time, against 7.1 percent for a uniform choice among the 14 moves, and the in-sample figures are 43.1 and 71.1 percent, so the clone is not memorising the instances. The value model explains 0.81 of the variance of log remaining moves on the same held-out instances.

## 4. Results on sample200, tmax 0.5 s per id, depth 400, cap 150

No method solved any of the 200 ids, so the informative column is the floor, meaning the lowest total relator length reached during the run, taken over the 200 unsolved ids.

| method | solved | rate | median floor | mean floor | summed seconds |
|---|---:|---:|---:|---:|---:|
| uniform | 0 | 0.000 | 27 | 27.16 | 109.3 |
| heur, greedy on 4*total+ab | 0 | 0.000 | 25 | 25.70 | 2.1 |
| heurn, 4*total+ab plus noise | 0 | 0.000 | 18 | 19.83 | 105.2 |
| value, learned value argmin | 0 | 0.000 | 28 | 27.60 | 8.0 |
| pgreedy, learned policy argmax | 0 | 0.000 | 25 | 25.70 | 6.5 |
| policy424, learned posterior top 3 | 0 | 0.000 | 24 | 23.70 | 108.0 |
| policysplit, 85 instances held out | 0 | 0.000 | 24 | 23.81 | 108.7 |
| policy424 with lam 0.05 | 0 | 0.000 | 24 | 23.73 | 109.3 |
| policy424 with lam 1.0 | 0 | 0.000 | 24 | 23.89 | 109.0 |
| policy_all, pool paths included | 0 | 0.000 | 23 | 23.62 | 108.2 |

The untrained score with noise added reaches a mean floor of 19.83 and the learned move policy reaches 23.70. Uniform choice reaches 27.16 and the learned value model reaches 27.60, so the learned policy does contain real information about which moves are worth taking. That information is however weaker than the plain instruction to shorten the total relator length, and no ordering in this family comes near a solution on the unsolved pool.

## 5. Results on train424, tmax 0.2 s per id, depth 300, cap 120

The published baseline for this set is median 26, mean 33.6, minimum 7 and maximum 159. The floors in this table are over the ids a method failed on, and a solved id contributes a floor of 2 or 3 because its path ends at the target.

| method | solved | rate | median length | mean length | summed seconds |
|---|---:|---:|---:|---:|---:|
| uniform | 0 | 0.000 | - | - | 97.5 |
| heur, greedy on 4*total+ab | 0 | 0.000 | - | - | 3.5 |
| heurn, 4*total+ab plus noise | 318 | 0.750 | 67 | 99.5 | 28.5 |
| value, learned value argmin | 0 | 0.000 | - | - | 10.6 |
| pgreedy, learned policy argmax | 65 | 0.153 | 15 | 15.5 | 8.8 |
| policy424 | 239 | 0.564 | 30 | 44.0 | 47.9 |
| policysplit | 242 | 0.571 | 30 | 43.8 | 46.5 |
| policy424 with lam 0.05 | 231 | 0.545 | 29 | 39.0 | 49.0 |
| policy424 with lam 1.0 | 205 | 0.483 | 24 | 33.7 | 53.5 |
| policy_all | 261 | 0.616 | 59 | 81.6 | 47.5 |

On the 85 held-out instances alone the picture is the same, with `policysplit` at 48 of 85, median 35, and `policy424` also at 48 of 85, so the held-out rate matches the in-sample rate. The randomised untrained score solves more instances here (60 of 85) and its paths are much longer (median 91).

Across all runs I hold 325 verified training paths, of which 107 are strictly shorter than the published path, 13 are equal and 205 are longer. The learned policy is the source of the short ones and the randomised untrained score is the source of the long ones. The fixed greedy rule on 4*total+ab solves nothing on this set, so that score works as a ranking inside a beam and fails as a greedy rule.

## 6. The one new scored id

The pool sweep ran the learned policy for 0.05 s on each of the 8758 unsolved ids with `policy_all`, and it solved `ac-06586` in 81 moves. The official verifier accepted it with exit code 0 and reported `{"challenge_id": "ac-06586", "length": 81, "ok": true, "work": 1530, "certificate_hash": "sha256:8ead972e47f239fe2ee0c551f27be5dfddb36901034850686be13981f61b70d8"}`. A second sweep of the remaining 8757 ids with three different policy models at 0.2 s per id found nothing more, so this one hit is at the edge of what the budget can reach.

## 7. Machine readable block

`all_paths.txt` holds one line per id, `id<TAB>[move ids]`, and the same content is split into `submission_scored.txt` and `submission_train.txt` in the submission format that the official verifier reads. The training block is 325 lines and the scored block is 1 line.

```
ac-06586	[0, 7, 6, 4, 5, 4, 12, 12, 10, 12, 8, 10, 9, 8, 9, 7, 6, 8, 11, 8, 9, 10, 9, 8, 9, 8, 9, 11, 7, 2, 3, 2, 3, 9, 10, 8, 11, 6, 7, 6, 8, 9, 8, 9, 10, 7, 6, 11, 7, 2, 5, 4, 5, 8, 10, 6, 7, 6, 8, 6, 4, 9, 7, 2, 2, 2, 0, 6, 4, 4, 5, 5, 4, 4, 5, 5, 4, 2, 5, 0, 1]
```

This report and the path files are private until 30 November and must not be published before then.

## 8. Dead ends worth recording

The learned value model is worthless as a greedy guide. It fits log remaining moves at 0.81 of variance and its argmin still reaches only a mean floor of 27.60 on sample200 and solves nothing on the training set, which means the ordering it induces over the 14 successors of a single state carries almost no information even though the value itself is predictable across states.

Deterministic argmax of the learned policy stalls. It solves 65 of 424 training instances with a median of 15 moves, which is the shortest median of any method here, and it fails completely on the pool. Sampling the top three moves from the same posterior is what makes the method work at all.

Fitting on the `runs/best.tsv` paths does not transfer. The model trained on all data solves more training instances (261 against 239) and its median length is much worse (59 against 30), because those paths wander, and the clone learns the wander.

A lam term that mixes the untrained score into the learned score helps only at large weight, where the learned part stops mattering. At lam 1.0 the training median length improves to 24 while the solve rate falls to 205 of 424, and the pool floor stays at 23.89.

Restricting the untrained score to the moves the learned policy likes best does not help either. On the first 30 sample200 ids at 0.4 s per id, keeping only the policy's top six moves and then taking the best of those by 4*total+ab plus noise reached a mean floor of 20.27, against 20.00 for the same search over all 14 moves, and keeping only the top three reached 24.33. That experiment rules out the most natural way of combining the two orderings, which is to let the learned prior prune the branching factor and let the untrained score rank what survives.

## 9. What I could not do

No ordering in this family reaches a solution on the unsolved pool in a rollout, so the learned guide cannot be tested against the deep beam on the quantity that matters and the floor comparison is the only evidence available from this direction. The 424 training instances are solved by the published paths themselves, which means the clone has a teacher for those and only those, and the pool instances outside the Miller-Schupp family have no teacher at all. All timings were taken on four cores shared with nine other members, so the summed seconds overstate true single process cost by the degree of contention.

The single most useful thing found: a structured softmax over the 14 moves, cloned from 424 published paths, is a fast and generalising move policy that found one new scored id (ac-06586, 81 moves) in 0.05 s of search, and the untrained score 4*total+ab remains the better descent rule on the unsolved pool with a mean floor of 19.83 against 23.70.
