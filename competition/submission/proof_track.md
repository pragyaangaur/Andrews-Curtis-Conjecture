# Proof Track entry

Status: NOT READY. Two of the four conditions for a Proof Track submission are met and two are not. Do not submit this text until the conditions in the last section are met.

## Conjecture and direction

Conjecture: AC. Direction: proof of partial results, not a proof or disproof of the conjecture.

## What is established

The official problem statement in `AC.lean` proves that the ordinary Andrews-Curtis conjecture implies the stable one. It also uses two facts that appear only in docstrings and are not proved anywhere in the repository: that `Reachable` is an equivalence relation, and that multiplication by an inverse relator and permutation of relators are derived moves. The second of these is not a cosmetic remark. The Discovery Track requires a path to end at the ordered pair `(x, y)` and not at any signed permutation of it, and the official verifier's own README justifies that requirement with a published table of shortest suffixes from the eight signed permutations. That justification assumes relator order and inverse multiplication are harmless, which is exactly the unproved docstring claim.

Two Lean files, checked against the pinned `AC.lean` with the installed toolchain, establish the following.

1. Every single Andrews-Curtis move is undone by a finite sequence of moves. Inversion and conjugation are undone in one move. Right multiplication needs three, because the move set multiplies only by `R j` and never by `R j⁻¹`. The proof is `AC.step_rev`.
2. Consequently `Reachable` is symmetric, transitive and reflexive, so it is an equivalence relation on balanced presentations of a fixed rank. The proof is `AC.reachable_equivalence`. This is the docstring claim in `AC.lean` made into a theorem.
3. Multiplying a relator by the inverse of another relator is a derived move in exactly three steps. The proof is `AC.reachable_mul_inv`. This is the derived move the verifier needs and `AC.lean` only mentions.
4. Each of the 14 rows of the verifier's frozen move table `ac-r2-v1`, read as a transformation of the ordered pair of relators at rank 2, is a single `AC.Step` or a three-step composite. The proof is `ACCheck.reachable_inv`, `ACCheck.reachable_mul`, `ACCheck.reachable_conj` and `ACCheck.reachable_mul_inv`, together with the composition lemma `ACCheck.reachable_conj_mul` which shows that conjugation by a product of words is conjugation by each factor in turn. This is the direction of the correspondence that says every legal verifier move is a legal move of the published conjecture.

5. The two relators can be exchanged at rank 2 in nine steps. The proof is `AC.referee_swap` in `lean/Swap.lean`, and it was supplied by a referee after the first draft. Without it the claim that the ordered target is legitimate had no theorem behind it.

Taken together these five items say that the verifier's move set is sound with respect to the published statement at rank 2, and that the ordered target used for scoring is legitimate.

## What is not established

The converse direction, that every `AC.Step` at rank 2 is a finite sequence of verifier moves, is argued in `notes/lit-verifier-ac-r2-v1.md` but not formalised. In particular the case of conjugation by an arbitrary free-group word is only argued by induction on the word in prose, with the length count `L` given for a word of length `L`. Until that induction is written in Lean, the two move sets are known to agree only in the soundness direction.

Nothing in this entry says anything about the Andrews-Curtis conjecture itself. No counterexample is exhibited and no case is resolved.

## Evidence

The Lean source is `lean/Derived.lean`, `lean/CheckLemma2.lean` and `lean/Swap.lean`, with audits in `lean/Axioms.lean` and `lean/Axioms2.lean`. The exact compiler output, including the `#print axioms` audit, is reproduced in `REPORT.md`. Every theorem depends only on Lean's own axioms, with no `sorry`, no added axiom and no `native_decide`. The audit is per theorem: the theorems in `lean/Derived.lean` and the first three in `lean/CheckLemma2.lean` use `propext` and `Quot.sound`, while `ACCheck.reachable_mul_inv`, `ACCheck.reachable_conj_mul` and `AC.referee_swap` also use `Classical.choice`. An earlier draft of this file said that every theorem used only the first two, which was wrong and was caught by a referee.

Versions: Lean 4.33.1, commit 819816b2e0a3bf405af45ae5c7af2491d8f5bee6, against the Mathlib installed on this machine. The competition's `lean-toolchain` pins v4.29.1, so a reader on the pinned toolchain should recheck the files. The statement file used is `upstream/competition/tools/lean/AC.lean` at commit a0fd6e6f52d82c93ccc06ab91d81e8fa3678256e.

Prior work relied on: the statement and framing of the conjecture in `AC.lean`, the verifier move table in the official repository at the same commit, and the closure properties of Nielsen transformations used implicitly in every textbook treatment of Andrews-Curtis moves. The Docstring claims being proved are quoted from `AC.lean` itself.

## Why this is worth submitting

The competition scores the Discovery Track on paths that end at an ordered pair. A reader could reasonably ask whether the ordering restriction changes the problem. This entry answers that question with a machine-checked proof rather than an assertion, and it repairs two gaps in the published statement file. Both are small results, and both are of the kind that is easy to state and easy to get wrong, which is exactly what a formal check is for.

## Conditions before submitting

The entry may be marked ready only when all four hold.

1. The Lean files compile on the toolchain pinned by the competition, namely v4.29.1, not only on the 4.33.1 installed here. This is not yet done.
2. The three referees named in section 4 of the working instructions have checked the Lean statements against the prose and found no gap. A referee pass is in progress; its outcome is recorded in `REPORT.md`.
3. The public repository `Andrews-Curtis-Swarm` exists, contains `lean/Derived.lean`, `lean/CheckLemma2.lean` and `lean/Swap.lean`, and its full commit hash is recorded here. It does not exist yet, so the required commit hash cannot be given.
4. Pragyaan Gaur has read the text and confirms the sharing agreement and the citation list.

Until all four hold, this file is a draft and must not be submitted.
