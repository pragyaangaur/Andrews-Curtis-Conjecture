# Proof Track entry

Conjecture: AC. Direction: partial results, proved. This is not a proof or a disproof of the Andrews-Curtis conjecture, and nothing below bears on its truth.

## Summary

Two results are machine checked in Lean 4 against the competition's own statement file. The first closes a gap in the official repository: the statement file allows a single move to conjugate a relator by an arbitrary element of the free group, while the scored verifier allows only conjugation by one generator letter, and until now the two move sets were known to agree in only one direction. The second turns the exponent-sum floor that the organisers' own search data suggests into a theorem, and shows that the absolute value of the exponent-matrix determinant is invariant along any path.

Both are small. Both are the kind of statement that is easy to believe and easy to get wrong, which is what a formal check is for.

## Result 1: the two move sets generate the same reachability relation at rank two

The official statement `AC.lean` defines `Step` with three constructors: invert a relator, multiply one relator by another with `i ≠ j`, and conjugate by any `w : FreeGroup (Fin n)`. The scored move set `ac-r2-v1` offers fourteen moves: two inversions, four multiplications by the other relator or its inverse, and eight conjugations by a generator letter or its inverse.

Soundness, that every one of the fourteen verifier moves is a single `Step` or a three step composite, was established earlier and is in `lean/CheckLemma2.lean`.

The converse is in `lean/Converse.lean`. Define `VStep` as the verifier's move relation at rank two, with four constructors: inversion, multiplication by the other relator, conjugation by a generator, and conjugation by the inverse of a generator. Then:

* `AC.conj_mul_eq` shows that conjugating by a product is conjugating by each factor in turn.
* `AC.conj_word_reachable` shows, by induction on the word using `FreeGroup.induction_on`, that conjugation by any element of the free group is a finite sequence of conjugations by generators and their inverses. This is the substantive step.
* `AC.step_to_vstep` shows that every single `Step` at rank two is a finite sequence of `VStep`s.
* `AC.reachable_to_vstep` extends that to arbitrary finite sequences.

Together with the earlier direction, this makes the correspondence between the published conjecture and the scored verifier exact at rank two, which is the only rank the competition scores. It also justifies the ordered target `(x, y)`, in the only sense that matters for scoring: relator order and inverse multiplication are derived moves, so a path to the unordered standard presentation can be turned into a path to the ordered one, and the shortfall is a bounded number of extra moves rather than an obstruction. What is proved is reachability, not that the two targets have equal distance.

## Result 2: the exponent-sum matrix and the determinant obstruction

Every `ac-r2-v1` move is a Tietze move, so it preserves the group presented. That classical fact is not itself formalised here. What `lean/Abelian.lean` proves is the computable form of it: the action of each move on the exponent-sum matrix, which is the image of the presentation in its abelianisation.

Map each word to its exponent-sum vector in `ℤ × ℤ`, the image of the abelianisation, using the free group's universal property. The two relators give a pair of integer vectors, and each kind of move acts on them in a fixed elementary way:

* `AC.exAdd_update_inv`, inversion negates the vector;
* `AC.exAdd_update_mul`, multiplying by the other relator adds the two vectors;
* `AC.exAdd_update_conj`, conjugation leaves the vector exactly as it was.

The determinant of the resulting matrix is therefore preserved by multiplication, negated by inversion, and untouched by conjugation. So its absolute value is invariant along any path (`AC.detm_natAbs_invariant`), and since the standard presentation has determinant one, a presentation whose determinant is not plus or minus one has no path to it at any length (`AC.no_trivialisation_of_det`).

This is an obstruction rather than a lower bound in the strict sense, and it is worth being precise about which it is. It rules out trivialisation for presentations with the wrong determinant. It gives no lower bound for presentations with the right one, because at that point it is satisfied by every path. The lower-bound use of the same matrix, as a search heuristic, depends on counting elementary row operations and is not formalised here.

## Result 3: the bridge to the verifier's free reduction

Earlier drafts of this entry had to concede that no Lean theorem mentioned the verifier's own word representation or its free reduction, so the link between the formal statement and the Python tool was a hand translation. `lean/FreeReduce.lean` closes that gap.

It models the verifier's `free_reduce` as the verifier actually defines it, a left-to-right stack loop on a list of signed generators, and proves `freeReduce_eq_foldl`, that the loop is exactly the left fold of a one-step function. It proves the output is freely reduced, and `freeReduce_eq_reduce` identifies the model with Mathlib's `FreeGroup.reduce`, so the model is not merely an implementation but the canonical normal form. `freeReduce_eq_iff` and insertion invariance follow as corollaries.

The link back to the verifier's own code is `IntWord.freeReduceInt_map`, which proves that the verifier's integer-word algorithm, decoded into signed letters, is exactly the model. That is the theorem which was missing.

On top of that, all fourteen rows of the move table are formalised as `applyMove`, and `RankTwo.applyMove_reachable` proves each one is `AC.Reachable` in the published statement after its internal free reductions, in one or three steps, lifted to whole paths by `RankTwo.path_reachable`. A real seven-move path from the training data is replayed by `decide` in `RankTwo.train0160_reachable`, and the official verifier accepts the same path.

The model was differential tested against the verifier's Python on one thousand words and two thousand evaluations with no mismatch. That test was run outside this repository and its output is not shipped here, so the claim rests on the run rather than on an artifact a reader can rerun; the Lean statements themselves are in the repository and are what the audit covers. Sixty theorems carry the file and there is no `sorry`.

## What is not established

Nothing here touches the conjecture. No counterexample is exhibited, no case resolved, and the abelian obstruction is vacuous on the competition's actual pool, whose presentations were chosen to have the right determinant.

One limit remains and it is a tooling limit rather than a mathematical one. The competition pins Lean v4.29.1. That toolchain installs on the build machine and the Mathlib-free core of the model compiles on it, but a full pinned build needs Mathlib, which requires a git fetch that the standing rules of this project forbid. The files here are therefore compiled on 4.33.1 against the Mathlib already present, and a reader on the pinned toolchain should recheck them.

## Evidence

| file | contents | theorems |
|---|---|---|
| `lean/AC.lean` | the published statement, reachability, the counterexample form | 7 |
| `lean/Converse.lean` | the converse direction | 4 |
| `lean/Abelian.lean` | exponent sums and the determinant | 20 |
| `lean/FreeReduce.lean` | the verifier's free reduction, bridged | 80 |
| `lean/CheckLemma2.lean` | verifier soundness, fourteen rows | 6 |
| `lean/Derived.lean` | equivalence relation, inverse multiplication | 7 |
| `lean/Swap.lean` | relator permutation in nine moves | 1 |

The counts are `theorem` declarations with comments stripped, 125 in total, which is exactly the number of names an independent audit printed with `#print axioms` in one file importing all seven.

Every theorem depends only on Lean's own axioms, `propext`, `Quot.sound` and in some cases `Classical.choice`. There is no `sorry`, no added axiom and no use of `native_decide`. The per-theorem audit is emitted by `lean/Axioms.lean`, `lean/Axioms2.lean` and the `#print axioms` lines at the foot of the other files; those cover 51 of the 125 names, and the remaining ones were printed by an audit file assembled for the independent review, whose 125 output lines name only those three axioms.

## Prior work

The statement of the conjecture and the framing used here are the competition organisers' own, in `competition/tools/lean/AC.lean` at commit `a0fd6e6f52d82c93ccc06ab91d81e8fa3678256e`. The verifier's move table and its conventions are from `competition/tools/verifier/README.md` at the same commit. The standard fact that Andrews-Curtis moves are Tietze moves, and that the exponent sum gives an abelian invariant, is classical and appears in any treatment of the conjecture, including the survey literature cited in the project's notes. No result of another competitor is used.

## Submission fields

The public repository link and its full commit hash are required by the track. The repository is `Andrews-Curtis-Swarm`; the commit hash must be inserted here after the files are committed, and the author of that commit is the team member, not any tool.
