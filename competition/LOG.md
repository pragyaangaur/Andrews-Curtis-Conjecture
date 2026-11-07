# Log

## 4 November 2026, morning: coverage

Coverage rose from 1,354 ids to 3,426 of 10,115, with 32 proved optimal.

The lever was the S-move port, which canonicalises each relator to its least cyclic rotation and so collapses the conjugation freedom that a plain beam wastes its effort on. On a hard 500-id sample it took the solve rate from about five percent to seventeen percent, and it solved all 424 training ids in under a second.

Replaying the public certificate artifact gave twenty-one new ids and thirty-five shorter paths for no search at all, and a late ingest recovered three more ids.

The failure that mattered was a silent cap: the engine truncates relators at 128 letters, so it emitted 99 paths whose intermediate relators exceed the competition's 10,000-letter limit. They never entered a submission, because the part builder replays every line with the official verifier, but the headline count was inflated until a referee caught one instance by hand.

## 4 November 2026, evening: shortening after the first upload

The first upload was accepted in full, all fourteen part files, 3,426 ids on each track. It scored 0.0000 at rank 43 on AC and 41 on Stable AC. We tie the best known length on 80 AC ids and 74 Stable AC ids, and on the other 3,346 an opponent holds a strictly shorter path. Coverage at our lengths is therefore worth nothing, and every decision after this point is judged by how many moves it removes from ids we already hold.

Shortening removed 504,084 moves, 46.10 percent of the 1,093,561 held at the start, on the same 3,426 ids. Median path length fell from 249 to 133, paths over 100 moves from 2,975 to 2,252, and paths over 400 moves from 967 to 170.

What worked. Window repair with a ladder of widths 10, 12 and 14, two rounds per invocation, and a slack of 2 that lets a replacement drift slightly off the endpoint before a later window repairs it. Slack alone was worth 33 percent more savings than slack 0 on the longest paths. Iteration is necessary rather than optional, because each pass changes the states that later passes see, so one pass leaves most of the available saving behind. The global splice after every pass kept paying, removing 74,667, then 26,137, then 28,913, then 8,156 moves as the paths it walks over got shorter.

What failed. Re-solving long paths from scratch, because the existing paths came from a stronger search than the one being rerun, so the rerun found nothing shorter on any of 50 ids tested. Truncating path states through the depth-8 ball, which improved exactly none of 3,426 paths, because every path already ends with a ball suffix.

Proof Track started. The converse of verifier soundness is proved: every published move at rank two is a finite sequence of verifier moves, so the two move sets agree exactly at the scored rank, which is what makes the ordered target legitimate. The exponent-sum determinant is proved invariant, so a presentation whose determinant is not plus or minus one admits no trivialisation at any length. Fifteen theorems audited, standard Lean axioms only, no `sorry`.

Bugs. A fixed 96-letter buffer in the splice that segfaulted on the first path long enough to overflow it. The merge reading result files that were still being appended to, which made it hang for ten minutes at a time. Earlier in the day, the silent relator cap, now closed by filtering the table through the official verifier on every merge.
