# Outer-class Nielsen transport: 461 new ids, and cost 9 and 10 are dead

**Verdict:** the registered question has a clean negative answer, since move cost 9 and move cost 10 add exactly zero ids on top of cost 8 and I measured that at two different search depths; the same machinery did take 461 previously unsolved ids, all 461 accepted by the official verifier with exit code 0, and the reason it took them is the larger path library plus short move prefixes on the candidate side, not the deeper automorphism ball.

## 1. What the registered direction asked, and what came back

The direction asked for Nielsen transport at verifier-move cost 9 and 10, indexing every state of every stored path in the current `runs/best.tsv`. I ran that and the honest cost curve is flat. Against a library of 5,734 paths, the ball of move cost at most 8 has 3,808 distinct outer classes and takes 56 previously unsolved ids in 22 seconds. The ball of move cost at most 10 has 15,328 distinct outer classes and takes the same 56 ids in 144 seconds. The two extra cost levels, which are 11,520 extra outer classes, added nothing. I repeated the measurement at prefix depth 1 and the answer was identical: cost at most 8 gave 272 ids, cost at most 10 gave 273, so 11,520 extra classes bought one id for 14 minutes of CPU. Cost 11 is not worth trying, and the same reasoning rules out every deeper level, because the class count grows like 15 times 2 to the cost while the yield has already collapsed.

The earlier run reported that its cost-8 orbit was closed, and it was right about the ball. It was wrong about the library. It swept against a frozen library of 4,515 paths and found no hits at all; the same test against 5,734 paths finds 56 ids. That is the swarm's thesis measured directly on this method.

## 2. Why 55,490 automorphisms are only 3,808 tests

This is the reusable part. Let canon be cyclic reduction followed by least rotation. If psi equals phi composed with an inner automorphism inn_c, then psi(r) equals phi(c) phi(r) phi(c) inverse, which is a conjugate of phi(r), so canon(psi(r)) equals canon(phi(r)). The transport test compares canon of the image against canon of a stored relator, so it depends only on the image of phi in Out(F2), which is GL(2,Z). The four cost-2 generators of the earlier ball are the two conjugations and their inverses, so all four are inner and all four have the identity matrix. Deleting them from any word leaves the outer class and cannot raise the move cost, so the minimum cost of an outer class over all automorphisms equals its minimum length in the six letters A, Ai, B, Bi, I, J.

The reduction is lossless and large. At cost at most 8 the automorphism ball has 55,490 elements mapping onto 3,808 outer classes, a factor of 14.6. At cost at most 10 the counts are 468,462 and 15,328, a factor of 30.6. I enumerate the outer classes directly by breadth-first search on the integer matrix, keep a parent pointer per class, and read the images off the parent word, so no automorphism is ever applied twice. `mball.c` prints `cost, word, image of x, image of y` per class, and `sweep2.c` reads that file. The class counts per level are 1, 6, 21, 58, 122, 240, 480, 960, 1920, 3840, 7680 for levels 0 to 10, which matches the independent count of distinct matrices inside the earlier automorphism ball.

## 3. Where the 461 ids came from

The automorphism ball alone was worth 56 ids. The rest came from two levers that the transport framework allows and that no earlier run used.

The first lever is a move prefix on the candidate side. If U becomes U prime after k moves, and U prime matches a stored state modulo an outer class, then U has a path, namely the k moves and then the transport path. Moves 6 to 13 conjugate a single relator, and canon is conjugation invariant, so those prefixes change nothing and only moves 0 to 5 need to be enumerated. Prefix enumeration is exhaustive and deduplicated by exact state, and the state counts grow by a factor of about 3.1 per level: 1, 6, 25, 94, 319, 986, 2885, 8216 for depths 0 to 7, the same for every candidate presentation.

The second lever is the conjugation constructor. Given two freely reduced conjugate words w and t, write w as f1 c1 f1 inverse and t as f2 c2 f2 inverse with c1 and c2 cyclically reduced, and c2 as r inverse c1 r for r the first k letters of c1. Then conjugating by g equal to f2 r inverse f1 inverse sends w to t, and conjugating by a word means applying its letters from the last to the first. This is a closed form with no search, and it also covers the case where a relator cyclically reduces to nothing, which the earlier build script refused; that refusal threw away 190 of 209 hits on one of my configurations.

## 4. Commands and exit codes

```
gcc -O2 -o mball mball.c                                            exit 0
gcc -O2 -pthread -o sweep2 sweep2.c                                 exit 0
./mball 8 .scratch/ballm_8.txt                                      exit 0   3808 outer classes
./mball 10 .scratch/ballm_10.txt                                    exit 0   15328 outer classes
./sweep2 <root> .scratch/ball_id.txt <out> 2 1                      exit 0   identity class only,
                                                                            5734 hits on 5734 solved
                                                                            ids, which validates the
                                                                            replay, the state index and
                                                                            the canonical index
./sweep2 <root> .scratch/ballm_8.txt <out> 3 0 1                    exit 0   prefix depth 1
python3 build2.py <root> <hits> <ball> <out>                        exit 0   builds and replays
PYTHONPATH=upstream/competition/tools python3 -m verifier \
  --manifest upstream/competition/tools/verifier/data/manifest.json \
  --submission .ultramath/smw48pfyf/m2/submission_m2.txt            exit 0
```

The verifier receipt is `.scratch/verdict_final.json` and reports `accepted: true`, 461 results, 461 with `ok: true`, 0 failures.

## 5. Ids taken per configuration, with cost

Wall and user times are on a four-core machine shared with five other members, three threads. "New" means ids not already held by me at that point, so the last column sums to 461. The wall column is the wall clock of the original run and it varies by a factor of two with the load on the machine, which rose and fell during the session; the two rows marked with an asterisk are the only two where I did not capture the user CPU of the original run, so their CPU figure comes from re-running the identical command against a library of the same size, and that re-run also returned no new ids.

| prefix depth | ball cost at most | outer classes | wall | user CPU | hits | new ids |
|---:|---:|---:|---:|---:|---:|---:|
| 0 | 8 | 3808 | 22 s | 11 s * | 88 | 56 |
| 0 | 10 | 15328 | 144 s | 66 s * | 89 | 0 |
| 1 | 8 | 3808 | 3 m 22 s | 1 m 46 s | 790 | 216 |
| 2 | 8 | 3808 | 19 m 27 s | 9 m 57 s | 421 | 116 |
| 3 | 4 | 208 | 2 m 24 s | 1 m 02 s | 159 | 34 |
| 4 | 2 | 28 | 52 s | 23 s | 147 | 0 |
| 4 | 4 | 208 | 6 m 52 s | 4 m 15 s | 209 | 0 |
| 5 | 2 | 28 | 2 m 18 s | 1 m 28 s | 15 | 0 |
| 7 | 2 | 28 | 40 m 20 s | 21 m 38 s | 1110 | 26 |
| 3 | 7 | 1888 | 20 m 51 s | 16 m 56 s | 25 | 10 |
| 2 | 6 | 928 | 2 m 03 s | 1 m 26 s | 3 | 2 |
| 1 | 10 | 15328 | 14 m 01 s | 10 m 54 s | 1 | 0 |
| 1 | 8, second pass | 3808 | 3 m 00 s | 1 m 40 s | 3 | 1 |

The single pass at prefix depth 1 and ball cost at most 8 is by far the best buy, at 216 ids for 1 m 46 s of CPU. Everything after it saturates quickly, and 69 of my own earlier paths were replaced by shorter ones as later configurations re-found the same id with a cheaper class.

## 6. What failed, plainly

Deeper move prefixes stop paying because the relator length grows and the library states are short. The depth-7 run cost 40 minutes and returned 26 ids, and I would not repeat it. Depth 5 and 6 were no better. Widening the ball past cost 8 never paid at any depth I tested.

I also wrote a second driver, `sweep3.c`, that does a hash deduplicated breadth-first search so it could reach prefix depth 7 or more. It crashes and it also reports hits whose prefix chain does not reproduce the matched state, so its hits are not trustworthy; the 26 ids I kept from it are only the ones that survive the exact replay in `build2.py`, and I mention it so that nobody reuses that file. `sweep2.c`, which enumerates prefixes into fixed arrays with an exact duplicate check, produced clean output on every configuration.

## 7. Deliverables

`submission_m2.txt` holds the 461 lines in submission grammar and is the machine-readable `id: [moves]` block, ready to merge as a file. It is 1,912,642 bytes, 461 lines, 777,142 moves in total, longest path 17,098 moves against the 100,000 limit, largest work 751,576 against the 5,000,000 limit, largest single relator length 237 letters against the 10,000 limit. The code is `mball.c`, `sweep2.c`, `build2.py` and `merge.py`. The private library snapshot with all 461 paths merged in, and the library I searched, is `.scratch/rf/runs/best.tsv` with 6,195 rows, of which 461 are mine. I never wrote to `runs/`, `results/`, `submission/` or `acc/`.

## 8. What I would do with another eight hours

I would stop widening the ball and start growing the library, because the two measurements in section 5 that matter both say the library is the binding constraint. Concretely, a second route into the same index: for each already stored path, also store every state of its reverse, read as a path from a state back to the initial presentation, which doubles the reachable state set for free and turns the transport into a two-sided match. Second, I would index the states by single canonical relator with a length and letter-sum prefilter, so a candidate state costs one hash probe instead of a full substitution of both relators; the current 0.4 microseconds per candidate and outer class is dominated by the substitution, so a factor of five on that step is a factor of five on every future sweep. Third, I would re-run the depth-1 and depth-2 passes whenever the shared library gains a few hundred paths, since the 4,515 to 5,734 jump was worth 56 ids and my own second pass on a 116 path growth was worth 1, which says the curve is steep somewhere in between and worth measuring properly.
