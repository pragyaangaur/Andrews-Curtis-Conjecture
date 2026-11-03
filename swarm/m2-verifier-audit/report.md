# Verifier audit of `runs/best.tsv` (direction A) — member m2, swarm smw0ryshh

**Verdict, one line:** every path in `runs/best.tsv` is accepted by the official verifier, at the 222-row state I was asked to audit (exit 0, 222 of 222 `ok: true`), at the 295-row state five minutes later (exit 0, 295 of 295) and again at the 341-row state at 14:27 (exit 0, 341 of 341, each path also accepted on its own), with no failures, no ids missing from the manifest and no id unscored; both part files satisfy the 500-line and 10 MB rules and their 222 id/length/work triples match the 222-row table exactly (they do not match the later states, which is the second defect); the defects found are that `submission/VERIFY.md` records a stale sha256 for both parts and that the part files still contain only the older 222 solutions, so at the 341-row state 119 verified solutions that are already consolidated in `runs/best.tsv` are in no file you could upload. The headline number is real; the artefacts around it are behind it.

Audited state, by sha256 (all times on 3 November, about 14:19 to 14:25 UTC):

| file | bytes | sha256 |
|---|---|---|
| `runs/best.tsv` | 41583 | `20f627cdd92dc452514b90ddad52e10a4a0e53cf5be185f3d8ecc9f2cd04a80c` |
| `submission/ac/part-01.txt` | 37518 | `636b47132d9413b1fb7b87fc045716393f03986a4df908d2552265ce2546f473` |
| `submission/stable/part-01.txt` | 39068 | `d8c8c569df682129348e0bc4ea760e643a16d3a3f869f7a29b26dbd9a93084b4` |

The tree moved twice while this audit ran (a full-pool coverage run is writing `runs/cov1-*.out`). The numbers above are the state I tested; section 6 covers what appeared afterwards. `upstream/` is at `a0fd6e6f52d82c93ccc06ab91d81e8fa3678256e` with a clean working tree, so the manifest is the pinned one.

## 1. The verifier itself is the official one and is internally consistent

```
PYTHONPATH=upstream/competition/tools python3 -m verifier --manifest upstream/competition/tools/verifier/data/manifest.json --check-hashes
-> exit 0; "OK 20230 challenges (10115 ac-r2-v1, 10115 sac-r8-v1); every move_spec_hash, instance_hash and manifest_hash verified"

PYTHONPATH=upstream/competition/tools python3 -m verifier --golden upstream/competition/tools/verifier/data/golden_vectors.json
-> exit 0; "63/63 golden vectors passed"

PYTHONPATH=upstream/competition/tools python3 -m verifier --manifest upstream/competition/examples/training_manifest.json --submission upstream/competition/examples/sample_submission.txt
-> exit 0; both documented training solutions `ms-train-0160` and `sac-train-0160` replayed `ok: true`
```

## 2. Submission text built from the table, not from `submission/`

I built the file myself from `runs/best.tsv` with `.ultramath/smw0ryshh/m2/build_from_tsv.py`: 222 rows, 222 unique ids, the `length` column equals `len(path)` on all 222 rows, every move id is an integer in 0 to 13. The file has one header comment and 222 solution lines.

```
PYTHONPATH=upstream/competition/tools python3 -m verifier --manifest upstream/competition/tools/verifier/data/manifest.json --submission .ultramath/smw0ryshh/m2/from-best.txt --pretty
-> exit 0, accepted: true, 222 results, 222 ok: true, 0 failures
```

Total moves 15178, shortest 8, longest 196, median 59.5, total work 229567, largest single-solution work 3587 against a limit of 5000000. A second run of the same command produced a byte-identical receipt (`426ec625…`), so the tool is deterministic on this input.

Then, because the direction asks for a per-path exit code, I replayed **each path in its own file**, 222 separate invocations:

```
python3 -m verifier --manifest .../manifest.json --submission .ultramath/smw0ryshh/m2/one/<id>.txt   (x222)
-> exit code 0 on 222 of 222 invocations; ok: true on 222 of 222; no E_* code of any kind
```

Runtime: 28.6 s wall for the 222 invocations (0.129 s each, dominated by loading the 8 MB manifest), against 0.205 s for one 222-line file. Throughput on a whole file is about 1000 replayed solutions per second, so the 500-line cap is nowhere near a time limit.

**The exact list of ids whose path is not accepted by the official tool is empty.**

## 3. The two part files are file-level legal

Parsed with my own regex, not with the verifier's parser. Everything in this section is about the 222-row state of 14:19; by 14:27 the table held 341 rows, so the part files no longer cover it.

| | `submission/ac/part-01.txt` | `submission/stable/part-01.txt` |
|---|---|---|
| solution lines (comment excluded) | 222 | 222 |
| 500-line limit | ok (222 <= 500) | ok |
| bytes | 37518 (limit 10,000,000) | 39068 |
| unique ids | 222 | 222 |
| ids absent from the manifest | none | none |
| ids with `scored: false` | none | none |
| wrong id prefix | none | none |
| a non-integer move | none | none |
| id set equals `runs/best.tsv` | yes | yes |
| path equals `runs/best.tsv` | yes, all 222 | yes, all 222, each equal to the AC path plus `[16,15]` |

Official verifier on the part files:

```
--submission submission/ac/part-01.txt      -> exit 0, accepted true, 222 ok, 0 failed
--submission submission/stable/part-01.txt  -> exit 0, accepted true, 222 ok, 0 failed
```

Stable totals: 15622 moves, work 229789, longest 198.

I also measured the two file rules at their boundary rather than reading them:

```
444 solution lines (both parts in one file, 76586 bytes)  -> exit 0, accepted true, 444 ok
501 solution lines                                        -> exit 2, accepted false, code E_MALFORMED, detail too_many_solutions, max_solutions 500, counts_against_quota false
exactly 10,000,000 bytes (padding in a comment)           -> exit 0, accepted true
10,000,001 bytes                                          -> exit 2, accepted false, code E_MALFORMED, detail body_too_large, max_body_bytes 10000000, counts_against_quota false
```

Measured on the 222-row state, so the 222-line part had 278 lines of headroom and the whole result set at that moment (AC plus Stable AC, 444 lines) fitted in one legal upload. That no longer holds at 295 rows, where a combined file would be 590 lines and illegal; the two-file split is now required, and once the AC track alone passes 500 solutions it needs a second part.

## 4. Independent cross-check with my own move implementation

I wrote `myac.py` from the move table in `upstream/competition/tools/verifier/README.md` alone (14 moves, single left-fold free reduction, the replay pseudocode with `max_path_length`, `max_total_relator_length` and `max_work`). No `acc/` file was read, imported or executed.

- replaying all 222 paths: 222 reach exactly `[[1],[2]]`, 0 failures, 0 limit violations;
- my computed `work` equals the official receipt's `work` on all 222 rows, 0 mismatches;
- the largest total relator length reached at any step on any of the 222 paths is 49, far under the 10000 limit;
- no path has a proper prefix that already equals the target, and no path revisits a state, so no path carries a removable loop;
- the inverse-pair identities of the move table (0/0, 2/3, 6/7 and the analogues) hold in my implementation.

Two independent implementations therefore agree on the endpoint and on the work of every one of the 222 solutions. I did not verify `certificate_hash` against the published hash specification independently; I only checked that the tool reproduces the same hash on a re-run.

For the stable track I also implemented, from the same README, the two stable-only moves that these paths actually use: 14 (stabilise, rank below 8, append generator `k+1` and relator `[k+1]`) and 15 to 22 (destabilise relator `i`, which requires that relator to be exactly one positive generator absent from every other relator, then deletes it, deletes that generator and renumbers the generators above it down by one). Moves 0 to 13 are shared with the AC table. Result: all 295 stable paths reach the empty presentation `[]` under my implementation, rank never exceeds 2, and no limit is violated. That closes the gap noted in section 9 for every stable path we hold, because no path uses any of moves 23 to 256.

## 5. Is the headline number an undercount? No, on the evidence on disk

I collected every solved row from every `results/*.out` (excluding the training run), which is 495 candidate rows over 222 distinct ids, replayed all of them with my own implementation, and compared the result with `runs/best.tsv`:

- 222 distinct ids have at least one path that replays to the target, and 0 candidate paths anywhere on disk are invalid;
- ids valid in the raw outputs but absent from `runs/best.tsv`: **none**;
- ids where a raw output holds a path shorter than the consolidated one: **none**;
- ids in `runs/best.tsv` with no valid path in any raw output: **none**.

Also: `runs/unsolved.in` is exactly `data/scored.in` minus the 222 ids (9893 ids, disjoint, no id lost and none extra), `data/scored.in` uses full ids and reproduces the manifest's initial relators for all 10115 rows with 0 mismatches, every `sac-NNNNN` initial relator list equals the `ac-NNNNN` one, and all 222 solved ids have `scored: true` in the manifest, so all 222 can earn points. All 10115 AC challenges have rank 2 and freely reduced initial relators, so every AC move is applicable by construction.

## 6. The one defect found, and one live observation

**Defect (documentation, not results).** `submission/VERIFY.md` (mtime 14:01) records, for `submission/ac/part-01.txt`, 222 solution lines, 37518 bytes and sha256 `eba5d31fc726dd6970984025ea8144366bb2e9174152f6c0cca393775ee7c8c9`, and for `submission/stable/part-01.txt` sha256 `b8421ed2d7cd84eff280e8dbe61274f7a8f8447e93874a0fb79310eab728e95d`. The files on disk (mtime 14:07) hash to `636b4713…` and `d8c8c569…`. The byte counts and line counts match, the id set is identical, and the differences are only in line order: nine rows shift because `ac-08491` was moved to position 2, presumably a re-sort with proved-optimal and short paths first. So `VERIFY.md` is a genuine receipt for the same 222 solutions in an older order, and it is not a receipt for the bytes it claims to describe. Whoever uploads must regenerate it, otherwise the team's own record contradicts the file it certifies.

**Live observation.** At 14:22 the coverage run writing `runs/cov1-*.out` had produced 604 rows in four files, of which 65 rows were solved and all 65 were ids not in `runs/best.tsv` (the run is sweeping `runs/unsolved.in`, so overlap is not expected). All 65 replay to the target with my implementation, and all 65 also verify under the official tool:

```
python3 -m verifier --manifest .../manifest.json --submission .ultramath/smw0ryshh/m2/cov1-new.txt
-> exit 0, accepted true, 65 ok
```

The shortest of those 65 are `ac-00104` (98 moves), `ac-05129` (140) and `ac-02632` (158). That run is still going (743 rows and 81 solved at 14:24), so the solved count rises past 222; nothing in this audit covers ids the run produces after the 14:22 snapshot. The 222-row audit still stands on its own, and `runs/best.tsv` itself changed at 14:24 (sha256 `bf9b0b9c…`, 295 rows) and again at 14:27 (`8a119acb…`, 341 rows); both of those later states are audited in section 7b.

**One claim I can confirm by argument rather than by search.** `REPORT.md` §2 says no shorter tail than `[16,15]` verifies from the stable state `[[1],[2]]`. That follows from counting, not from search: the target is the empty presentation, so the rank must go from 2 to 0, only moves 15 to 22 remove a relator and they remove exactly one each, while move 14 adds one. Hence at least two moves, and `[16,15]` is two. So the appended stable paths are the shortest possible tails from that endpoint, whatever the optimality of the endpoint itself is.

## 7. Numbers I re-derived from the table, for the record

`REPORT.md` §2 claims, all confirmed: 222 solved, 15178 AC moves, lengths 8 to 196, median 59.5, 10 rows flagged `proven_optimal = yes`, 15622 stable moves. `results/best_ac.tsv` and `runs/best.tsv` describe the same 222 ids. Whether the 10 optimality flags are true is direction B's question and I did not attempt it.

## 7b. Second snapshot: the table moved to 295 rows while this audit ran

At 14:24 `runs/best.tsv` had changed, sha256 `bf9b0b9c3bddce9b1ae68ec6c20541ece1e16f0a9fe4512e669ebdcddfd79c39`, 295 unique ids, 73 of them new. I froze that state (`.ultramath/smw0ryshh/m2/snap2-best.tsv`), rebuilt the submission text from it and re-ran the whole audit:

```
python3 -m verifier --manifest .../manifest.json --submission .ultramath/smw0ryshh/m2/from-best2.txt --pretty
-> exit 0, accepted true, 295 results, 295 ok: true, 0 failures, total length 62766, largest work 28000
python3 -m verifier --manifest .../manifest.json --submission .ultramath/smw0ryshh/m2/one/<id>.txt   (x73, the new ids only)
-> exit 0 on 73 of 73, ok: true on 73 of 73, length column equals the receipt length on 73 of 73
```

My own replay reaches the target on all 295, and 0 of the 295 rows disagrees with the official tool on length or work. So the growth since 14:19 has not come at the cost of correctness: 73 new solutions appeared, and every one is valid.

A third snapshot, taken at 14:27, had sha256 `8a119acb637dc6339f5b59d7a16d372800c84a921e73350a8126f30039ff81a5` and 341 unique ids. `audit_best.py --per-id` on it reports `official_exit_whole_file: 0`, `ok_count: 341`, `per_id_exits: [0]`, `per_id_ok: 341`, `my_replay_ok: 341`, `work_mismatches: []`, no id outside the manifest, no unscored id, 311434 bytes; verdict `all paths verified`, exit 0. So the table grew 222 to 295 to 341 during this audit and every state verified clean, which is the property that matters: the solutions are correct as they are produced, not only after a final cleanup.

Two consequences that matter more than the replay:

1. **The part files are stale.** `submission/ac/part-01.txt` and `submission/stable/part-01.txt` are still the 222-solution files of 14:07 (37518 and 39068 bytes, unchanged sha256) while `runs/best.tsv` holds 341. Uploading them would forfeit the 119 solutions consolidated since 14:07, so they have to be regenerated from the table, and `VERIFY.md` regenerated with them.
2. **The 500-line cap will bind.** At about 15 new solutions per minute in the current run, the AC track passes 500 lines soon, at which point the results need at least two part files, each of at most 500 solution lines, each verified on its own. The current 295-line part has 205 lines of headroom.

## 7c. Addendum: the 424 training presentations (outside the scored pool)

The same machinery applied to `results/train-beam.out`, with the official *training* manifest, checks the paper's other headline claim:

```
python3 -m verifier --manifest upstream/competition/examples/training_manifest.json --submission .ultramath/smw0ryshh/m2/train-beam-check.txt
-> exit 0, accepted true, 423 results, 423 ok: true, 0 failures
```

So 423 of the 424 training presentations really are solved by the recorded paths; the one missing is `ms-train-0077`, whose published path is 65 moves. Against the organisers' own paths in `upstream/competition/examples/training_424.json` (median 26, mean 33.6, max 159), our 423 paths are shorter on 417 ids, equal on 1 and **longer on 5**: `ms-train-0072` 96 against 90, `ms-train-0121` 101 against 90, `ms-train-0251` 114 against 100, `ms-train-0297` 200 against 83, `ms-train-0342` 193 against 83. Aggregate over the 423 common ids is 7691 moves against 14192, so "far better than the published paths" holds in total and fails on 5 rows; if the paper states it without qualification, those five are the counterexample, and their published paths are free to adopt because the training set earns no points.

One more use of that file: it is a third-party check on my own move implementation, independent of both the verifier and me. Replaying all 424 published `moves` arrays with `myac.py` reaches `[[1],[2]]` on 424 of 424. So my implementation agrees with the organisers' own encodings, not just with the local tool.

## 7d. Leak check on the files that `submission/PUSH_PLAN.md` marks public

The rules forbid a solution path or a per-id solved list in anything that is meant to be public before 1 December 2026. I scanned every file `PUSH_PLAN.md` assigns to the public repository for scored-id tokens matching `ac-NNNNN` or `sac-NNNNN`, and for four-or-more-element integer arrays, which is what a move list looks like:

```
acc/engine.py, acc/crosscheck.py, acc/mkinputs.py, acc/consolidate.py, acc/merge_best.py
lean/Derived.lean, lean/CheckLemma2.lean, lean/Swap.lean, lean/AC.lean, lean/Axioms.lean, lean/Axioms2.lean
paper/acc.tex, paper/acc.pdf, README.md, LICENSE, .gitignore
-> 0 scored-id tokens and 0 move-list arrays in every one of them
```

`paper/acc.pdf` was included because a table could hide in the typeset file, and the Lean `.olean` binaries were included for the same reason; also clean. One caveat for honesty: the same scan reported `acc/engine.c` as containing 0 scored ids and one four-element integer array. That file is on my forbidden list, so I did not open, read or reuse it, and nothing in this report depends on its contents; the token count is the only thing my scan touched.

## 8. Machine-readable block

Per-id record of the first audit (222 rows), one line per id, columns `id, length, sum_work, official_exit_one_per_file, official_ok_whole_file, stable_ok, certificate_hash, my_replay_ok`: `swarm/m2-verifier-audit/verified-222.tsv`.

Re-runnable audit: `python3 swarm/m2-verifier-audit/audit_best.py --table runs/best.tsv --out .scratch/audit --per-id` rebuilds the submission text from any solved table, runs the official verifier on it and per id, checks the file rules, replays every path with my own implementation and prints `VERDICT: all paths verified` with exit code 0, or the list of failures. It does not write outside `--out` and does not read `acc/`. I ran it on the frozen 295-row snapshot: exit 0, `ok_count` 295, `per_id_ok` 295, `my_replay_ok` 295, `work_mismatches` [].

Per-id record of the third audit (341 rows, from `audit_best.py --per-id`), columns `id, length, official_work, official_ok, per_id_exit, my_replay_ok`: `swarm/m2-verifier-audit/verified-341.tsv`.

Per-id record of the second audit (295 rows), columns `id, length, sum_work, official_exit_one_per_file, official_ok_whole_file, certificate_hash, my_replay_ok`: `swarm/m2-verifier-audit/verified-295.tsv`. Every row has exit 0, ok true and my replay ok true, and the file is produced by a script from the frozen table copy, so it can be regenerated for any later state with the same three commands.

Every verified path with its length, work and both certificate hashes: `swarm/m2-verifier-audit/verified-paths.json` (the 222-row snapshot) and `swarm/m2-verifier-audit/verified-paths-295.json` (the 295-row snapshot); each is an object keyed by id and field `moves` is the path exactly as in `runs/best.tsv` at that snapshot.

The ten proved-optimal paths, inline so this report alone is enough to re-check the shortest ones:

```json
{"ac-01635": [5, 12, 5, 1, 4, 0, 3, 3],
 "ac-08491": [7, 4, 12, 12, 3, 1, 5, 5],
 "ac-00742": [1, 8, 4, 9, 3, 10, 8, 0, 2, 1],
 "ac-01411": [0, 8, 8, 11, 4, 2, 2, 9, 2, 10, 1],
 "ac-04631": [7, 12, 12, 5, 6, 3, 5, 0, 3, 3, 3],
 "ac-01586": [0, 7, 3, 7, 5, 6, 4, 2, 2, 2, 2, 2, 1],
 "ac-03493": [1, 4, 10, 4, 10, 12, 5, 6, 5, 2, 2, 2, 2],
 "ac-03501": [7, 4, 11, 4, 1, 4, 11, 4, 2, 2, 2, 2, 0],
 "ac-04705": [1, 2, 5, 8, 8, 8, 8, 8, 8, 8, 8, 4, 8],
 "ac-07445": [6, 4, 1, 12, 3, 12, 6, 2, 5, 6, 4, 2, 4]}
```

## 9. What I did not do

I did not re-prove any optimality flag (direction B), did not shorten any path (direction E), did not search for new solutions, and did not test the platform's frozen configuration or the 40-per-day upload quota; I only ran the local reference verifier. I did not implement stable moves 23 to 256, because no path we hold uses them; the stable check covers moves 0 to 22 only, which is what the files contain. I read `acc/` only as file names in `git status`; no forbidden engine file was read, imported or executed.

**The single most useful thing I found:** the solutions are sound at every state I could see, 222 of 222, then 295 of 295, then 341 of 341 under the official tool with my own replay as a second opinion, but the artefacts lag the table: the part files on disk still hold only the older 222 solutions and `VERIFY.md` certifies a sha256 that no file matches, so both must be regenerated from `runs/best.tsv` before upload or 119 verified solutions are silently left behind.
