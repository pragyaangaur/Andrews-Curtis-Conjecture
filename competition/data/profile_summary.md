# Pool profile

Status: computed from `upstream/competition/tools/verifier/data/manifest.json` at commit a0fd6e6f52d82c93ccc06ab91d81e8fa3678256e. Per-id data is in `data/profile.csv`.

Total scored presentations: 10115. Total relator length runs from 9 to 40 with mean 27.31 and median 28.

Every presentation has abelianised determinant plus or minus one, which is necessary for the presented group to be trivial. Counts: {1: 5126, -1: 4989}.

| family | ids | min length | median length | max length |
|---|---:|---:|---:|---:|
| ak-2 | 2 | 11 | 11 | 11 |
| ak-3 | 2 | 13 | 13 | 13 |
| ak-4 | 1 | 15 | 15 | 15 |
| ak-5 | 1 | 17 | 17 | 17 |
| ak-6 | 1 | 19 | 19 | 19 |
| ak-7 | 1 | 21 | 21 | 21 |
| draw | 9287 | 9 | 29 | 40 |
| ms-open | 550 | 14 | 21 | 25 |
| ms-swap-copy | 87 | 14 | 19 | 25 |
| ms-uncertified | 183 | 12 | 19 | 25 |

The family labels come from reconstructing the Miller-Schupp encoding `r0 = x^-1 y^n x y^-(n+1)`, `r1 = x w^-1` and the Akbulut-Kirby encoding `r0 = xyx(yxy)^-1`, `r1 = x^n y^-(n+1)`, and matching up to cyclic rotation, inversion, relator order and generator swap. The encoding reproduces all 424 certified training presentations exactly, which validates it. Labels are a guide and not an official classification.

The Akbulut-Kirby family is matched up to the same symmetries. In particular AK(3), the classical open case of total length 13, appears in the pool.

We did not compute symmetry classes under the automorphisms that preserve move counts, nor AC-equivalence classes between scored presentations. Both were in the plan and neither was done, so this profile stops at the per-id and per-family level.
