# Today, 2026-11-06 05:03 UTC

Generated from the files on disk. Every exit code below is from running the official verifier on the exact bytes in this directory.

## Since the 4 November baseline

| measure | baseline | now | change |
|---|---:|---:|---:|
| ids held | 3426 | 6230 | +2804 |
| total moves | 1093561 | 1874082 | +780521 |
| median length | 249 | 143.5 | -105.5 |
| paths over 100 moves | 2975 | 4241 | +1266 |
| paths over 400 moves | 967 | 574 | -393 |

**Moves saved since 4 November: -780521 (-71.37% of 1093561).**

## Proven optimal

67 ids carry a path that exhaustive search proves shortest. For those no competitor can be shorter, so the best available result is a tie.

## Delta files, split by what can be proved

The per-id leaderboard targets are absent from this workspace, so the split asked for, strictly beats best versus matches best versus on an id no team has solved, cannot be computed. What can be proved is whether a line is a new id we did not hold at 15:08, or a strictly shorter path on one we did.

| file | lines | new ids | shorter paths |
|---|---:|---:|---:|
| `submission/delta/ac-01.txt` | 500 | 193 | 307 |
| `submission/delta/ac-02.txt` | 500 | 209 | 291 |
| `submission/delta/ac-03.txt` | 500 | 238 | 262 |
| `submission/delta/ac-04.txt` | 500 | 219 | 281 |
| `submission/delta/ac-05.txt` | 500 | 245 | 255 |
| `submission/delta/ac-06.txt` | 500 | 301 | 199 |
| `submission/delta/ac-07.txt` | 500 | 324 | 176 |
| `submission/delta/ac-08.txt` | 500 | 304 | 196 |
| `submission/delta/ac-09.txt` | 500 | 345 | 155 |
| `submission/delta/ac-10.txt` | 442 | 426 | 16 |

Totals: 2804 new ids and 2138 strictly shorter paths.

Expected points: not computable here. A point needs a path on an id no team has solved, or a path strictly shorter than the current best, and both facts live in the missing targets files. Every line above is verified by the official tool; how many would score is unknown until those files are supplied.

## Files to upload

| file | lines | bytes | sha256 (first 12) | verifier exit |
|---|---:|---:|---|---:|
| `submission/ac/part-01.txt` | 500 | 49328 | `a5cee75b3d18` | 0 |
| `submission/ac/part-02.txt` | 500 | 74388 | `a46c6b3f95e2` | 0 |
| `submission/ac/part-03.txt` | 500 | 93513 | `7a8f800a2eab` | 0 |
| `submission/ac/part-04.txt` | 500 | 112904 | `a3beae557c5d` | 0 |
| `submission/ac/part-05.txt` | 500 | 133763 | `719739832be5` | 0 |
| `submission/ac/part-06.txt` | 500 | 155705 | `81612e50e81c` | 0 |
| `submission/ac/part-07.txt` | 500 | 182258 | `26f78cfc9737` | 0 |
| `submission/ac/part-08.txt` | 500 | 216057 | `2d32ace48e42` | 0 |
| `submission/ac/part-09.txt` | 500 | 259427 | `6701c0729ae7` | 0 |
| `submission/ac/part-10.txt` | 500 | 314583 | `20f2de0bd152` | 0 |
| `submission/ac/part-11.txt` | 500 | 388415 | `fd74c828b362` | 0 |
| `submission/ac/part-12.txt` | 500 | 589829 | `e61f4cdc0b37` | 0 |
| `submission/ac/part-13.txt` | 230 | 2005668 | `48cff1fea552` | 0 |
| `submission/stable/part-01.txt` | 500 | 52824 | `d23474677485` | 0 |
| `submission/stable/part-02.txt` | 500 | 77884 | `1a108d68c573` | 0 |
| `submission/stable/part-03.txt` | 500 | 97009 | `d9eae09920cc` | 0 |
| `submission/stable/part-04.txt` | 500 | 116400 | `29543053be3e` | 0 |
| `submission/stable/part-05.txt` | 500 | 137259 | `57c5d5ee2e1c` | 0 |
| `submission/stable/part-06.txt` | 500 | 159201 | `1ab6214d577f` | 0 |
| `submission/stable/part-07.txt` | 500 | 185754 | `6932effe4383` | 0 |
| `submission/stable/part-08.txt` | 500 | 219553 | `aa5e976a60c9` | 0 |
| `submission/stable/part-09.txt` | 500 | 262923 | `a2d9f91a9412` | 0 |
| `submission/stable/part-10.txt` | 500 | 318079 | `888713fc3793` | 0 |
| `submission/stable/part-11.txt` | 500 | 391911 | `1c8d81eb6b9f` | 0 |
| `submission/stable/part-12.txt` | 500 | 593325 | `bc3792559606` | 0 |
| `submission/stable/part-13.txt` | 230 | 2007274 | `c7cd4a5a1d2c` | 0 |

All part files verify: **yes**.

