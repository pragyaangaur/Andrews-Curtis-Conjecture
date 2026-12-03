# The automorphism quotient: the 50 undecided presentations reduce to four questions

Written 10 November 2026, after the campaign closed. This direction was run by hand on the author's Mac in one session, with no swarm. Every claim is labelled **Verified** (an explicit certificate replays under an independent checker), **Computed** (an exact program was run and its output is quoted) or **Argument** (a written proof that is not machine checked). Nothing here is a claim for or against the Andrews-Curtis conjecture, and no presentation is claimed to be a counterexample.

## 0. Summary

The campaign left 50 presentations of total relator length 14 undecided, in nine classes (`FINAL_REPORT.md`, section 11, item 2). Every search behind that figure worked in a box of states under the twelve restricted moves. This direction searches a much smaller graph, in which a state is a pair of cyclic words up to the action of the automorphism group of the free group. Triviality is invariant under that action (Lemma 1), so a path in the smaller graph settles triviality in the usual sense.

1. **Verified.** The 50 undecided presentations lie in at most four triviality classes. Five explicit certificates, each a twelve-move sequence together with one automorphism, replay under an independent checker (`verify_merge.py`, 5 passed and 0 failed). The campaign's figure was nine.
2. **Computed.** Two of the four classes are the two Miller-Schupp classes that the published record leaves open at length 14 (Carreras, arXiv:2607.23611): the class of the classical presentation `<x,y | x^-1 y^2 x = y^3, y^-1 x^2 y = x^3>` and the class of `MS(2, y x^2 y x^-2)`. The other two classes contain no Miller-Schupp presentation of that list.
3. **Computed.** None of the four classes reaches the standard pair or the class of AK(3) while every intermediate state has Whitehead-minimal total length at most 30 (classes X2 and X4) or 28 (classes X1 and X3). These bounds are in the quotient graph, where a state of minimal length 28 stands for infinitely many ordinary pairs of unbounded length.
4. **Computed.** The class of AK(3) in the same graph has 23,848 states at minimal length at most 22 and does not contain the standard pair. Panteleev and Ushakov stopped at 20.
5. **Computed.** The 2,672 competition presentations that no team had solved on 6 November fall into 1,155 automorphism classes. The method was run on the shortest of them, and section 7 reports what it found.

The method also reproduces earlier results quickly. All 114 resisters that the campaign decided, including both blocks of eight that fell in rounds 5 and 7, are settled in the quotient graph at cap 17 or lower (`check_decided.py`: settled 114 of 114, worst cap 17).

## 1. The lemma that makes the quotient sound

Write `F` for the free group on `a, b`. A state is an ordered pair `(r1, r2)` of words. The AC moves are inversion of a relator, replacement of `r_i` by `r_i r_j`, and conjugation of a relator by any word.

**Lemma 1 (Argument).** Let `phi` be an automorphism of `F`. A pair `(r1, r2)` is AC-trivial if and only if `(phi(r1), phi(r2))` is AC-trivial.

Proof. Applying `phi` to every state of an AC path gives an AC path, because `phi` respects inverses and products and sends a conjugation by `g` to a conjugation by `phi(g)`. So a path from `(r1, r2)` to `(a, b)` gives a path from `(phi(r1), phi(r2))` to `(phi(a), phi(b))`. The pair `(phi(a), phi(b))` is a basis of `F`, and every basis is carried to `(a, b)` by Nielsen moves, which are AC moves. The converse is the same argument for the inverse of `phi`.

The lemma is classical, and the campaign used it once, for class C in round 8 (`REPORT.md`, entry 58). It was never applied to the resisters. For equivalence with AK(3) the corresponding statement is the theorem of Panteleev and Ushakov that automorphic images of AK(n) are AC-equivalent to AK(n) (arXiv:1609.00325).

Lemma 1 gives equivalence of triviality questions and not AC-equivalence. If `A` is AC-equivalent to `phi(B)`, then `A` is AC-trivial exactly when `B` is. Whether `A` and `B` are AC-equivalent to each other is not decided by this, unless both are trivial. This is the sense of "triviality class" throughout, and it is the sense in which the campaign counted its nine classes, where one hit settles a class.

## 2. The quotient graph

A node is an orbit of unordered pairs of cyclic words under automorphisms of `F`, inversion of either word and exchange of the two words. Each orbit is stored by a canonical representative of least total length, found by Whitehead's algorithm: apply a transvection (`a -> ab`, `a -> aB`, `b -> ba`, `b -> bA`) while the total cyclic length drops, then walk the level set of equal length and take the least key over it and over the eight signed letter permutations.

An edge leaves a canonical representative `(u, v)` for every rotation `x` of `u` and every rotation `y` of `v` or of its inverse. The product `w = xy` is cyclically reduced, and the two new pairs `(w, v)` and `(u, w)` are canonicalised. Each edge is one AC multiplication between two conjugations, followed by an automorphism.

A search at cap `T` keeps the nodes whose minimal total length is at most `T`. A node of minimal length 28 is an infinite family of ordinary pairs, and those pairs have unbounded length, so a cap in this graph is not comparable with a cap in the twelve-move box. The quotient is what makes large caps affordable. The component of the 22-block had 176,714,288 states in the box at cap 22, and its component in the quotient at cap 22 has 12,894 nodes.

## 3. Three implementations that agree

| quantity | `quot.py` | `qs.cpp` | `qsn.cpp` (rank 2) |
| --- | --- | --- | --- |
| X1 component, cap 19 | 809 | 809 | 809 |
| X2 component, cap 19 | 64 | 64 | 64 |
| X2 component, cap 22 | | 878 | 878 |
| X3 component, cap 19 | 266 | 266 | |

`quot.py` is Python with string words. `qs.cpp` is C++ with packed words and Booth's least rotation. `qsn.cpp` was written for general rank and uses the full list of Whitehead automorphisms instead of the four transvections. **Computed**, by running each.

The large runs use `qs5.cpp`, which stores states in 128 bits and drops a product whose length before minimisation exceeds the cap by more than 8. That pruning is exact at caps 22 and 24 on X2 (878 and 5,764 states with and without it) and loses 3 of 37,898 states at cap 26. A positive result never depends on it, because every positive result is replayed as a certificate. The state counts above cap 24 in section 5 should be read with this in mind.

## 4. The four classes

The 66 presentations of `resisters/round4/final_status_round4.tsv` fall into eleven automorphism classes. Two of those are the blocks of eight that fell in rounds 5 and 7, and the quotient search finds both trivial at depth 2 and 3. The other nine hold the 50, and the search joins them as follows.

| class | members among the 50 | representatives joined | contains |
| --- | --- | --- | --- |
| X1 | 22 | `AAAABBB,ABABBAb`, `AABAbab,ABaBAbb`, `AABaB,ABBBBBAbb`, `AABabaB,ABaBAbb` | the 22-block |
| X2 | 4 | `AAAABaB,ABBBAbb` | |
| X3 | 16 | `AAABaaB,ABBBabb`, `AABBaab,ABABabb` | `MS(2, y x^2 y x^-2)` and `MS(2, x^-2 y^-1 x^2 y^-1)` |
| X4 | 8 | `AAABaab,ABBBabb`, `AABAAbb,ABBAbab` | the classical presentation, `MS(2, y x^2 y^-1 x^-2)` and `MS(2, x^-2 y^-1 x^2 y)` |

Letters are those of `c14/`: `a = x`, `A = x^-1`, `b = y`, `B = y^-1`.

**Verified.** `merge_certs.txt` holds five lines, one for each join. A line gives a start `A`, a sequence of twelve-move tokens in the format of `c14/replay14.py`, the end pair `E`, a target `B` and an automorphism `phi`. The checker `verify_merge.py` shares no code with the generator. It replays the tokens from `A` and requires the result to be exactly `E`, it requires `phi` to be an automorphism by Nielsen reduction of its two images, and it requires the two relators of `E` to be `phi(B_0)` and `phi(B_1)` up to order and inversion.

```
python3 verify_merge.py merge_certs.txt
PASS AAAABBB,ABABBAb ~ phi(AABAbab,ABaBAbb), 12 moves, peak 17
PASS AAAABBB,ABABBAb ~ phi(AABabaB,ABaBAbb), 31 moves, peak 29
PASS AAAABBB,ABABBAb ~ phi(AABaB,ABBBBBAbb), 50 moves, peak 43
PASS AAABaaB,ABBBabb ~ phi(AABBaab,ABABabb), 573 moves, peak 261
PASS AAABaab,ABBBabb ~ phi(AABAAbb,ABBAbab), 705 moves, peak 361
5 passed, 0 failed
```

The campaign's own `c14/replay14.py` replays the five move sequences from start to end pair as well (`replayed 5 certificates, 0 failed, longest 705 moves`). Two corrupted controls fail as they should, one with a token removed and one with `phi` replaced by a map that is not an automorphism. The last two joins need intermediate pairs of total length 261 and 361 in ordinary coordinates, which is why no box search could have found them.

Within each class the members among the 50 that share an automorphism class are joined by Lemma 1 with no search, since they are images of one another. The identification of X3 and X4 with the Miller-Schupp presentations is by canonical form: `quot.canon` sends each named presentation to the representative shown. **Computed.**

Carreras proves that the classical presentation is AC-equivalent to `MS(2, y x^2 y^-1 x^-2)` and that `MS(2, y x^2 y x^-2)` is AC-equivalent to `MS(2, x^-2 y^-1 x^2 y^-1)`, and he notes that these realise the automorphism `y -> y^-1`. The joins above add the blocks `AABAAbb,ABBAbab` and `AABBaab,ABABabb`, which are not Miller-Schupp presentations.

## 5. Bounded negatives in the quotient

Each run starts from one representative and stops at the standard class, at any class of minimal length at most 13, at any census class marked AC-trivial or AK(3)-equivalent, or at exhaustion. **Computed.**

| class | cap 19 | cap 22 | cap 24 | cap 26 | cap 28 | cap 30 |
| --- | --- | --- | --- | --- | --- | --- |
| X1 | 809 | 12,894 | 98,070 | 770,486 | 5,955,982 | |
| X2 | 64 | 878 | 5,764 | 37,898 | 252,815 | 1,711,586 |
| X3 | 266 | 9,246 | 51,363 | 344,194 | 2,148,431 | |
| X4 | 211 | 4,533 | 31,181 | 230,309 | 1,726,856 | 13,577,213 |

Every entry is an exhausted component with no hit. So no class reaches the standard pair, a pair of length at most 13 or the class of AK(3) through states of minimal length at most the cap shown. The components grow by a factor of about seven for every two units of cap.

A bounded negative is only that. It says nothing about longer paths.

## 6. AK(3) in the same graph

**Computed**, with `NOSTOP_AK3=1 ./qs2 CAP ... abaBAB,aaaBBBB`.

| cap | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 | 21 | 22 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| states | 1 | 1 | 33 | 75 | 299 | 583 | 2,089 | 3,659 | 12,964 | 23,848 |

No state has a relator of length one, so AK(3) has no trivialisation through states of minimal length at most 22 in this graph. Panteleev and Ushakov report 3,356 at total length 20 for their own normal form and move set, against 3,659 here. The two counts are of the same kind, and they are not the same quantity.

## 7. The unsolved competition instances

The 2,672 presentations with no verified solution from any team in the leaderboard snapshot of 6 November have total length 13 to 40. They fall into 1,155 automorphism classes, of minimal total length 13 to 34 (`unsolved.txt`, `classes_all.txt`). **Computed.**

Two runs were made. The first searched each of the 126 classes of minimal length at most 17 with a cap eight above its minimal length and a limit of 400 seconds (`batch.py`, `pass_c17_e8.tsv`). It exhausted 124 components and timed out on 2, and it found no trivialisation. The second searched every class with a cap four above its minimal length and a limit of 90 seconds, and recorded each meeting with another unsolved class, with X1 to X4 or with AK(3) to AK(12) (`linkmap.py`, `links_e4.tsv`). It exhausted 1,130 components and timed out on 39, again with no trivialisation. **Computed.**

The meetings join the 1,155 classes into 945 groups, so the unsolved set contains at most 945 independent triviality questions at this depth. The groups of AK(3), AK(4), AK(5), AK(6) and AK(7) hold 12, 10, 7, 4 and 4 unsolved classes, and the groups of X3 and X4 hold 10 and 7. So the instances that defeated every team include the known hard families, and the quotient search gives no first solve at these depths. A deeper link run would join more groups and was not made.

## 8. What was tried and did not help

- **Conjugated products.** Allowing `w = x g y g^-1` for every word `g` of length at most 2 adds 3 states to the X2 component at cap 22 and 2 at cap 24. The rotation products already give almost everything.
- **One stabilisation.** `qsn.cpp` in rank 3, started from `(r1, r2, c)`, exhausts the X2 component at caps 16, 17 and 18 with 318, 2,284 and 15,083 states and no hit. Each state costs about a hundred times more than in rank 2, because there are 84 Whitehead automorphisms and the level sets are large. The stable question is untouched.
- **Automorphisms alone.** No automorphic image of one of the 66 round-4 resisters of total length at most 16 is a decided census presentation. Up to signed letter permutations each of those orbits has between 1 and 6 members of length at most 16.

## 9. Honest limits

1. The four classes are an upper bound. Any two of them may still be one class.
2. The negatives of section 5 are bounded, they are in the quotient graph, and above cap 24 they carry the pruning of section 3.
3. The merge certificates prove AC-equivalence to an automorphic image. They do not lower the campaign's count of AC classes, c(14) at most 20, which is a count of a different relation.
4. Nothing here is checked in Lean. The certificates are in the format the campaign's Lean layers already consume, with one extra field for the automorphism.

## 10. Files and commands

| file | role |
| --- | --- |
| `f2.py`, `quot.py` | words, canonical form and search in Python |
| `qs.cpp`, `qs3.cpp`, `qs5.cpp` | the C++ engines; `qs5` is the one used for large caps |
| `qsn.cpp` | general rank, used as the third implementation and for rank 3 |
| `cert.py`, `certc.py` | turn a quotient path into twelve-move tokens |
| `mkmerges.py`, `merge_certs.txt` | the five merge certificates |
| `verify_merge.py` | the independent checker |
| `batch.py`, `unsolved.txt`, `classes_all.txt` | the competition runs |
| `runs/` | logs of the large runs |

```
clang++ -O2 -std=c++17 -o qs qs.cpp && clang++ -O2 -std=c++17 -o qs5 qs5.cpp
python3 mkmerges.py && python3 verify_merge.py merge_certs.txt
QUIETMERGE=1 ./qs5 28 150000000 10 ../c14/final_classes.txt AAABaab,ABBBabb
python3 test_cert.py AAAABAB,ABBBAbb 16 > t1.txt && python3 ../c14/replay14.py t1.txt
```

The last command is the end-to-end test of the certificate generator on a presentation the campaign had already decided: it prints `replayed 1 certificates, 0 failed, longest 307 moves`.
