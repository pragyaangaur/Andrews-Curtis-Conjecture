# Upload plan

This plan covers the Discovery Track only. It assumes the files under `submission/ac/` and `submission/stable/` have all passed the official verifier locally, and that nothing here has been uploaded yet.

## The hard limits that shape the plan

The deadline is 30 November 2026, end of day AoE, which is 1 December 2026 at 11:59 UTC. A team may upload 40 submissions per UTC day, counting AC and Stable AC together. One submission file may contain at most 500 solution lines, including repeated ids and skipped lines, and at most 10,000,000 bytes. A structurally accepted upload consumes one of the 40 even if every solution in it fails. A structural rejection does not consume one.

## Order of upload

The parts are already ordered by expected points. Inside each part, solutions appear in this order: first the ids where our path is proved optimal by exhaustive search, shortest first, because nobody can beat a proved optimum and a tie is the best we can do; then every remaining id by increasing path length, because a shorter path is more likely to survive being overtaken.

Upload order across days:

1. Day one, first upload: the single strongest AC part, that is `submission/ac/part-01.txt`. Take the AC leaderboard seriously first, because AC is the primary problem and our proved-optimal paths are concentrated there.
2. Day one, second upload: the matching `submission/stable/part-01.txt`. The Stable AC leaderboard is scored separately and the same presentations appear there, so the two uploads cover both leaderboards with the same work.
3. Day two onward: upload one further AC part and its Stable AC twin per day, in part order, until every part has been uploaded once. With the current file sizes this takes one day.
4. After the first pass, stop uploading unless a part has been rebuilt with a strictly shorter path for at least one id. Each rebuild is one AC upload and one Stable AC upload.

This leaves the great majority of the daily quota unused every day. That is deliberate. The quota is per day and does not carry over, so the plan spends a small amount early and keeps most of it for the last week, when shortening work is most likely to pay.

## Last safe upload date

Treat 27 November 2026 AoE as the last safe upload date, which is three days before the deadline. Two reasons. First, the platform verifies after upload and the rules say verification may finish later than the deadline, so a file that arrives on 30 November is accepted but leaves no time to react if something is wrong. Second, an upload can be structurally rejected for a reason nobody predicted, for example a byte limit or an encoding surprise, and a rejected upload cannot be diagnosed and replaced on the final day.

Upload nothing at all after 27 November 2026 AoE unless a part has already been verified locally in exactly the bytes that will be sent.

## Rule for re-uploading shorter paths

The rules say that a shorter selected solution replaces the previous record and that later uploads may improve your team's record, which reads as monotone improvement: the record for an id is the shortest path the team has had accepted, so a later upload can improve it and cannot make it worse. That reading is not stated in one sentence anywhere in the rules, and I could not test it locally. The safe behaviour follows from it either way, namely to send a complete part and never a patch, so that the outcome is the same under both readings. If an id is absent from a later file, treat it as unknown whether its earlier record stands, and do not rely on omission.

Re-upload a part only when all of the following hold.

1. At least one id in that part has a strictly shorter verified path than the one already uploaded, and the improvement is at least one move.
2. The rebuilt part has been re-verified as a whole with the official verifier and returns exit code 0.
3. The part still contains every id it contained before, so that no earlier record is lost by omission.

Never re-upload a part to fix a comment, to change formatting, or to add an id that was previously absent. Adding coverage is worth one upload only if the new ids are likely to be uniquely shortest, which for this pool they are not.

## Bookkeeping

Keep a single log file, `submission/UPLOAD_LOG.md`, with one line per upload: UTC timestamp, file name, number of solution lines, exit code of the local verification, and the sha256 of the exact bytes uploaded. Before every upload, re-run the official verifier on the exact file being sent and paste the exit code into the log. If the byte hash does not match the tested file, do not upload.
