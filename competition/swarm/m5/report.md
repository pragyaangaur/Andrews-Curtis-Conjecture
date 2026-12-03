# Direction E — shortening the existing solution paths (member m5)

**Verdict: the existing paths carry real removable slack — 4860 of 62766 moves (7.74%) can be deleted without touching either endpoint, 196 of 295 ids improve, and all 295 rewritten paths are accepted by the official verifier (exit 0, `accepted: true`, 295/295 `ok`). The paths are state-simple, so none of this comes from loop removal; it comes from replacing locally suboptimal segments, and the wider the window the more it gives.**

## What I built (own code, no acc/)

- `ac.py` — my own `ac-r2-v1` move implementation read off `upstream/competition/tools/verifier/README.md`. `apply` vs an independently written `apply_ref` agree on 20000 random states x 14 moves (0 mismatches); `apply(apply(s,m), INV[m]) == s` on 5000 random states x 14 moves (0 failures). All 295 snapshot paths replay to the exact target `[[1],[2]]`.
- `shorten.py` (Python reference) and `shorten.c` (fast C, same semantics). One pass: for each window of `w` consecutive moves take its two endpoint states, run a forward BFS ball of radius `a = w/2` from the left endpoint and a backward ball of radius `b = w - a` from the right endpoint, and splice in the shortest meeting route when it is strictly shorter than `w`. Since `a + b = w`, every route of length `<= w-1` between the endpoints is found — exact for windows that size, not heuristic. Repeated until no window changes. Path endpoints are never touched.
- Cross-check: Python `w=6` and C `w=6` agree path-for-path on the sample both ran (e.g. ac-00150 79 -> 73). Both implementations independently had the same suffix-reconstruction bug at first; it showed up as an endpoint mismatch, was fixed in both, and is why every output is re-validated move-by-move with `val.py` before the verifier is called.

## Measured numbers

Snapshot used: `.ultramath/smw0ryshh/m5/best-snapshot.tsv`, md5 `406626a677d1381df750fbd319909268`, 295 rows, 62766 total moves (taken while the coverage run was still writing `runs/best.tsv`; the live file keeps growing, so these numbers are for that fixed snapshot).

- loop removal alone (repeated state on a path): **0 moves**. Every path is state-simple.
- `w=6` on all 295: 62766 -> 59434, **3332 saved (5.31%)**, 136 ids improved. 5m55s wall / 2m43s CPU.
- `w=8` on the 250 ids whose `w=6` length is <= 400 (22877 moves): 22877 -> 21349, **1528 saved (6.68%)** on those ids, 140 improved. 6m57s wall / 4m34s CPU.
- combined (`w=8` where computed, `w=6` elsewhere): **62766 -> 57906, 4860 saved (7.74%)**, **196 of 295 ids improved**.
- convergence: re-running `w=6` on already-`w=6`-shortened paths changes nothing (10/10 ids identical).
- slack by original length:

| original length | ids | before | after | saved | saved % | ids improved |
|---|---|---|---|---|---|---|
| <= 20 | 74 | 1092 | 1092 | 0 | 0.00% | 0 |
| 21-50 | 32 | 1045 | 998 | 47 | 4.50% | 11 |
| 51-150 | 104 | 10899 | 10235 | 664 | 6.09% | 102 |
| 151-400 | 36 | 8819 | 7715 | 1104 | 12.52% | 35 |
| > 400 | 49 | 40911 | 37866 | 3045 | 7.44% | 48 |

Biggest: ac-00174 1508->1335, ac-00147 1345->1181, ac-02660 1354->1195, ac-07706 1331->1176, ac-00028 1369->1225, ac-05149 376->240, ac-00083 444->310, ac-05197 1069->940, ac-00101 1055->934, ac-02587 1098->979, ac-05086 390->286, ac-07738 445->342.

The 74 ids at length <= 20 are untouched at `w <= 8`; none of the 10 rows marked `proven_optimal` changes.

## Exact commands and exit codes

Run from the project root; build and inputs live in `.ultramath/smw0ryshh/m5/`.

```
gcc -O2 -o shorten shorten.c                                  exit 0
python3 make_in.py                                            exit 0   # 295 rows, longest initial relator 26 letters
./shorten 6 12 < in.txt > out6.txt                            exit 0   5m55s wall
python3 val.py out6.txt                                       exit 0   validated 295 bad 0, saved 3332 (5.31%)
./shorten96 8 12 < in8.txt > out8.txt                         exit 0   6m57s wall
python3 val.py out8.txt                                       exit 0   validated 250 bad 0, saved 1528 (6.68%)
PYTHONPATH=upstream/competition/tools python3 -m verifier \
  --manifest upstream/competition/tools/verifier/data/manifest.json \
  --submission .ultramath/smw0ryshh/m5/sub_final.txt          exit 0   accepted true, 295/295 ok
```

Receipt: `swarm/m5/verdict-final.json`. Max `work` over the results is 24509 (limit 5,000,000), max length 1335 (limit 100,000).

`val.py` re-derives every state with `ac.py` and requires the terminal state to be exactly `[[1],[2]]` and the recorded length to match. Nothing here was accepted on the strength of the C code alone.

## Machine-readable results

- `swarm/m5/shortened-paths.tsv` — `id<TAB>before<TAB>after<TAB>path`, path as comma-separated `ac-r2-v1` move ids.
- `swarm/m5/submission-shortened.txt` — the same paths in verifier submission syntax (`ac-NNNNN: [...]`); this is the file that was verified.

## Caveats

- I ran on a fixed snapshot; `runs/best.tsv` has grown since. Re-run `./shorten96 8 12` on the final table before merging — the pass is a pure function of the input paths, so merging is "take the shorter of the two per id".
- The C build caps relator words at 96 letters (longest relator met on the real paths is 30). States that would exceed the cap are not expanded, so the pass can miss improvements; it cannot emit an invalid path, and every path was re-validated.
- `w=8` was run only on ids with `w=6` length <= 400. ac-00150 went 73 -> 54 at `w=8` after 79 -> 73 at `w=6`, so 7.74% is a lower bound for `w=8` everywhere.
- Not attempted: `w>=10` (a radius-5 ball is ~500k states, ~20x the radius-4 cost) and the commutation pass in `shorten.py` (implemented, not exercised — loop removal is identically zero here and the window pass dominates).

## The single most useful thing

The slack is systematically concentrated in the long paths: 0 moves removable from anything of length <= 20, but 12.5% and 7.4% of the 151-400 and >400 length bands, exactly where the coverage run's fallback solutions live — and widening the window from 6 to 8 recovered another 6.7% on paths already repaired to a `w=6` fixed point, so those long paths are not locally tight at all, and cheap post-processing on the hard instances buys more than the marginal search effort does.
