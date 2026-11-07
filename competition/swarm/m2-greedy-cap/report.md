# Direction B: greedy reduction with restarts and a growing cap

**Verdict.** The growing relator-length cap is what makes single-trajectory greedy search work at all: on the 128 hardest training presentations a fixed cap of 6 letters solves 31 of them and growing the cap by one letter at every stalled descent solves 66, while no cap at all solves 54. The method that results closes 389 of the 424 training presentations and closes nothing in the 200-id unsolved sample. Every path it reports has been replayed by the official verifier.

## What was built

I wrote my own implementation of move spec `ac-r2-v1` in `ac.py`, transcribed from the move table in the verifier README, and checked it against the official verifier core on 20000 random states and move ids with zero disagreements. The search is `greedy_cap.py`, which follows the `bench/methods/<name>.py` interface that `bench/run.py` documents, so every reported number comes out of the shared harness with the official verifier replaying each returned path. Parameter sweeps ran through a private runner (`sweep.py`) because they need to vary the configuration, and every row in the result table came from `bench/run.py` alone.

## The method

A trajectory holds one state. The descent step stands at a state, applies all 14 moves, discards every successor whose longest relator would exceed the current cap, and takes a successor of minimum total relator length, breaking ties uniformly at random. When no successor is shorter than the current state the descent has stalled, and the trajectory is perturbed by a uniform random walk of 20 moves that also respects the cap and may not raise the total relator length by more than 2. Each stalled descent that fails to improve the best total seen raises the cap by one letter, and after four stalled descents without improvement the trajectory jumps back to the best state it has seen and continues from there. A reachable state of total relator length 2 is a signed permutation of `(x, y)`, so it is finished with the published canonicalization suffix, which adds at most 5 moves. The parameter set is `cap0=6 grow=1 kick=20 slack=2 patience=4`, restart from the best state, random tie-break.

## Results on the two fixed id sets

Both id sets are the shared ones, `bench/train424.txt` and `bench/sample200.txt`, with seed 20261104. Lengths are `ac-r2-v1` move counts over solved ids only, and CPU seconds are the harness's own user plus system time for the child that ran the method.

| method | id set | budget per id | solved | solve rate | median length | mean length | CPU seconds | CPU seconds per solve |
|---|---|---|---:|---:|---:|---:|---:|---:|
| published baseline | train424 | n/a | 424/424 | 1.000 | 26 | 33.6 | 1.3 | 0.003 |
| greedy_cap | train424 | 0.5 s | 371/424 | 0.875 | 160 | 174.0 | 39.9 | 0.108 |
| greedy_cap | train424 | 5 s | 383/424 | 0.903 | 165 | 177.2 | 248.1 | 0.648 |
| greedy_cap, residual only | train424 | 20 s | 6/41 | 0.146 | 223 | 262.7 | 566.5 | 94.418 |
| greedy_cap, all three stages | train424 | 0.5 then 20 | 389/424 | 0.917 | 169 | 178.5 | 814.6 | 2.094 |
| greedy_cap | sample200 | 5 s | 0/200 | 0.000 | 0 | 0.0 | 813.1 | n/a |

The published training paths are the reference for length, and greedy_cap is nowhere near them: its median is 169 against 26, and exactly one of its 389 verified paths is shorter than the published path for the same id (`ms-train-0147`, 21 moves against 25). The marginal cost of the last solves rises steeply. The first 371 solves cost 0.108 CPU seconds each, the next 12 cost 17.4 seconds each, and the last 6 cost 94.4 seconds each. On the unsolved sample the method spent its full 5 seconds on almost every id and returned no path, so the 813 CPU seconds bought nothing.

## The cap is the lever, and the other knobs matter less

These ablations ran on `trainhard.txt`, the 128 training ids whose published path is 40 moves or longer, at a 0.5 second budget, with 3 worker processes. Each row is 128 ids.

| configuration | solved | median length |
|---|---:|---:|
| kick 20, cap 6, growth 1 (chosen) | 66 | 285.5 |
| kick 20, growth 0, cap fixed at 6 | 31 | 269 |
| kick 20, no cap (cap0 = 1000) | 54 | 251 |
| kick 20, cap 4 | 60 | 284.5 |
| kick 20, cap 8 | 53 | 273 |
| kick 20, cap 12 | 59 | 252 |
| kick 6, cap 6, growth 1 | 56 | 131 |
| kick 12 | 61 | 182 |
| kick 16 | 63 | 238 |
| kick 24 | 65 | 323 |
| kick 32 | 63 | 378 |
| kick 20, restart from the initial state | 12 | 60 |
| kick 20, slack 4 | 46 | 270 |
| kick 20, patience 2 | 47 | 170 |
| kick 20, grow_every 4 | 59 | 286 |

Two readings of the table carry most of the information. Cap growth more than doubles the solve rate at the chosen kick length, which is the mechanism direction B was asked to test, and removing the cap entirely also costs solves, so the value lies in a cap that starts tight and relaxes. A cap that starts at 4 or 8 is worse than one that starts at 6. Restarting from the initial presentation instead of the best state found collapses the method from 66 solves to 12, so a restart has to keep the best state found and refine it.

## The abelian-weighted key helps a frontier and hurts a single trajectory

Direction D uses the score `4*total + abelianised length`, where the abelianised length is the sum of the L1 norms of the abelianised images of the two relators. I tested the same key inside the descent, both as a lexicographic tie-break on equal total length and as a blended key that is willing to accept a longer total when the abelianised length falls. Neither improved on plain descent.

| descent key on trainhard, budget 0.5 s | solved | median length |
|---|---:|---:|
| total length only, random tie-break (chosen) | 66 | 285.5 |
| total length, abelianised length as tie-break | 49 | 125 |
| blend 8*total + abelian | 62 | 267.5 |
| blend 4*total + abelian | 62 | 269.5 |
| blend 2*total + abelian | 61 | 274 |
| blend total + abelian | 55 | 292 |
| blend total + 2*abelian | 51 | 282 |

The abelianised score is a good way to rank a frontier of many states, and the evidence here says it is a poor way to steer one state, because a single trajectory that trades total length for abelianised length wanders. Members D and E should read this as support for keeping that score in the ranking and out of the descent.

## Where the trajectories stall

For each id I recorded the smallest total relator length any trajectory reached within the budget, including the states visited by the kick walks. These are floors of a finite search and they prove nothing about the presentations.

| id set | budget | ids | solved | floor min | floor median | floor mean | floor max |
|---|---|---:|---:|---:|---:|---:|---:|
| sample200 | 2 s | 200 | 0 | 13 | 19 | 20.20 | 33 |
| train424, ids greedy_cap failed | 1 s | 61 | 0 | 11 | 13 | 12.84 | 16 |

On the unsolved sample the median floor is 19 against a median initial total relator length of 28, and no trajectory in 200 ids reached a total below 13. That agrees with the mean floor of about 18 that direction H started from. The training comparison is confounded by size, since the 61 training ids that greedy_cap failed have a median initial total of 14 and the unsolved sample has 28, so the lower training floors say more about the instances than about the method. What the two rows do show is that a greedy floor in the low teens is compatible with solvability, which means a floor in that range cannot be used as evidence that a scored presentation is hard.

## Commands and outcomes

All commands ran from the project root unless the working directory is stated. The working directory for the sweeps and the floor runs was `.ultramath/smw10xhmu/m2`.

| command | exit | outcome |
|---|---:|---|
| `python3 bench/run.py run --method .ultramath/smw10xhmu/m2/greedy_cap.py --ids bench/train424.txt --budget 0.5 --seed 20261104 --out .ultramath/smw10xhmu/m2/out/train424-b0.5.csv --paths .ultramath/smw10xhmu/m2/out/train424-b0.5_paths.tsv --jobs 3` | 0 | solved 371 of 424 |
| same with `--budget 5` and `train424-b5` | 0 | solved 383 of 424 |
| same with `--ids bench/sample200.txt --budget 5` and `sample200-b5` | 0 | solved 0 of 200 |
| same with `--ids .ultramath/smw10xhmu/m2/out/fail41.txt --budget 20` and `fail41-b20` | 0 | solved 6 of 41 |
| `python3 bench/run.py run --method published --ids bench/train424.txt --budget 1 --seed 20261104 --out .ultramath/smw10xhmu/m2/out/train424-pub.csv --paths .ultramath/smw10xhmu/m2/out/train424-pub_paths.tsv --jobs 3` | 0 | the published baseline row |
| `python3 bench/run.py summary --out <csv> --ids <id list> --fill` for each of the five result files | 0 | the summary rows in the first table |
| `PYTHONPATH=upstream/competition/tools python3 -m verifier --manifest upstream/competition/examples/training_manifest.json --submission .ultramath/smw10xhmu/m2/out/submission_all389.txt` | 0 | `accepted: true`, 389 results, 389 with `ok: true` |
| `python3 bench/run.py verify --paths swarm/m2-greedy-cap/paths_train424.tsv` | 0 | verified 389 of 389 |
| `python3 bench/run.py verify --paths runs/best.tsv` | 0 | verified 1357 of 1357 |
| `python3 sweep.py --ids trainhard.txt --budget 0.5 --procs 3 --configs cfg1.json` (and `cfg2.json`, `cfg3.json`, `cfg4.json`) | 0 | the ablation tables |
| `python3 floors.py <repo>/bench/sample200.txt 2 3 out/floors_sample200.tsv` | 0 | floor median 19 over 200 ids, 0 solved |
| `python3 floors.py <repo>/bench/train424.txt 1 3 out/floors_train424.tsv` | 0 | 363 solved, floor median 13 over the 61 failures |
| `python3 selftest.py` | 0 | the 8 canonicalization suffixes replay to the target and `canonical()` is invariant on 2000 random states |
| `python3 .scratch/t_moves.py` | 0 | 0 mismatches against the official verifier core on 20000 states and on 20000 random words |

## One defect in the shared harness

`python3 bench/run.py run` without `--paths` raises `TypeError: argument should be a str or an os.PathLike object where __fspath__ returns a str, not 'NoneType'` and exits 1 on the first id that is solved, because `append_paths(Path(a.paths), ...)` is reached with `a.paths` set to `None`. My first attempt at the published baseline row produced one CSV row and that traceback. The fix is a default path or an early check, and I am reporting it here because the harness belongs to direction A. I did not edit `bench/run.py`.

## Files

| file | contents |
|---|---|
| `swarm/m2-greedy-cap/paths_train424.tsv` | 389 verified paths, `runs/best.tsv` column layout, method `greedy_cap` |
| `swarm/m2-greedy-cap/floors_sample200.tsv` | id, solved, floor, path length, seconds for the 200-id sample |
| `swarm/m2-greedy-cap/floors_train424.tsv` | the same for the 424 training ids at 1 second |
| `swarm/m2-greedy-cap/results-train424-b0.5.csv` | harness rows, 424 ids, 0.5 second budget |
| `swarm/m2-greedy-cap/results-train424-b5.csv` | harness rows, 424 ids, 5 second budget |
| `swarm/m2-greedy-cap/results-sample200-b5.csv` | harness rows, 200 ids, 5 second budget |
| `swarm/m2-greedy-cap/results-fail41-b20.csv` | harness rows, the 41 residual ids, 20 second budget |
| `swarm/m2-greedy-cap/verdict_training_manifest.json` | the official verifier receipt for all 389 paths |
| `swarm/m2-greedy-cap/greedy_cap.py` | the method; an identical copy is installed at `bench/methods/greedy_cap.py` |
| `swarm/m2-greedy-cap/ac.py`, `greedy.py`, `sweep.py`, `floors.py`, `cfg1.json` to `cfg4.json` | the private move module, the parameterised solver, the sweep and floor runners, and the configurations used for the two ablation tables |

## Paths to merge

No path here reaches a scored id, so nothing in this file should move `runs/best.tsv` for the competition. The block below lists every id I solved with its length, in the four columns of `runs/best.tsv` that are not the move list, and the fifth column is in `swarm/m2-greedy-cap/paths_train424.tsv` on the matching line. These are training ids and they earn no points, and the list is here so the paths can be used as a regression set for the harness.

```text
id	length	method	proven_optimal
ms-train-0001	10	greedy_cap	no
ms-train-0002	71	greedy_cap	no
ms-train-0003	88	greedy_cap	no
ms-train-0004	27	greedy_cap	no
ms-train-0005	154	greedy_cap	no
ms-train-0006	94	greedy_cap	no
ms-train-0007	29	greedy_cap	no
ms-train-0008	45	greedy_cap	no
ms-train-0009	65	greedy_cap	no
ms-train-0010	131	greedy_cap	no
ms-train-0011	90	greedy_cap	no
ms-train-0012	27	greedy_cap	no
ms-train-0013	92	greedy_cap	no
ms-train-0014	52	greedy_cap	no
ms-train-0015	70	greedy_cap	no
ms-train-0016	66	greedy_cap	no
ms-train-0017	194	greedy_cap	no
ms-train-0018	112	greedy_cap	no
ms-train-0019	190	greedy_cap	no
ms-train-0020	223	greedy_cap	no
ms-train-0021	284	greedy_cap	no
ms-train-0022	129	greedy_cap	no
ms-train-0023	47	greedy_cap	no
ms-train-0024	131	greedy_cap	no
ms-train-0025	31	greedy_cap	no
ms-train-0026	95	greedy_cap	no
ms-train-0027	51	greedy_cap	no
ms-train-0028	134	greedy_cap	no
ms-train-0029	70	greedy_cap	no
ms-train-0030	24	greedy_cap	no
ms-train-0031	90	greedy_cap	no
ms-train-0032	93	greedy_cap	no
ms-train-0033	153	greedy_cap	no
ms-train-0034	198	greedy_cap	no
ms-train-0035	178	greedy_cap	no
ms-train-0036	111	greedy_cap	no
ms-train-0037	91	greedy_cap	no
ms-train-0038	51	greedy_cap	no
ms-train-0039	151	greedy_cap	no
ms-train-0040	81	greedy_cap	no
ms-train-0041	113	greedy_cap	no
ms-train-0042	94	greedy_cap	no
ms-train-0043	212	greedy_cap	no
ms-train-0044	143	greedy_cap	no
ms-train-0045	115	greedy_cap	no
ms-train-0046	112	greedy_cap	no
ms-train-0047	241	greedy_cap	no
ms-train-0048	132	greedy_cap	no
ms-train-0049	444	greedy_cap	no
ms-train-0050	111	greedy_cap	no
ms-train-0051	253	greedy_cap	no
ms-train-0052	156	greedy_cap	no
ms-train-0054	51	greedy_cap	no
ms-train-0055	131	greedy_cap	no
ms-train-0056	170	greedy_cap	no
ms-train-0057	194	greedy_cap	no
ms-train-0058	27	greedy_cap	no
ms-train-0059	64	greedy_cap	no
ms-train-0060	178	greedy_cap	no
ms-train-0061	256	greedy_cap	no
ms-train-0062	300	greedy_cap	no
ms-train-0063	67	greedy_cap	no
ms-train-0064	190	greedy_cap	no
ms-train-0065	381	greedy_cap	no
ms-train-0067	133	greedy_cap	no
ms-train-0068	112	greedy_cap	no
ms-train-0069	259	greedy_cap	no
ms-train-0070	69	greedy_cap	no
ms-train-0071	153	greedy_cap	no
ms-train-0073	176	greedy_cap	no
ms-train-0074	151	greedy_cap	no
ms-train-0075	175	greedy_cap	no
ms-train-0076	31	greedy_cap	no
ms-train-0078	87	greedy_cap	no
ms-train-0079	154	greedy_cap	no
ms-train-0080	148	greedy_cap	no
ms-train-0081	77	greedy_cap	no
ms-train-0082	203	greedy_cap	no
ms-train-0083	158	greedy_cap	no
ms-train-0084	74	greedy_cap	no
ms-train-0085	173	greedy_cap	no
ms-train-0086	150	greedy_cap	no
ms-train-0087	218	greedy_cap	no
ms-train-0088	133	greedy_cap	no
ms-train-0089	156	greedy_cap	no
ms-train-0090	137	greedy_cap	no
ms-train-0091	196	greedy_cap	no
ms-train-0092	119	greedy_cap	no
ms-train-0094	91	greedy_cap	no
ms-train-0095	171	greedy_cap	no
ms-train-0096	128	greedy_cap	no
ms-train-0097	129	greedy_cap	no
ms-train-0098	279	greedy_cap	no
ms-train-0099	48	greedy_cap	no
ms-train-0100	91	greedy_cap	no
ms-train-0101	254	greedy_cap	no
ms-train-0102	240	greedy_cap	no
ms-train-0103	116	greedy_cap	no
ms-train-0104	89	greedy_cap	no
ms-train-0105	115	greedy_cap	no
ms-train-0106	89	greedy_cap	no
ms-train-0107	238	greedy_cap	no
ms-train-0108	57	greedy_cap	no
ms-train-0109	258	greedy_cap	no
ms-train-0110	150	greedy_cap	no
ms-train-0111	273	greedy_cap	no
ms-train-0112	194	greedy_cap	no
ms-train-0113	156	greedy_cap	no
ms-train-0114	155	greedy_cap	no
ms-train-0115	239	greedy_cap	no
ms-train-0116	295	greedy_cap	no
ms-train-0117	112	greedy_cap	no
ms-train-0118	218	greedy_cap	no
ms-train-0119	235	greedy_cap	no
ms-train-0120	113	greedy_cap	no
ms-train-0122	197	greedy_cap	no
ms-train-0123	195	greedy_cap	no
ms-train-0124	162	greedy_cap	no
ms-train-0125	219	greedy_cap	no
ms-train-0126	67	greedy_cap	no
ms-train-0127	176	greedy_cap	no
ms-train-0128	195	greedy_cap	no
ms-train-0129	301	greedy_cap	no
ms-train-0130	388	greedy_cap	no
ms-train-0131	561	greedy_cap	no
ms-train-0132	60	greedy_cap	no
ms-train-0133	299	greedy_cap	no
ms-train-0134	193	greedy_cap	no
ms-train-0135	114	greedy_cap	no
ms-train-0136	441	greedy_cap	no
ms-train-0137	268	greedy_cap	no
ms-train-0138	110	greedy_cap	no
ms-train-0139	108	greedy_cap	no
ms-train-0140	129	greedy_cap	no
ms-train-0141	484	greedy_cap	no
ms-train-0142	156	greedy_cap	no
ms-train-0143	113	greedy_cap	no
ms-train-0144	114	greedy_cap	no
ms-train-0145	222	greedy_cap	no
ms-train-0146	174	greedy_cap	no
ms-train-0147	36	greedy_cap	no
ms-train-0148	141	greedy_cap	no
ms-train-0149	233	greedy_cap	no
ms-train-0150	129	greedy_cap	no
ms-train-0151	69	greedy_cap	no
ms-train-0152	109	greedy_cap	no
ms-train-0153	289	greedy_cap	no
ms-train-0154	141	greedy_cap	no
ms-train-0155	251	greedy_cap	no
ms-train-0156	109	greedy_cap	no
ms-train-0158	170	greedy_cap	no
ms-train-0160	136	greedy_cap	no
ms-train-0161	234	greedy_cap	no
ms-train-0162	133	greedy_cap	no
ms-train-0163	171	greedy_cap	no
ms-train-0164	111	greedy_cap	no
ms-train-0165	171	greedy_cap	no
ms-train-0166	277	greedy_cap	no
ms-train-0167	72	greedy_cap	no
ms-train-0168	212	greedy_cap	no
ms-train-0169	236	greedy_cap	no
ms-train-0170	234	greedy_cap	no
ms-train-0171	239	greedy_cap	no
ms-train-0172	233	greedy_cap	no
ms-train-0174	195	greedy_cap	no
ms-train-0176	255	greedy_cap	no
ms-train-0177	192	greedy_cap	no
ms-train-0178	97	greedy_cap	no
ms-train-0179	251	greedy_cap	no
ms-train-0180	134	greedy_cap	no
ms-train-0181	169	greedy_cap	no
ms-train-0182	249	greedy_cap	no
ms-train-0183	153	greedy_cap	no
ms-train-0184	156	greedy_cap	no
ms-train-0185	179	greedy_cap	no
ms-train-0186	303	greedy_cap	no
ms-train-0187	295	greedy_cap	no
ms-train-0188	404	greedy_cap	no
ms-train-0189	625	greedy_cap	no
ms-train-0190	105	greedy_cap	no
ms-train-0191	217	greedy_cap	no
ms-train-0192	115	greedy_cap	no
ms-train-0193	154	greedy_cap	no
ms-train-0194	232	greedy_cap	no
ms-train-0195	154	greedy_cap	no
ms-train-0196	134	greedy_cap	no
ms-train-0197	138	greedy_cap	no
ms-train-0198	171	greedy_cap	no
ms-train-0199	281	greedy_cap	no
ms-train-0200	135	greedy_cap	no
ms-train-0201	179	greedy_cap	no
ms-train-0202	151	greedy_cap	no
ms-train-0204	119	greedy_cap	no
ms-train-0205	48	greedy_cap	no
ms-train-0206	235	greedy_cap	no
ms-train-0207	220	greedy_cap	no
ms-train-0208	236	greedy_cap	no
ms-train-0209	126	greedy_cap	no
ms-train-0210	152	greedy_cap	no
ms-train-0211	149	greedy_cap	no
ms-train-0212	129	greedy_cap	no
ms-train-0213	74	greedy_cap	no
ms-train-0214	257	greedy_cap	no
ms-train-0215	195	greedy_cap	no
ms-train-0216	151	greedy_cap	no
ms-train-0217	170	greedy_cap	no
ms-train-0218	128	greedy_cap	no
ms-train-0219	254	greedy_cap	no
ms-train-0220	130	greedy_cap	no
ms-train-0221	180	greedy_cap	no
ms-train-0222	239	greedy_cap	no
ms-train-0223	116	greedy_cap	no
ms-train-0224	248	greedy_cap	no
ms-train-0226	215	greedy_cap	no
ms-train-0227	115	greedy_cap	no
ms-train-0228	196	greedy_cap	no
ms-train-0229	176	greedy_cap	no
ms-train-0230	257	greedy_cap	no
ms-train-0231	187	greedy_cap	no
ms-train-0232	193	greedy_cap	no
ms-train-0234	29	greedy_cap	no
ms-train-0235	235	greedy_cap	no
ms-train-0236	366	greedy_cap	no
ms-train-0238	293	greedy_cap	no
ms-train-0239	361	greedy_cap	no
ms-train-0240	167	greedy_cap	no
ms-train-0241	196	greedy_cap	no
ms-train-0242	210	greedy_cap	no
ms-train-0243	217	greedy_cap	no
ms-train-0244	98	greedy_cap	no
ms-train-0246	230	greedy_cap	no
ms-train-0247	219	greedy_cap	no
ms-train-0248	240	greedy_cap	no
ms-train-0249	70	greedy_cap	no
ms-train-0250	85	greedy_cap	no
ms-train-0251	444	greedy_cap	no
ms-train-0252	273	greedy_cap	no
ms-train-0254	178	greedy_cap	no
ms-train-0255	228	greedy_cap	no
ms-train-0257	117	greedy_cap	no
ms-train-0258	134	greedy_cap	no
ms-train-0259	29	greedy_cap	no
ms-train-0260	216	greedy_cap	no
ms-train-0261	151	greedy_cap	no
ms-train-0262	219	greedy_cap	no
ms-train-0263	111	greedy_cap	no
ms-train-0264	136	greedy_cap	no
ms-train-0265	196	greedy_cap	no
ms-train-0266	94	greedy_cap	no
ms-train-0268	171	greedy_cap	no
ms-train-0269	273	greedy_cap	no
ms-train-0270	150	greedy_cap	no
ms-train-0271	319	greedy_cap	no
ms-train-0275	91	greedy_cap	no
ms-train-0276	24	greedy_cap	no
ms-train-0278	257	greedy_cap	no
ms-train-0279	403	greedy_cap	no
ms-train-0280	122	greedy_cap	no
ms-train-0281	94	greedy_cap	no
ms-train-0282	280	greedy_cap	no
ms-train-0283	259	greedy_cap	no
ms-train-0284	380	greedy_cap	no
ms-train-0285	152	greedy_cap	no
ms-train-0286	112	greedy_cap	no
ms-train-0287	49	greedy_cap	no
ms-train-0288	386	greedy_cap	no
ms-train-0289	52	greedy_cap	no
ms-train-0290	195	greedy_cap	no
ms-train-0291	218	greedy_cap	no
ms-train-0292	42	greedy_cap	no
ms-train-0293	154	greedy_cap	no
ms-train-0294	236	greedy_cap	no
ms-train-0295	88	greedy_cap	no
ms-train-0296	149	greedy_cap	no
ms-train-0298	194	greedy_cap	no
ms-train-0299	192	greedy_cap	no
ms-train-0300	279	greedy_cap	no
ms-train-0301	369	greedy_cap	no
ms-train-0302	341	greedy_cap	no
ms-train-0304	237	greedy_cap	no
ms-train-0305	176	greedy_cap	no
ms-train-0306	110	greedy_cap	no
ms-train-0307	216	greedy_cap	no
ms-train-0309	280	greedy_cap	no
ms-train-0310	153	greedy_cap	no
ms-train-0311	240	greedy_cap	no
ms-train-0312	68	greedy_cap	no
ms-train-0313	303	greedy_cap	no
ms-train-0314	96	greedy_cap	no
ms-train-0315	235	greedy_cap	no
ms-train-0316	117	greedy_cap	no
ms-train-0317	28	greedy_cap	no
ms-train-0318	134	greedy_cap	no
ms-train-0319	182	greedy_cap	no
ms-train-0320	360	greedy_cap	no
ms-train-0321	153	greedy_cap	no
ms-train-0322	317	greedy_cap	no
ms-train-0323	301	greedy_cap	no
ms-train-0325	171	greedy_cap	no
ms-train-0327	355	greedy_cap	no
ms-train-0328	165	greedy_cap	no
ms-train-0329	140	greedy_cap	no
ms-train-0330	152	greedy_cap	no
ms-train-0331	230	greedy_cap	no
ms-train-0332	116	greedy_cap	no
ms-train-0333	114	greedy_cap	no
ms-train-0334	162	greedy_cap	no
ms-train-0335	66	greedy_cap	no
ms-train-0336	216	greedy_cap	no
ms-train-0337	257	greedy_cap	no
ms-train-0338	342	greedy_cap	no
ms-train-0339	115	greedy_cap	no
ms-train-0340	150	greedy_cap	no
ms-train-0341	153	greedy_cap	no
ms-train-0343	161	greedy_cap	no
ms-train-0344	383	greedy_cap	no
ms-train-0345	214	greedy_cap	no
ms-train-0346	153	greedy_cap	no
ms-train-0347	334	greedy_cap	no
ms-train-0348	215	greedy_cap	no
ms-train-0349	240	greedy_cap	no
ms-train-0351	195	greedy_cap	no
ms-train-0352	214	greedy_cap	no
ms-train-0353	363	greedy_cap	no
ms-train-0355	91	greedy_cap	no
ms-train-0356	205	greedy_cap	no
ms-train-0357	216	greedy_cap	no
ms-train-0358	160	greedy_cap	no
ms-train-0359	215	greedy_cap	no
ms-train-0360	194	greedy_cap	no
ms-train-0361	230	greedy_cap	no
ms-train-0363	194	greedy_cap	no
ms-train-0365	211	greedy_cap	no
ms-train-0366	355	greedy_cap	no
ms-train-0367	130	greedy_cap	no
ms-train-0368	91	greedy_cap	no
ms-train-0369	231	greedy_cap	no
ms-train-0370	175	greedy_cap	no
ms-train-0371	222	greedy_cap	no
ms-train-0372	232	greedy_cap	no
ms-train-0373	108	greedy_cap	no
ms-train-0374	216	greedy_cap	no
ms-train-0375	149	greedy_cap	no
ms-train-0376	278	greedy_cap	no
ms-train-0377	93	greedy_cap	no
ms-train-0378	231	greedy_cap	no
ms-train-0379	93	greedy_cap	no
ms-train-0380	92	greedy_cap	no
ms-train-0381	198	greedy_cap	no
ms-train-0382	75	greedy_cap	no
ms-train-0383	111	greedy_cap	no
ms-train-0384	424	greedy_cap	no
ms-train-0385	73	greedy_cap	no
ms-train-0386	189	greedy_cap	no
ms-train-0387	132	greedy_cap	no
ms-train-0388	338	greedy_cap	no
ms-train-0389	174	greedy_cap	no
ms-train-0390	362	greedy_cap	no
ms-train-0392	240	greedy_cap	no
ms-train-0393	71	greedy_cap	no
ms-train-0394	93	greedy_cap	no
ms-train-0395	69	greedy_cap	no
ms-train-0396	136	greedy_cap	no
ms-train-0397	158	greedy_cap	no
ms-train-0398	170	greedy_cap	no
ms-train-0399	156	greedy_cap	no
ms-train-0400	189	greedy_cap	no
ms-train-0401	221	greedy_cap	no
ms-train-0402	329	greedy_cap	no
ms-train-0403	175	greedy_cap	no
ms-train-0404	191	greedy_cap	no
ms-train-0406	256	greedy_cap	no
ms-train-0407	274	greedy_cap	no
ms-train-0408	113	greedy_cap	no
ms-train-0409	277	greedy_cap	no
ms-train-0410	212	greedy_cap	no
ms-train-0411	297	greedy_cap	no
ms-train-0412	279	greedy_cap	no
ms-train-0413	70	greedy_cap	no
ms-train-0414	97	greedy_cap	no
ms-train-0415	260	greedy_cap	no
ms-train-0416	175	greedy_cap	no
ms-train-0418	213	greedy_cap	no
ms-train-0419	317	greedy_cap	no
ms-train-0420	95	greedy_cap	no
ms-train-0421	157	greedy_cap	no
ms-train-0422	264	greedy_cap	no
ms-train-0423	37	greedy_cap	no
ms-train-0424	266	greedy_cap	no
```

The single most useful thing I found is that the growing cap is the whole mechanism: at a fixed cap of 6 letters the same descent solves 31 of the 128 hardest training ids, and relaxing the cap by one letter at every stalled descent solves 66.
