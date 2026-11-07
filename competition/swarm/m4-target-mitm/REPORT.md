# Direction D (m4): meet in the middle from the target side

**Verdict.** The literal target-side meet in the middle is infeasible here, and I give the measured reason below. The usable form of the same idea is a target-side suffix library, and a forward beam that stops on a library state. That produced 486 verified paths on ids we did not solve with that method before: 459 of the 6,082 new presentations and 27 of the 607 Miller-Schupp presentations, median length 169.5. The official verifier accepted all of them with exit code 0 and 486 of 486 results `ok`.

## Why the literal version fails, measured

The exact backward ball around the target `((x,), (2,))` grows by about 7.7 times per level, built with my own implementation of the 14 moves and a cap of 18 on the total relator length.

| depth | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---:|---:|---:|---:|---:|---:|---:|
| new states | 10 | 77 | 574 | 4,453 | 34,644 | 241,802 | 1,355,774 |
| cumulative | 11 | 88 | 662 | 5,115 | 39,759 | 281,561 | 1,637,335 |

Depth 20 is then above $10^{17}$ states. I also measured how much radius a real solution needs, by replaying the stored paths move by move and recording the total relator length at a fixed distance from the end.

| moves before the end | 5 | 10 | 15 | 20 | 30 | 50 |
|---|---:|---:|---:|---:|---:|---:|
| median total relator length | 9 | 15 | 16 | 17 | 17 | 18 |

The total relator length is already at its floor of about 17 twenty moves before the target, so the last stretch of a real solution is 20 or more moves long in a region where the ball cannot be built. A target-side ball of radius 8 covers under half of that stretch, and the forward width and depth do not move the other end.

## The version that works

Every stored path gives, for each of its states, a real suffix of `ac-r2-v1` moves that reaches the exact target. Those states are id independent, so a suffix attached to a state of one presentation is a valid suffix from the same state reached from any other presentation. I harvest every state of every stored path into a hash table with the shortest suffix whose peak total relator length stays under 9,000, which respects the verifier limit of 10,000. With the 3,426 stored paths this is 529,910 states and 272,168 of them are distinct.

A forward beam over the 14 moves, width 200, score `4*total_relator_length + abelianised_length`, then stops on the first state it generates that is in the table, and the reported path is the beam prefix followed by the stored suffix. The engine replays every output path through its own move table before writing it and refuses any path that does not end exactly at `((1,), (2,))` or that breaks the length or work limit.

Three settings matter. Depth saturates early because hits arrive at beam levels 8 to 49, so depth 100 and depth 1,600 give the same seven ids on my 100-id calibration sample. Width saturates too, since width 600 gives the same seven. The score does not saturate on the Miller-Schupp family: score 0 takes 5 of the 607 ids, and score 1, which is total relator length alone, takes 26, with a union of 27 over all the scores I tried. On the new presentations the score variants add only 20 ids over the whole failure set. The cost is 0.11 CPU seconds per id at width 200 and depth 150, so the whole new set costs 680 CPU seconds.

Adding the newly found paths back into the library grows it by only 10,800 states and changes nothing on the calibration sample, so the method does not compound much.

## Commands and exit codes

All commands run in `.ultramath/smw3oz0yy/m4` with `R=../../..` the project root. `dlab.c` is my own engine and shares no code with `acc/`.

1. `gcc -O2 -march=native -o dlab dlab.c`, exit 0.
2. `./dlab --root $R --mode build`, exit 0. This prints the library statistics quoted above.
3. `./dlab --root $R --mode beam --inits train_ac.in --ids train_ac.ids --width 200 --depth 1600 --out tr_d1600.tsv`, exit 0. Solves 424 of 424 training ids with median 14 in 4.6 CPU seconds.
4. `python3 verify.py $M/tr_d1600.tsv $M/tr_d1600.sub.txt upstream/competition/examples/training_manifest.json`, exit 0, accepted, 424 of 424 `ok`. This is the check that my move table equals the official one.
5. `./dlab --root $R --mode beam --ids nn_even.ids --width 200 --depth 150 --out nn_even.tsv`, and the same with `nn_odd.ids`, run as two processes under one `wait`, exit 0. 229 and 211 ids, 336.3 and 343.4 CPU seconds.
6. `./dlab --root $R --mode beam --ids fail_nonms.ids --width 200 --depth 150 --score 3 --out f_nonms_v3.tsv`, exit 0, 19 ids, 664.1 CPU seconds. The same with `--score 5` gives the same 19 ids in 665.6 CPU seconds.
7. `./dlab --root $R --mode beam --ids ms.ids --width 200 --depth 150 --out ms_lib.tsv`, exit 0, 5 of 607 ids, 64.8 CPU seconds. `--score 3` and `--score 5` give 6 each. `--score 1` gives 26, `--score 4` gives 26, `--width 600 --score 1` gives 26 and `--depth 450 --score 1` gives 26, with a union of 27.
8. `python3 verify.py $M/final_all2.tsv $M/final_all2.sub.txt upstream/competition/tools/verifier/data/manifest.json`, exit 0, `accepted: true`, 486 results, 486 `ok`, 0 failed.
9. Calibration on `s100.ids`, all with the same seven ids except the last: `--depth 800` 57.6 CPU s, `--depth 1600` 120.6 CPU s, `--depth 100 --width 200` 7.6 CPU s, `--depth 100 --width 600` 21.9 CPU s, `--score 1` 7 ids, `--score 2` 0 ids, `--score 3` 8 ids.

## Ids taken

| id set | attempted | taken | rate | median length | CPU s total | CPU s per id |
|---|---:|---:|---:|---:|---:|---:|
| new_nonms, 4 runs | 6,082 | 459 | 7.5% | 164 | 2,009 | 0.33 |
| new_ms, 6 runs | 607 | 27 | 4.4% | 185 | 856 | 1.41 |
| training | 424 | 424 | 100% | 14 | 4.6 | 0.011 |

The 486 distinct ids have median length 169.5, minimum 21 and maximum 5,586. 433 of them had no stored path in `runs/best.tsv` at the time of their run, and 53 now do because the table grew while I worked; 15 of those 53 are beaten by the new path. The largest gains are `ac-00088` from 4,651 to 106, `ac-05179` from 4,812 to 353, and `ac-05185` from 4,432 to 101.

Two corrections to the brief. `runs/new_nonms.in` is not disjoint from `runs/best.tsv`, since 177 of its 6,082 ids already had a stored path, and 25 of the 607 ids of `runs/new_ms.in` had one as well. The table also grew from 3,426 to 3,628 rows during the run, so a later library is slightly larger than the one quoted here.

## Machine readable

`paths_new_ids.tsv` holds one line per id as `id<TAB>length<TAB>[moves]`, 486 lines, ready to merge. `submission_lines.txt` holds the same paths in verifier submission format, one `id: [moves]` per line, and that file is exactly the one accepted in step 8. It is under the 500-line limit of one upload.

## What I would do with another eight hours

The take rate is a property of the library, so the next step is to enlarge the library by harvesting the states of every path the team produces, and then to rerun the same 0.11-second beam over the whole scored pool with several scores. After that I would attack the last stretch directly, because the measurement shows it is 20 to 30 moves inside a state space of total relator length 17, and a dedicated exact solver for that region is the only thing that closes the ids this method cannot reach.
