# Upload log

One line per upload. Fill this in as you upload. Before every upload, re-run the official verifier on the exact file being sent and record the exit code and the sha256 of those bytes.

| UTC timestamp | file | solution lines | local verifier exit | sha256 of uploaded bytes | platform response |
|---|---|---:|---:|---|---|
| | `submission/ac/part-01.txt` | 222 | 0 | `eba5d31fc726dd6970984025ea8144366bb2e9174152f6c0cca393775ee7c8c9` | not uploaded |
| | `submission/stable/part-01.txt` | 222 | 0 | `b8421ed2d7cd84eff280e8dbe61274f7a8f8447e93874a0fb79310eab728e95d` | not uploaded |

The two hashes above were recomputed by the referee worker from the bytes on disk and agree with the local verifier receipts in `VERIFY.md`. Recompute them yourself before uploading, because the part files may have been rebuilt since.
