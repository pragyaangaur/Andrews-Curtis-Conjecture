# Report

This report covers the Discovery and Proof Track work. It is written from artefacts on disk and every number can be regenerated with the scripts named beside it.

## 1. What the leaderboard taught us

The first upload of fourteen part files, 3,426 ids on each track, was accepted in full and scored 0.0000 at rank 43 on AC and 41 on Stable AC. We match the best known length on 80 AC ids and 74 Stable AC ids, every one of those a tie, and on the remaining 3,346 ids another team holds a strictly shorter path.

The conclusion is unambiguous and it governs everything after this point. Coverage earns nothing under a rule that awards points only to the unique shortest path. An id solved at 200 moves is worth exactly as much as an id not solved at all. From here every change is judged by one number, how many moves it removes from ids we already hold.

## 2. Shortening, and how much it returned

Window repair replaces a block of `w` consecutive moves by the shortest route between the same two states, found by meet in the middle. The tool is a C implementation by a swarm member, run with a ladder of window widths and a bounded amount of slack, which lets the replacement drift slightly off the original endpoint and then be repaired by a later window.

| stage | total moves | median | over 100 moves | over 400 moves |
|---|---:|---:|---:|---:|
| baseline, 4 November | 1,093,561 | 249 | 2,975 | 967 |
| window repair w=10 on every path over 150 | 937,599 | 209 | 2,975 | 715 |
| window repair w=12 on every path over 400 | 879,611 | 209 | 2,975 | 512 |
| global splice | 804,944 | 187 | 2,857 | 443 |
| ladder 10,12,14 with two rounds, plus slack pass | 677,512 | 155 | 2,530 | 271 |
| global splice again | 648,599 | 149 | 2,448 | 230 |

That is **444,962 moves removed, 40.69 percent of the starting total**, on the same 3,426 ids. The number of paths over 400 moves fell from 967 to 230.

Two things made the difference. Slack is worth having: on the 500 longest paths a slack of 2 found 33 percent more savings than a slack of 0. And iteration is necessary, because each pass changes the states that later passes see, so a second ladder finds windows the first could not.

## 3. The global splice

Every recorded path is a walk to the target, so the union of all of them is a graph, and if two paths visit the same presentation then either can switch onto the other's tail there. One reverse breadth first search from the target over that union gives every visited presentation its exact distance using recorded moves only, and reconstruction follows any edge that decreases the distance.

This costs one pass over the union rather than one search per id. Repeated after each shortening pass it removed 74,667, then 26,137, then 28,913 moves, and it keeps paying because each pass creates states that later paths can use.

## 4. Two things that did not work, and why

Both were tried because they looked promising and both are recorded so that nobody repeats them.

**Re-solving long paths does not help.** The plan was to re-solve every path over 100 moves from scratch and keep whichever result is shorter. On a sample of 50 ids held at 150 to 400 moves, a beam of width 200 found nothing at depth 200, three ids at depth 400, and none of those three was shorter than the path we already had. The reason is that our existing paths came from the S-move beam, which is a stronger search than the plain beam over the fourteen moves, so re-running a weaker search on the same ids cannot improve them.

**Truncating through the target ball does not help.** The depth-8 ball contains 24,587,144 presentations with their exact distances to the target, so any path state inside it can be cut and replaced by the ball's own suffix. Run over all 3,426 paths it improved exactly none. The reason is that every path was already built by a search that stops the moment it enters the ball, so its tail is already a ball suffix and no earlier state is closer to the target than its index suggests.

## 5. Benchmark, and what the published training lengths actually are

The instrument is `bench/run.py`, which writes a row only when the official verifier accepts the path.

| method | training ids solved | median length | hard sample |
|---|---:|---:|---:|
| published baseline | 424 of 424 | 26 | not applicable |
| S-move beam, width 60, depth 40 | 424 of 424 | 32 | not applicable |
| best-first, admissible score | 353 of 424 | 13 | 0 of 200 |
| deep beam, width 200, depth 6400 | 424 of 424 | 14 | 32 of 200 |
| greedy with a growing cap | 389 of 424 | 165 | 0 of 200 |

The published training lengths are not a length baseline at all. They are the prototype twelve-move paths converted into the competition metric, and the conversion alone accounts for the ratio of 1.13 between the published median of 26 and the prototype median of 23. Nobody optimised them for length in our metric. Beating them therefore says nothing about the pool, and the useful comparison is against our own previous best.

Depth scaling is clean and does not saturate: on a fixed sample of 200 unsolved ids the deep beam solves 4, 8, 15 and 32 as depth goes 800, 1600, 3200 and 6400, at cost linear in depth. Width saturates, and two independent members found that separately.

## 6. Proof Track

Two results are machine checked in Lean 4 against the competition's own statement file, on toolchain 4.33.1 because v4.29.1 is not present on this machine.

**The two move sets agree at rank two.** The statement file allows a single move to conjugate by an arbitrary element of the free group, while the scored verifier allows only single generator letters. Soundness was already proved. `lean/Converse.lean` proves the converse: conjugation by a product is conjugation by each factor, so by induction on the word every published move is a finite sequence of verifier moves. The correspondence is therefore exact at rank two, which is the only rank scored, and the ordered target loses nothing.

**The exponent-sum determinant is invariant.** `lean/Abelian.lean` proves that conjugation leaves the exponent-sum vector of a relator exactly fixed, that inversion negates it, and that multiplication adds the other relator's vector. It follows that the absolute value of the exponent-matrix determinant is unchanged along any path, so a presentation whose determinant is not plus or minus one admits no trivialisation at any length.

Every theorem depends only on `propext`, `Quot.sound` and, for some, `Classical.choice`. There is no `sorry`, no added axiom and no `native_decide`.

The honest limit is that no Lean theorem mentions the verifier's own word representation or its free reduction, so the bridge between the formal statement and the Python verifier is a hand translation checked move by move, not a formalisation of the verifier. That is the weakest link and it is a separate piece of work.

## 7. Bugs found

1. **The silent relator cap.** The engine truncates relators at 128 letters and says nothing, so it can emit a path whose intermediate relators exceed the competition's 10,000-letter limit while believing it reached the target. Ninety-nine such rows were in the table. They never entered a submission, because the part builder replays every line with the official verifier, but the headline count was inflated until a referee caught one instance. The table is now filtered by the official verifier itself on every merge.
2. **Reading a file that is still being written.** The merge read result files to end of file, so a run appending to its output made the read loop never finish. It now reads only the bytes present when the file was opened.
3. **A fixed buffer in the splice.** The splice wrote reduced words into a 96-letter buffer, so it segfaulted on the first path long enough to overflow it. The buffer is 512 letters and an overflow stops that walk cleanly.
4. **The S-move rotated the wrong way,** so the cyclic reduction loop never terminated and the program crashed. Conjugation by the first letter rotates a word right, not left.
5. **The canonical form rotated before cyclically reducing,** which can create a letter adjacent to its inverse across the wrap point. Ten percent of expansions were wrong until the order was fixed.
6. **The merge's slow path was killed under memory pressure.** The fast path plus the official verifier filter is both cheaper and stricter.

Six of the seven were found by an independent checker rather than by the code that produced them.

## 8. What is worth doing next

Shortening still has room, because the tail is still there: 230 paths remain above 400 moves and the median is 149. The two levers that have actually paid are wider windows with slack and repeated splice after each pass, and both should be run again until a pass returns nothing.

Beyond that, the only way to win ids is to be strictly shorter than every other team, and we do not know their length. What we do know is that we are starting from a much better position than at the first upload, having removed 40.69 percent of our own moves.
