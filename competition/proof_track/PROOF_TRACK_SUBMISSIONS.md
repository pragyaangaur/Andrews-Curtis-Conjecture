# Proof Track submissions

Submitted on 7 November 2026 as ACC-P000021 (entry 1) and ACC-P000022 (entry 2).

Prepared on 7 November 2026. Submit both through the form at competition.sair.foundation/competitions/acc (Proof Track). The deadline is 30 November 2026 AoE. Each entry is published in the SAIR Contributor Network once submitted.

Both entries link the public repository github.com/pragyaangaur/Andrews-Curtis-Conjecture. The commit hash below is the head of the `proof-track` branch, a trimmed snapshot under the 20 MB submission limit.

Commit hash: `eb176c8f56ba092f68543d99e384f437fdac280b`

---

## Entry 1: a measured neighbourhood of AK(3) and the length-14 census

| field | value |
| --- | --- |
| Conjecture | AC |
| Direction | proof |
| Public GitHub repository link | https://github.com/pragyaangaur/Andrews-Curtis-Conjecture |
| Git commit hash | the hash above |
| arXiv or paper link | https://doi.org/10.5281/zenodo.24035724 |

### Description

This is a set of partial results about balanced two-generator presentations of the trivial group. It does not prove or disprove the Andrews-Curtis conjecture, and AK(3) remains open. The results come from a four-day campaign run with a multi-agent system, in which every accepted result was rerun by an independent referee before it was recorded. Every result carries a rerunnable command or a Lean 4 proof, listed in `research/REPORT.md`, and the certificates are in `research/directions/`. The full account is `research/FINAL_REPORT.md`.

What is established:

- **Census to total length 14.** The campaign enumerated canonical balanced two-generator presentations by total relator length. Up to length 11 every presentation is decided, which agrees with the published results of Miasnikov and Myasnikov (length at most 12) and is an independent check of them. At length 13 the 14 hard cases split into 8 AC-trivial presentations and 6 that are AC-equivalent to AK(3), which confirms Havas and Ramsay by computation. At length 14 the unimodular stratum has 57,765 presentations: 57,727 present the trivial group, 34 present SL(2,5) and 4 present infinite groups. Of the 164 presentations of the trivial group that resisted the first searches, all but 50 are now decided with replayed certificates, and the 50 lie in at most 9 classes, so there are at most 20 AC-classes at length 14. Each of the 50 needs an intermediate of total length at least 24, 26, 29 or 30, depending on its class. As far as we found, no complete length-14 classification has been published.
- **The box around AK(3).** The set of presentations reachable from AK(3) without exceeding total length 25 was enumerated exactly (2.9 billion orbits under a symmetry quotient), and it does not contain the standard presentation. A second hard class at length 13, class C, is absent from every such box up to cap 24, so any AC path from AK(3) to class C passes through total length at least 25. All sixteen length-13 states of class C are AC-trivial, so class C is AC-equivalent to AK(3) exactly when AK(3) is AC-trivial.
- **Exact peaks on the AC-19 dataset.** For the presentations of total length at most 18 in the AC-19 dataset of Fagan et al., the campaign found the exact minimal peak total length of an AC-trivialisation for 51,766 of 57,115 rows, each with a replayed certificate that attains it and an exhausted search below it. The remaining rows carry lower bounds.
- **Formal layer.** The campaign's Lean 4 archive has 829 files, and 824 of them are in `research/toolkit/lean/`. It contains, among other things, a uniform proof that the Metzler presentations with k = 1 + t·j are Q**-equivalent in 13 + 4t + 4j moves, a shift theorem showing that this hypothesis is sufficient but not necessary, a soundness theorem for Q** certificates (with a counterexample showing that the diagonal Nielsen moves of an earlier checker change the group), kernel-checked negatives showing that certain presentations have no path inside a stated total-length cap, and proofs that 38 presentations at length 12 to 14 are not AC-trivial because they map onto A5 or PSL(2,7). Every axiom report names only propext, Classical.choice and Quot.sound.

What remains open: AK(3) itself, the 50 length-14 presentations, the stable status of AK(3), and everything outside the boxes and caps stated above. A statement about a box is a statement about paths inside that cap and says nothing about longer paths.

Work by others that this uses: the AC-19 dataset and the ACSolverX code of Fagan, Tarquini, Shehper, Manko, Gruen, Huang, Butbaia, Passaro and Gukov (arXiv:2606.21611); the computational results and the misprint discussion of Shehper et al. (arXiv:2408.15332); the certificates of Carreras (arXiv:2607.23611), whose nine published state counts were reproduced; Miasnikov and Myasnikov (arXiv:math/0304305); Havas and Ramsay; Panteleev and Ushakov; Lisitsa (arXiv:2501.18601), whose 160-move sequence replays after correcting a one-letter misprint at step 81; Akbulut and Kirby; Miller and Schupp; Metzler; and Mathlib. The campaign's code and certificates are original. The work was done with AI agents under the direction of Pragyaan Gaur, who checked it and is the sole author.

---

## Entry 2: the verifier's move set is the published statement at rank 2

| field | value |
| --- | --- |
| Conjecture | AC |
| Direction | proof |
| Public GitHub repository link | https://github.com/pragyaangaur/Andrews-Curtis-Conjecture |
| Git commit hash | the hash above |
| arXiv or paper link | leave empty |

### Description

This is a small formal result about the challenge itself. It does not prove or disprove the conjecture. It checks in Lean 4 that the Discovery Track verifier and the shared formal statement in `AC.lean` describe the same relation at rank 2, so that a verified Discovery path is a real AC-trivialisation and the ordered target loses nothing.

What is established, in `lean/` (125 theorems, no sorry, axioms only propext, Classical.choice and Quot.sound):

- Each of the 14 rows of the verifier's move table `ac-r2-v1` is one `AC.Step` or a three-move derived move, so every verifier path is an AC path (soundness).
- Every `AC.Step` at rank 2, including conjugation by an arbitrary word, is a finite sequence of verifier moves (the converse). Together these say the two move sets generate the same reachability relation at rank 2.
- `Reachable` in `AC.lean` is an equivalence relation, multiplication by an inverse relator is a derived move in three steps, and the two relators can be exchanged in nine steps. These were stated in docstrings of `AC.lean` but not proved there.
- A Lean model of free reduction agrees with the verifier's definition, and the determinant of the exponent-sum matrix is invariant under every move.

What remains open: the correspondence is for reachability; it does not say that the shortest path length is the same in both systems. The identification of each Lean constructor with a row of the verifier table is checked by inspection. The files were checked with Lean 4.33.1, not the pinned 4.29.1.

Work by others that this uses: the shared statement `AC.lean` and the reference verifier of the SAIR and Caltech organisers (github.com/SAIRcompetition/Andrews-Curtis), and Mathlib. The work was done with AI agents under the direction of Pragyaan Gaur, who checked it and is the sole author.
