# Member m1, direction A: new ids by a deep beam over the fourteen AC moves

**Verdict.** The deep beam does take ids the table does not hold: 14 verified paths on 14 ids that were absent from `runs/best.tsv` when the run started, every one accepted by the official verifier. It costs about 95 CPU seconds per id taken at depth 6400 and about 263 CPU seconds per id taken for the extension from 6400 to 12800, so depth 12800 is worse value than depth 6400, and the per-id rate rises with depth only because every level keeps producing fresh states at a constant rate of about 1820.

## 1. What was built

`beam.c` is my own search, written for this direction. It implements the fourteen numbered moves of `ac-r2-v1` directly from the table in `upstream/competition/tools/verifier/README.md`, applies free reduction as the single left fold the verifier specifies, and keeps a state as the ordered pair of reduced relators. The beam has width 200 and orders states by `4*(|r0|+|r1|) + |ab(r0)|_1 + |ab(r1)|_1`. Each level expands every beam state by all fourteen moves and drops a state that any earlier level already produced; the visited set is exact on the state through a 64 bit hash in an open addressing table with generation stamps, so a drop is a genuine repeat up to a hash collision. Ties at the selection threshold are broken by the low byte of the state hash. Whenever a generated state is a signed permutation of `(x, y)` the published shortest suffix from the `canonicalization_table` is appended, so the path ends on the exact ordered target `[[1], [2]]`. Every path is replayed by the same move function before it is written, and the line is flushed per id, so a killed run resumes with `--skip-existing`.

Three checks were made before any measurement was believed.

1. An independent Python model of the fourteen moves reproduced the published suffix table by breadth first search: all eight signed permutations are reached at distances 0, 1, 1, 2, 4, 4, 4 and 5, matching the README row for row (`work/moves.py`).
2. The first probe on 20 training ids solved 20 of 20, and the official verifier accepted all 20 against `training_manifest.json` (`ok: true` for each).
3. Every path in this report was replayed by the official verifier against `tools/verifier/data/manifest.json`: 14 rows, `accepted: true`, 14 `ok`, 0 failures, exit code 0.

## 2. How the measurement was designed

The pool is `runs/new_nonms.in`, 6,082 scored ids with no path in `runs/best.tsv`. I drew a uniform sample without replacement with seed 20261105 by Fisher and Yates over the pool order, and used the first 600 ids for a shallow screen, the first 120 of the same order for the deep stage, and the failures of the deep stage for the 12800 stage. The three stages are therefore nested on the same ids, and the depth comparison is paired rather than between two different samples. The sample's initial total relator length has median 29, first quartile 24, third quartile 32 and mean 27.94, against a pool median of 29 and a pool mean of 27.72, so it is representative on the one covariate the manifest carries.

CPU time is each id's own process CPU time (`CLOCK_PROCESS_CPUTIME_ID`), so it does not include contention. Eight members shared four cores throughout, the load average moved between 11 and 21, and wall clock ran at 2 to 6 times CPU. Total CPU was 2,069 seconds of search against roughly 2 hours 10 minutes of wall clock.

## 3. Results

| stage | depth | ids | taken | rate | median length | CPU s per id | CPU s per id taken | new states per level |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| screen | 1600 | 600 | 6 | 1.00% | 1003.5 | 0.906 | 90.6 | 1831 |
| deep | 6400 | 120 | 5 | 4.17% | 4908 | 3.948 | 94.8 | 1813 |
| deep | 12800 | 115 (the 6400 failures) | 4 | 3.48% | 8580.5 | 9.143 | 262.9 | 1827 |

Median length is over the ids taken in that stage. On the same 120 ids the cumulative count is 1 at depth 1600, 5 at 6400 and 9 at 12800, which is 7.5 percent. The lengths in the three stages are 243, 372, 936, 1071, 1392, 1427 at depth 1600; 1392, 1741, 4908, 4922, 5642 at 6400; and 7053, 7654, 9507, 12101 at 12800.

The cost per 1000 levels rises slowly with depth: 0.544 seconds at 1600, 0.617 at 6400 and 0.714 at 12800. The cause is longer probe chains in the visited table, which is 33 million slots at both deep settings and reaches 45 percent occupancy at 12800.

**Does the rate still improve at 12800?** The per-id rate does keep improving. The 12800 stage took a further 3.48 percent of the ids that had already survived 6400, so the cumulative rate doubled from 4.17 to 7.5 percent for a doubling of depth. The price of a taken id does not improve. The marginal id cost 262.9 CPU seconds at 12800 against 94.8 at 6400, and a full sweep of all 6,082 ids would cost 6.7 CPU hours at 6400 against 15.4 at 12800. Depth buys tickets, and the tickets get more expensive per win.

## 4. Why the rate tracks the state count

The number of newly generated states per level is flat at 1813 to 1831 out of 2800 candidates, at every depth from 1600 to 12800. The visited set therefore never saturates and never prunes the search into a corner; each level contributes a constant number of fresh states, and the total number of states visited is proportional to the depth.

Against that, the median floor, meaning the smallest total relator length seen among all generated states for an id, is 20 at depth 1600, 20 at depth 6400 and 20 at depth 12800. On the 115 ids that survived 6400 the floor fell for 12 in the 12800 run, stayed exactly the same for 103, and never rose. The beam falls to about total relator length 20 within its first few hundred levels and then wanders on that plateau, where the score is about 4 times 20 plus the abelian term. The goal sits at score 10, so the beam is not descending toward it. A taken id is a chance hit on one of the eight signed permutations during the wander, which explains both regularities: taken ids are proportional to states generated, and path length is about 0.7 times the depth (4908 against 6400, 8580 against 12800). This is also why I found no cheap screen. A floor of 2 already means the id was taken, and every other id has a floor of at least 14 with nothing in between, so the floor statistic cannot select survivors.

## 5. The ids taken and the state of the table

Fourteen ids were taken and all fourteen paths are in `paths_ac.tsv` in the five column shape of `runs/best.tsv`, and in `paths_ac.submission.txt` in submission syntax. The method label is `beamA1600`, `beamA6400` or `beamA12800` according to the stage.

| id | length | stage | in runs/best.tsv at 17:42 |
|---|---:|---|---|
| ac-03641 | 243 | 1600 | yes, held at 156 |
| ac-07649 | 372 | 1600 | no |
| ac-08372 | 936 | 1600 | no |
| ac-05890 | 1071 | 1600 | no |
| ac-04797 | 1392 | 1600 | no |
| ac-06661 | 1427 | 1600 | no |
| ac-07588 | 1741 | 6400 | yes, held at 102 |
| ac-10071 | 4922 | 6400 | yes, held at 5323 |
| ac-05677 | 4908 | 6400 | yes, held at 1840 |
| ac-03575 | 5642 | 6400 | no |
| ac-01782 | 7053 | 12800 | no |
| ac-09760 | 7654 | 12800 | no |
| ac-07437 | 9507 | 12800 | no |
| ac-08428 | 12101 | 12800 | yes, held at 49 |

`runs/best.tsv` grew from 3,426 to 4,069 ids between the start of my run and 17:42, because another member was merging target side paths while I ran. Five of my fourteen ids were overtaken that way, and four of those five are beaten by a factor of 1.6 to 247, which says plainly that a deep beam path is worth nothing where a shorter path is already held. Nine ids remain absent from the table at 17:42: ac-01782, ac-03575, ac-04797, ac-05890, ac-06661, ac-07437, ac-07649, ac-08372 and ac-09760. Those are the only ones with any chance of a point, and only if no other team holds them.

All fourteen paths are inside the competition limits with room to spare: longest path 12,101 moves against a limit of 100,000; largest work 258,635 against 5,000,000; largest peak total relator length 43 against 10,000.

## 6. Exact commands and exit codes

All commands run from `.ultramath/smw3oz0yy/m1`, with the repository root at `../../..`. Data files are in `data/`, outputs in `out/`.

1. `gcc -O2 -march=native -o beam beam.c`, exit 0. One warning: my static function `conj` shadows a complex builtin, which is harmless.
2. `python3 work/moves.py`, exit 0. Independent BFS check of the eight suffixes against the published distances.
3. `python3 work/mkdata.py`, exit 0. Writes the 20 id training probe and the first uniform sample.
4. `python3 work/mksample.py`, exit 0. Writes `data/screen600.in` and `data/deep240.in`.
5. `./beam --in data/train20.in --out out/train20_d800.tsv --width 200 --depth 800`, exit 0, 20 of 20 taken, 0.09 seconds wall.
6. `python3 work/mksub.py out/sub_train ../../../upstream/competition/examples/training_manifest.json out/train20_d800.tsv`, exit 0; then `python3 work/runverifier.py ../../../upstream/competition/examples/training_manifest.json out/sub_train/part_00.txt`, exit 0, `accepted: true`, 20 of 20 `ok`.
7. `./beam --in data/screen600.in --out out/screen600_d1600.tsv --width 200 --depth 1600 --skip-existing`, two invocations, exit 0. The first was stopped by a 30 minute wall limit with 475 rows written; the second completed the remaining 125. 600 rows, 6 taken, 543.5 CPU seconds.
8. `./beam --in data/deep120.in --out out/deep120_d6400.tsv --width 200 --depth 6400 --skip-existing`, two invocations, exit 0. The first stopped at 76 rows; the second completed 120. 120 rows, 5 taken, 473.8 CPU seconds.
9. `./beam --in data/deep120_fail.in --out out/fail115_d12800.tsv --width 200 --depth 12800 --skip-existing`, three invocations, exit 0. They stopped at 60 and 110 rows and the third completed 115. 115 rows, 4 taken, 1,051.5 CPU seconds.
10. `python3 work/mksub.py out/sub_final ../../../upstream/competition/tools/verifier/data/manifest.json out/screen600_d1600.tsv out/deep120_d6400.tsv out/fail115_d12800.tsv`, exit 0, 14 solution lines.
11. `PYTHONPATH=../../../upstream/competition/tools python3 -m verifier --manifest ../../../upstream/competition/tools/verifier/data/manifest.json --submission out/sub_final/part_00.txt`, exit 0, `accepted: true`, 14 of 14 `ok: true`, no failed rows.
12. `python3 work/analyse.py`, exit 0. Writes `out/summary.json` with every number in section 3 and 4.

## 7. What I would do with another eight hours

Sweep all 6,082 ids of `runs/new_nonms.in` at depth 6400 at width 200, which costs 6.7 CPU hours and should take about 250 ids, rather than spend any of it on depth 12800. Feed whatever the beam takes into a shorter path method before merging, because five of my fourteen were beaten during the run by factors up to 247, and a long path on a held id is worth nothing under the scoring rule. The ids to watch are the nine I list in section 5, and the cheap test of whether the sweep is worth its cost is the 1.0 percent screen rate at depth 1600, which a full sweep at 1600 would convert into about 60 ids for 1.5 CPU hours.

## Files

- `beam.c`, the search.
- `beam` (binary, built with the command above).
- `work/moves.py`, independent BFS model of the fourteen moves.
- `work/mkdata.py`, `work/mksample.py`, sampling with seed 20261105.
- `work/mksub.py`, `work/runverifier.py`, submission building and official verification.
- `work/analyse.py`, all summary numbers.
- `out/screen600_d1600.tsv`, `out/deep120_d6400.tsv`, `out/fail115_d12800.tsv`, raw per-id rows with CPU, states, floor and path.
- `out/summary.json`, the numbers.
- `out/sub_final/part_00.txt`, the 14 submission lines; `out/sub_final/part_00.txt.verdict.json`, the official receipt.
- `paths_ac.tsv`, the 14 paths in `runs/best.tsv` shape, ready to merge.
- `paths_ac.submission.txt`, the same 14 paths in submission syntax.
