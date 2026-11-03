# The 14-move verifier ac-r2-v1 induces exactly the rank-2 Andrews-Curtis reachability relation

Status: PARTLY VERIFIED

## Scope and standard of evidence

This note proves both inclusions between the frozen verifier move set `ac-r2-v1` and the relation `AC.Step` of `upstream/competition/tools/lean/AC.lean`, at rank 2. The proof is complete on paper. The finitely many atomic facts it uses are also machine-checked exhaustively over bounded boxes, and randomly beyond them, against the shipped verifier, and the statements of Lemma 2 and the two-letter case of Lemma 3 are checked in Lean 4 (Section 3). The full equivalence is not formalized end to end, and one question (minimality of the conjugation cost, Section 9 (b)) is left open and marked. That is why the status is PARTLY VERIFIED rather than VERIFIED.

Sources, all read at upstream commit a0fd6e6f52d82c93ccc06ab91d81e8fa3678256e: `upstream/competition/tools/lean/AC.lean`, `upstream/competition/tools/lean/README.md`, `upstream/competition/rules/proof.md`, `upstream/competition/tools/verifier/README.md`, `upstream/competition/tools/verifier/core.py`, `upstream/competition/tools/verifier/specs.py`, `upstream/competition/tools/verifier/stable_core.py`, `upstream/competition/tools/verifier/data/README.md`, `upstream/competition/tools/verifier/data/move_spec.json`, `upstream/competition/tools/verifier/data/manifest.json`. The repository is https://github.com/SAIRcompetition/Andrews-Curtis.

The machine checks are the file `.ultramath/smw0qg2zc/m2/verifier_equiv_check.py`, run with python3 against the installed verifier package; Section 10 quotes the output verbatim.

## 1. The two relations

Fix the free group $F_2 = \langle x, y\rangle$ and encode letters as integers: $x = 1$, $x^{-1} = -1$, $y = 2$, $y^{-1} = -2$, as in `upstream/competition/tools/verifier/data/README.md` and `core.py`. A verifier state is an ordered pair $(r_0, r_1)$ of freely reduced words over these letters; `core.apply_move` always returns a reduced pair.

Write $[w] \in F_2$ for the element represented by a word $w$, and $\mathrm{enc}(r_0,r_1) = ([r_0],[r_1])$.

On the Lean side, with $n = 2$, `AC.Relators 2` is the type $\mathrm{Fin}\,2 \to F_2$; `AC.standard 2` is the function $i \mapsto$ `FreeGroup.of` $i$, that is $(x, y)$, matching the verifier target `[[1],[2]]` exactly and in order. `AC.Step` has three constructors:

- `Step.inv R i`: replace $R_i$ by $R_i^{-1}$.
- `Step.mulRight R i j h` with $h : i \neq j$: replace $R_i$ by $R_i R_j$.
- `Step.conj R i w` for any $w \in F_2$: replace $R_i$ by $w R_i w^{-1}$.

`AC.Reachable` is `Relation.ReflTransGen AC.Step`, the reflexive transitive closure. The comment in `AC.lean` states that the conjugator ranges over the whole free group and that the `i ≠ j` guard excludes squaring a relator, which need not preserve the presented group.

The verifier relation $V$ on reduced pairs is the one implemented in `core.py`: a finite sequence of the 14 moves of the frozen table, with the single left-fold stack reduction `free_reduce` applied after every move.

Theorem (rank 2). For all reduced pairs $r, s$: $V(r,s)$ holds if and only if $\mathrm{Reachable}\,(\mathrm{enc}\,r)\,(\mathrm{enc}\,s)$ holds.

Sections 2 to 6 prove this. Sections 7 to 9 discuss the two restrictions, higher rank, the official limits, and the literature.

## 2. Lemma 1: free reduction is the free-group normal form

`core.free_reduce` scans left to right, cancelling a letter against the top of the output stack when the two are inverse. Its docstring claims it is deterministic and idempotent and equals full reduction for any input. That is correct: the stack is reduced at every stage and each pop or push preserves the group element, so the output is a reduced word in the class of the input, and by the normal form theorem for free groups it is the unique one (https://en.wikipedia.org/wiki/Normal_form_for_free_groups_and_free_product_of_groups). Three consequences are used below:

(i) $\mathrm{enc}$ is a bijection from reduced pairs to $F_2^2$, so a statement about group elements is a statement about verifier states.
(ii) $[\texttt{free\_reduce}(w)] = [w]$, so wrapping a move in free reduction changes no element.
(iii) $[\texttt{invert}(w)] = [w]^{-1}$, and `invert` of a reduced word is reduced without any further reduction, which is why `apply_move` does not call `free_reduce` on moves 0 and 1.

Machine check A verifies that `free_reduce` is idempotent, agrees with naive repeated cancellation, and commutes with `invert` on all reduced words of length at most 7 over the 4 letters, and on 20,000 random words over 6 letters of length at most 13. Check B verifies that `INVERSE_MOVE` is an involution and that move $m$ followed by `INVERSE_MOVE[m]` is the identity on all 2,809 states with relators of length at most 3.

## 3. Lemma 2: every verifier move is one or three AC steps

Read the table from `core.py` and `upstream/competition/tools/verifier/README.md`. The third column is a sequence of `AC.Step` moves with the same effect on the encoded state, and the fourth column is its length.

| verifier move | effect | `AC.Step` decomposition | steps |
|---|---|---:|---:|
| 0 | $r_0 \mapsto r_0^{-1}$ | `inv 0` | 1 |
| 1 | $r_1 \mapsto r_1^{-1}$ | `inv 1` | 1 |
| 2 | $r_0 \mapsto r_0 r_1$ | `mulRight 0 1` | 1 |
| 3 | $r_0 \mapsto r_0 r_1^{-1}$ | `inv 1`; `mulRight 0 1`; `inv 1` | 3 |
| 4 | $r_1 \mapsto r_1 r_0$ | `mulRight 1 0` | 1 |
| 5 | $r_1 \mapsto r_1 r_0^{-1}$ | `inv 0`; `mulRight 1 0`; `inv 0` | 3 |
| 6 to 9 | $r_0 \mapsto g r_0 g^{-1}$, $g \in \{x, x^{-1}, y, y^{-1}\}$ | `conj 0` at $g$ | 1 |
| 10 to 13 | $r_1 \mapsto g r_1 g^{-1}$, $g \in \{x, x^{-1}, y, y^{-1}\}$ | `conj 1` at $g$ | 1 |

Proof. Rows 0, 1, 2, 4 and 6 to 13 are the three constructors read off directly. For row 2, $i = 0$, $j = 1$ and $0 \neq 1$ holds in `Fin 2`; for row 4 the indices are swapped. For rows 6 to 13 the verifier's single generator letter is a legitimate conjugator $w$ in `Step.conj`, and the verifier's first component after move 6 is `free_reduce((1,) + r0 + (-1,))`, whose class is $x R_0 x^{-1}$ by Lemma 1 (ii).

Rows 3 and 5 are the only interesting ones. Take row 3. First apply `Step.inv 1`: the state becomes $(R_0, R_1^{-1})$. Then apply `Step.mulRight 0 1`, which is legal because $0 \neq 1$: the state becomes $(R_0 R_1^{-1}, R_1^{-1})$. Then apply `Step.inv 1` again: the state is $(R_0 R_1^{-1}, R_1)$, which differs from the original state only at index 0, as required. Row 5 is the same argument with the roles of 0 and 1 exchanged and `Step.inv 0` used twice. Neither row is a single `Step` in general: the only constructor that changes $R_0$ without conjugating is `mulRight 0 j` with $j = 1$, which multiplies by $R_1$ and not by $R_1^{-1}$, and `inv 1` does not make $R_1^{-1}$ available as a relator to multiply by. Machine check C confirms all 14 rows on all 2,809 states whose two relators have length at most 3.

Remark. Lemma 2 gives $V \subseteq \mathrm{Reachable}$ after closing under composition, and it gives a cost bound: a verifier path of length $m$ becomes a `Step` path of length $m + 2k$, where $k$ is the number of moves in it equal to 3 or 5, so at most $3m$.

### Lean check of Lemma 2

The file `.ultramath/smw0qg2zc/m2/CheckLemma2.lean` formalizes the statements of Lemma 2 and the two-letter case of Lemma 3 in Lean 4, and the installed kernel accepts them with no `sorry`. It imports `AC`, a byte-identical copy of `upstream/competition/tools/lean/AC.lean` at the commit above placed in the same directory so that `import AC` resolves, plus Mathlib. The five theorems and their printed types:

```text
reachable_inv : ∀ (R : Relators 2) (i : Fin 2), Reachable R (Function.update R i (R i)⁻¹)
reachable_mul : ∀ (R : Relators 2) (i j : Fin 2), i ≠ j → Reachable R (Function.update R i (R i * R j))
reachable_conj : ∀ (R : Relators 2) (i : Fin 2) (w : Word 2), Reachable R (Function.update R i (w * R i * w⁻¹))
reachable_mul_inv : ∀ (R : Relators 2) (i j : Fin 2), i ≠ j → Reachable R (Function.update R i (R i * (R j)⁻¹))
reachable_conj_mul : ∀ (R : Relators 2) (i : Fin 2) (a b : Word 2), Reachable R (Function.update R i (a * b * R i * (a * b)⁻¹))
```

The first three are one `Step` each. The fourth is the three-step composite that proves rows 3 and 5 of the table, and its proof is the only place where `i ≠ j` is used inside Lean (`Step.mulRight` requires it, and the final state equality needs `i ≠ j` to commute two `Function.update`s). The fifth is the two-letter case of the conjugation expansion in Section 4, proved from `Function.update_idem` and the group identity `(a*b) * r * (a*b)⁻¹ = a * (b * r * b⁻¹) * a⁻¹`. Together the five cover all 14 move ids: moves 0 and 1 are the first at the two indices, moves 2 and 4 are the second at (0,1) and (1,0), moves 3 and 5 are the fourth at (0,1) and (1,0), and moves 6 to 13 are the third at the two indices with $w$ one of $x$, $x^{-1}$, $y$, $y^{-1}$.

Commands and versions: `lean -o AC.olean AC.lean` then `LEAN_PATH=$PWD:$LEAN_PATH lean CheckLemma2.lean`, both with exit code 0. The toolchain is Lean 4.33.1 (commit 819816b2e0a3bf405af45ae5c7af2491d8f5bee6) with the Mathlib installed at /opt/mathlib, whose own `lean-toolchain` is `leanprover/lean4:v4.33.1`. The official pin in `upstream/competition/tools/lean/lean-toolchain` is Lean 4.29.1, with Mathlib `5e932f97dd25535344f80f9dd8da3aab83df0fe6` per `upstream/competition/tools/lean/README.md`, so this check ran on a newer toolchain than the pin. The API used is stable, but the check was not re-run under the pinned version, and that residue is UNVERIFIED.

What is not formalized: the induction over paths that turns these one-step statements into the two inclusions of Section 5, and the letter-by-letter induction over a general reduced word in Lemma 3.

## 4. Lemma 3: every AC step is a verifier path, and the exact conjugation cost

| `AC.Step` | verifier moves | count |
|---|---|---:|
| `inv i` | move 0 if $i = 0$, move 1 if $i = 1$ | 1 |
| `mulRight i j h`, $h : i \neq j$ | move 2 if $(i,j) = (0,1)$, move 4 if $(i,j) = (1,0)$ | 1 |
| `conj i w` with reduced word length $L$ | letters of $w$ read from the right, ids 6 to 9 for $i = 0$, 10 to 13 for $i = 1$ | $L$ |

The multiplication row is where the $i \neq j$ guard pays off: in `Fin 2` there are exactly two indices, so $i \neq j$ forces $\{i,j\} = \{0,1\}$, which is precisely the pair of multiplications the verifier has. No `Step.mulRight` is lost and no verifier multiplication lies outside `Step.mulRight`.

The conjugation row is the content of the lemma. Let $w \in F_2$ be reduced of length $L \geq 0$, written $w = a_1 a_2 \cdots a_L$ with each $a_k \in \{x, x^{-1}, y, y^{-1}\}$, and write $f_a(r) = a r a^{-1}$. The identity

$$f_{a_1 \cdots a_L}(r) \;=\; a_1 \cdots a_L\, r\, a_L^{-1} \cdots a_1^{-1} \;=\; f_{a_1}\bigl(f_{a_2}\bigl(\cdots f_{a_L}(r)\cdots\bigr)\bigr)$$

is associativity plus $(uv)^{-1} = v^{-1}u^{-1}$; it holds in every group and uses nothing about $r$. So applying the verifier's conjugation moves for $a_L, a_{L-1}, \ldots, a_1$ in that order, in $L$ moves, realises $w r w^{-1}$. For $L = 0$ the move list is empty, which is correct because $w = 1$ and $w r w^{-1} = r$. Since the verifier has the conjugation moves for all four letters at both indices (ids 6 to 13), every letter is available.

Answer to the question posed for this direction: conjugation by a general free-group word of reduced length $L$ costs exactly $L$ verifier moves in this construction, one per letter, and zero for the identity word. If the word is given unreduced, the cost is the reduced length, because `Step.conj` depends only on the element $w$, not on a spelling of it. Whether fewer than $L$ moves can ever do the same job is a separate question, left open in Section 9 (b).

Derived moves that come up in practice, with the cost in each of the two metrics. Here "AC steps" means `Step` moves as in `AC.lean` and "verifier moves" means `ac-r2-v1` moves.

| derived move on $R_i$ | construction | AC steps | verifier moves |
|---|---|---:|---:|
| multiply by $R_j^{-1}$, $i 
eq j$ | `inv j`, `mulRight i j`, `inv j` | 3 | 1 |
| conjugate by a word of reduced length $L$ | letter by letter, as above | 1 | $L$ |
| conjugate by the other relator word $R_j$ | letter by letter | 1 | $\ell(R_j)$ |
| left-multiply by $R_j$, that is $R_i \mapsto R_j R_i$ | right-multiply by $R_j$, then conjugate by $R_j$, which is `AC.lean`'s own remark | 2 | $1 + \ell(R_j)$ |

The first row is why the two metrics are not interchangeable: inverse-multiplication is one verifier move where `Step` needs three. Conjugation is one `Step` where the verifier needs one move per letter. Left multiplication is cheap in `AC.lean` (two steps) and relatively expensive in the verifier metric (one move plus one per letter of the multiplying relator), because the verifier's multiplication moves are right multiplication. All entries are upper bounds from these constructions; the entries that are single moves are exact, and the AC-step entry for left multiplication cannot be 1 in general because a single `Step` is an inversion, a right multiplication by the other relator, or a conjugation.

Machine check D confirms the simulation on 915,734 (state, `Step`) pairs: all pairs of relators of length at most 3 together with both indices, both multiplications, both inversions, and all 161 reduced words with $L \le 4$; and again on 20,000 random steps with relators of length at most 8 and conjugation words of length at most 16, checking in each case that the simulating move list has length exactly $L$ for a conjugation and 1 otherwise.

## 5. Proof of the theorem

($V \subseteq \mathrm{Reachable}$, that is, every verifier path is an AC path.) Induct on the path length $m$. For $m = 0$, `Reachable` is reflexive. For the step from $m$ to $m+1$, Lemma 2 gives, for the last verifier move, a `Step` sequence of length 1 or 3 leading from the encoding of the previous state to the encoding of the next one, and `Relation.ReflTransGen` is closed under appending such a sequence. This direction needs only Lemma 1 (ii), not uniqueness of reduced words.

($\mathrm{Reachable} \subseteq V$, that is, every AC path is a verifier path.) Induct on the `Reachable` derivation. The empty derivation is the empty move list. For a single `Step`, Lemma 3 gives a verifier move list, and the concatenation of the lists of a path is a verifier path. This direction is exactly the statement that the verifier moves generate the relation, and it is where the arbitrary conjugator and the $i \neq j$ guard are both absorbed: the conjugator is expanded letter by letter, and the guard is discharged by the fact that `Fin 2` has only one other index.

Combining the two inductions with Lemma 1 (i) proves the theorem stated in Section 1. The same proof, read backwards, gives the cost formula for a `Step` path with $p$ moves, $q$ of which are conjugations by words of reduced length $L_1, \ldots, L_q$: it becomes a verifier path of length $(p - q) + \sum_k L_k$. A search that uses only generator conjugations transfers with no change of length.

## 6. The target and the official limits

The target in the manifest is `[[1],[2]]`, that is $(x,y)$ in order, and `AC.standard 2` is the same pair. So "the verifier accepts a path from $r$" and "`Reachable` $(\mathrm{enc}\,r)$ $(\mathrm{standard}\,2)$" are the same proposition up to the limits in the next paragraph. The verifier README's `canonicalization_table` saves at most 5 moves for a state that has already reached a signed permutation of $(x,y)$, and machine check E confirms the published distances 0, 1, 1, 2, 4, 4, 4, 5 by breadth-first search over 18,344 states and confirms that the published paths realise them.

The equivalence proved above is for reachability with no resource bounds. The official verification adds three, read from `upstream/competition/tools/verifier/data/manifest.json`: `max_path_length` 100000, `max_total_relator_length` 10000, `max_work` 5000000, where work is the sum of the total relator length over the initial state and every intermediate state. So an accepted path is exactly a verifier path inside those bounds, and a mathematical AC trivialisation with very long intermediate words does not automatically verify. This is a real constraint for us: a single generator conjugation can add 2 to the total relator length, so a long conjugator is expensive in both moves and work, and the work budget caps the product of path length and typical relator length.

## 7. The `i ≠ j` guard and the exclusion of squaring

The guard is on indices, not on words. If the two relators happen to be equal as elements, $R_0 = R_1$, then `Step.mulRight R 0 1` squares $R_0$, and the verifier's move 2 does exactly the same thing, because it multiplies index 0 by the current relator at index 1. So both relations allow that coincidence. What both exclude is using the same index twice, that is, replacing $R_i$ by $R_i^2$ while the other relator is untouched.

That exclusion is necessary, not cosmetic. Every AC move replaces the relator tuple by another tuple generating the same normal closure, so it preserves the presented group: an inverse generates the same normal closure as the element, $R_i R_j$ lies in the normal closure of $R_i$ and $R_j$ and conversely $R_i = (R_i R_j) R_j^{-1}$, and $w R_i w^{-1}$ is a conjugate. Squaring does not preserve the presented group. The standard pair $(x, y)$ presents the trivial group; the pair $(x^2, y)$ presents the cyclic group of order 2, whose abelianisation is $\mathbb{Z}/2$ rather than trivial. Machine check G confirms this by Smith normal form of the two exponent-sum matrices, $\mathrm{diag}(1,1)$ with diagonal $(1,1)$ and $\mathrm{diag}(2,1)$ with diagonal $(1,2)$.

Consequently a hypothetical 15th verifier move that squared a relator would break Lemma 2 and hence the inclusion $V \subseteq \mathrm{Reachable}$: it would produce a verifier edge joining two presentations that present different groups. Conversely, if `Step.mulRight` dropped its guard, `Reachable` would contain edges that no verifier path realises, breaking the reverse inclusion. The equivalence is therefore a statement about the move sets as they are, and any variant of either side must be re-examined.

## 8. Higher rank

At rank $n$ the same proof gives a complete move set with $n$ inversions, $2n(n-1)$ multiplications and $2n^2$ conjugations, that is $4n^2 - n$ moves, and the same letter-by-letter expansion, with $2n$ conjugators per relator. For $n = 2$ this is $2 + 4 + 8 = 14$, which is the decomposition the verifier README gives. The verifier fixes $n = 2$ because the scored pool has two generators, so the theorem above is the case that matters for submissions; the general count is only a check that the 14 is not an accident.

## 9. What the equivalence does not give, and the published literature

(a) It says nothing about the stable specification `sac-r8-v1` beyond its first 14 moves. `stable_core.py` copies the `ac-r2-v1` table verbatim for ids 0 to 13 (assertion at line 101 of that file), and on rank-2 states its `apply_move` agrees with `core.apply_move`; machine check H confirms this on all 2,809 small states. Stabilization and destabilization are outside `AC.Step` altogether and correspond to `AC.StableStep`; I did not verify the stable specification against `AC.StableStep` and make no claim about it.

(b) It does not claim that the conjugation cost $L$ is minimal. The question is whether some verifier path shorter than $L$ can realise $w r w^{-1}$ in the presence of the multiplication and inversion moves. I did not find an argument either way, so this is open here. The obvious cheap invariants cannot settle it: the exponent sums of $r_0$ and $r_1$ in $\mathbb{Z}^2$ are unchanged by conjugation and inversion and change only by addition under multiplication, so they constrain the total path but are blind to how many of its moves were conjugations.

(c) It is only partly formalized. Lemma 2 and the two-letter conjugation step are checked in Lean, as reported in Section 3. The end to end statement is not: the missing pieces are the induction over verifier paths, the letter-by-letter induction over a general reduced word, and a Lean copy of the move table. Even that would only formalize the easy inclusion, because the hard inclusion needs a word-level normal form principle for `FreeGroup (Fin 2)`; that is a project, not a paragraph, and I did not attempt it.

(d) The convention question is not ours alone. Havas and Ramsay, "Breadth-first search and the Andrews-Curtis conjecture", International Journal of Algebra and Computation 13 (2003) 61 to 68, DOI 10.1142/S0218196703001365, preprint at https://staff.itee.uq.edu.au/havas/2003hr.pdf, write: "Normally, conjugation by an arbitrary word is allowed in AC3, but we adopt a more restrictive definition to facilitate counting AC-moves; arbitrary conjugation is simply a succession of AC3 moves." Their AC1, AC2, AC3 are $r_i \mapsto r_i r_j$ with $j \neq i$, $r_i \mapsto r_i^{-1}$, and $r_i \mapsto g^{-1} r_i g$ with $g$ a generator or its inverse, which is the same move set as the verifier's, up to writing $g$ for $g^{-1}$ in the conjugation convention. Lemma 3 makes their folklore remark quantitative: changing convention costs one move per conjugator letter. Their path lengths are therefore stated in the same metric as our submission lengths, with one caveat: their searches stop as soon as any signed permutation of the generators appears, so their reported lengths omit the at most 5 moves that our ordered target requires; lengths from sources that allow arbitrary conjugators are not, unless converted.

The original move types are from J. J. Andrews and M. L. Curtis, "Free groups and handlebodies", Proceedings of the American Mathematical Society 16 (1965) 192 to 195, DOI 10.1090/S0002-9939-1965-0173241-8.

## 10. Machine checks, verbatim output

Command: `python3 .ultramath/smw0qg2zc/m2/verifier_equiv_check.py`, run with the repository's own `verifier` package on the import path. It completed in about 2.5 seconds with exit code 0 and printed:

```text
ac-r2-v1 14
A,B ok
C ok: 2809 states x 14 moves
D ok: 915734 (state, Step) pairs
D ok: 20000 random Steps with |w| <= 16
F ok: 4000 random verifier paths, round trip
E ok: BFS over 18344 states, distances 0,1,1,2,4,4,4,5
G ok: no multiplication row squares; abelianisations differ
H ok: stable spec AC block agrees on 2809 rank-2 states
ALL CHECKS PASSED
```

The checks use no presentation from the scored pool and write no submission file. They import `verifier.core` and `verifier.stable_core` from `upstream/competition/tools`, so they test the frozen implementation, not a reimplementation of it.

## What this changes for our entry

1. We may search in the mathematically natural `Step` space, with conjugators of any length, and still submit: the conversion is one verifier move per conjugator letter and three steps for each inverse-multiplication, so nothing found is unusable.
2. Conversely, every accepted Discovery path is a valid AC path in the sense of `AC.lean`, so Discovery certificates are Proof Track evidence without extra work; this lemma is the bridge to cite for that.
3. Lengths from Havas and Ramsay and from ACME are in our metric and are directly comparable; lengths from any source that allows arbitrary conjugation are not, and must be expanded by $|w|$ before comparison.
4. Reaching a signed permutation of $(x,y)$ costs at most 5 extra moves, so a search may stop at loose triviality and pay at most 5.
5. The limits bite through work and intermediate length, not only moves: a long conjugator adds 2 to the total relator length per letter, so keep intermediate relators short.
6. The `i ≠ j` guard rules out squaring on both sides; no search should expect such a shortcut.
