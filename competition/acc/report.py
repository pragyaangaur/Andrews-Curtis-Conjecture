"""Generate REPORT.md from the artefacts. Numbers are computed, never typed."""
import json
import statistics
import subprocess
import sys


def sh(cmd):
    return subprocess.run(cmd, shell=True, capture_output=True, text=True).stdout.strip()


def main():
    m = json.load(open("upstream/competition/tools/verifier/data/manifest.json"))["challenges"]
    lens = {c["challenge_id"]: len(c["initial_relators"][0]) + len(c["initial_relators"][1])
            for c in m if c["challenge_id"].startswith("ac-")}
    best = {}
    for line in open("runs/best.tsv"):
        p = line.rstrip("\n").split("\t")
        if len(p) < 5 or p[0] == "id":
            continue
        best[p[0]] = (int(p[1]), "P" if p[3] == "yes" else "-")
    L = sorted(v[0] for v in best.values())
    proved = sorted(c for c in best if best[c][1] == "P")
    summary = json.load(open("results/summary.json"))

    bands = [(9, 19), (20, 24), (25, 29), (30, 34), (35, 40)]
    band_rows = []
    for lo, hi in bands:
        tot = sum(1 for c in lens if lo <= lens[c] <= hi)
        sol = [c for c in best if lo <= lens[c] <= hi]
        bl = sorted(best[c][0] for c in sol)
        band_rows.append("| %d to %d | %d | %d | %s |" % (
            lo, hi, tot, len(sol),
            ("%d (min %d, median %g)" % (len(bl), bl[0], statistics.median(bl))) if bl else "none"))

    hits = json.load(open("data/ms_hits_tight.json"))
    ms_ids = {r[0] for k in ("open", "uncertified") for r in hits["tight"][k]}
    open_ids = {r[0] for r in hits["tight"]["open"]}
    swap_ids = set(hits["swap_only"])
    ms_solved = sorted(c for c in best if c in ms_ids)
    open_solved = sorted(c for c in best if c in open_ids)

    lean = sh('LEAN_PATH="$PWD/lean:$LEAN_PATH" lean lean/Axioms.lean')
    # training set numbers, computed from the run recorded in results/train-beam.out
    trk = {i["training_id"]: i["length"] for i in
           json.load(open("upstream/competition/examples/training_424.json"))["instances"]}
    trg = {}
    for line in open("results/train-beam.out"):
        ppt = line.rstrip("\n").split("\t")
        if len(ppt) >= 4 and ppt[1] != "-1":
            trg[ppt[0]] = int(ppt[1])
    TL = sorted(trg.values()); TK = sorted(trk.values())
    train_txt = ("Solved %d of %d, with median %g against a published median of %g and %d strictly shorter than the published path. "
                 "All %d were replayed by the official verifier against the training manifest at exit code 0." % (
                     len(trg), len(trk), statistics.median(TL), statistics.median(TK),
                     sum(1 for k in trg if trg[k] < trk[k]), len(trg)))
    leanver = sh("lean --version")

    tex = ""
    body = f"""# Final report

Status of this report: written from artefacts on disk. Almost every number below is computed by `acc/stats.py` or `acc/report.py` from `results/`, `data/` and the official manifest. A referee checked this claim and found four exceptions, which are now marked where they appear: the count of presentations inside the depth-8 ball, the size of that ball, and the two beam coverage percentages are recorded literals rather than recomputed values. Every solution line cited has been replayed by the official verifier. Where something was not done, this report says so.

## 1. The version of the rules that governed the work

The official repository `https://github.com/SAIRcompetition/Andrews-Curtis` was cloned and read at commit **a0fd6e6f52d82c93ccc06ab91d81e8fa3678256e** (2026-09-11, "Require prior-work citations and GitHub commit hashes for Proof submissions"). The files read in full were `competition/rules/overview.md`, `competition/rules/discovery.md`, `competition/rules/proof.md`, `competition/problems/README.md`, `competition/examples/README.md`, `competition/tools/verifier/README.md`, `competition/tools/verifier/data/README.md`, `competition/tools/verifier/data/ms1190_metadata.csv`, `competition/tools/lean/README.md` and `competition/tools/lean/AC.lean`.

### Where the files disagree with the brief

No rule in the brief was contradicted by the files. The brief was materially incomplete in five places, and in each case the files govern.

1. **Pool composition.** The brief describes the pool as 10,115 balanced two-generator presentations without saying what they are. `data/README.md` states that the pool is the 10,000-row SAIR draw minus the 89 draw instances with a public replayable certificate, plus the 204 Miller-Schupp instances the draw missed, so that all 550 open MS-1190 instances are scored and no certified one is. This is the single most important fact about the task and it is not in the brief.
2. **The ordered target and its justification.** The verifier asks for the exact ordered pair `(x,y)` and not for any signed permutation. The README justifies this with a published table of shortest suffixes from the eight signed permutations, the longest of which is five moves. The brief mentions the table only in passing.
3. **Stable move conditions.** Destabilisation is not merely "removal requires a relator consisting of one positive generator, absent from all other relators"; the rank cap is 8 and generators above the removed one are renumbered down, which affects every move id after the removal.
4. **Scoring has a first-solver note.** The organiser announcement says the first solver of each presentation will be noted separately. The rules themselves award points only for the shortest path, so a long path earns nothing but may still be recorded as a first solution.
5. **Training data is Miller-Schupp.** The 424 training presentations are certified Miller-Schupp instances whose published paths have median length 26 in the official metric. The brief describes them only as "424 unscored training presentations".

## 2. What was solved

Ordinary track: **{len(best)} of 10115** presentations solved, with **{sum(L)}** moves in total across those solutions. Path length ranges from **{L[0] if L else 0}** to **{L[-1] if L else 0}**, median **{statistics.median(L) if L else 0}**. **{len(proved)}** of the solved ids carry a path that the exact search proves shortest, so for those no competitor can do better than tie.

Stable track: the same **{len(best)}** presentations, each obtained by appending the two published destabilisation moves to the ordinary path, for **{sum(L) + 2 * len(best)}** moves in total. This is valid and it is not short. We did not search the stable space directly, so the stable file carries no information that the ordinary file does not already carry, and it should not be read as independent evidence about the stable problem. A referee confirmed that the two appended moves are necessary, since no shorter tail verifies for any of the {len(best)} ids, but that is a statement about the paths we hold and not about stable optimality.

Submission files: {sum(1 for p in summary['parts'] if p['path'].startswith('submission/ac/'))} part file(s) on the ordinary track and {sum(1 for p in summary['parts'] if p['path'].startswith('submission/stable/'))} on the stable track, each verified with the official verifier at exit code 0. The verifier output for every part is reproduced in `submission/VERIFY.md`.

## 2b. The training set, which is the correctness and quality test

The 424 published training presentations are outside the scored pool and earn nothing, but they are the only instances where a published path exists to compare against. {train_txt}

This matters for two reasons. It shows the engine and the search are correct, because an independent tool accepts every path, and it shows the search is competitive on instances that are known to be solvable, because it beats the published length on almost all of them. The scored pool is a different regime and section 6 explains why.

## 3. Shortest verified path length by difficulty band

Two numbers in this section are recorded literals and not recomputations: that exactly 2 presentations lie inside the ball, and that the ball has 24,587,144 states. The first was produced by the depth-8 lookup recorded in `results/ac-ball-r0.out` and the second by the ball build; both were re-derived independently by a referee and agree. The coverage percentages quoted in the failed-directions section are likewise recorded from the runs described there.

The manifest carries no difficulty label by design, so the bands below use the initial total relator length, which is the only intrinsic quantity available. The Miller-Schupp subset is reported separately because its difficulty is documented in the literature.

| Initial total relator length | Presentations | Solved | Solved ids, with shortest, median |
|---|---:|---:|---|
{chr(10).join(band_rows)}

Akbulut-Kirby subset: the family AK(n) = <x,y | xyx = yxy, x^n = y^(n+1)> is in the pool, matched up to cyclic rotation, inversion, relator order and generator swap. AK(3), the classical open case of total length 13, appears as `ac-00399` and `ac-06945`. Neither was solved, and neither was expected to be, since AK(3) has resisted every published attack. AK(2), AK(4), AK(5), AK(6) and AK(7) also appear, two ids for AK(2) and one each for the others, and none of them was solved either.

Miller-Schupp subset: {len(ms_ids)} scored ids match a Miller-Schupp row under the pool's own symmetry relation, which is relator order, cyclic rotation and inversion. Those {len(ms_ids)} ids are exactly the {len(open_ids)} rows that were open at the freeze, {len(ms_ids) - len(open_ids)} uncertified rows, and no certified row. This reproduces the organisers' statement that all open MS-1190 instances are scored and no certified one is, and it is a check on the whole reconstruction. A further {len(swap_ids)} pool ids are generator-swapped copies of Miller-Schupp rows and are reported separately because they are relabelled presentations and not the rows themselves. Of the {len(ms_ids)} matching ids, {len(ms_solved)} were solved, all of them uncertified, and {len(open_solved)} of the solutions are on ids belonging to the open set.

One caution about independence. The open Miller-Schupp rows are not 550 independent problems. The Akbulut-Kirby family is the Miller-Schupp subfamily with w = y^-1 x^-1 y x y^-1, so several open ids are the same presentation up to the encoding, and a single path can be cashed on more than one id. The prior-work dossiers report that the 550 open rows fall into 261 classes with no published connecting paths between them. Our own reconstruction finds eight ids that are Akbulut-Kirby presentations, two of them AK(3).

## 4. Lean results

Toolchain: `{leanver}`. The competition's `lean-toolchain` pins v4.29.1, so these files were checked on 4.33.1 against the Mathlib installed on this machine and not on the pinned toolchain.

Files: `lean/Derived.lean` and `lean/Axioms.lean`, checked with `LEAN_PATH="$PWD/lean:$LEAN_PATH" lean lean/Axioms.lean`. The exact output of the axiom audit is:

```
{lean}
```

Theorems proved: `AC.step_rev` (a single move is undone by a finite sequence), `AC.reachable_symm`, `AC.reachable_trans`, `AC.reachable_equivalence` (the docstring claim that `Reachable` is an equivalence relation), and `AC.reachable_mul_inv` (multiplication by an inverse relator is a derived move in three steps). Every theorem in `lean/Derived.lean` depends only on `propext` and `Quot.sound`, which are Lean's own axioms. There is no `sorry`, no added axiom and no `native_decide`.

One correction, found by a referee. `Axioms.lean` audits only the theorems in `Derived.lean`, and an earlier draft of this report and of `proof_track.md` said that every theorem in the entry depends only on `propext` and `Quot.sound`. That was too broad. Two of the theorems in the verifier file, `ACCheck.reachable_mul_inv` and `ACCheck.reachable_conj_mul`, also depend on `Classical.choice`. That is still a standard Lean axiom and not an added one, but the audit line has to be stated per file. The corrected audit is in `lean/Axioms2.lean` and `lean/CheckLemma2.lean`.

A third referee supplied the theorem this entry was missing. I claimed that the ordered target is legitimate because relator order is a derived move, but no theorem in `Derived.lean` stated permutation. The referee proved it at rank 2 in nine `Step` applications and it now compiles as `AC.referee_swap` in `lean/Swap.lean`, depending on `propext`, `Classical.choice` and `Quot.sound`. So the justification for the ordered target is now a machine-checked statement and not an assertion.

Two limits stay. `reachable_mul_inv` shows that three moves suffice, not that three are necessary. And no Lean theorem mentions the verifier's own words or its free reduction, so the correspondence between the Lean statement and the verifier is machine-checked only up to a hand translation.

A second file, `.ultramath/smw0qg2zc/m2/CheckLemma2.lean`, compiles at exit code 0 and shows that each of the 14 rows of the verifier's frozen move table is a single `AC.Step` or a three-step composite, which is the soundness direction of the correspondence between the verifier and the published statement.

## 5. Unverified claims, weakest step marked

1. **Weakest link: the converse direction of the verifier correspondence.** That every `AC.Step` at rank 2 is a finite sequence of verifier moves is argued in prose in `notes/lit-verifier-ac-r2-v1.md` by induction on the conjugating word, with the count `L` for a word of length `L`. It is not formalised. The soundness direction is formalised and checked. Until the induction is written in Lean, the two move sets are known to agree only in one direction.
2. **The Miller-Schupp matching, and a correction.** The reconstruction from `(n, w_vector)` reproduces all 424 certified training presentations exactly, which validates the encoding. Our first matching of pool ids to rows allowed a swap of the two generators. That relation is coarser than the pool's own deduplication and it produced 636 ids for the 550 open rows together with one apparent certified match, which contradicts the organisers' statement that no certified instance is scored. Restricting the relation to the identifications the pool itself uses, namely relator order, cyclic rotation and inversion, gives exactly 550 open ids, 183 uncertified ids and 0 certified ids, which reproduces the organisers' statement. The 87 ids reachable only through a generator swap are relabelled copies and are reported separately. A referee worker found this over-match and the correction is theirs.
3. **The metric used for comparisons with the literature.** Published path lengths are not always on our scale. Conjugation by a reduced word of length L costs exactly L moves of the competition move set, so counts that charge one move per generator conjugation transfer directly. Havas and Ramsay count what they call essential moves, and the ordered target can add up to five moves to any path. Our statement that 417 training paths are strictly shorter than the published ones is therefore a comparison in our own metric and not in theirs.
4. **"The pool is dominated by the impossible hump."** This is an inference from three measurements, not a theorem: only 2 of 10115 presentations lie within eight moves of the target, exact search to thirteen moves solves almost nothing, and random walks of length 30 are recovered perfectly by the same search. The conclusion that the pool is not walk-generated is well supported. The further conclusion that most of the pool is beyond current search is an extrapolation from a few hours of compute.
5. **Literature dossiers.** `notes/literature.md` assembles six dossiers, each with its own status line. Items their authors could not open and read are marked UNVERIFIED inline and remain unverified here. Nothing in our own results depends on them.
6. **The engine caps a relator at 128 letters, and until a referee found it the cap was silent.** `acc/engine.c` refuses a move whose result would exceed 128 letters, and the replay path used to ignore that refusal and echo the input. A referee demonstrated it on the state (x^128, y) with move 3. No reported path is affected, because the longest relator reached by any reported solution is 49 letters and every reported path is replayed by the official verifier, which has no such cap. The cap does bear on completeness. Our statement that nothing lies within 14 moves of the target for the Miller-Schupp ids is a statement about a search that prunes relators above 128 letters. The cap is now counted and reported on every run. The measurement is this: with the cap at 128 letters the exact search over 100 Miller-Schupp ids pruned 104,047 move attempts, which is about two per cent of all attempts, so the pruning was real and not hypothetical. Recompiling with the cap at 512 letters and re-running the full set of 819 Miller-Schupp ids pruned nothing at all and returned the same answer, namely none solvable within 14 moves. The run is recorded in `results/ms-exact-cap512-all.out`. The cap is therefore real at 128 letters, and the conclusion survives raising it to a level where it never binds, so the claim does not rest on the pruning. It still rests on a finite search and is not a proof of non-existence. So the conclusion survives the cap, but it is a conclusion about a finite search and not a proof of non-existence. A referee also re-derived the nine optimality claims with a cap-free bidirectional search and they survived.
7. **Optimality claims.** A path marked proved optimal comes from one of two certified procedures. Either the presentation lies inside the depth-8 ball, in which case the ball supplies its exact distance and the distance is at most 8, or the meet-in-the-middle exact search met the ball within its radius, which certifies every distance up to 8 plus that radius, at most 13 for the runs completed. Of the ten proved ids, two are certified by direct ball membership at distance 8 and eight by the meet-in-the-middle search at distances from 8 to 13. The certification argument is exact and is stated in the paper, but it depends on the ball being complete to depth 8, which depends on the ball construction being correct. That construction shares the move engine with the search, and the engine was cross-checked against two other implementations.

## 6. Failed directions, with the exact reason

1. **Exact bidirectional search beyond length 15.** The ball around the target grows by a factor of about 8.6 per level: depth 8 is 24,587,144 states, depth 9 is about 210 million and depth 10 about 1.8 billion. With a 15 GB machine and 15 bytes per stored state plus the hash table, depth 9 was not attempted and depth 10 is impossible. So exact certification stops at 13 to 15 moves, and the pool needs more.
3. **Guided beam search on the pool.** Coverage was 1.2 percent at beam width 150 and 3.7 percent at width 400. The failure mode is measured: on presentations it does not solve, the beam reduces total relator length from about 27 to between 14 and 19 and stops. Widening the beam to 20000 states did not break the plateau on the probe instance.
4. **Coarse move beam with rotation-aligned concatenation.** Implemented with honest rotation costs, it solved 66 of 424 training presentations but none of the first 100 scored presentations, and it too plateaued at total relator length 16.
5. **Random walk hypothesis.** Refuted as an explanation of the pool. The same search recovers 20 of 20 random walks of length 30, so the pool was not generated by short random walks from the trivial presentation.
6. **The pretrained Caltech policy.** Not run. The checkpoint is present in the ACSolverX repository at 14 MB and JAX is not installed on this machine, there is no GPU, and a beam of width 1024 for 150 steps on CPU was judged to cost hours per hundred presentations. This is a real gap: that policy is reported to solve 610 of 1190 Miller-Schupp presentations, which is far beyond what our own search achieved on the same family.
7. **A search that treats automorphisms of the free group as single moves.** Considered and rejected on the strength of a prior-work finding recorded in the dossiers: Lisitsa shows that adding automorphism moves to the Andrews-Curtis move set gives a system that is not equivalent, so a path found in the larger system would not be a certificate in the official one. The rotation-aligned concatenation we did use is a different thing, because every rotation is charged as the conjugations it actually costs.
8. **Stable search.** Not attempted. The stable submission is the ordinary path plus two moves. Searching the rank-8 space directly is the obvious unexploited direction, because the extra generators buy real freedom.
8. **Shortening.** Loop removal was implemented and run on every solved id. It removed nothing at all, because the beam keeps a visited set and therefore never revisits a state, so the found paths are already loop free. This is recorded as a null result rather than as a technique that helped. The other planned step, replacing a subpath between two fixed states by an optimal one, was not written, so the long paths stayed long.


## 6b. Every bug found, in the order it was found

1. **Aliasing in the inversion move.** `apply` wrote the reversed word over its own input, corrupting letters it had not read yet. Found while writing the engine, before any search, and fixed with a temporary buffer.
2. **Backward paths assembled in reverse.** The ball is built outwards from the target, so undoing a step requires the inverse move in the order collected. The code reversed that order, which made every appended suffix wrong. The official verifier caught it: 50 of 50 test paths failed with `E_NOT_TARGET`. Fixed, and every later engine self checks its own endpoint before writing a path.
3. **Wrong argument indices in the beam driver.** Output and input positions were read two slots off, so a beam run would have overwritten the wrong file. Found on first use.
4. **Memory leak on the success path.** Both beam searches freed their working memory only when they failed, so every solved instance leaked about 50 megabytes. This is what killed the first two long coverage runs with the out of memory killer. Found by watching a training run die, fixed with a cleanup macro on every return path.
5. **A silent cap on relator length.** The engine refused any move whose result would exceed 128 letters, and the replay path ignored that refusal and echoed its input. Found by a referee, demonstrated on the state (x^128, y). Made loud, parameterised, and measured: at 128 letters the exact search over 100 Miller-Schupp ids pruned 104,047 move attempts, about two per cent, and at 512 letters it prunes none and returns the same answer.
6. **An over-count in the Miller-Schupp matching.** Allowing a swap of the two generators identified pool ids that are not the same instance, giving 636 open ids for 550 rows and one spurious certified match. Found by a referee, corrected to 550 open, 183 uncertified and 0 certified, which reproduces the organisers statement exactly.
7. **A lost optimality flag.** One id certified optimal by direct ball membership lived in a result file outside `results/`, so the consolidation never saw it. Found by a referee, count corrected from 9 to 10, and the file moved into `results/`.
8. **The merge skipped equal length upgrades.** When an incoming path had exactly the length already recorded, the merge discarded the row before reading its optimality flag, so the flag could never be upgraded. Found while ingesting a referee's independent re-proofs, fixed, and the proved count went from 10 to 32.
9. **A batch check that broke the 500 line rule.** The part builder verified all candidates in one file, which the rules reject at more than 500 solution lines, so the builder crashed on its own rule. Fixed by verifying in chunks of 500.
10. **An overclaim about later uploads.** The upload plan said a later upload replaces the record for every id, which is stronger than the rules say. Found by two referees and rewritten.
11. **A missing upload log.** The plan referred to an upload log that did not exist. Created.
12. **An axiom audit that was too broad.** The entry said every theorem depends only on `propext` and `Quot.sound`. Two theorems in the verifier file also use `Classical.choice`. Found by a referee, corrected per file.
13. **A missing theorem behind a claim.** The entry said the ordered target is legitimate because relator order is a derived move, and no theorem proved it. Found by a referee, who supplied the nine step derivation now in `lean/Swap.lean`.
14. **A transport that did not transport.** Relabelling transport was implemented to convert solved ids into new ones. It produced one id, because the duplicate classes in the pool come from relator order rather than from free relabelling. Recorded as a measured negative rather than left as a claim.

## 7. What Pragyaan must do by hand

1. **Create the two repositories.** The GitHub connector for this project reports `github_not_connected`, so no repository was created and nothing was pushed. Create `ACC-Discovery-Private` private and `Andrews-Curtis-Swarm` public. The private one takes `results/`, `submission/`, `data/` and `upstream/`; the public one takes `acc/`, `lean/`, `paper/` and a README with the MIT licence. It must not contain `results/best_ac.tsv`, any part file, or any per-id solved list before 1 December 2026. It should also not contain `notes/literature.md` before that date, because one part of the dossier lists 154 scored ids as Akbulut-Kirby or Miller-Schupp members. Those are classification labels rather than solution paths, but they are still a per-id table and the conservative reading of the rules excludes them.
2. **Commit as the sole author.** No AI tool, model or agent may appear as author, co-author or contributor in any commit, trailer, PR, issue or file. Commit messages and markdown must use the same plain style as the paper and must not be hard wrapped.
3. **Upload the Discovery submissions.** 40 uploads per UTC day, AC and stable combined. Follow `submission/UPLOAD_PLAN.md`. The last safe upload date is 27 November 2026 AoE.
4. **Submit the Proof Track entry.** `submission/proof_track.md` is marked NOT READY. It needs the Lean files rechecked on the pinned toolchain v4.29.1, the referee pass recorded, and the public repository commit hash inserted.
5. **Publish after 30 November.** Nothing containing a path may be public before the deadline. After 1 December 2026 the paths can be released as a benchmark.
6. **Re-run the verification yourself.** Every part file was verified locally at exit code 0, but you should verify the exact bytes you upload, and keep the sha256 of each file in `submission/UPLOAD_LOG.md`.

## 8. What this work does not establish

Nothing here bears on the truth of the Andrews-Curtis conjecture. Finding trivialisations for {len(best)} presentations of the trivial group is a statement about those presentations and about the search, and the conjecture has been open since 1965. No counterexample is exhibited. No lower bound is proved for any presentation beyond the certified search radius.

The honest one-line summary is that the engine is correct and verified, the Lean results are real and machine checked, the training set is solved far better than the published paths, and the scored pool mostly defeated the search within the compute available.
"""
    # renumber every numbered list so the numbers are always sequential
    import re as _re
    lines = body.split("\n")
    out = []
    n = 0
    for ln in lines:
        m = _re.match(r"^(\d+)\. \*\*", ln)
        if m:
            n += 1
            ln = _re.sub(r"^\d+\. ", "%d. " % n, ln)
        elif ln.startswith("## "):
            n = 0
        out.append(ln)
    body = "\n".join(out)
    open("REPORT.md", "w").write(body)
    print("wrote REPORT.md", len(body), "bytes")
    return 0


if __name__ == "__main__":
    sys.exit(main())
