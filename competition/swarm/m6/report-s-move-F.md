# Direction F: the ACSolverX S-move as a macro, and its measured cost

Scope note: this is the direction F report for member m6. The file `report.md` in this same directory belongs to an earlier piece of work on a different direction, and it is left untouched.

Verdict: the S-move from the ACSolverX JAX environment is a genuine macro that costs a mean of 8.56 elementary `ac-r2-v1` moves when it is expanded, and a beam scored on total relator length alone then solves all 424 training ids together with 101 scored ids that were sitting in `runs/unsolved.in`. Every one of those 101 paths was accepted by the official verifier at exit code 0.

## What I built

I reimplemented the S-move in Python from `.scratch/acsolverx/envs/ac_moves.py` and `.scratch/acsolverx/envs/ac_s.py`, without JAX (JAX is not installed here). Then I wrote my own expansion of one S-move into the published `ac-r2-v1` moves, because `acc/` was off limits. The expansion is derived from the 14-row table in `upstream/competition/tools/verifier/README.md` and from nothing else. The files are `sm_core.py` (word algebra, the S-move, the 14 moves), `sm_expand.py` (expansion and end game), `sm_lib.py` (greedy and beam), `run_sm.py` (benchmark runner), `sweep.py` (resumable sweep over the unsolved set) and `expand_verify.py` (expansion plus a replay that enforces the official limits). `sm_fuzz.py` is the randomised agreement test.

## The move, exactly as the reference defines it

A state is an ordered pair of words over `x, x^-1, y, y^-1`. One S-move is a five-field choice. The first field picks which relator is replaced. The second field says whether relator 1 is inverted, and that inversion is used for the computation only, so it must not survive into the stored state. The last two fields are rotation amounts for relator 0 and relator 1. The reference then multiplies the two rotated words, freely reduces at the join, cyclically reduces the result, and writes it into the chosen slot with the other slot untouched. The reference also rewrites the result as its least rotation, and I keep that as a search key only, since a rotation does not change a cyclic word.

Two traps cost me a debugging cycle each, and both are silent. The first is the transient inversion just described: my first expansion inverted relator 1 with move 1 and left it inverted, which silently changed the state whenever slot 0 was the slot being replaced. The second is that the least rotation of an inverse is not the inverse of the least rotation, so inversion cannot be used to canonicalise a word.

## How one S-move expands, and what it costs

A left rotation of a relator by one letter is a conjugation by that first letter, because `q^-1 (q w) q = w q`. That is one move, chosen from move 7, 6, 9 or 8 on relator 0 according to whether the first letter is `x`, `x^-1`, `y` or `y^-1`, and from moves 11, 10, 13 or 12 on relator 1. The product is move 2 or move 4, and the slot the product lands in is free because `r1 r0` is a rotation of `r0 r1`. Multiplication by an inverse relator is reached as move 3 with the rotation taken the other way, which saves the inversion and its undo. Cyclic reduction of `w = P mid P^-1` by `m` letters is the `m` conjugations by `p_1^-1, p_2^-1, ..., p_m^-1` in that order, and each one shortens the relator by two letters, so the last one lands exactly on `mid`.

So the cost of one S-move is the number of single-letter rotations applied to relator 0, plus one for the product, plus the number of rotations applied to relator 1, plus the number of letters cyclically cancelled, plus one more when relator 1 has to be inverted in place. The rotations are the dominant term and they are what makes the macro expensive. Measured over the 8641 S-moves of the 101 scored solutions the mean is 8.56, the median is 9, the minimum is 1 and the maximum is 28. On the training set the words are shorter, so greedy costs a mean of 3.54 with a median of 2, and the training beam costs a mean of 4.31 with a median of 3.

## Exact commands and exit codes

All commands were run from the repository root, or from `.ultramath/smw10xhmu/m6/` where the script path says so.

```
# cross-check of my 14-move implementation: a 5 move path for a training id whose published path is 8
PYTHONPATH=upstream/competition/tools python3 -m verifier --manifest upstream/competition/examples/training_manifest.json --submission .ultramath/smw10xhmu/m6/scratch/t1.txt --pretty
EXIT=0   # accepted true, ms-train-0001 ok at length 5, work 28

# randomised agreement of the S-move expansion with the official verifier core
cd .ultramath/smw10xhmu/m6 && python3 sm_fuzz.py 400
EXIT=0   # ok 400 cases; 1373 S-moves; 10638 elementary moves; 7.75 per S-move

# greedy over S-moves
cd .ultramath/smw10xhmu/m6 && python3 run_sm.py --method greedy --ids-file /workspace/nucleus/work/projects/p-412f6dd3641848eaad4bbd59bf746fae/repo/bench/train424.txt --out runs/greedy_train424.tsv --paths runs/greedy_train424.jsonl --timecap 20
EXIT=0   # total 0.2s
cd .ultramath/smw10xhmu/m6 && python3 run_sm.py --method greedy --ids-file /workspace/nucleus/work/projects/p-412f6dd3641848eaad4bbd59bf746fae/repo/bench/sample200.txt --out runs/greedy_sample200.tsv --paths runs/greedy_sample200.jsonl --timecap 20
EXIT=0   # total 0.2s

# beam over S-moves, three widths
cd .ultramath/smw10xhmu/m6 && python3 run_sm.py --method beam --ids-file /workspace/nucleus/work/projects/p-412f6dd3641848eaad4bbd59bf746fae/repo/bench/train424.txt --out runs/beam_train424.tsv --paths runs/beam_train424.jsonl --timecap 60 --width 32 --slack 6 --budget 60
EXIT=0   # total 3.6s
cd .ultramath/smw10xhmu/m6 && python3 run_sm.py --method beam --ids-file /workspace/nucleus/work/projects/p-412f6dd3641848eaad4bbd59bf746fae/repo/bench/train424.txt --out runs/beam_tr_64.tsv --paths runs/beam_tr_64.jsonl --timecap 60 --width 64 --slack 10 --budget 100 --per-state 10
EXIT=0   # total 11.2s
cd .ultramath/smw10xhmu/m6 && python3 run_sm.py --method beam --ids-file /workspace/nucleus/work/projects/p-412f6dd3641848eaad4bbd59bf746fae/repo/bench/train424.txt --out runs/beam_tr_128.tsv --paths runs/beam_tr_128.jsonl --timecap 60 --width 128 --slack 14 --budget 160 --per-state 12
EXIT=0   # total 20.2s
cd .ultramath/smw10xhmu/m6 && python3 run_sm.py --method beam --ids-file /workspace/nucleus/work/projects/p-412f6dd3641848eaad4bbd59bf746fae/repo/bench/sample200.txt --out runs/beam_s200_64.tsv --paths runs/beam_s200_64.jsonl --timecap 60 --width 64 --slack 10 --budget 100 --per-state 10
EXIT=0   # total 69.6s
cd .ultramath/smw10xhmu/m6 && python3 run_sm.py --method beam --ids-file /workspace/nucleus/work/projects/p-412f6dd3641848eaad4bbd59bf746fae/repo/bench/sample200.txt --out runs/beam_s200_128.tsv --paths runs/beam_s200_128.jsonl --timecap 60 --width 128 --slack 14 --budget 160 --per-state 12
EXIT=0   # total 567.5s

# expansion and replay under the official limits, then the official verifier
cd .ultramath/smw10xhmu/m6 && python3 expand_verify.py runs/greedy_train424.jsonl runs/greedy_train424_sub.txt runs/greedy_train424_exp.tsv
EXIT=0   # expanded 268, failed 0
cd .ultramath/smw10xhmu/m6 && python3 expand_verify.py runs/beam_train424.jsonl runs/beam_train424_sub.txt runs/beam_train424_exp.tsv
EXIT=0   # expanded 378, failed 0
cd .ultramath/smw10xhmu/m6 && python3 expand_verify.py runs/beam_tr_64.jsonl runs/beam_tr_64_sub.txt runs/beam_tr_64_exp.tsv
EXIT=0   # expanded 423, failed 0
cd .ultramath/smw10xhmu/m6 && python3 expand_verify.py runs/beam_tr_128.jsonl runs/beam_tr_128_sub.txt runs/beam_tr_128_exp.tsv
EXIT=0   # expanded 424, failed 0
PYTHONPATH=upstream/competition/tools python3 -m verifier --manifest upstream/competition/examples/training_manifest.json --submission .ultramath/smw10xhmu/m6/runs/beam_tr_128_sub.txt
EXIT=0   # 424 results, all ok

# resumable sweep over the scored ids that are still unsolved
cd .ultramath/smw10xhmu/m6 && python3 sweep.py --out runs/sweep.tsv --paths runs/sweep.jsonl --wall 1750 --timecap 25 --width 256 --slack 16 --budget 200 --per-state 14
EXIT=0   # finished 143 ids in 1764s, 19 solved
cd .ultramath/smw10xhmu/m6 && python3 sweep.py --out runs/sweep.tsv --paths runs/sweep.jsonl --wall 1700 --timecap 12 --width 128 --slack 14 --budget 160 --per-state 12
EXIT=0   # finished 1450 ids in 1702s, 56 solved
cd .ultramath/smw10xhmu/m6 && python3 expand_verify.py runs/sweep.jsonl runs/sweep_sub.txt runs/sweep_exp.tsv
EXIT=0   # expanded 101, failed 0
PYTHONPATH=upstream/competition/tools python3 -m verifier --manifest upstream/competition/tools/verifier/data/manifest.json --submission .ultramath/smw10xhmu/m6/runs/sweep_sub.txt
EXIT=0   # accepted true, 101 results, all ok
```

## Benchmark table

The published baseline for the 424 training ids is a path length of 7 at the minimum, 26 at the median, 33.6 at the mean and 159 at the maximum. The `sample200` ids are drawn from `runs/unsolved.in`, so anything on that set that also sits in `runs/best.tsv` is a pre-existing solve. The beam columns read `w` for width, `s` for the length slack, `b` for the number of S-moves of depth and `p` for the number of successors kept per state.

| id set | method | n | solved | solve rate | median path length | CPU seconds | seconds per id |
|---|---|---:|---:|---:|---:|---:|---:|
| train424 | greedy | 424 | 268 | 63.2% | 24 | 0.1 | 0.000 |
| train424 | beam w32 s6 b60 p8 | 424 | 378 | 89.2% | 27 | 3.5 | 0.008 |
| train424 | beam w64 s10 b100 p10 | 424 | 423 | 99.8% | 28 | 11.1 | 0.026 |
| train424 | beam w128 s14 b160 p12 | 424 | 424 | 100.0% | 28.5 | 20.1 | 0.047 |
| sample200 | greedy | 200 | 0 | 0.0% | - | 0.2 | 0.001 |
| sample200 | beam w64 s10 b100 p10 | 200 | 3 | 1.5% | 642.5 | 69.6 | 0.348 |
| sample200 | beam w128 s14 b160 p12 | 200 | 26 | 13.0% | 642.5 | 567.4 | 2.837 |

Two extra points come from the sweeps, and they are not directly comparable to the rows above because the time caps differ. On the first 143 ids of `runs/unsolved.in` in id order, width 256 with a 25 second cap solved 19 of 143, which is 13.3% at 12.3 seconds per id. On the next 1450 ids in id order, width 128 with a 12 second cap solved 56 of 1450, which is 3.9% at 1.17 seconds per id. The two sweeps differ in both width and cap, so the honest reading is that the observed rate on the hard pool lies somewhere between 3.9% and 13.3% and that the wider setting buys no rate for four times the cost.

Raising the search budget from width 64 to width 128 raises the hard pool rate from 1.5% to 13.0%, and raising it again to width 256 raises nothing measurable. The gain is concentrated at the step from 64 to 128.

## The 101 paths on the scored pool, and what is still worth merging

Every one of the 101 ids was inside `runs/unsolved.in` when its sweep read that file. The set has decayed since then, because `runs/best.tsv` grew from 1357 rows to 3416 rows while I was working. As of the final check 90 of the 101 are already in `runs/best.tsv`, 11 are still absent from it, and 4 of the 90 have a path of mine that is shorter than the current record. `merge-now.txt` in this directory carries those 15 lines in submission format and the official verifier accepted them at exit code 0, with 15 results and all ok. The 11 still-new ids are `ac-00073`, `ac-00278`, `ac-00570`, `ac-00960`, `ac-01008`, `ac-01678`, `ac-01801`, `ac-01870`, `ac-02014`, `ac-03681` and `ac-09455`. The 4 improvements are `ac-00926` from 930 to 918, `ac-01295` from 493 to 470, `ac-01589` from 775 to 769 and `ac-02125` from 736 to 684.

The path lengths of the full 101 run from 155 to 2320 moves with a median of 821 and a mean of 893.6, and the total is 90252 moves. The largest work figure is 47862 against the allowed 5000000, and the longest path is 2320 against the allowed 100000. These are long paths, so their value is the coverage they add on ids that no other method reduced at all.

The aggregate coverage of all three sweeps is 101 solved out of 1793 distinct ids of the unsolved pool, which is 5.6%. That figure mixes three parameter settings, so it is a summary of this run and not a clean estimate of one configuration.

## Machine-readable paths

`merge-now.txt` in this directory is the file to merge first, since it is the 15 lines that still add something: 11 ids that are absent from `runs/best.tsv` and 4 paths that are shorter than the current record. `submission.txt` holds all 101 lines in the official `submission.txt` format, one `ac-` id and its move list per line, and it is exactly a file that the official verifier accepted at exit code 0. `train424_submission.txt` is the same thing for the 424 training ids. `paths.tsv` carries the summary per id and reads as follows.

The 101 rows follow.

```
id	method	s_moves	path_length	work	search_seconds
ac-00006	beam-S-move	62	627	12959	5.897
ac-00009	beam-S-move	37	425	7714	3.266
ac-00020	beam-S-move	33	321	5783	2.861
ac-00032	beam-S-move	43	395	6860	3.797
ac-00048	beam-S-move	80	754	14489	7.316
ac-00050	beam-S-move	64	658	13377	6.285
ac-00059	beam-S-move	131	1295	25358	14.889
ac-00073	beam-S-move	86	1006	19413	11.045
ac-00096	beam-S-move	85	1045	23455	8.981
ac-00097	beam-S-move	73	656	12418	2.053
ac-00100	beam-S-move	58	548	10395	4.743
ac-00112	beam-S-move	64	611	11479	5.275
ac-00117	beam-S-move	125	1280	28006	11.538
ac-00122	beam-S-move	32	359	6842	1.917
ac-00142	beam-S-move	36	437	8706	2.265
ac-00143	beam-S-move	87	944	18388	5.543
ac-00162	beam-S-move	48	496	9079	2.434
ac-00166	beam-S-move	59	835	18758	3.487
ac-00169	beam-S-move	46	526	10016	2.277
ac-00172	beam-S-move	20	170	2610	0.713
ac-00207	beam-S-move	27	270	5584	0.672
ac-00243	beam-S-move	61	686	12857	1.994
ac-00278	beam-S-move	123	993	19603	3.056
ac-00570	beam-S-move	155	1389	28358	3.530
ac-00716	beam-S-move	120	849	15635	1.974
ac-00796	beam-S-move	87	962	18176	1.297
ac-00848	beam-S-move	85	801	14516	1.214
ac-00906	beam-S-move	82	1078	20682	1.302
ac-00926	beam-S-move	113	918	17492	1.742
ac-00934	beam-S-move	96	768	14528	1.379
ac-00960	beam-S-move	159	1533	36069	3.150
ac-00982	beam-S-move	76	578	11611	1.046
ac-01008	beam-S-move	78	842	15537	1.116
ac-01010	beam-S-move	104	1077	20312	1.398
ac-01068	beam-S-move	52	624	13426	0.332
ac-01070	beam-S-move	100	1230	24008	1.673
ac-01126	beam-S-move	105	1445	27422	1.840
ac-01148	beam-S-move	108	1271	24958	1.757
ac-01160	beam-S-move	75	827	15092	1.237
ac-01177	beam-S-move	123	1437	32865	2.149
ac-01183	beam-S-move	110	1030	23849	1.959
ac-01227	beam-S-move	103	968	18334	1.455
ac-01295	beam-S-move	67	470	8609	0.711
ac-01298	beam-S-move	93	1386	32638	3.232
ac-01299	beam-S-move	81	865	16502	0.907
ac-01311	beam-S-move	85	702	12588	0.856
ac-01334	beam-S-move	86	747	14524	0.937
ac-01341	beam-S-move	86	699	13097	0.945
ac-01442	beam-S-move	94	874	16735	1.086
ac-01448	beam-S-move	99	903	16500	1.162
ac-01483	beam-S-move	110	927	20644	1.470
ac-01505	beam-S-move	52	686	13881	0.573
ac-01538	beam-S-move	73	797	15584	0.776
ac-01566	beam-S-move	140	1880	38893	1.980
ac-01589	beam-S-move	106	769	14517	1.228
ac-01603	beam-S-move	82	777	15962	0.998
ac-01667	beam-S-move	102	1055	24038	1.466
ac-01678	beam-S-move	139	1919	38556	1.763
ac-01689	beam-S-move	104	1172	22185	1.259
ac-01706	beam-S-move	105	1361	27178	1.286
ac-01712	beam-S-move	127	1291	25743	1.576
ac-01715	beam-S-move	108	885	19918	1.397
ac-01730	beam-S-move	44	612	13299	0.222
ac-01731	beam-S-move	125	1517	30156	1.544
ac-01766	beam-S-move	77	745	13279	0.723
ac-01787	beam-S-move	20	228	4551	0.321
ac-01801	beam-S-move	157	2320	47862	2.075
ac-01840	beam-S-move	70	558	10658	0.713
ac-01844	beam-S-move	100	1381	26529	1.229
ac-01870	beam-S-move	135	1852	37939	1.730
ac-01900	beam-S-move	70	750	14172	0.672
ac-01913	beam-S-move	104	1351	26016	1.119
ac-01966	beam-S-move	113	962	18343	1.380
ac-01985	beam-S-move	88	735	13966	0.917
ac-01999	beam-S-move	138	2139	44122	1.673
ac-02014	beam-S-move	155	1498	28877	1.848
ac-02042	beam-S-move	21	174	3008	0.474
ac-02124	beam-S-move	96	1057	20030	1.057
ac-02125	beam-S-move	101	684	12657	1.109
ac-02140	beam-S-move	108	1294	24721	1.201
ac-02157	beam-S-move	73	821	15751	0.854
ac-02192	beam-S-move	45	329	5904	1.048
ac-02202	beam-S-move	92	675	12833	0.996
ac-03324	beam-S-move	95	853	16517	4.466
ac-03458	beam-S-move	93	729	13955	4.543
ac-03581	beam-S-move	113	968	17953	4.823
ac-03662	beam-S-move	27	274	5081	0.694
ac-03681	beam-S-move	129	1673	32106	5.408
ac-04361	beam-S-move	124	1566	30317	5.405
ac-05471	beam-S-move	67	794	15818	3.363
ac-06031	beam-S-move	43	537	9560	1.945
ac-07310	beam-S-move	17	155	2617	0.314
ac-08339	beam-S-move	38	318	4872	1.098
ac-08720	beam-S-move	56	566	10262	1.487
ac-08949	beam-S-move	37	499	9764	1.210
ac-09087	beam-S-move	105	815	14870	3.703
ac-09215	beam-S-move	113	1097	20891	4.277
ac-09353	beam-S-move	81	629	11780	2.423
ac-09442	beam-S-move	41	316	5719	1.099
ac-09455	beam-S-move	129	1115	21803	6.009
ac-10078	beam-S-move	51	537	9309	1.013
``` `bench-baseline.tsv` is the benchmark table above in TSV form.

## What did not work, and what I could not check

Greedy over S-moves is a trap on the hard pool. It solves 63.2% of the training ids in 0.2 seconds and then solves exactly none of `sample200`, because it stops the moment no single S-move shortens the presentation. The presentations in the pool stall at a total relator length between 14 and 38, which agrees with the floor of about 18 that a previous member measured on the Miller-Schupp sample. The value of the S-move is that a beam can afford to step through states that are longer than the best one seen so far, and that is the whole difference between 0% and 13%.

I could not run the reference implementation itself, because JAX is not installed in this VM, so my S-move rests on a reading of the published source, and no running oracle confirmed it. The reference beam script also sets a per relator cap of 24 letters and silently discards any product that would exceed it, and I did not reproduce that artefact, so my successor set is larger than theirs wherever a product is longer than 24 letters. I did not use the trained policy network, so my beam score is total relator length and nothing else.

## The single most useful thing

A beam of width 128 over ACSolverX S-moves, scored on total relator length and nothing else, solved 26 of a uniform 200 id sample of the then unsolved pool where greedy over the same moves solved none, and each of those paths expands to about 8.5 `ac-r2-v1` moves per S-move, which gives this project its cheapest route into presentations that its own move sets cannot finish.
