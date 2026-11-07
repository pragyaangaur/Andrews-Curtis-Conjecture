# Independent optimality re-proof (direction B), member m3

**Verdict, one line:** all 10 rows of `runs/best.tsv` flagged `proven_optimal = yes` really are optimal, no path is shorter than the recorded length, and the same independent method also proves 22 further rows at length 14 optimal, so the number of rows with a proved-minimal length rises from 10 to 32.

Everything below is my own code, written from the two written specifications (`upstream/competition/rules/discovery.md`, `upstream/competition/tools/verifier/README.md`). I did not read, call, copy or import `acc/engine.c`, `acc/engine.py`, `acc/greedy.py`, `acc/shorten.py` or any `acc/engine*` binary. The only outside check I used is the official verifier, as a black box, which is required.

## Method

A state is the ordered pair of freely reduced relator words `(r0, r1)` over letters `1 = x, -1 = x^-1, 2 = y, -2 = y^-1`; the target is the exact ordered pair `((1,), (2,))`. My move table is the 14 ids of `ac-r2-v1` from the verifier README's table, each applied then free-reduced by the stack fold the README describes. The move set is closed under inversion, so the state graph is undirected and the recorded path length `L` is a path length in it.

For a recorded length `L`, my code proves that no path of length `L-1` or less exists like this. Put `a = ceil((L-1)/2)`, `b = floor((L-1)/2)` and let `B_s(a)`, `B_t(b)` be the sets of states at graph distance at most `a` from the start and at most `b` from the target. If a walk of length `d <= L-1` existed, the vertex at distance `ceil(d/2)` from the start along it would satisfy `d(s,z) = ceil(d/2) <= a` and `d(t,z) = floor(d/2) <= b`, so `z` would lie in both balls. Hence `B_s(a) cap B_t(b) = empty` implies `d(s,t) >= L`; together with the verified path of length `L` that gives `d(s,t) = L`. If instead the balls meet, every common vertex gives a walk of length at most `L-1`, that is a genuinely shorter path, and my code reconstructs it and replays it with my own move implementation.

Nothing here uses our depth-8 ball, and nothing here uses the engine. `a + b = L - 1` is the only thing that makes the test decisive.

## Checks that my move implementation agrees with the official one

This matters more than usual because I am replacing a trusted component with my own, so I checked it five ways.

1. My implementation replays all 10 recorded paths of the flagged rows and lands on exactly `((1,),(2,))` every time (`python3 .ultramath/smw0ryshh/m3/work/selfcheck.py`, exit 0, output `replay ok 10 bad 0`).
2. The 10 recorded paths are accepted by the official verifier: the combined 32-row file described below verifies 32 of 32 with exit 0.
3. Five shortest paths that my own BFS produced, for the five flagged rows of length at most 11, are accepted by the official verifier, exit 0, 5 ok. So my code produces paths the official tool accepts, not merely paths my own code accepts.
4. The official receipt prints `work`, the sum of total relator lengths over the initial state and every intermediate state. My implementation reproduces that number exactly for all 15 paths (10 recorded plus my 5), values 62, 48, 93, 126, 114, 159, 178, 164, 203, 129. A disagreement about any single move would almost certainly change one of the intermediate lengths.
5. I probed each of the 14 move ids in isolation against the official verifier on 4 different start presentations, 56 probes. The verifier reports `E_NOT_TARGET` with `final_shape`, the two relator lengths it reached. All 56 lengths agree with my implementation. (`permove.txt`, exit 1 as expected, 56 results, 0 ok.)

The manifest also self-checks: `--check-hashes` prints `OK  20230 challenges (10115 ac-r2-v1, 10115 sac-r8-v1); every move_spec_hash, instance_hash and manifest_hash verified`, exit 0.

## Commands, with exit codes

All run from the project root. `V = PYTHONPATH=upstream/competition/tools python3 -m verifier`, `M = --manifest upstream/competition/tools/verifier/data/manifest.json`, `W = .ultramath/smw0ryshh/m3/work`.

| command | exit | output |
|---|---:|---|
| `python3 $W/selfcheck.py` | 0 | `replay ok 10 bad 0` |
| `python3 $W/runproof.py` | 0 | 10 rows, all `NO-SHORTER-PATH`, all consistency checks true, 5 controls ok |
| `$V $M --submission $W/check32.txt` | 0 | accepted true, 32 results, 32 ok |
| `$V $M --submission $W/checkwitness.txt` | 0 | accepted true, 5 results, 5 ok |
| `$V $M --submission $W/check14.txt` | 0 | accepted true, 22 results, 22 ok |
| `$V $M --submission $W/permove.txt` | 1 | accepted true, 56 results, 0 ok, all `E_NOT_TARGET`, all `final_shape` match mine |
| `$V $M --check-hashes` | 0 | `OK  20230 challenges ... every ... hash verified` |
| `python3 $W/ball14b.py <id>` for each of the 22 length-14 ids | 0 | one JSON line per id, all `NO-PATH-SHORTER-THAN-14` |
| `python3 $W/spotcheck14.py <id>` for `ac-00488`, `ac-09846` | 0 | `nodes_found=all` |

`$W/verifier-log.txt` holds the full transcript of the five verifier invocations with their exit codes.

## Result 1: the 10 rows already flagged `proven_optimal = yes`

Every one of them is confirmed. The recorded length equals the graph distance, so a shorter path does not exist.

| id | L | radii (start, target) | states at radius a from start | states at radius b from target | common | path nodes at the exact expected distance | control `L -> L+1` | seconds |
|---|---:|---|---:|---:|---:|---|---|---:|
| `ac-01635` | 8 | 4, 3 | 14,029 | 662 | 0 | yes | found a path of length 8 | 0.13 |
| `ac-08491` | 8 | 4, 3 | 11,985 | 662 | 0 | yes | found a path of length 8 | 0.02 |
| `ac-00742` | 10 | 5, 4 | 132,750 | 5,115 | 0 | yes | found a path of length 10 | 0.29 |
| `ac-01411` | 11 | 5, 5 | 132,776 | 40,779 | 0 | yes | found a path of length 11 | 0.59 |
| `ac-04631` | 11 | 5, 5 | 132,766 | 40,779 | 0 | yes | found a path of length 11 | 0.44 |
| `ac-01586` | 13 | 6, 6 | 1,206,132 | 336,477 | 0 | yes | not run, radius 7 too expensive | 6.32 |
| `ac-03493` | 13 | 6, 6 | 1,200,810 | 336,477 | 0 | yes | not run, radius 7 too expensive | 7.80 |
| `ac-03501` | 13 | 6, 6 | 1,200,810 | 336,477 | 0 | yes | not run, radius 7 too expensive | 7.50 |
| `ac-04705` | 13 | 6, 6 | 952,172 | 336,477 | 0 | yes | not run, radius 7 too expensive | 6.10 |
| `ac-07445` | 13 | 6, 6 | 1,200,765 | 336,477 | 0 | yes | not run, radius 7 too expensive | 5.34 |

Runtimes are ball construction only, in CPython 3 on one core of the shared VM; the whole 10-row run took 86 s wall. The `common` column is 0 for all ten, which is the proof.

Two extra checks make the negative result non-vacuous. First, I walked the recorded path node by node: for each node within `a` of the start my forward ball contains it at exactly its path index, and for each node within `b` of the target my backward ball contains it at exactly its remaining path length. A ball that was truncated or buggy would show up here as a missing node or a smaller distance. All ten rows pass. Second, I re-ran the same code with the claimed length raised by one, `L -> L+1`, which makes the balls provably meet, for the five rows where the added radius is affordable. In every case the code found and reconstructed a genuine path of length exactly `L`, and the official verifier accepted it. So the same machinery does find shorter paths when they exist.

For reference, the balls around the target are small and worth publishing because other members can reuse them: radius 1 to 7 around `((1,),(2,))` contains 11, 88, 662, 5115, 40779, 336477 and 2849131 states. The radius-6 ball around the start presentation is 14,029 to 1,206,132 states for these instances.

## Result 2: 22 further rows are proved optimal, at length 14

`runs/best.tsv` holds 22 rows of length 14, all flagged `proven_optimal = no`. Length 14 is the frontier this method can reach at reasonable cost: the test needs radii summing to 13, and the pair (6 around the start, 7 around the target) is affordable while (7, 7) is not, because one radius-7 ball around the target serves every row. Those 22 paths were first accepted by the official verifier (`check14.txt`, exit 0, 22 ok), which supplies the upper bound. Then the disjointness test supplied the lower bound for every one of them. **None of the two balls met for any of the 22, so none of these 22 rows has a path of length 13 or less, and their recorded length 14 is exactly minimal.**

| id | L | states at radius 6 from start | states at radius 7 from target | common | verdict | seconds |
|---|---:|---:|---:|---:|---|---:|
| `ac-00488` | 14 | 1,206,169 | 2,849,131 | 0 | proved minimal at 14 | 12.08 |
| `ac-00807` | 14 | 1,203,021 | 2,849,131 | 0 | proved minimal at 14 | 13.64 |
| `ac-00894` | 14 | 1,203,021 | 2,849,131 | 0 | proved minimal at 14 | 13.05 |
| `ac-01751` | 14 | 1,177,881 | 2,849,131 | 0 | proved minimal at 14 | 10.81 |
| `ac-01795` | 14 | 1,205,229 | 2,849,131 | 0 | proved minimal at 14 | 11.56 |
| `ac-01808` | 14 | 952,172 | 2,849,131 | 0 | proved minimal at 14 | 9.71 |
| `ac-02008` | 14 | 1,203,021 | 2,849,131 | 0 | proved minimal at 14 | 14.36 |
| `ac-02067` | 14 | 1,205,405 | 2,849,131 | 0 | proved minimal at 14 | 14.68 |
| `ac-02761` | 14 | 1,204,984 | 2,849,131 | 0 | proved minimal at 14 | 15.84 |
| `ac-03812` | 14 | 1,200,810 | 2,849,131 | 0 | proved minimal at 14 | 10.66 |
| `ac-04246` | 14 | 952,172 | 2,849,131 | 0 | proved minimal at 14 | 7.79 |
| `ac-05765` | 14 | 1,203,021 | 2,849,131 | 0 | proved minimal at 14 | 10.31 |
| `ac-06467` | 14 | 1,203,021 | 2,849,131 | 0 | proved minimal at 14 | 11.03 |
| `ac-06507` | 14 | 1,203,021 | 2,849,131 | 0 | proved minimal at 14 | 10.31 |
| `ac-06530` | 14 | 1,205,758 | 2,849,131 | 0 | proved minimal at 14 | 10.05 |
| `ac-07248` | 14 | 1,177,881 | 2,849,131 | 0 | proved minimal at 14 | 7.64 |
| `ac-07280` | 14 | 1,205,234 | 2,849,131 | 0 | proved minimal at 14 | 9.55 |
| `ac-08374` | 14 | 1,205,370 | 2,849,131 | 0 | proved minimal at 14 | 7.71 |
| `ac-08408` | 14 | 1,200,810 | 2,849,131 | 0 | proved minimal at 14 | 9.72 |
| `ac-09434` | 14 | 1,152,092 | 2,849,131 | 0 | proved minimal at 14 | 8.23 |
| `ac-09621` | 14 | 1,152,092 | 2,849,131 | 0 | proved minimal at 14 | 7.36 |
| `ac-09846` | 14 | 1,205,072 | 2,849,131 | 0 | proved minimal at 14 | 12.08 |

Each row cost one radius-6 ball from the start, 7 to 15 s, after a one-off radius-7 ball around the target of 16 s; about 6 minutes of CPU in total. The first attempt ran all 22 in one process and was killed by the kernel allocator high-water mark at 3.9 GB after 9 rows, so I re-ran the rest one process per id, peak 1.5 GB. That is a note about my Python, not about the mathematics.

I also spot-checked ball completeness on two of the 22 (`ac-00488`, `ac-09846`): every node of the recorded 14-move path within 6 moves of the start appears in my radius-6 start ball, and every node within 7 moves of the target appears in my radius-7 target ball, while the node at index 6 is outside the target ball and the node at index 7 is outside the start ball. That is exactly how a shortest path of length 14 has to sit between two disjoint balls, and it shows the two balls are complete right up to their boundary rather than merely disjoint. Script `$W/spotcheck14.py`, exit 0, peak 1.6 GB.

Note what is and is not new here. `REPORT.md` section 7 says the ten flags rest on a depth-8 ball that shares the move engine with the search. My lower bounds use no ball at all beyond the two I build myself, and they come from a separate implementation. The 22 new rows have no previous certification of any kind.

## What I did not do, and the exact frontier

- I did not extend this to the 17 rows at length 15 or the 18 at length 16. Length 15 needs radii summing to 14, so (7 from the start, 7 from the target). My radius-6 start balls already reach 1.2 million states, so a radius-7 start ball is roughly 9 to 10 million states, several GB in CPython and about 2 minutes each, times 17. It is mechanical but it does not fit this run's budget on a VM that is already at 12 GB of 16 GB used by the coverage engines. Anyone with a C implementation gets those 17 rows cheaply.
- I did not attempt any row of length 17 or more, which needs a radius-7 or larger ball from the start and is out of reach for the same reason.
- I did not check the rows flagged `no` for whether the claimed length is achievable at all; that is the verifier audit, not this direction.
- My results are about the `ac-r2-v1` move graph only. Nothing here says anything about the stable track.

## Machine-readable block

32 rows, each with a verified path, id, length, and the reason the length is minimal. Every path in this block is byte-for-byte the path already in the `path` column of the same id in `runs/best.tsv`; I added no new solution paths. The file `$W/proven32.json` is the same data.

```json
[
{
"id": "ac-01635",
"length": 8,
"source": "runs/best.tsv proven_optimal=yes",
"verdict": "AGREE",
"optimal": true,
"path": [
5,
12,
5,
1,
4,
0,
3,
3
],
"optimal_because": "recorded-proven_optimal-yes-confirmed",
"verified_by": "official verifier, ok:true"
},
{
"id": "ac-08491",
"length": 8,
"source": "runs/best.tsv proven_optimal=yes",
"verdict": "AGREE",
"optimal": true,
"path": [
7,
4,
12,
12,
3,
1,
5,
5
],
"optimal_because": "recorded-proven_optimal-yes-confirmed",
"verified_by": "official verifier, ok:true"
},
{
"id": "ac-00742",
"length": 10,
"source": "runs/best.tsv proven_optimal=yes",
"verdict": "AGREE",
"optimal": true,
"path": [
1,
8,
4,
9,
3,
10,
8,
0,
2,
1
],
"optimal_because": "recorded-proven_optimal-yes-confirmed",
"verified_by": "official verifier, ok:true"
},
{
"id": "ac-01411",
"length": 11,
"source": "runs/best.tsv proven_optimal=yes",
"verdict": "AGREE",
"optimal": true,
"path": [
0,
8,
8,
11,
4,
2,
2,
9,
2,
10,
1
],
"optimal_because": "recorded-proven_optimal-yes-confirmed",
"verified_by": "official verifier, ok:true"
},
{
"id": "ac-04631",
"length": 11,
"source": "runs/best.tsv proven_optimal=yes",
"verdict": "AGREE",
"optimal": true,
"path": [
7,
12,
12,
5,
6,
3,
5,
0,
3,
3,
3
],
"optimal_because": "recorded-proven_optimal-yes-confirmed",
"verified_by": "official verifier, ok:true"
},
{
"id": "ac-01586",
"length": 13,
"source": "runs/best.tsv proven_optimal=yes",
"verdict": "AGREE",
"optimal": true,
"path": [
0,
7,
3,
7,
5,
6,
4,
2,
2,
2,
2,
2,
1
],
"optimal_because": "recorded-proven_optimal-yes-confirmed",
"verified_by": "official verifier, ok:true"
},
{
"id": "ac-03493",
"length": 13,
"source": "runs/best.tsv proven_optimal=yes",
"verdict": "AGREE",
"optimal": true,
"path": [
1,
4,
10,
4,
10,
12,
5,
6,
5,
2,
2,
2,
2
],
"optimal_because": "recorded-proven_optimal-yes-confirmed",
"verified_by": "official verifier, ok:true"
},
{
"id": "ac-03501",
"length": 13,
"source": "runs/best.tsv proven_optimal=yes",
"verdict": "AGREE",
"optimal": true,
"path": [
7,
4,
11,
4,
1,
4,
11,
4,
2,
2,
2,
2,
0
],
"optimal_because": "recorded-proven_optimal-yes-confirmed",
"verified_by": "official verifier, ok:true"
},
{
"id": "ac-04705",
"length": 13,
"source": "runs/best.tsv proven_optimal=yes",
"verdict": "AGREE",
"optimal": true,
"path": [
1,
2,
5,
8,
8,
8,
8,
8,
8,
8,
8,
4,
8
],
"optimal_because": "recorded-proven_optimal-yes-confirmed",
"verified_by": "official verifier, ok:true"
},
{
"id": "ac-07445",
"length": 13,
"source": "runs/best.tsv proven_optimal=yes",
"verdict": "AGREE",
"optimal": true,
"path": [
6,
4,
1,
12,
3,
12,
6,
2,
5,
6,
4,
2,
4
],
"optimal_because": "recorded-proven_optimal-yes-confirmed",
"verified_by": "official verifier, ok:true"
},
{
"id": "ac-00488",
"length": 14,
"source": "this re-proof (was proven_optimal=no)",
"verdict": "AGREE",
"optimal": true,
"path": [
7,
4,
0,
11,
2,
7,
5,
5,
5,
5,
5,
3,
1,
5
],
"optimal_because": "m3-lower-bound-14",
"verified_by": "official verifier, ok:true"
},
{
"id": "ac-00807",
"length": 14,
"source": "this re-proof (was proven_optimal=no)",
"verdict": "AGREE",
"optimal": true,
"path": [
1,
4,
10,
12,
12,
12,
12,
5,
6,
2,
2,
2,
2,
2
],
"optimal_because": "m3-lower-bound-14",
"verified_by": "official verifier, ok:true"
},
{
"id": "ac-00894",
"length": 14,
"source": "this re-proof (was proven_optimal=no)",
"verdict": "AGREE",
"optimal": true,
"path": [
1,
4,
10,
4,
10,
5,
12,
6,
5,
2,
2,
2,
2,
2
],
"optimal_because": "m3-lower-bound-14",
"verified_by": "official verifier, ok:true"
},
{
"id": "ac-01751",
"length": 14,
"source": "this re-proof (was proven_optimal=no)",
"verdict": "AGREE",
"optimal": true,
"path": [
7,
4,
12,
12,
12,
0,
12,
12,
6,
4,
2,
2,
2,
1
],
"optimal_because": "m3-lower-bound-14",
"verified_by": "official verifier, ok:true"
},
{
"id": "ac-01795",
"length": 14,
"source": "this re-proof (was proven_optimal=no)",
"verdict": "AGREE",
"optimal": true,
"path": [
1,
4,
10,
12,
12,
12,
5,
6,
2,
2,
2,
2,
2,
2
],
"optimal_because": "m3-lower-bound-14",
"verified_by": "official verifier, ok:true"
},
{
"id": "ac-01808",
"length": 14,
"source": "this re-proof (was proven_optimal=no)",
"verdict": "AGREE",
"optimal": true,
"path": [
5,
12,
12,
12,
12,
12,
12,
12,
12,
12,
4,
6,
3,
1
],
"optimal_because": "m3-lower-bound-14",
"verified_by": "official verifier, ok:true"
},
{
"id": "ac-02008",
"length": 14,
"source": "this re-proof (was proven_optimal=no)",
"verdict": "AGREE",
"optimal": true,
"path": [
1,
4,
11,
4,
0,
10,
4,
10,
4,
3,
3,
3,
3,
3
],
"optimal_because": "m3-lower-bound-14",
"verified_by": "official verifier, ok:true"
},
{
"id": "ac-02067",
"length": 14,
"source": "this re-proof (was proven_optimal=no)",
"verdict": "AGREE",
"optimal": true,
"path": [
7,
4,
12,
6,
5,
0,
2,
2,
2,
2,
2,
2,
2,
1
],
"optimal_because": "m3-lower-bound-14",
"verified_by": "official verifier, ok:true"
},
{
"id": "ac-02761",
"length": 14,
"source": "this re-proof (was proven_optimal=no)",
"verdict": "AGREE",
"optimal": true,
"path": [
10,
4,
1,
6,
4,
2,
2,
2,
2,
2,
2,
2,
2,
2
],
"optimal_because": "m3-lower-bound-14",
"verified_by": "official verifier, ok:true"
},
{
"id": "ac-03812",
"length": 14,
"source": "this re-proof (was proven_optimal=no)",
"verdict": "AGREE",
"optimal": true,
"path": [
7,
4,
12,
11,
4,
1,
4,
11,
4,
2,
2,
2,
2,
0
],
"optimal_because": "m3-lower-bound-14",
"verified_by": "official verifier, ok:true"
},
{
"id": "ac-04246",
"length": 14,
"source": "this re-proof (was proven_optimal=no)",
"verdict": "AGREE",
"optimal": true,
"path": [
7,
4,
12,
12,
12,
0,
12,
12,
12,
12,
6,
4,
2,
1
],
"optimal_because": "m3-lower-bound-14",
"verified_by": "official verifier, ok:true"
},
{
"id": "ac-05765",
"length": 14,
"source": "this re-proof (was proven_optimal=no)",
"verdict": "AGREE",
"optimal": true,
"path": [
1,
4,
10,
4,
10,
12,
5,
6,
5,
2,
2,
2,
2,
2
],
"optimal_because": "m3-lower-bound-14",
"verified_by": "official verifier, ok:true"
},
{
"id": "ac-06467",
"length": 14,
"source": "this re-proof (was proven_optimal=no)",
"verdict": "AGREE",
"optimal": true,
"path": [
7,
4,
12,
12,
12,
0,
6,
4,
2,
2,
2,
2,
2,
1
],
"optimal_because": "m3-lower-bound-14",
"verified_by": "official verifier, ok:true"
},
{
"id": "ac-06507",
"length": 14,
"source": "this re-proof (was proven_optimal=no)",
"verdict": "AGREE",
"optimal": true,
"path": [
7,
4,
11,
4,
1,
4,
11,
4,
2,
2,
2,
2,
2,
0
],
"optimal_because": "m3-lower-bound-14",
"verified_by": "official verifier, ok:true"
},
{
"id": "ac-06530",
"length": 14,
"source": "this re-proof (was proven_optimal=no)",
"verdict": "AGREE",
"optimal": true,
"path": [
5,
12,
12,
1,
11,
5,
12,
2,
5,
12,
4,
8,
8,
4
],
"optimal_because": "m3-lower-bound-14",
"verified_by": "official verifier, ok:true"
},
{
"id": "ac-07248",
"length": 14,
"source": "this re-proof (was proven_optimal=no)",
"verdict": "AGREE",
"optimal": true,
"path": [
1,
4,
10,
12,
12,
4,
10,
12,
5,
6,
5,
2,
2,
2
],
"optimal_because": "m3-lower-bound-14",
"verified_by": "official verifier, ok:true"
},
{
"id": "ac-07280",
"length": 14,
"source": "this re-proof (was proven_optimal=no)",
"verdict": "AGREE",
"optimal": true,
"path": [
7,
4,
12,
12,
0,
6,
4,
2,
2,
2,
2,
2,
2,
1
],
"optimal_because": "m3-lower-bound-14",
"verified_by": "official verifier, ok:true"
},
{
"id": "ac-08374",
"length": 14,
"source": "this re-proof (was proven_optimal=no)",
"verdict": "AGREE",
"optimal": true,
"path": [
1,
4,
10,
12,
12,
5,
6,
2,
2,
2,
2,
2,
2,
2
],
"optimal_because": "m3-lower-bound-14",
"verified_by": "official verifier, ok:true"
},
{
"id": "ac-08408",
"length": 14,
"source": "this re-proof (was proven_optimal=no)",
"verdict": "AGREE",
"optimal": true,
"path": [
1,
4,
10,
12,
4,
10,
12,
5,
6,
5,
2,
2,
2,
2
],
"optimal_because": "m3-lower-bound-14",
"verified_by": "official verifier, ok:true"
},
{
"id": "ac-09434",
"length": 14,
"source": "this re-proof (was proven_optimal=no)",
"verdict": "AGREE",
"optimal": true,
"path": [
7,
4,
12,
12,
12,
0,
12,
12,
12,
6,
4,
2,
2,
1
],
"optimal_because": "m3-lower-bound-14",
"verified_by": "official verifier, ok:true"
},
{
"id": "ac-09621",
"length": 14,
"source": "this re-proof (was proven_optimal=no)",
"verdict": "AGREE",
"optimal": true,
"path": [
1,
4,
10,
12,
12,
12,
12,
12,
12,
12,
5,
6,
2,
2
],
"optimal_because": "m3-lower-bound-14",
"verified_by": "official verifier, ok:true"
},
{
"id": "ac-09846",
"length": 14,
"source": "this re-proof (was proven_optimal=no)",
"verdict": "AGREE",
"optimal": true,
"path": [
0,
2,
5,
6,
4,
1,
3,
3,
3,
3,
3,
3,
3,
3
],
"optimal_because": "m3-lower-bound-14",
"verified_by": "official verifier, ok:true"
}
]
```

`optimal_because` has two values in that block: `recorded-proven_optimal-yes-confirmed` for the 10, and `m3-lower-bound-14` for the 22 that I newly proved.

## The single most useful thing

The most useful thing I found is that the empty-intersection test at radii (6, 7) is cheap and reusable, and it converts the 22 rows at length 14 from unproven to proved minimal without touching the engine, so the count of rows with a certified-minimal length should be reported as 32 rather than 10.
