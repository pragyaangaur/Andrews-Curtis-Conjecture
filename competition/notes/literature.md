# Literature and prior work

Status: PARTLY VERIFIED. This file is an assembly of six independently written dossiers, each with its own evidence standard. Each part keeps its own status line, and any claim its author could not verify is marked UNVERIFIED inline. Nothing here was rewritten, so a claim is only as strong as the part that carries it.

Sources are cited as DOI, arXiv identifier, URL or full GitHub commit hash. The prior work this entry relies on most directly is the Miller-Schupp family, the Akbulut-Kirby family, the calibration and machine learning line of Shehper and coauthors and the Math-AI-Caltech ACSolverX code, and the classical computational work of Miasnikov and Myasnikov. The ACSolverX repository was cloned for this entry at commit 6a12515fe1d95178a483b76d5553266e61122417.

The parts are listed below in this order.

- `notes/lit-akbulut-kirby.md` : The Akbulut-Kirby family AK(n): exact relators, known cases, and which instances are in the scored pool
- `notes/lit-computational-ml-ac.md` : Published computational and machine-learning work on Andrews-Curtis: a sourced inventory
- `notes/lit-invariants-obstructions.md` : Invariants and obstructions for Andrews-Curtis triviality: what can exclude a balanced presentation, and what can only bound path length
- `notes/lit-ms1190.md` : Miller-Schupp MS-1190: the family, the numbering, the status labels, and an exact reconstruction from the competition metadata
- `notes/lit-shortest-trivialisations.md` : Shortest Andrews-Curtis trivialisations: what is published, what is provable, and what remains open
- `notes/lit-verifier-ac-r2-v1.md` : The 14-move verifier ac-r2-v1 induces exactly the rank-2 Andrews-Curtis reachability relation


---

# The Akbulut-Kirby family AK(n): exact relators, known cases, and which instances are in the scored pool
Status: PARTLY VERIFIED

Status note: every external claim below carries a DOI, arXiv id or URL and was read at the source listed. Two items are not independently verified and are marked in place: the details of the MMS02 misprint (reported by Shehper et al. v2 and by Lisitsa's journal version, not re-derived by me), and the Bowman-McCaul search statistics (quoted from a secondary description). Claims labelled "inference" are my own deductions from two published results, not quotations.

## 1. The family, exactly

Definition in the modern convention:
AK(n) = < x, y | xyx = yxy, x^n = y^(n+1) >, n >= 1.

This is a balanced presentation: two generators, two relators. In the verifier's letter encoding (1 = x, -1 = x^-1, 2 = y, -2 = y^-1) the two relators are

- r0 = xyx (yxy)^-1 = [1, 2, 1, -2, -1, -2], length 6, independent of n;
- r1 = x^n y^-(n+1) = [1,...,1, -2,...,-2], length 2n+1.

Total length 2n+7. Thus AK(2) has length 11, AK(3) has length 13, AK(4) 15, and in general AK(n) = 2n+7. For n = 3 this is the total length 13 that is often quoted. The relator xyx(yxy)^-1 is exactly the trefoil relator, so AK(n) is obtained from the trefoil group <x,y | xyx = yxy> by adding one relation.

The pool stores relators cyclically rotated. For the scored instance ac-00399 the manifest gives initial_relators = [[-2,-1,-2,1,2,1], [-2,-2,-2,-2,1,1,1]], which is r0 = (yxy)^-1(xyx) and r1 = y^-4 x^3, that is the relation x^3 = y^4. I verified this by reconstructing AK(n) from the definition and matching up to cyclic rotation and inversion against all 10,115 AC challenges (my computation, reproducible from upstream/competition/tools/verifier/data/manifest.json).

## 2. The presented group is trivial, for every n

Akbulut and Kirby prove it for x^5 = y^4, and state that the argument works for the family <x,y | xyx = yxy, x^(n+1) = y^n> (Topology 24 (1985) 375-390, https://doi.org/10.1016/0040-9383(85)90010-2, author copy http://www.selmanakbulut.com/papers/16.pdf). Here is the argument in the modern indexing, written out so it can be checked line by line.

Lemma. In any group, xyx = yxy if and only if y = (yx)^-1 x (yx).
Proof. Multiply (yx)^-1 x (yx) = x^-1 y^-1 x y x on the left by y and by x: you get x y x = y x y. Conversely if xyx = yxy then x^-1 y^-1 x y x = x^-1 (yxy) = x^-1 (xyx) = y.

Now let G = AK(n), so x^n = y^(n+1) holds in G. Conjugation is a homomorphism, so from y = (yx)^-1 x (yx) we get y^n = (yx)^-1 x^n (yx). Substitute x^n = y^(n+1): y^n = (yx)^-1 y^(n+1) (yx) = x^-1 y^-1 y^(n+1) y x = x^-1 y^(n+1) x. Substitute x^n = y^(n+1) again: x^-1 y^(n+1) x = x^-1 x^n x = x^n = y^(n+1). Hence y^n = y^(n+1), so y = 1, and then xyx = yxy gives x^2 = x, so x = 1. The group is trivial.

The same computation gives triviality of <x,y | xyx = yxy, x^(k+1) = y^k> for every k >= 1, which is the form Akbulut and Kirby use.

## 3. Naming and indexing hazards

The family is not indexed consistently in the literature, and the discrepancy is not cosmetic.

- Akbulut and Kirby's own candidate is <x,y | xyx = yxy, x^5 = y^4> (Akbulut-Kirby 1985, item (B) of the introduction, link above), and they remark that the triviality argument covers <x,y | xyx = yxy, x^(n+1) = y^n>.
- The modern convention x^n = y^(n+1) is used by Shehper et al. (https://arxiv.org/abs/2408.15332v2, Section 3.5) and by the June 2026 Fagan et al. paper (https://arxiv.org/abs/2606.21611), and it is the convention that matches the scored pool.
- Panteleev and Ushakov (https://arxiv.org/abs/1609.00325, Section 1) write "AK(n) = <x,y | xyx = yxy, x^(n+1) = y^n> for n >= 3" in their list of potential counterexamples, but their displayed shortest example is AK(3) = <x,y | x^3 = y^4, xyx = yxy>, and the relator pairs appearing in their proofs are of the form (x^k y^-(k+1), xyx y^-1 x^-1 y^-1). Their indexing line is therefore a slip; read the relators, not the index.

Practical rule: when a paper says AK(n), recover the relators before comparing it with another paper. In this dossier and in the pool, AK(n) means x^n = y^(n+1).

Inference: the original Akbulut-Kirby candidate x^5 = y^4 is the image of AK(4) = <x,y | x^4 = y^5, xyx = yxy> under the automorphism x <-> y. Panteleev-Ushakov prove that every Aut(F_2) image of AK(n) is AC-equivalent to AK(n) for n > 2 (Proposition 3.7, cited in Section 8), so the 1985 candidate is AC-equivalent to AK(4). AK(4) is in the scored pool as ac-00472.

## 4. Which n are solved

AK(1) and AK(2) are known AC-trivial; AK(n) for n >= 3 is open for ordinary AC, and after the withdrawal of the 2024 stable-AC claim (Section 6) it is open for stable AC too.

- AK(2) is AC-trivial, with two sources. Miasnikov's genetic-algorithm paper reports that all balanced presentations of the trivial group of total length at most 12 that were known to him satisfy the conjecture, "in particular ... the presentation [displayed formula] which was one of the well known potential counterexamples" (Internat. J. Algebra Comput. 9 (1999) 671-686, https://doi.org/10.1142/S0218196799000370); the formula is an image in the abstract I read, and Havas-Ramsay identify the length-eleven case he solved as AK(2). Separately, Myasnikov, Myasnikov and Shpilrain, Proposition 1.1(a), list <x,y | x^2 = y^3, xyx = yxy> among the presentations AC-equivalent to <x,y | x,y>, citing A. D. Myasnikov and A. G. Myasnikov, "Balanced presentations of the trivial group on two generators and the Andrews-Curtis conjecture", Groups and Computation III, Ohio State Univ. Math. Res. Inst. Publ. 8, de Gruyter (2001) 257-263 (https://arxiv.org/abs/math/0302080, published as Contemp. Math. 296 (2002) 183-198, https://doi.org/10.1090/conm/296/05074).
- AK(1) has total length 9, so it is covered by the exhaustive length <= 12 result (Section 5). Fagan et al., June 2026, state that "AK(1) and AK(2) are known to be trivializable, the status of AK(n) for n >= 3 remains open" (https://arxiv.org/abs/2606.21611).
- AK(3) is open. Panteleev and Ushakov: "despite a lot of effort we were unable to trivialize any of AK(n)-presentations, for n > 2", and their Table 1 "suggest[s] that the AC-equivalence class of AK(3) does not contain the canonical presentation" (https://arxiv.org/abs/1609.00325; Groups Complexity Cryptology 11 (2019) 43-60, https://doi.org/10.1515/gcc-2019-2005).
- Gilman and Myasnikov, "Andrews-Curtis groups" (https://arxiv.org/abs/2506.23031, Groups Complexity Cryptology 16(1)): "The question whether or not the presentations AK(n) with n > 2 are trivializable is still open despite an ongoing effort by the research community."
- Fagan et al. (June 2026): "famous potential counterexamples like AK(3) lie beyond current reach" (https://arxiv.org/abs/2606.21611).

Known path length for AK(2): Havas and Ramsay, Section 3 (https://staff.itee.uq.edu.au/havas/2003hr.pdf, Internat. J. Algebra Comput. 13 (2003) 61-68, https://doi.org/10.1142/S0218196703001365) report that Miasnikov's chain had eighteen essential moves and grew the presentation to length twenty-five; their ACME search found a fourteen-essential-move proof for x^2 = y^3, xyx = yxy that grows the total length to fifteen, and a bidirectional unconstrained search proved that no proof in fewer than fourteen essential moves exists (37 minutes CPU, about 2 GB). They also report that no proof exists if the intermediate presentations are limited to length at most twelve. "Essential moves" is their own count, not the ac-r2-v1 count; in ac-r2-v1 a conjugation by a word of length L costs L moves, so the verifier count for the same trivialisation is larger. No path length is known for any AK(n) with n >= 3, because no trivialisation is known.

## 5. AK(3) is the unique shortest potential counterexample

Havas and Ramsay's theorem (Section 4 of https://staff.itee.uq.edu.au/havas/2003hr.pdf, https://doi.org/10.1142/S0218196703001365), verbatim: "Let G be a group defined by a balanced presentation on two generators, with the sum of the relator lengths at most thirteen. Then: (i) if G has trivial abelianization, G is trivial or is isomorphic to L2(5), the unique perfect group of order 120; (ii) if G is trivial, its presentation is AC-equivalent to the standard presentation or to the presentation <x, y | x^3 = y^4, xyx = yxy>."

Their enumeration: canonical lists of sizes 20, 104, 204 and 1400 for total length 10, 11, 12 and 13. For length 13, allowing relators to grow to length eighteen reduced all but twelve presentations to the standard one; the twelve survivors fall into two orbits under the extended symmetric group, with representatives (a^3 = b^4, aba = bab) and (ab = bbaa, ba = aaabb), and ACME showed that the twelve are pairwise AC-equivalent, the first representative reaching the second in thirty-two essential moves. They add that an exhaustive search on a machine with about 8 GB of memory found no length-decreasing chain for these presentations if each relator may grow in length by at most five.

Corroboration: Gilman and Myasnikov state the same result as "if <x,y | u = 1, v = 1> is a presentation of the trivial group with |u| + |v| <= 13 then either (u,v) is AC-equivalent to (x,y) or to (x^3 y^-4, xyx y^-1 x^-1 y^-1)" (https://arxiv.org/abs/2506.23031). The length <= 12 case is stated in MMS02 Section 1, attributed there to Myasnikov-Myasnikov (2001), and is also what Havas-Ramsay credit to Miasnikov (1999): "any presentation of the trivial group of the form <x, y | r(x,y), s(x,y)> with |r| + |s| <= 12 is AC-equivalent to the standard one".

Consequence for the pool: total length alone settles triviality up to length 13, but says nothing past 13. What it does give is that AK(3) is the only obstruction of total length 13.

## 6. The stable-AC episode: claimed in 2024, withdrawn in 2025

This is the part most likely to be misreported, so here is the dated sequence.

1. Myasnikov, Myasnikov and Shpilrain, Proposition 1.2: "The presentation <x, y | x^3 = y^4, xyx = yxy> is stably AC-equivalent to <x, y | x^4 = yx^2 y^-1 x^-1 yx^2 y^-1, y = [x^2,y]^3>", with a proof using substitutions and generator changes (https://arxiv.org/abs/math/0302080, Section 1 and the proof in Section 2). The proposition asserts stable AC-equivalence of AK(3), not AC-equivalence.
2. Shehper et al. v1 (27 Aug 2024) used reinforcement learning to show that a length-25 presentation from MMS02 (their equation (1)) is AC-equivalent to AK(3), and, taking MMS02's stable-triviality claim for that presentation, concluded that AK(3) is stably AC-trivial. Lisitsa's arXiv v1 of 17 Jan 2025 restates this as established (https://arxiv.org/abs/2501.18601v1).
3. Shehper et al. v2 (11 Feb 2025) withdraws it: "after closer inspection, we discovered a subtle misprint in [MMS02, p.10] that had gone unnoticed for more than 20 years. This misprint undermines the claim that (1) is stably AC-trivial" (https://arxiv.org/abs/2408.15332v2, introduction).
4. Lisitsa's journal version (J. Comput. Algebra 16 (2025) 100041, published 15 Oct 2025, https://doi.org/10.1016/j.jaca.2025.100041) states in its abstract that "the earlier theoretical claim about the stable AC-trivializability of P, on which the Shehper et al. result relied, was based on an incorrect theorem, and thus the status of AK(3) remains unresolved."

So in the sources I read, AK(3) is open for stable AC as well. Anyone citing arXiv:2501.18601v1 for "AK(3) is stably AC-trivial" is citing a superseded version, and the same applies to Shehper et al. v1. Unverified: I did not locate the misprint in MMS02 myself; items 2 to 4 are reported as their authors state them.

## 7. AK(n) versus the Miller-Schupp family

MMS02 Proposition 1.3: "<x, y | x^n = y^(n+1), xyx = yxy>, n >= 2, is AC-equivalent to <x, y | x^-1 y^n x = y^(n+1), x = y^-1 x^-1 yxy>" (https://arxiv.org/abs/math/0302080). The second presentation is MS(n, w) with w = y^-1 x^-1 yxy. Shehper et al. restate this as Proposition 5 (https://arxiv.org/abs/2408.15332v2).

Shehper et al. then prove: Theorem 6, for fixed n the presentations MS(n, w_k) with w_k = y^-k x^-1 yxy, k in Z, are all AC-equivalent; Theorem 7, MS(n, w_k) is AC-equivalent to a presentation P(n,k) of length |k| + |n-k| + |n-k-1| + 11, minimised at k = n-1 with length n + 11; Theorem 4, for every n >= 2, AK(n) is AC-equivalent to <x, y | x^-1 yx = xyx^-1 y, x y^(n-1) x = yxy> of length n + 11, giving a length reduction for n >= 5 (since AK(n) has length 2n+7, the reduction is strict exactly when n + 11 < 2n + 7, that is n > 4); Corollary 9, each MS(2, w_k) and P(2,k) is AC-trivial, because AK(2) is. Their abstract summarises this as "length reducibility of all but two presentations in the Akbulut-Kirby series".

Read as a statement about the pool, the consequence is large: AK(n) is AC-equivalent to a member of the Miller-Schupp family, so the two families are not independent targets.

## 8. Automorphism invariance, and a conjecture that would disprove AC

Panteleev and Ushakov, Proposition 3.7: "phi(AK(n)) is AC-equivalent to AK(n) for any n > 2 and any phi in Aut(F_2)" (https://arxiv.org/abs/1609.00325). Corollary 3.8: if (u,v) is AC-equivalent to AK(3) then so is (phi(u), phi(v)) for every automorphism phi. They also show that adding automorphism moves to AC moves does not enlarge the orbits of AK(n) presentations, and they conjecture that this fails for general balanced presentations; they remark that this conjecture "immediately implies negative answer to ACC", because if AC held then both (u,v) and its automorphic image would be AC-equivalent to (x,y), by their Lemma 3.1.

That is the sharpest published route to a disproof that I found in this direction: exhibit one balanced presentation of the trivial group and one automorphism of F_2 such that the presentation and its image are not AC-equivalent.

## 9. Published search record on AK(3) and AK(n)

- Havas and Ramsay 2003 (link in Section 5): exhaustive breadth-first search over canonical presentations; no length-decreasing chain for the AK(3) class if relators grow by at most five; ACME reduced all but twelve length-13 presentations to the standard one.
- Bowman and McCaul, "Fast searching for Andrews-Curtis trivializations", Experiment. Math. 15 (2006) 193-197, https://doi.org/10.1080/10586458.2006.10128962. Secondary description, unverified by me: they enumerated the constrained search space for AK(3) for maximum individual relator lengths 10 to 17 inclusive, about 85 million presentations and 93 hours on an IBM z800, without finding a solution (as reported in Krawiec and Swan, https://arxiv.org/abs/1606.01412, Section 1).
- Panteleev and Ushakov 2019 (link in Section 4): ACM moves and reduction by Aut(F_2); they enumerate "balanced presentations AC-equivalent to AK(3) with relations of lengths up to 20 (previous record was 17)".
- Shehper et al. 2024/2025 (link in Section 4), Section 3.5: greedy search for 20 million nodes starting from AK(5) reduces its total length from 17 to 16, which is a length reduction, not a trivialisation. Their Miller-Schupp benchmark has 170 presentations for each n in 1..7 (1190 total); greedy solved 533, breadth-first search 278, each capped at one million nodes.
- Fagan et al., June 2026 (https://arxiv.org/abs/2606.21611): they enumerate 213,946 balanced presentations of the trivial group of length at most 19 and solve 125,192 of them by greedy search with a 10-million-node budget (the AC-19 dataset), plus AC-1M with 1,136,154 presentations of length at most 30; they state that "famous potential counterexamples like AK(3) lie beyond current reach" and that "scrambling known hard presentations like AK(3) produces presentations trapped in the same local minimum".
- Lisitsa, "New Andrews-Curtis trivializations for Miller-Schupp group presentations", Examples and Counterexamples 6 (2024) 100168, https://doi.org/10.1016/j.exco.2024.100168: automated theorem proving gives trivialisations of MS_n(w*) for n = 3,...,8. That is the Miller-Schupp family, not AK, but by Section 7 it is AC-equivalent territory.

## 10. What is actually in the scored pool

Everything in this section is my own reconstruction against upstream/competition/tools/verifier/data/manifest.json and is reproducible; the matching convention is "equal to the reconstructed relator up to cyclic rotation and inversion, and up to the order of the two relators".

Exact AK(n) instances: ac-09594 (AK(2), length 11), ac-00399 (AK(3), length 13), ac-00472 (AK(4), length 15), ac-02839 (AK(5), length 17), ac-06362 (AK(6), length 19), ac-04302 (AK(7), length 21). AK(1) and AK(8) are not in the pool.

Swap images under x <-> y of AK(n): ac-04359 (image of AK(2), length 11) and ac-06945 (image of AK(3), length 13). ac-04359 has length 11, so it is AC-trivial by the length <= 12 result; ac-06945 is AC-equivalent to AK(3) by Proposition 3.7, which applies because 3 > 2. Concretely, ac-06945 has relators [(yxy)^-1(xyx), y^-3 x^4], and applying x <-> y to ac-00399 gives [(xyx)^-1(yxy), x^-4 y^3], which is ac-06945 with both relators inverted; relator inversion is move 0 or move 1, so ac-06945 is AC-equivalent to ac-00399 by Panteleev-Ushakov Proposition 3.7.

Miller-Schupp instances AC-equivalent to AK(n): by Section 7, AK(n) is AC-equivalent to MS(n, x^-1 y x y) (Theorem 6 with k = 0, then MMS02 Proposition 1.3). Reconstructing MS(n, x^-1yxy) as r0 = x^-1 y^n x y^-(n+1) and r1 = x (x^-1yxy)^-1, and matching, gives: ac-06556 (n = 3, length 14), ac-06388 (n = 4, length 16), ac-01223 (n = 5, length 18), ac-06364 (n = 6, length 20), ac-06865 (n = 7, length 22). Each of these corresponds to a Miller-Schupp row with status_at_freeze = open (ms1190_metadata.csv seq 59, 60, 61, 62, 63), which is why they are scored.

So at least eleven scored presentations are AC-equivalent to AK(n) for some n in {3,4,5,6,7} and are therefore open: the five exact AK instances with n from 3 to 7, the five Miller-Schupp instances just listed, and ac-06945. Two more, ac-09594 and ac-04359, are AC-equivalent to AK(2) and hence AC-trivial. Any verified trivialisation of one member transfers to the others at the cost of composing with the published AC-equivalences, whose move counts I have not worked out. "At least" is the right word: I can only detect the AK commutator relator inside one of the two relators, so AC-images and longer relatives are invisible to this test.

The AK commutator relator itself is common in the pool: 40 of the 10,115 AC challenges have one relator equal to xyx(yxy)^-1 up to cyclic rotation and inversion. Of these, 8 are the power-form instances listed above (ac-04302, ac-04359, ac-00399, ac-00472, ac-02839, ac-06362, ac-06945, ac-09594); the remaining 32 have an arbitrary second relator and I found no published statement about their AC class. The full list of 40 ids: ac-00170, ac-00261, ac-00399, ac-00472, ac-01011, ac-01208, ac-01475, ac-01754, ac-02418, ac-02689, ac-02839, ac-02943, ac-03025, ac-03052, ac-03061, ac-03439, ac-04302, ac-04359, ac-04400, ac-04482, ac-04559, ac-05125, ac-05818, ac-05909, ac-05973, ac-06296, ac-06362, ac-06672, ac-06945, ac-07215, ac-07251, ac-07373, ac-07500, ac-08053, ac-08703, ac-09025, ac-09063, ac-09192, ac-09594, ac-10052.

## What this changes for our entry

1. AK(3) is not a single target in the pool but one of at least three scored presentations in its AC class (ac-00399, ac-06945, ac-06556), so one worked path can be cashed in more than once.
2. The same holds for AK(4) to AK(7): each has an AC-equivalent Miller-Schupp instance in the pool, so the 550 open MS instances are not 550 independent problems.
3. Solving any of these would settle a question open since 1985 and belongs in the Proof Track, not only in the Discovery Track; it would not settle AK(n) for other n.
4. Do not cite MMS02, or arXiv:2501.18601v1, as proving that AK(3) is stably AC-trivial; the claim was withdrawn in 2025 and the present status is open.
5. When comparing path lengths, remember that AK(2)'s provably shortest trivialisation is 14 essential moves in the ACME count, and each ACME move can cost several ac-r2-v1 moves, so the verifier count for AK(2) is larger than 14.
6. Total length identifies AK-hard instances only up to 13, so any hardness estimate beyond that has to come from search, not from the classification theorem.


---

# Published computational and machine-learning work on Andrews-Curtis: a sourced inventory

Status: PARTLY VERIFIED

Everything below was read from a primary source (paper, PDF, abstract page, repository API) on 2026-11-03 unless it carries the tag UNVERIFIED inline. Where I could not open a source I say so. No solution path for any scored challenge id appears in this file, and no path here was computed by me.

## Why this file exists

The Proof Track and our own Discovery work both need one thing that is easy to get wrong: knowing what the published baselines actually are, in what move-count convention, on what family, with what code. The literature is small, spans 25 years, and mixes several incompatible length conventions. This file separates what is verified from what is folklore.

## Move-count conventions, read this before comparing any two numbers

Path lengths in the literature are not automatically comparable to `ac-r2-v1` counts. Four separate conventions occur.

1. Conjugation granularity. `AC.lean` and this literature's "AC3" allow conjugation by an arbitrary word. The verifier `ac-r2-v1` allows only conjugation by one generator letter or its inverse per move. These agree in cost: conjugating by a freely reduced word of length L takes exactly L verifier moves (apply the letters from last to first), and no verifier move conjugates by more than one letter. Havas and Ramsay state the same convention explicitly: "arbitrary conjugation is simply a succession of AC3 moves" (p. 62 of https://staff.itee.uq.edu.au/havas/2003hr.pdf). So generator-conjugation counts in Miasnikov, Havas-Ramsay, Shehper et al. and Lisitsa are on the same scale as ours.
2. Essential moves. Havas and Ramsay prune moves that only cyclically permute or invert relators and call the rest "essential" (same PDF, pp. 64-65). Their shortest-path claims are about essential length. Our verifier charges for every move, so their numbers are lower bounds on ours, not equal.
3. Endpoint. Most of the literature targets the trivial presentation up to permutation and inversion of the generators, or works modulo Aut(F2). `ac-r2-v1` demands exactly the ordered pair `[[1],[2]]`. The verifier's own `canonicalization_table` (`upstream/competition/tools/verifier/data/move_spec.json`) shows a signed permutation of the endpoints costs up to 5 further moves. Any published length must be adjusted by up to 5 before it is a length in our metric.
4. Supermoves and quotient spaces. Fagan et al. report lengths in substitution steps, not primitive AC moves (arXiv:2606.21611, caption of Figure 7). Panteleev and Ushakov search modulo Aut(F2) after proving that automorphism moves are AC-realised on AK(n) presentations specifically (arXiv:1609.00325, Section 3). Lisitsa showed by finite countermodel finding that adding automorphic transformations to the AC rules gives a non-equivalent system of transformations (AITP 2019 abstract, https://aitp-conference.org/2019/abstract/paper%2024.pdf). Consequence for us: a path found in an Aut(F2) quotient is not automatically an AC path.

## The classical search line

### Miasnikov 1999/2003, genetic algorithms

A. D. Miasnikov, "Genetic algorithms and the Andrews-Curtis conjecture", International Journal of Algebra and Computation 9(6) (1999) 671-686, doi 10.1142/S0218196799000370. Author PDF: https://web.stevens.edu/algebraic/alexeim/Publications/AC%20Conjecture/ACalex.pdf. arXiv version: arXiv:math/0304306.

Claims, from the paper. Theorem 1: all presentations in the Akbulut-Kirby series and the Miller-Schupp series with total relator length at most 12 satisfy the conjecture; there are 273 such presentations in these two series. The paper also asserts that all balanced presentations of the trivial group known to the author with total length at most 12 satisfy the conjecture. The concrete headline result is a 21-transformation chain trivialising `<x,y | xyx = yxy, x^2 = y^3>`, which is AK(2), of length 11, not AK(3) (the paper says "the shortest one in the series n >= 2"). The method is a genetic algorithm over the 3n^2 elementary moves at rank n, with AC3 split into the two one-sided conjugations AC3' and AC3''. No code is linked in the paper; I did not find a public implementation (absence of evidence, not verified absence).

Sizes: singleton families of length 11 and 12 plus the 273 presentations of length at most 12 in the two series. Path lengths: 21 moves for AK(2), described by the author as 16 moves plus 2 further moves per AC3 split.

### Myasnikov and Miasnikov 2001, classification at length 12

A. Myasnikov and A. Miasnikov, "Balanced presentations of the trivial group on two generators and the Andrews-Curtis conjecture", in Groups and Computation III, de Gruyter, Berlin, 2001, pp. 257-263. I did not open the paper. Two independent traces: the author's publication list (https://web.stevens.edu/algebraic/alexeim/Publications/Computer%20Science%20methods%20in%20Algebra/CS%20methods%20in%20algebra.htm), which states that they described all trivial (perfect) groups given by balanced presentations of length at most 12 and proved that every balanced two-generator presentation of the trivial group satisfies AC; and Havas and Ramsay (p. 62), who write "Miasnikov and Myasnikov [9] have shown that the conjecture holds for all balanced presentations of the trivial group on two generators with the total length of the relators at most twelve". Treat the exact scope of the enumeration as PARTLY VERIFIED: the length-12 statement is corroborated twice, the wider "every balanced two-generator presentation" phrasing comes only from the author's own summary.

### Havas and Ramsay 2003, exhaustive breadth-first search (ACME)

G. Havas and C. Ramsay, "Breadth-first search and the Andrews-Curtis conjecture", International Journal of Algebra and Computation 13(1) (2003) 61-68, doi 10.1142/S0218196703001365. Full PDF: https://staff.itee.uq.edu.au/havas/2003hr.pdf. Project page for the ACME software: https://staff.itee.uq.edu.au/havas/ACME/.

This is the most useful paper for calibration, because it publishes both path lengths and genuine lower bounds.

- Length-10 warm-up `<a,b | ab = a^2, ba = b^2>`: unconstrained search to depth 8 visits 1, 12, 101, 782, 5906, 44048, 326200, 2406914, 17724982 presentations. With both relators bounded by length 5 the search completes in 1.5 s over 31240 presentations and gives 8 proofs, four of length 10 and four of length 11. After pruning, essential length 7, and exhaustive testing over all 100 cyclic-permutation/inversion forms shows no shorter essential proof exists.
- AK(2) (`<a,b | a^2 = b^3, aba = bab>`): Miasnikov's chain was 18 essential moves and needed intermediate length 25. ACME shows no proof exists with intermediate presentations of length at most 12; length 13 allows 19 essential moves; length 15 allows 14 essential moves. A bidirectional unconstrained search (forward from the presentation, backward from `(a,b)`) proved no proof exists in fewer than 14 essential moves, in 37 minutes of CPU time and about 2 GB.
- The four hard Miller-Schupp length-12 presentations with w = y^{+-1} x y^{+-1} x^{-1}: Miasnikov gave 17 essential moves for one using two Whitehead automorphisms; ACME gives direct proofs of 14, 14, 23 and 23 essential moves.
- Length-13 classification. Theorem: if a two-generator balanced presentation has total relator length at most 13 and trivial abelianisation, the group is trivial or is L2(5), the perfect group of order 120; if the group is trivial, the presentation is AC-equivalent to the standard presentation or to `<x,y | x^3 = y^4, xyx = yxy>`. So AK(3) is the unique minimal potential counterexample up to AC-equivalence.

Software: ACME, written in C, was distributed from the second author's then web page (http://www.itee.uq.edu.au/~cram per the paper). I did not verify that this download is still live. Related tool: PEACE, which turns Todd-Coxeter proofs into AC proofs, in Havas and Ramsay, "Andrews-Curtis and Todd-Coxeter proof words", Groups St Andrews 2001 in Oxford, LMS Lecture Note Series 304, CUP 2003, 232-237, doi 10.1017/CBO9780511542770.022.

### Bowman and McCaul 2006, disk-based search

R. S. Bowman and S. B. McCaul, "Fast searching for Andrews-Curtis trivializations", Experimental Mathematics 15(2) (2006) 193-197, doi 10.1080/10586458.2006.10128962. Abstract: a high-performance program enumerating the AC tree with a disk-based hash table of seen words, plus measurements of the growth of the searched Cayley graph. No family sizes or path lengths are in the abstract; I did not obtain the full text. Shehper et al. cite it, with Havas-Ramsay and Panteleev-Ushakov, as one of the failed attempts on AK(3) (arXiv:2408.15332v2, p. 7).

### Panteleev and Ushakov 2019, AC-moves plus Aut(F2) and normal forms

D. Panteleev and A. Ushakov, "Conjugacy search problem and the Andrews-Curtis conjecture", Groups Complexity Cryptology 11(1) (2019) 43-60, doi 10.1515/gcc-2019-2005. arXiv:1609.00325, PDF text used here.

Content: a new generalised move (ACM-move) built on conjugacy search, an equivalence relation on rank-2 pairs with normal forms, and a proof that automorphism moves may be used together with AC moves on AK(n) presentations. Results: no AK(n) presentation with n > 2 was trivialised. Enumeration around AK(3) with a single-relator length bound L = 20 and total length T up to 20 took 10 days wall clock and 207 CPU-days on two 8-core 3.1 GHz Xeon E5-2687W machines with 64 GB, never exceeding 8 GB; the row counts stabilise, and the authors conjecture 3356 normal forms of AK(3)-equivalent presentations of total length at most 20 and no canonical one among them. They also dispose of old non-counterexamples quickly: AK(2) and the Gordon presentation in fewer than 5 ACM-moves, under 10 seconds per core. They publish three reference tables of Miller-Schupp type presentations (failed equivalences, automorphic equivalences but no trivialisation, trivialisable).

Caveat for our entry: the L = 20 bound is a search bound on a normal-form representation, not a theorem, and the paper says the bound "can increase length of one of the words beyond L (which is allowed in our implementation)". Shehper et al. summarise it as "no sequence of AC-moves that allows relator lengths to increase up to 20 trivializes AK(3)" (arXiv:2408.15332v2, p. 7); that summary is slightly stronger than the paper, and we should cite the paper's own wording.

## The machine-learning line

### Shehper et al. 2024/2025, RL environment, greedy and BFS baselines

A. Shehper, A. M. Medina-Mardones, L. Fagan, B. Lewandowski, A. Gruen, Y. Qiu, P. Kucharski, Z. Wang, S. Gukov, "What makes math problems hard for reinforcement learning: a case study", arXiv:2408.15332v2 (11 Feb 2025), DOI 10.48550/arXiv.2408.15332; NeurIPS 2025, https://proceedings.neurips.cc/paper_files/paper/2025/hash/ea8c9cd935dc62e0288bbf33a15e65e9-Abstract-Conference.html. PDF text read. Code: https://github.com/shehper/AC-Solver, latest commit fd65d8f6464eb6ebc4d4814051b36eafdf4028ad (committer date 2025-08-11), confirmed through the GitHub API.

Benchmark: the 1190 Miller-Schupp presentations with n <= 7 and length(w) <= 7, which is exactly the MS-1190 denominator in `upstream/competition/tools/verifier/data/ms1190_metadata.csv`.

Numbers, from the paper.
- Greedy search, 1 million node cap: 533 of 1190 solved. Breadth-first search, same cap: 278. Per-relator length was allowed to grow to 2*max(2n+3, length(w)+1)+2.
- Greedy solved every presentation of length below 14. At length 14 exactly six presentations were not solved. Four were verified AC-equivalent to AK(3) with no move sequences published; the other two could be connected neither to AK(3) nor to the trivial presentation by paths where both relators stay shorter than 20.
- Longest greedy path reported: 344 moves, for one n = 5 presentation.
- PPO agents with constant horizon: 431 (T = 200), 402 (T = 400), 219 (T = 2000) of 1190. PPO underperformed greedy overall.
- PPO newly solved two MS presentations that greedy missed, with raw paths of 205 and 1085 moves; after deleting move subsequences that act trivially, 195 and 381 moves. Initial lengths 17 and 19; peak lengths 29 and 30.
- Mathematical results: Theorem 2, MS(1,w) is AC-trivial for all w; Theorem 3, MS(n, w*) with w* = y^{-1} x y x^{-1} is AC-trivial for all n; the 1-parameter family MS(n, w_k) with w_k = y^{-k} x^{-1} y x y is one AC-equivalence class for each n and contains AK(n) by Proposition 5 (attributed there to MMS02); Theorem 4/Theorem A, AK(n) is AC-equivalent to a presentation of length n+11, a length reduction for all n >= 5 from the original 2n+7.
- Proposition 5 is from A. Myasnikov, A. Myasnikov, V. Shpilrain, "On the Andrews-Curtis equivalence", Contemporary Mathematics 296 (2002). The same paper's claim that a specific length-15 presentation is stably AC-trivial is reported by Shehper et al. to rest on a misprint in MMS02 p. 10 that went unnoticed for over 20 years (arXiv:2408.15332v2, p. 5). Anyone citing MMS02 for stable AC should read that passage first.

### Fagan et al. 2026, ICML, supermoves, datasets, pretrained model

L. Fagan, M. Tarquini, A. Shehper, M. Manko, A. Gruen, C. Huang, G. Butbaia, D. Passaro, S. Gukov, "The Two-Hump Problem: Bridging the Difficulty Gap in Mathematical Reinforcement Learning", arXiv:2606.21611 (19 Jun 2026), accepted at ICML 2026, DOI 10.48550/arXiv.2606.21611. PDF text read. Code and data: https://github.com/Math-AI-Caltech/ACSolverX, commit 6a12515fe1d95178a483b76d5553266e61122417 (README read at that commit).

Numbers, from Table 1 and the text.
- Greedy search with AC moves (the previous state of the art): 533 of 1190, matching Shehper et al.
- Greedy search with substitution supermoves: 604 at 10K nodes, 634 at 100K, 640 at 1M, 640 at 10M. The paper reports about a 1600x exploration-efficiency gain over the baseline greedy search.
- PPO with AC moves and ResNet: 457. PPO with substitutions and the Dual-Ring Transformer: mean 588.2 over 5 seeds, max 591. Adding AC-19 and AC-1M training data: mean 607.2, max 610.
- Path lengths are reported in substitution steps (supermoves), explicitly not in primitive AC moves, so they are not comparable to our counts.
- Mathematical claims: over 100 new MS presentations trivialised; the 550 unsolved MS presentations are grouped into 261 AC-equivalence classes with minimal representatives. The paper does not publish the connecting paths or the classification algorithm (this absence is asserted by Carreras 2026, arXiv:2607.23611, Section 6; I did not find paths in the repository either).

Artifacts at commit 6a12515: `data/1190MS.txt` (the 1190 benchmark, stored in canonical form: each relator is the lexicographically minimal element among cyclic rotations of itself and its inverse, and the two relators are ordered lexicographically), `data/AC19.txt` (140,535 presentations of length at most 19), `data/AC1M.txt.gz` (1,136,154 presentations of length at most 30), `beam/beam_search.py`, a pretrained checkpoint (`610model`), `greedy_search.ipynb`, `ppo_ac_s.py`. The datasets contain presentations, not paths; solved paths live inside checkpoints under `ppo_checkpoints/<name>/` and there is a validator `scripts/check_checkpoint_paths.py`. The abstract of arXiv:2606.21611 gives 125,192 for AC-19 while the README at this commit says 140,535; the two numbers come from different versions and we should quote the README with the commit hash if we cite a count.

Caution if we reuse these artifacts: their canonical form inverts and reorders relators. Our verifier wants the ordered pair `(x, y)`, so a path transported from their format needs explicit bookkeeping of every relator swap and generator inversion, and generator inversions are not free (see the Lisitsa 2019 non-equivalence result above).

### Zhang et al. 2025, Lean plus LLM lemmas plus RL

C. Zhang, A. Zhou, R. J. George, S. Gukov, A. Anandkumar, "AI-driven mathematical discovery for the Andrews-Curtis conjecture", NeurIPS 2025 Workshop MATH-AI, https://openreview.net/forum?id=lt3Lpa4d2d. UNVERIFIED content: OpenReview served a Cloudflare browser check to every request I made, so I could not read the paper. What is verified is only that Fagan et al. cite it, at arXiv:2606.21611, related-work section, as combining Lean-based formal verification and LLM-extracted lemmas with RL for AC trivialisation.

### Krawiec and Swan 2016, ensemble learned distance metrics

K. Krawiec and J. Swan, "Distance Metric Ensemble Learning and the Andrews-Curtis Conjecture", arXiv:1606.01412, DOI 10.48550/arXiv.1606.01412. Abstract: quality measures induced from problem structure and combined by ensemble machine learning to drive search; this eliminated 19 potential counterexamples whose status had been unknown for years. I read only the abstract. No path lengths, family names or code are given there.

### Swan, Ochoa, Kendall and Edjvet 2012, fitness landscape analysis

J. Swan, G. Ochoa, G. Kendall, M. Edjvet, "Fitness landscapes and the Andrews-Curtis conjecture", International Journal of Algebra and Computation 22(2) (2012) 1250009, doi 10.1142/S0218196711006753. Author PDF: https://www.graham-kendall.com/papers/sgke2012.pdf. Two instances only, HR2 (sequence length 5) and AK2 (length 10). Conclusion: large plateaus dominate the landscape, no alternative fitness function carries large-scale structure, and this is the authors' explanation for Miasnikov's genetic algorithm needing a 95 percent mutation rate, effectively degenerating to random search. This is the clearest published negative result about heuristic search on AC.

## Automated theorem proving: the Lisitsa line

This line currently holds the record for the longest published AC path lengths, and it is the strongest evidence that length-increasing search pays.

- "Towards computer-assisted proofs of parametric Andrews-Curtis simplifications, II", LPAR 2024 Complementary Volume, Kalpa Publications in Computing 18, 131-136, doi 10.29007/p2w1. Simplification steps for the family MS_n(w*): n = 2, 34 steps (0.05 s); n = 3, 85 steps (0.66 s); n = 4, 242 steps; counts more than double from n to n+1 for 3 <= n < 6; n = 6 about 1282 steps found in over 10600 s; n = 7 confirmed only with the EN encoding, 42681 s of Prover9, giving 892 macrosteps and no extracted elementary moves; n = 8 proved, 189707 s, 9 GB, proof length 6270 steps. Encoding names IG, IN, EN and the "I-R2R" axiom are the author's; a negative result worth keeping is that automated countermodel finding can show impossibility of trivialisation by subsystems of AC moves.
- "New Andrews-Curtis trivializations for Miller-Schupp group presentations", Examples and Counterexamples 6 (2024) 100168, doi 10.1016/j.exco.2024.100168. MS_n(w*) trivialised for n = 3,4,5,6,7,8, with two conjectures on the shape of the simplifications. Supplementary material at doi 10.5281/zenodo.14647749.
- "Automated theorem proving reveals a lengthy Andrews-Curtis trivialization for a Miller-Schupp trivial group presentation", Examples and Counterexamples (2025), ScienceDirect PII S2666657X2500028X, preprint https://papers.ssrn.com/sol3/papers.cfm?abstract_id=5100345. MS_9(w*) = `<a,b | a^{-1} b^9 a b^{-10}, a^{-1} b^{-1} a b a^{-1}>` trivialised in 8634 elementary moves, the longest published AC sequence, found by Prover9 in about 74 days and over 56 GB.
- Earlier stage: "Automated Reasoning for the Andrews-Curtis Conjecture", AITP 2019 abstract, https://aitp-conference.org/2019/abstract/paper%2024.pdf, which answers Panteleev and Ushakov's open question negatively: adding automorphic transformations to the AC rules does not give an equivalent system.

Scale comparison that matters for us: a presentation of total length 23 (MS_9(w*)) needed 8634 published AC moves. That is two orders of magnitude beyond anything discovery-track style search has produced, and it is consistent with the superexponential lower bounds below.

## The 2026 certificate work

J. Carreras, "Machine-checkable equivalence certificates at the length-14 Andrews-Curtis frontier", arXiv:2607.23611 (26 Jul 2026), DOI 10.48550/arXiv.2607.23611, single author, preprint, not refereed. Artifacts: https://github.com/joe-carr-data/ac-certificates, commit d347fc4764ee55de6fc779fe697769127dde48e3 (22 Jul 2026), archived at doi 10.5281/zenodo.21499081. I read the abstract and the repository metadata but did not replay any certificate, so every claim here is UNVERIFIED by me beyond the abstract's own wording. Claims: four explicit AC-equivalences among the six hard length-14 MS presentations, in 36, 85, 66 and 13 packaged moves (58, 155, 101 and 22 classical moves); the last two connect MS(3, yx^2y) and MS(3, y^{-1}x^2y^{-1}) to AK(3), which if correct makes part of the length-14 collapse public for the first time; a substitution-graph bottleneck distance of exactly 19 to AK(3) from one case and at least 27 for the MS(2) cases; an analysis of the Two-Hump classification table and an audit of its solved set. Note the paper's framing claim that the length-13 classification is Havas-Ramsay's, which matches the primary source quoted above.

## Superexponential lower bounds, as the reason the baselines look the way they do

M. R. Bridson, "The complexity of balanced presentations and the Andrews-Curtis conjecture", arXiv:1504.04187 (2015), DOI 10.48550/arXiv.1504.04187. Theorem A, read from https://ar5iv.labs.arxiv.org/html/1504.04187: for k >= 4 there are explicit sequences of k-generator balanced presentations P_n of the trivial group with relator length sum at most 24(n+1), AC-trivialisable, and requiring at least Delta(floor(log2 n)) dihedral AC moves, where Delta(0) = 2 and Delta(m+1) = 2^{Delta(m)}. Bridson counts r_j -> r_j (u r_i^{+-1} u^{-1}) as one move. Also: B. Lishak, "Balanced finite presentations of the trivial group", Journal of Topology and Analysis 9(2) (2017) 363-378, doi 10.1142/S1793525317500182. These are lower bounds on length, not obstructions to AC-triviality, and they say nothing about AK(3) specifically.

## Summary table of achieved path lengths

| Work | Method | Family and size | Path lengths reported | Code |
|---|---|---|---|---|
| Miasnikov 1999 | genetic algorithm | 273 presentations of length <= 12 in AK and MS series | 21 moves for AK(2) (length 11) | none found |
| Myasnikov and Miasnikov 2001 | exhaustive plus GA | all balanced 2-generator trivial presentations of length <= 12 | not stated in the traces I saw | none found |
| Havas and Ramsay 2003 | BFS, ACME | length <= 13 classification; did not attempt 1190 | 7 essential (proved shortest), 14 essential for AK(2) (proved shortest), 14/14/23/23 essential for four length-12 MS cases | ACME, availability unverified |
| Bowman and McCaul 2006 | BFS with disk hash | not stated in abstract | not stated in abstract | not stated |
| Panteleev and Ushakov 2019 | ACM moves, Aut(F2) normal forms | AK(3) neighbourhood to relator length 20; MS samples | none for AK(3); under 5 ACM moves for old examples | none found |
| Krawiec and Swan 2016 | learned distance metrics | unnamed potential counterexamples | not stated in abstract; 19 eliminated | not stated |
| Shehper et al. 2025 | greedy, BFS, PPO | 1190 MS presentations, n <= 7, length(w) <= 7 | 533 greedy, 278 BFS, 431 PPO, longest greedy 344, two PPO-only at 195 and 381 | shehper/AC-Solver at fd65d8f |
| Lisitsa 2024, 2025 | Prover9 | MS_n(w*), n = 2..9 | 34, 85, 242, ..., 1282, ..., 6270, 8634 steps | Zenodo 14647749 |
| Fagan et al. 2026 | supermove greedy, beam, PPO | 1190 MS plus AC-19 and AC-1M | 640 greedy, 610 PPO (in supermoves, not comparable) | Math-AI-Caltech/ACSolverX at 6a12515 |
| Carreras 2026 | certificate construction, bottleneck search | six length-14 MS presentations | 36, 85, 66, 13 packaged moves | joe-carr-data/ac-certificates at d347fc4 |

## Negative findings, stated as such

- I found no published SAT, CP or SMT encoding of Andrews-Curtis trivialisation. Searches run on 2026-11-03 covered the terms SAT, planning, constraint programming and encoding together with Andrews-Curtis, and returned the works above instead. This is absence of evidence, not a verified absence. If our entry wants to claim that the SAT route is unexplored, we should say "we did not find" rather than "there is none".
- I found no public code for Miasnikov's genetic algorithm, Myasnikov-Miasnikov, Havas-Ramsay ACME (the 2003 URL is likely dead; I did not test it), Bowman-McCaul, or Panteleev-Ushakov. The only public, runnable AC search stacks I verified are shehper/AC-Solver and Math-AI-Caltech/ACSolverX, plus the Carreras certificate artifact.
- OpenReview refused automated access with a browser check, so the Zhang et al. content is unverified. Do not cite its numbers.

## What this changes for our entry

- Our move metric agrees with the published generator-conjugation counts, so a length L path here is comparable with the literature after subtracting at most 5 for endpoint canonicalisation and after dropping "essential move" pruning. Cite lengths with the convention stated.
- The two honest frontiers are: length <= 12 fully solved (Myasnikov-Miasnikov) and length 13 solved modulo AK(3) (Havas-Ramsay). Nothing published resolves AK(3), and the strongest negative evidence is Panteleev-Ushakov's length-20 bounded enumeration.
- The 550 open MS instances in our pool are reported by Fagan et al. to fall into 261 AC-equivalence classes, but the connecting paths are not published. Chasing class representatives, and deriving our own links between class members, beats treating 550 cases as independent.
- Public reusable assets, all outside our scored pool: AC-19 (140,535 presentations of length <= 19) and AC-1M (1,136,154 of length <= 30) as hard-instance generators and as heuristic training data, plus a pretrained beam-search model. Reusing them requires re-expressing paths in the ordered `(x, y)` target convention.
- Lisitsa's 8634-move trivialisation proves that instances of a size well inside our pool can need very long paths, so a Discovery strategy that caps path length will miss them, and a Proof Track submission should not assume short paths exist.
- Do not build on the MMS02 stable-AC claim without checking the misprint reported by Shehper et al., and do not transport paths found in an Aut(F2) quotient into an AC certificate, since Lisitsa 2019 shows the systems differ.


---

Invariants and obstructions for Andrews-Curtis triviality: what can exclude a balanced presentation, and what can only bound path length

Status: PARTLY VERIFIED

## Scope and conventions

This note asks one question: which invariants can obstruct Andrews-Curtis (AC) triviality of a balanced rank-2 presentation, as opposed to merely bounding the length of a trivialisation. It is written for the Proof Track and for our own orientation. I write no solution path for any scored challenge id and I create no submission file.

Sources are given inline as DOI, arXiv id or URL, with the upstream repository pinned at commit `a0fd6e6f52d82c93ccc06ab91d81e8fa3678256e`. Where a statement is my own deduction rather than a quotation I say so. Where a claim rests on memory and I did not open the source I mark it UNVERIFIED.

The competition's move set is fixed by `ac-r2-v1`: 14 moves, two relator inversions, four right multiplications by the other relator or its inverse, eight conjugations by a single generator letter or its inverse, target the exact ordered pair `[[1],[2]]` (`upstream/competition/tools/verifier/README.md`, and `upstream/competition/tools/verifier/data/move_spec.json`). The formal counterpart is `AC.Step` in `upstream/competition/tools/lean/AC.lean`.

## 1. The one obstruction that really is an obstruction: the presented group

Every AC move preserves the normal closure of the relator tuple in the free group, and hence preserves the presented group up to isomorphism. Concretely, for a tuple `R` of relators in the free group `F`: replacing `r_i` by `r_i^{-1}`, by `w r_i w^{-1}`, or by `r_i r_j` with `i != j` leaves the normal closure `<R>^F` unchanged, because `<r_i r_j, r_j> = <r_i, r_j>` and conjugation is an inner automorphism. Therefore `PresentsTrivialGroup` is an AC-invariant.

The `i != j` hypothesis is load bearing, and both reference implementations enforce it. `AC.lean` guards `mulRight` with `i != j` and its docstring says the guard "excludes squaring a relator, which need not preserve the presented group". The verifier's move table likewise never squares a relator (`upstream/competition/tools/verifier/README.md`, "AC moves"). So the two designs agree on exactly this point.

Consequence for the Proof Track: a presentation whose group is not trivial cannot be AC-trivial, and it is also not a counterexample in the competition's formal sense, since `AC.IsCounterexample` requires `PresentsTrivialGroup` as its first conjunct (`upstream/competition/tools/lean/AC.lean`). Any disproof submission must therefore exhibit a presentation of the trivial group with no AC path, and the only invariant that can exclude AC-triviality in general is the presented group itself. That is the central open problem, not a technique.

This is also why the literature computes triviality rather than invariants. Miasnikov and Myasnikov list all balanced rank-2 presentations with total relator length at most 12 whose abelianisation is trivial, using the Whitehead algorithm, Todd-Coxeter and the Magnus package, and they recall in passing that "it is known that there is no algorithm to decide whether a group given by a finite presentation is trivial or not", citing Adjan and Rabin (`https://arxiv.org/abs/math/0304305`, Section 2).

## 2. The abelian Fox invariant is vacuous on the entire scored pool

Fox's free differential calculus (`Ann. of Math. (2) 57 (1953) 547-560`, DOI `10.2307/1969736`) gives, for a word `r` in generators `x_j`, derivatives `dr/dx_j` in the integral group ring. Composing with the augmentation `Z F_n -> Z` that sends every `x_j` to 1 maps `dr/dx_j` to the exponent sum of `x_j` in `r`.

**Lemma (mine, elementary).** Let `P = <x_1..x_n | r_1..r_n>` be a balanced presentation of the trivial group. Then the augmented Fox matrix `J = (dr_i/dx_j)^aug` is an `n x n` integer matrix with determinant `+1` or `-1`. Consequently (a) the abelian Alexander polynomial of `P` is 1, (b) the elementary ideal generated by the `n x n` minors of `J` is the unit ideal, (c) the relation module `R_ab = R/[R,R]` is free abelian of rank `n`, and (d) `H_2` of the standard 2-complex vanishes.

Proof. For (a) and (b): the presentation presents the trivial group, so `G_ab = 0`, so `J` is surjective, so `det J = +-1` for the square matrix. For (c): the standard exact sequence of a presentation reads `0 -> R_ab -> (Z G)^n -> I G -> 0` with `I G` the augmentation ideal; for `G = 1` we have `I G = 0`, so `R_ab` is free of rank `n`. For (d): `H_2` of the standard 2-complex of a balanced presentation of `G = 1` is `ker(Z^n -> Z^n) = 0`. Nothing here uses anything beyond triviality of `G`.

So the whole abelian apparatus, Alexander polynomial, elementary ideals, relation module, `H_2`, cannot separate a potential counterexample from a trivialisable presentation. In topological language, a contractible 2-complex has no torsion or homology left to detect.

I checked the hypothesis of the lemma on the actual pool. All 10,115 `ac-` challenges in `upstream/competition/tools/verifier/data/manifest.json` have exponent-sum determinant `+1` (5,126 instances) or `-1` (4,989 instances), with no exception. So every scored presentation has trivial abelianisation and therefore a unit Alexander invariant. The reproduction script is in Appendix A. The computation certifies trivial abelianisation, not triviality of the group; by the Adjan-Rabin undecidability quoted above, no uniform test is available for the group itself.

## 3. The nonabelian refinements, and why they collapse here

**Full Fox matrix.** Over `Z F_n` the Fox matrix `(dr_i/dx_j)` is genuinely nonabelian, and its classical use is for presentations of groups with `G_ab != 0` (knot groups, lens spaces). For a presentation of the trivial group I could not find a published theorem asserting that an elementary ideal of the nonabelian Fox matrix is an AC-invariant, so I do not claim one; treat the nonabelian elementary ideal as UNVERIFIED as an AC-invariant. The mechanism is visible: under `r_i -> w r_i w^{-1}` the `i`-th row becomes `w (dr_i) + (1 - w r_i w^{-1})(dw)`, so invariance of the ideal generated by the maximal minors holds only granted that a complementary Fitting ideal is already the unit ideal, and no source I found states that condition for the trivial-group case.

**Whitehead group and simple homotopy type.** The dictionary between AC moves and 3-deformations of the standard 2-complex is due to P. Wright, "Group presentations and formal deformations", `Trans. Amer. Math. Soc. 208 (1975) 161-169`, DOI `10.1090/S0002-9947-1975-0380813-5`; its abstract states that formal deformations of dimension at most 3 among 2-polyhedra are explained by operations on finite presentations, valid for any simple homotopy type. The topological statement of the conjecture, that every contractible 2-complex 3-deforms to a point, is recorded in the Encyclopedia of Mathematics article "Low-dimensional topology, problems in", `https://encyclopediaofmath.org/wiki/Low-dimensional_topology,_problems_in`, which also lists the four algebraic moves including stabilisation and cites Wright for the equivalence.

The Whitehead group obstruction is vacuous in our case, by a one line computation: `Wh(1) = K_1(Z)/{+-1}` and `K_1(Z) = Z^x = {+-1}`, so `Wh(1) = 0`. A contractible 2-complex therefore has no torsion invariant that could distinguish its simple homotopy class from that of a point. For nontrivial fundamental groups the torsion does obstruct; for presentations of the trivial group it cannot.

**Metabelian quotients and K-theory.** Myasnikov, Myasnikov and Shpilrain, "On the Andrews-Curtis equivalence", `Contemp. Math. 296 (2002) 183-198`, DOI `10.1090/conm/296/05074`, arXiv `math/0302080`, study AC-equivalence in metabelian groups and connect it to K-theory. Their Theorem 1.6 states that in `M = F/[R,R]` there are infinitely many pairwise AC-inequivalent but stably AC-equivalent 2-tuples each of which has the same normal closure `R`; the proof uses non-tame invertible `2 x 2` matrices over Laurent polynomial rings, due to Bachmuth and Mochizuki, with a concrete example by Evans. Their Proposition 1.7 states that every matrix in `GL_2(Z[t^+-1])` is tame if and only if a corresponding statement about 2-tuples holds.

Deduction (mine): this obstruction is empty on the class we care about. For a presentation of the trivial group the normal closure is `R = F`, so `M = F/[F,F] = Z^n` is abelian, conjugation acts trivially, and the induced moves on tuples in `Z^n` generate `GL_n(Z)`: right multiplications give the elementary matrices and relator inversions give the diagonal sign changes. `GL_n(Z)` acts transitively on bases, so there is only one class and nothing is obstructed.

**Structural results that are not obstructions to triviality.** Roman'kov, "On the Andrews-Curtis groups: non-finite presentability", arXiv `2305.11838` (2023), proves that the group `AC(F_2)` generated by AC-moves is not finitely presentable, answering Question 18.89 of the Kourovka notebook. That constrains the transformation group, not AC-triviality of a presentation. Similarly, Barmak's example quoted by Fernandez shows that the `Q*` version of the generalised conjecture is strictly finer than simple homotopy equivalence for presentations of a nontrivial group (`B_1 = <x,y | [x,y], 1>` versus a two-relator `B_2`), another reminder that AC-type relations are finer than homotopy invariants; it says nothing about the trivial group.

## 4. What the literature uses instead of invariants

The accepted definition of a potential counterexample is not invariant-theoretic at all. Miasnikov and Myasnikov define a balanced presentation of the trivial group to be a potential counterexample if it is not known to be AC-equivalent to the standard presentation and no single elementary AC-transformation decreases the total relator length (`https://arxiv.org/abs/math/0304305`). The test is length descent, and search is the only tool.

Two results settle the problem completely at small total length.

Miasnikov and Myasnikov, "Balanced presentations of the trivial group on two generators and the Andrews-Curtis conjecture", in Groups and Computation III, 2001, DOI `10.1515/9783110872743.257`, arXiv `math/0304305`: Theorem 1.1 states that every balanced presentation of the trivial group on two generators with total relator length at most 12 satisfies the Andrews-Curtis conjecture. Theorem 1.2 states that for `<x,y | r, s>` with `|r| + |s| <= 12` and trivial abelianisation, the group is either trivial or is isomorphic to a specific group of order 120.

Havas and Ramsay, "Breadth-first search and the Andrews-Curtis conjecture", `Internat. J. Algebra Comput. 13 (2003) 61-68`, DOI `10.1142/S0218196703001365`, preprint at `https://staff.itee.uq.edu.au/havas/2003hr.pdf`, extend this to length 13. Their theorem: let `G` be defined by a balanced presentation on two generators with the sum of the relator lengths at most thirteen; then (i) if `G` has trivial abelianisation, `G` is trivial or is isomorphic to `L_2(5)`, the unique perfect group of order 120; (ii) if `G` is trivial, its presentation is AC-equivalent to the standard presentation or to `<x,y | x^3 = y^4, xyx = yxy>`. They also state that up to equivalence there is a unique minimum potential counterexample, namely that presentation, which is AK(3).

So at total length at most 13 the class is classified, and the classification is by exhaustive search plus group recognition, not by an invariant. Bowman and McCaul, "Fast searching for Andrews-Curtis trivializations", `Experiment. Math. 15 (2006)` (MR2253006), push the same technique to relator length 14 for one parametric family, and Fernandez reports that they also enumerated the `m = 3` Akbulut-Kirby case for total lengths 10 to 17 under an intermediate-length constraint without finding a trivialisation.

## 5. Lower bounds on path length: what exists and what does not

These are the only statements I found that limit how short a trivialisation can be. None is an obstruction to existence.

**Bridson.** "The complexity of balanced presentations and the Andrews-Curtis conjecture", arXiv `1504.04187` (2015). The abstract states that the paper obtains "large lower bounds on the complexity of Andrews-Curtis trivialisations, beginning in rank 4", using presentations `P_w` built from deficiency-1 groups `S`, so that if `w = 1` in `S` then `P_w` is AC-trivialisable and the number of moves needed is bounded below in terms of the Dehn function of `S`. Two limits on its use for us: the construction starts in rank 4, and it produces lower bounds, not obstructions. Fernandez's introduction summarises the consequence as a super-exponential minimal length in the total relator length (`https://arxiv.org/abs/1912.00115`, introduction). No published result of this kind covers rank 2 at length at most 40.

**Havas and Ramsay's shortest-proof results.** For the length-11 Akbulut-Kirby case `m = 2`, that is `<a,b | a^2 = b^3, aba = bab>`, Miasnikov had produced a proof chain of 18 essential moves that grows the presentation to length 25. Havas and Ramsay show that no proof is possible if all intermediate presentations are limited in length to at most 12, that 19 essential moves suffice if length 13 is allowed, and that 14 essential moves suffice if length 15 is allowed; combining a forward search with a reverse search from the target, they report that "an unconstrained search based on this idea established that no proof is possible in less than fourteen essential moves", with 37 minutes of CPU time and about 2 GB of memory (`https://staff.itee.uq.edu.au/havas/2003hr.pdf`, Section 3). This is the only published shortest-path theorem for a specific interesting presentation that I found, and it is a computer proof by meet-in-the-middle enumeration.

**Burns and Macedonska's derived-series complexity.** "Balanced presentations of the trivial group", `Bull. London Math. Soc. 25 (1993) 513-526`, DOI `10.1112/blms/25.6.513`. They define the complexity of a normally generating pair as the least number of elementary M-transformations needed to produce a tuple containing a primitive element, prove that the pair `{x^3 y^-1 x^-2 y, y^3 x^-1 y^-2 x}` has complexity greater than 1 (their Theorem 1), prove that every normally generating pair becomes AC-equivalent to `{x,y}` modulo the commutator subgroup `[R,S]` with complexity at most 2 (their Theorem 2), and that the complexity modulo the `n`-th derived subgroup is at most `3n - 1`. Their Remark 6 proposes exactly the lower-bound programme: show that the complexity modulo the derived series tends to infinity. That is a genuine lower-bound technique, not an obstruction to existence, and as far as I can tell it has not been carried out at our scale.

**What is missing.** No published lower bound applies to a specific rank-2 presentation of total relator length between 14 and 40. Any claim by us that a path is the unique shortest, or even shortest known, must therefore rest on our own exhaustive search, and the only precedent for making such a claim stick is the Havas-Ramsay pattern: an explicitly bounded search from both ends, with the bound and the search space published. The only published statement at our frontier is Carreras, "Machine-checkable equivalence certificates at the length-14 Andrews-Curtis frontier", arXiv `2607.23611` (July 2026), whose abstract reports AC-equivalences among six hard Miller-Schupp presentations of length 14 with explicit move counts (36, 85, 66 and 13 moves) and a bottleneck analysis in a restricted substitution-move graph. That is a prior-art fact for our orientation; I read only the abstract and have not verified its certificates.

## 6. A terminology trap that matters for our entry: Q**-trivial versus AC-trivial

The modern literature usually states the conjecture with a larger move set. Fernandez, "Morse theory for group presentations", `Trans. Amer. Math. Soc. 377 (2024) 2495-2523`, DOI `10.1090/tran/8958`, arXiv `1912.00115`, lists operations (1) inverse, (2) right multiplication by another relator, (3) conjugation by an arbitrary word, (4) add a generator together with its defining relator or the inverse operation, (5) apply an automorphism of the free group to all relators, (6) add a relator `1`, and calls sequences of (1) to (5) `Q**`-transformations. She then writes "we prove that the presentation AK_2 ... satisfies the Andrews-Curtis conjecture" on the strength of a `Q**`-trivialisation. Her proven examples are AK_2, the Miller-Schupp presentation `MS_3(w_*)` with `w_* = y^-1 x y x^-1`, Gordon's family `G_{n,m,p,q} = <x,y | x = [x^m,y^n], y = [y^p,x^q]>` for a subfamily, and Barmak's nontrivial-group example.

`Q**` includes stabilisation, so `Q**`-triviality is the competition's Stable AC, not its AC. Whether `Q**`-triviality implies AC-triviality at fixed rank is, as far as I could tell, not known; UNVERIFIED as a statement about the literature, but supported by the fact that Miasnikov, Myasnikov and Shpilrain prove that stable AC-equivalence is strictly coarser than AC-equivalence in metabelian quotients (Theorem 1.6 above). A Proof Track submission that cited Fernandez as if she established fixed-rank AC-triviality of AK_2 would be making an unsupported claim.

By contrast, Shehper, Medina-Mardones, Fagan, Lewandowski, Gruen, Qiu, Kucharski, Wang and Gukov, "What makes math problems hard for reinforcement learning: a case study", arXiv `2408.15332`, NeurIPS 2025, state their moves as AC1 `r_i -> r_i r_j` for `i != j`, AC2 `r_i -> r_i^-1`, AC3 `r_i -> g r_i g^-1` with `g` a generator or its inverse. That is exactly the verifier's move set, so their paths transfer to `ac-r2-v1` up to bookkeeping. Their Theorem B states that the Miller-Schupp presentations `MS(1,w)` for all `w`, `MS(n,w_*)` for all `n > 0`, and `MS(2,w_k)` with `w_k = y^-k x^-1 y x y` are AC-trivial, and that for fixed `n` all `MS(n,w_k)` are AC-equivalent to each other and to `AK(n)`. Their Theorem 10 gives two further presentations solved by an RL agent, with paths of 205 and 1085 moves reduced to 195 and 381. They also report that greedy search solved 533 of the 1190 Miller-Schupp instances with `n <= 7` and `|w| <= 7` under a one-million-node cap, against 278 for breadth-first search.

## 7. Verified data facts about the scored pool

These are my own computations on `upstream/competition/tools/verifier/data/manifest.json` at commit `a0fd6e6f52d82c93ccc06ab91d81e8fa3678256e`; the script is in Appendix A.

There are 10,115 `ac-` challenges. Every one has exponent-sum determinant `+1` or `-1`, as recorded in Section 2, so every scored presentation has trivial abelianisation and unit Alexander invariant.

The distribution of total relator length is: 1 instance at 9, 3 at 11, 2 at 12, 7 at 13, 14 at 14, and then rising to 2 instances at 40. The `limits` block fixes `max_path_length` 100000, `max_total_relator_length` 10000 and `max_work` 5000000.

**The A_5 test.** For a group with trivial abelianisation every quotient is perfect, and A_5 is the smallest perfect group (a perfect group has a nonabelian simple composition factor, and A_5 is the smallest nonabelian simple group), so "has a nontrivial A_5 quotient" is the cheapest sound test that a presentation does not present the trivial group (a nontrivial perfect quotient forces the group to be nontrivial). I ran it on all 10,115 instances: none has a nontrivial A_5 quotient. The test enumerates the 3,600 pairs in A_5 x A_5, keeps the pairs satisfying both relators, and asks whether any surviving pair other than the identity pair exists. It was validated against a positive control, Miasnikov and Myasnikov's group of order 120 `<x,y | yxy = x^2, xyx = y^4>`, which has 120 nontrivial solutions, and against the sanity presentation `<x,y | xy>`, which has 59. So the cheapest non-triviality obstruction is as empty on this pool as the abelian one. The script is in Appendix B.

**AK(3) presents the trivial group.** This is verified conditionally on the Havas-Ramsay classification. AK(3) has total length 13 and exponent-sum determinant `-1`, so it has trivial abelianisation; by their Theorem (i) its group is trivial or is `L_2(5)`. If the group were `L_2(5)` then the images of `x` and `y` would be a generating pair satisfying both relators, but the only pair in A_5 satisfying both relators is the identity pair, which generates the trivial subgroup. Hence the group of AK(3) is trivial. In particular AK(3) is a legitimate candidate under `AC.IsCounterexample`, and it cannot be dismissed by the presented-group obstruction. The same argument applies to the other twelve scored instances of total length at most 13, none of which has a nontrivial A_5 quotient: all thirteen present the trivial group, and by Havas-Ramsay part (ii) each is AC-equivalent to the standard presentation or to AK(3).

Thirteen instances have total length at most 13. Exactly one of them is literally AK(3), meaning equal to `<x,y | xyx = yxy, x^3 = y^4>` up to relator order, cyclic rotation and inversion; it has total length 13 and challenge id `ac-00399`. That is an identification of the instance, not a solution path. Forty instances contain a relator cyclically equal to the commutator relator `x y x y^-1 x^-1 y^-1`. I did not determine which of the thirteen lie in the AK(3) class, since that is an AC-equivalence computation rather than an invariant computation, and I attempted no path.

## Sources

Andrews and Curtis, "Free groups and handlebodies", `Proc. Amer. Math. Soc. 16 (1965) 192-195` (MR0173241). Akbulut and Kirby, "A potential smooth counterexample in dimension 4 to the Poincare conjecture, the Schoenflies conjecture, and the Andrews-Curtis conjecture", `Topology 24 (1985) 375-390`, DOI `10.1016/0040-9383(85)90010-2`. Fox, "Free differential calculus I", `Ann. of Math. (2) 57 (1953) 547-560`, DOI `10.2307/1969736`. Wright, "Group presentations and formal deformations", `Trans. Amer. Math. Soc. 208 (1975) 161-169`, DOI `10.1090/S0002-9947-1975-0380813-5`. Burns and Macedonska, `Bull. London Math. Soc. 25 (1993) 513-526`, DOI `10.1112/blms/25.6.513`, PDF `http://repolis.bg.polsl.pl/Content/32887/REPO_36427_1993_Balanced-presentatio_0000.PDF`. Hog-Angeloni and Metzler, "The Andrews-Curtis conjecture and its generalizations", in Two-dimensional homotopy and combinatorial group theory, `London Math. Soc. Lecture Note Ser. 197 (1993) 365-380`, DOI `10.1017/CBO9780511629358.014`. Miasnikov, "Genetic algorithms and the Andrews-Curtis conjecture", `Internat. J. Algebra Comput. 9 (1999)` (MR1727164). Miller and Schupp, "Some presentations of the trivial group", `Contemp. Math. 250 (2000) 113-115` (MR1732210). Miasnikov and Myasnikov, DOI `10.1515/9783110872743.257`, arXiv `math/0304305`. Myasnikov, Myasnikov and Shpilrain, DOI `10.1090/conm/296/05074`, arXiv `math/0302080`. Havas and Ramsay, DOI `10.1142/S0218196703001365`, `https://staff.itee.uq.edu.au/havas/2003hr.pdf`, software page `https://staff.itee.uq.edu.au/havas/ACME/`. Bowman and McCaul, `Experiment. Math. 15 (2006)` (MR2253006). Bridson, arXiv `1504.04187`. Fernandez, DOI `10.1090/tran/8958`, arXiv `1912.00115`. Shehper et al., arXiv `2408.15332`. Romankov, arXiv `2305.11838`. Carreras, arXiv `2607.23611`. Encyclopedia of Mathematics, `https://encyclopediaofmath.org/wiki/Low-dimensional_topology,_problems_in`.

## Appendix A: reproduction script

Run from the repository root. It uses only the Python standard library and writes nothing.

```python
import json, collections
m = json.load(open("upstream/competition/tools/verifier/data/manifest.json"))
ch = [c for c in m["challenges"] if c["challenge_id"].startswith("ac-")]

def expsum(w):
    return (sum(1 for l in w if l == 1) - sum(1 for l in w if l == -1),
            sum(1 for l in w if l == 2) - sum(1 for l in w if l == -2))

dets, lens = collections.Counter(), collections.Counter()
for c in ch:
    r0, r1 = c["initial_relators"]
    a0, b0 = expsum(r0)
    a1, b1 = expsum(r1)
    dets[a0 * b1 - a1 * b0] += 1
    lens[len(r0) + len(r1)] += 1
print(len(ch), dict(sorted(dets.items())))
print(sorted(lens.items()))
```

To locate AK(3), canonicalise each relator by taking the lexicographic minimum over its cyclic rotations and over the rotations of its inverse, then compare the resulting pair of canonical forms with that of `[1,2,1,-2,-1,-2]` and `[1,1,1,-2,-2,-2,-2]`.

## Appendix B: the A_5 quotient test

A_5 is realised as the 60 even permutations of five points. The test keeps, for each relator, only the pairs `(x,y)` whose image is the identity, working over a vector of all 3,600 pairs at once so that a whole instance costs a few tenths of a millisecond. `has_A5` returns `True` exactly when some surviving pair is not the identity pair.

```python
import itertools, numpy as np
pts = range(5)
def compose(p, q): return tuple(p[q[i]] for i in pts)
def inv(p):
    r = [0]*5
    for i, pi in enumerate(p): r[pi] = i
    return tuple(r)
def parity(p):
    s = 0; seen = [False]*5
    for i in pts:
        if not seen[i]:
            j = i; c = 0
            while not seen[j]: seen[j] = True; j = p[j]; c += 1
            s += c - 1
    return s % 2
E = [p for p in itertools.permutations(pts) if parity(p) == 0]
idx = {p: i for i, p in enumerate(E)}
comp = np.array([[idx[compose(p, q)] for q in E] for p in E], dtype=np.int16)
invE = np.array([idx[inv(p)] for p in E], dtype=np.int16)
pairs = [(i, j) for i in range(60) for j in range(60)]
X = np.array([a for a, b in pairs], dtype=np.int16)
Y = np.array([b for a, b in pairs], dtype=np.int16)
ident = idx[tuple(range(5))]

def has_A5(rels):
    L = {1: X.copy(), 2: Y.copy(), -1: invE[X], -2: invE[Y]}
    for w in rels:
        cur = L[w[0]].copy()
        for l in w[1:]:
            cur = comp[cur, L[l]]
        good = (cur == ident)
        if not good.any():
            return False
        if not good.all():
            for k in L:
                L[k] = L[k][good]
    return any(not (L[1][i] == ident and L[2][i] == ident) for i in range(len(L[1])))
```

Controls used: `has_A5([[1,2]])` is `True` (59 nontrivial solutions, since `y = x^-1`), `has_A5([[2,1,2,-1,-1],[1,2,1,-2,-2,-2,-2]])` is `True` (Miasnikov and Myasnikov's group of order 120 has 120 nontrivial solutions), and `has_A5([[1,2,1,-2,-1,-2],[1,1,1,-2,-2,-2,-2]])` is `False` (AK(3)). All three were cross-checked against an independent brute-force enumeration over `A_5 x A_5`.

## What this changes for our entry

1. No published invariant can exclude any scored instance. The abelian Fox and Alexander tests are provably vacuous on the whole pool and I verified the hypothesis on all 10,115 instances; the Whitehead group obstruction dies with `Wh(1) = 0`; the metabelian K-theory obstruction of Myasnikov-Myasnikov-Shpilrain is empty because `F/[R,R] = Z^n` when `R = F`.
2. The cheapest non-triviality test is also empty: no scored instance has a nontrivial A_5 quotient, so every scored instance passes both the abelian and the smallest perfect-quotient obstruction.
3. So the Proof Track cannot be built on an obstruction argument. What we can honestly submit is constructive: explicit families, and exact statements about what is known at small length.
4. Do not cite Fernandez as fixed-rank AC. Her proven examples are `Q**`, that is Stable AC. If we make a `sac-` claim we should cite her; for `ac-` we must not.
5. Shehper et al. use exactly the verifier's three move types, so their Theorem B families and their two RL paths are usable `ac-` prior art and must be cited if our paths overlap.
6. All thirteen instances of total length at most 13 present the trivial group (verified via Havas-Ramsay plus the no-A_5-quotient computation), and all thirteen are AC-trivial except possibly those inside AK(3)'s single AC-class. That is the cheapest principled place to look for instances we know are solvable.
7. AK(3) itself presents the trivial group, so it is a genuine `IsCounterexample` candidate and not excludable by the presented-group obstruction.
8. "Unique shortest" claims need our own bounded two-sided exhaustive search in the Havas-Ramsay style; there is no literature lower bound at rank 2 for lengths 14 to 40. The most promising cheap new invariant work is the Burns-Macedonska derived-series complexity programme, which nobody appears to have run at our scale.


---

# Miller-Schupp MS-1190: the family, the numbering, the status labels, and an exact reconstruction from the competition metadata

Status: PARTLY VERIFIED

The reconstruction results in Sections 3 to 5 and 7 to 9 were computed by me against the files named there and are reproducible. The meaning of `reported_class`, the origin of the prototype paths, and the rule selecting the 170 words in Section 4 have no public source and are marked UNVERIFIED inline. No solution path for any scored challenge id appears in this file.

## 1. What this file is for

The scored pool of 10,115 presentations contains a large, identifiable block of Miller-Schupp (MS) instances. This file pins down the family from the primary source, decodes `upstream/competition/tools/verifier/data/ms1190_metadata.csv`, verifies the competition's encoding by reconstruction, and states exactly how the scored encoding of an MS instance differs from the classical one. All paths are relative to the project root; `upstream/` is the official repository at commit `a0fd6e6f52d82c93ccc06ab91d81e8fa3678256e` (https://github.com/SAIRcompetition/Andrews-Curtis).

## 2. The family, from the primary source

Miller and Schupp, "Some presentations of the trivial group", Contemporary Mathematics 250 (1999), 113-115, DOI 10.1090/conm/250/03848. I read the extracted text of a third-party PDF copy, https://hcmuaf.edu.vn/giangvien/data/file/Some%20presentations%20of%20the%20trivial%20group.pdf.

Their abstract: "if w is a word in a and b with exponent sum 0 on a and n > 0, then <a, b | a^-1 b^n a = b^(n+1), a = w> is a presentation of the trivial group."

Their Theorem 1: "Let G be a perfect group generated by two elements a and b which satisfy the equation a^-1 b^n a = b^m where n > 0 and m > 0 are relatively prime. Then G is the trivial group."

Their Corollary 3: "Let w be any word in a and b and their inverses which has exponent sum 0 on a. If n > 0 then the balanced presentation <a, b | a^-1 b^n a = b^(n+1), a = w> is a presentation of the trivial group."

Their Corollary 4: "The group <a, b | a^-1 b^n a = b^m> where m, n > 0 has a non-trivial perfect quotient group if and only if gcd(m, n) > 1."

They state that the examples were first explored with George Havas's coset enumeration programs, on words w "which required progressively larger and faster computers". So the paper proves triviality for the whole two-parameter family; it does not assert anything about Andrews-Curtis (AC) trivialisability of individual members. The MS family was nevertheless described as a source of "potential counterexamples in rank 2" in the survey Baumslag, Myasnikov, Shpilrain, "Open problems in combinatorial group theory. Second edition", Contemp. Math. 296 (2002), DOI 10.1090/conm/296/05067, free PDF https://shpilrain.ccny.cuny.edu/problems2.pdf. That is the correct way to read the family for our purposes: presentations of the trivial group whose AC status is a separate question.

## 3. The encoding used by the competition, and the reconstruction test

`upstream/competition/tools/verifier/data/README.md` states the frozen instance encoding: "r0 = x^-1 y^n x y^-(n+1), r1 = x w^-1, both freely reduced; the target is the exact ordered pair [[1],[2]] for AC and [] for Stable AC", with `w_vector` the canonical integer form of w. Letter codes are 1 = x, 2 = y, -1 = x^-1, -2 = y^-1 (`upstream/competition/problems/README.md`).

My reconstruction, with free reduction, is r0 = [-1] + [2]*n + [1] + [-2]*(n+1) and r1 = [1] + inverse(w_vector). Results:

* Against the 424 training instances in `upstream/competition/examples/training_424.json`: 424 of 424 reconstructions equal `initial_relators` exactly, and the `n` and `w_vector` fields agree with the CSV for all 424. Zero mismatches. The certified training rows are therefore exactly the MS instances in their classical form.
* Against `upstream/competition/tools/verifier/data/manifest.json`, using equality of the ordered pair of words as stored, zero of the 1190 reconstructions match. The scored pool stores every MS instance in a different but AC-equivalent form; see Section 8.
* Allowing, for each relator separately, any cyclic rotation or inverse of a cyclic rotation, and allowing the two relators to be interchanged, 733 of the 1190 reconstructions match a scored `ac-` challenge, and every match is unique: for each of the 733 rows there is exactly one challenge and one pair of relator forms that matches. The pool has no two presentations equal up to relator order, cyclic rotation and inversion (`data/README.md`), which is why uniqueness is the expected outcome and is evidence that the match set is complete and not inflated.

The 733 split by `status_at_freeze` as 550 open, 183 uncertified, 0 certified. All 550 open rows are present, and no certified row is present, exactly as the data README requires ("all 550 open MS-1190 instances are scored, no certified one is").

## 4. The numbering

`seq` runs from 1 to 1190 and is not a plain product index. Verified: the table is a 7 by 170 grid, with `seq = 7*(k-1) + n` for the k-th word and the n-th value, n in 1..7. All seven rows of a block carry the same `w_vector`, and n takes each value 1..7 exactly once per block. So the family is { (n, w_k) : 1 <= n <= 7, 1 <= k <= 170 } with 170 distinct w. Each n value appears 170 times, and the 170 words are the same list for every n.

Properties of the 170 words, all verified:

* Every one of the 1190 words is freely reduced and has exponent sum 0 on x. The exponent sum condition is exactly the hypothesis of Corollary 3, so the table is a finite sample of admissible w, not a sample of counterexamples in any way.
* Length distribution of the 170 words: 2 words of length 1, 2 of length 2, 2 of length 3, 6 of length 4, 18 of length 5, 42 of length 6, 98 of length 7. There are no words of length 8 or more.
* There are 650 freely reduced words of length at most 7 with exponent sum 0 on x, and the 170 are neither all of them nor one representative per orbit under cyclic rotation, inversion or their combination. The selection rule is not documented in the public repository. Treat the 170-word table as data: any solver that needs the family must read the CSV, and no rule reconstructs it. UNVERIFIED: what Miller and Schupp's own criterion was.
* r0 = x^-1 y^n x y^-(n+1) is freely reduced and cyclically reduced for every n. r1 = x w^-1 is freely reduced; it is cyclically reduced exactly when w does not begin with x, which fails for some of the 170 words.

## 5. Status labels and what is known to be solvable

The data README defines `status_at_freeze`: open means no known trivialisation, uncertified means the literature reports a solution but no public replayable certificate exists, certified means a public replayable path exists. Counts: 550 open, 216 uncertified, 424 certified.

Difficulty is monotone in both parameters. Counts by n: n=1 all 170 certified; n=2: 32 open, 30 uncertified, 108 certified; n=3: 70/39/61; n=4: 94/43/33; n=5: 104/46/20; n=6: 118/34/18; n=7: 132/24/14. Counts by |w|: length 1, 2, 3: all certified (14 each); length 4: 10 open, 8 uncertified, 24 certified; length 5: 48/31/47; length 6: 130/60/104; length 7: 362/117/207. This is the profile of a computational campaign with a fixed effort budget, not of a structural classification.

Counts by total relator length, 2n+4+|w|: length 7: 2, 8: 2, 9: 4, 10: 8, 11: 22, all certified; length 12: 48 certified and 2 uncertified; length 13: 118 certified and 2 uncertified; length 14: 38 certified, 6 open, 6 uncertified; lengths 15 to 25 increasingly open. The smallest total relator length of an open MS instance is 14.

This boundary lines up with the published exhaustive results. Miasnikov and Myasnikov, "Balanced presentations of the trivial group on two generators and the Andrews-Curtis conjecture", Groups and Computation III, de Gruyter (2001), 257-264, DOI 10.1515/9783110872743.257, arXiv:math/0304305, preprint https://web.stevens.edu/algebraic/alexeim/Publications/AC%20Conjecture/AC12_preprint.pdf, prove (Theorem 1.1) that every balanced presentation of the trivial group on two generators with total relator length at most 12 satisfies AC, and (Theorem 1.2) that a two-relator two-generator presentation with trivial abelianisation and total length at most 12 is either trivial or is the group of order 120 presented by <x, y | yxy = x^2, xyx = y^4>. Their intermediate counts are: about 6 million generated presentations, 122,240 survivors of the abelianisation and primitive-relator filters, 1,632 presentations of the trivial group. They note that the difficult cases start at total length 11.

Havas and Ramsay, "Breadth-first search and the Andrews-Curtis conjecture", Internat. J. Algebra Comput. 13 (2003), 61-68, DOI 10.1142/s0218196703001365, report a breadth-first search of the space of AC-equivalent presentations, shorter proofs in some cases provably shortest, the length-thirteen case for two generators, and "up to equivalence, there is a unique minimum potential counterexample". K. Panteleev and A. Ushakov, "Conjugacy search problem and the Andrews-Curtis conjecture", J. Groups Complexity Cryptology 11 (2019), 43-60, DOI 10.1515/gcc-2019-2005, is the other algorithmic reference in this line.

A caution on citation. The publication list page https://web.stevens.edu/algebraic/alexeim/Publications/AC%20Conjecture/AC_conjecture_2.htm summarises the 2001 paper as "We proved that every balanced presentation on two generators of the trivial group satisfies the AC conjecture". The paper proves no such thing; its range is total relator length at most 12. If our Proof Track entry cites this work, cite Theorem 1.1 with its length bound.

Separate literature covers the specific subfamily of MS presentations of the form MS_n(w*) for one fixed word w*. Alexei Lisitsa, "New Andrews-Curtis trivializations for Miller-Schupp group presentations", Examples and Counterexamples 6 (2024) 100168, DOI 10.1016/j.exco.2024.100168 (preprint DOI 10.2139/ssrn.4882597), gives Prover9-derived trivialisations for n = 3,4,5,6,7,8 and two conjectures on their structure; the companion "Towards computer-assisted proofs of parametric Andrews-Curtis simplifications, II", Kalpa Publications in Computing 18 (2024), DOI 10.29007/p2w1, tabulates simplification-step counts 34, 85, 242, 573, 1282 for n = 2,3,4,5,6, and 892 macrosteps for n = 7. I did not identify which element of the 170-word table w* is, so I cannot say which rows those results cover. UNVERIFIED: the identification of w* with a row of `ms1190_metadata.csv`.

## 6. `reported_class`

Verified structure. The column is non-empty for exactly the 550 open rows and empty for all 424 certified and all 216 uncertified rows. Every value has the form N_k or N_{k} with N an integer in 13..25 and k a positive integer; for each N the observed k values are exactly 1..K(N), with K(13)=1, K(14)=2, K(15)=15, K(16)=10, K(17)=42, K(18)=11, K(19)=52, K(20)=12, K(21)=42, K(22)=14, K(23)=24, K(24)=4, K(25)=32. The 550 open rows fall into 261 classes; class sizes are 1 (193 classes), 2, 3, 4, 5, 6, 8, 9, and then single classes of size 16, 22, 34 and 36. N is at most the total relator length for every row, and equals it for 196 of the 550.

Hypothesis, UNVERIFIED. The natural reading is that N is a total relator length, namely the length of the shortest representative of an AC-equivalence class, and k indexes the classes at that length (the notation matches how such a class would be cited in a paper, for example class 14_1). Two observations support it: the smallest observed N is 13, one more than the largest total length (12) covered by Miasnikov-Myasnikov's exhaustive theorem, and every open row has total relator length at least 14, so no open MS instance is claimed to be equivalent to anything inside the exhaustively verified range. If the hypothesis is right, the labels are a genuine grouping: the 550 open instances represent only 261 distinct classes.

Two reasons not to act on it. First, `data/README.md` says the labels are "computed under a different move metric, never a merging basis", which is an explicit warning that the relation behind the label is not the ac-r2-v1 relation. Second, using the labels as AC-equivalence would risk direct contradiction with the open status: a class whose shortest member has total length 13, if that length-13 member is itself solvable, would make all its members solvable. Neither we nor anyone else should merge instances on the strength of this column. The safe use is as a scheduling heuristic only.

## 7. Provenance of the 424 certified (training) instances

Verified. The 424 rows with `status_at_freeze = certified` carry `training_id` values `ms-train-0001` to `ms-train-0424` in `seq` order, and the 424 records of `upstream/competition/examples/training_424.json` agree with them on n, on `w_vector`, and on `initial_relators` computed by the classical encoding (Section 3). The training presentations are therefore the certified MS rows exactly, in the classical form, and are outside the scored pool.

Verified statistics of the certificates in `training_424.json`: `length` (ac-r2-v1 move count) has minimum 7, median 26, maximum 159, mean 33.6, total 14257; `prototype_path_length` has minimum 6, median 23, maximum 155, total 12963.

The file's own note says the paths were "converted from the prototype 12-move ids to ac-r2-v1 and canonicalized to the exact ordered target (x, y)", and references an internal design document that is not in the public repository. The offset `length - prototype_path_length` takes exactly the values 0, 1, 2, 4, 5 with counts 38, 80, 43, 187, 76. Those are exactly the possible costs in the published `canonicalization_table` of `upstream/competition/tools/verifier/data/move_spec.json` (0, 1, 2, 4, 4, 4, 5 moves from a signed permutation of (x, y) to the ordered target), so the conversion introduced no extra moves beyond that suffix. UNVERIFIED: which older move set the "12-move" ids refer to, and which program produced the prototypes. The natural candidate is the 12-operation AC generating set (2 inversions, 2 right multiplications, 8 conjugations by a generator letter), which is the set used by Havas and Ramsay and by Lisitsa, but I found no statement of it in the competition repository.

## 8. The scored encoding is not the classical one, and that costs moves

Verified. Of the 733 MS instances in the scored pool, 687 are stored with the two relators interchanged relative to the classical ordered pair (r0, r1) and 46 keep the classical order. In 724 of 733 the shorter relator is listed first. Each stored relator is a cyclic rotation of the classical relator or of its inverse; it is the lexicographic minimum of its rotation-plus-inversion orbit in 715 of 733 cases, so some other canonical rule is used in 18 cases. The number of single-letter conjugations plus inversions needed to go from the stored relator pair to the classical pair has minimum 5, maximum 16 and is 11 at the median; 386 of the 733 require the inversion of exactly one relator and none requires both.

Cost of the individual transformations in the ac-r2-v1 metric. I checked all three against the shipped core `upstream/competition/tools/verifier/core.py`, on general words:

* Inversion of one relator: 1 move (ids 0 and 1).
* Cyclic rotation of r = p q to q p, that is conjugation by p^-1: exactly |p| moves, using ids 6..13 once per letter of p.
* Interchange of the two relators: at most min(|r0|, |r1|) + 4 moves. The derivation, with a = r0, b = r1: id 2 gives (a, b) -> (ab, b); id 5 gives (ab, b(ab)^-1) = (ab, a^-1); id 1 gives (ab, a); then conjugation of r0 by a^-1, |a| moves, gives (b a, a); then id 3 gives (b, a). I verified this on two instances with |a| = 3 and |a| = 5. Minimality is not claimed.

Consequence: reusing a trivialisation written for the classical pair (n, w) costs between about 11 and about 28 extra ac-r2-v1 moves on top of the classical path length, because the swap alone costs 6 to 12 (|r1| = 1 + |w| is between 2 and 8, |r0| = 2n+3 is between 5 and 17) and the rotation and inversion part costs 5 to 16. Since MS instances have total length up to 25, this overhead is comparable to the whole classical path length for the easy instances (prototype median 23). Anything that benchmarks against published MS path lengths must state which encoding it is counting in.

## 9. Corrections worth recording

A match of MS instances to pool ids that allows the generator swap x <-> y as an extra symmetry over-matches. Such a match, produced elsewhere in this project and stored in `data/ms_hits.json`, reports 636 open rows, 183 uncertified rows and 1 certified row. The scored pool cannot contain a certified instance, and there are only 550 open rows in total, so that match set is inflated. My exact match, which allows only relator interchange and cyclic rotation/inversion of each relator, gives the 550 + 183 + 0 = 733 above and closes the pool arithmetic exactly: the data README's construction is 10000 draw rows minus 89 certified rows plus 204 added open rows, equal to 10115, and 618 (= 89 + 183 + 346) MS rows in the draw plus 335 certified rows never drawn plus 33 uncertified rows never drawn plus the 204 additions reconstructs all 1190.

I do not publish here which challenge id corresponds to which `seq`. The data README states that the public package deliberately omits "internal source records and direct source-ID mappings", and there is no competition reason to republish that mapping.

For completeness: of the 10,115 scored presentations, only 6 have total relator length at most 12 and only 13 at most 13. So Miasnikov-Myasnikov's theorem, while it settles the boundary, guarantees solutions for almost nothing in our pool.

## 10. Sources

* C. F. Miller III and P. E. Schupp, Some presentations of the trivial group, Contemp. Math. 250 (1999) 113-115, DOI 10.1090/conm/250/03848; copy read: https://hcmuaf.edu.vn/giangvien/data/file/Some%20presentations%20of%20the%20trivial%20group.pdf
* A. D. Miasnikov and A. G. Myasnikov, Balanced presentations of the trivial group on two generators and the Andrews-Curtis conjecture, Groups and Computation III, de Gruyter (2001) 257-264, DOI 10.1515/9783110872743.257, arXiv:math/0304305, preprint https://web.stevens.edu/algebraic/alexeim/Publications/AC%20Conjecture/AC12_preprint.pdf
* A. D. Myasnikov, A. G. Myasnikov and V. Shpilrain, On the Andrews-Curtis equivalence, Contemp. Math. 296 (2002) 183-198, DOI 10.1090/conm/296/05074, arXiv:math/0302080, PDF https://shpilrain.ccny.cuny.edu/ac.pdf
* G. Baumslag, A. G. Myasnikov and V. Shpilrain, Open problems in combinatorial group theory. Second edition, Contemp. Math. 296 (2002), DOI 10.1090/conm/296/05067, PDF https://shpilrain.ccny.cuny.edu/problems2.pdf
* G. Havas and C. Ramsay, Breadth-first search and the Andrews-Curtis conjecture, Internat. J. Algebra Comput. 13 (2003) 61-68, DOI 10.1142/s0218196703001365
* G. Havas and C. Ramsay, Andrews-Curtis and Todd-Coxeter proof words, DOI 10.1017/cbo9780511542770.022
* A. Miasnikov, Genetic algorithms and the Andrews-Curtis conjecture, Internat. J. Algebra Comput. 9 (1999) 671-686, DOI 10.1142/s0218196799000370
* A. Lisitsa, New Andrews-Curtis trivializations for Miller-Schupp group presentations, Examples and Counterexamples 6 (2024) 100168, DOI 10.1016/j.exco.2024.100168
* A. Lisitsa, Towards computer-assisted proofs of parametric Andrews-Curtis simplifications, II, Kalpa Publications in Computing 18 (2024), DOI 10.29007/p2w1
* D. Panteleev and A. Ushakov, Conjugacy search problem and the Andrews-Curtis conjecture, J. Groups Complexity Cryptology 11 (2019) 43-60, DOI 10.1515/gcc-2019-2005
* Official repository, commit a0fd6e6f52d82c93ccc06ab91d81e8fa3678256e: https://github.com/SAIRcompetition/Andrews-Curtis, local files under `upstream/competition/` as cited in the text

## 11. What this changes for our entry

1. 733 of the 10,115 scored presentations (7.2 percent) are MS instances: 550 open plus 183 that the literature reports solved. All 550 opens are in; no certified one is.
2. The pool stores none of them in the classical (n, w) form: 687 of 733 have the relators interchanged, all have them cyclically rotated, and about half are also inverted. Hard-coding `r0 = x^-1 y^n x y^-(n+1)`, `r1 = x w^-1` silently produces paths that fail on the scored ids.
3. The conversion overhead is not small: 5 to 16 moves for rotation and inversion, plus at most min(|r0|,|r1|) + 4 for the swap. Any comparison with published MS path lengths must be made in the same encoding.
4. The 183 uncertified pool instances are where published paths plausibly exist; the 550 open ones are where a genuine search is needed, and 289 of them are still open even if we work one representative per `reported_class` (261 classes, heuristic only, not a merging basis).
5. Difficulty rises with n and with |w|; work the small n and short w first, and do not expect the n = 6,7 long-word block to fall to the same method that cracks n = 1,2.



---

# Shortest Andrews-Curtis trivialisations: what is published, what is provable, and what remains open

Status: PARTLY VERIFIED

Every literature claim below carries a DOI, arXiv id or URL. The computational claims marked "checked here" were recomputed from scratch in this VM against the pinned upstream commit a0fd6e6f52d82c93ccc06ab91d81e8fa3678256e (https://github.com/SAIRcompetition/Andrews-Curtis/tree/a0fd6e6f52d82c93ccc06ab91d81e8fa3678256e); the scripts are `acgraph.py` and `canon.py` in my directory. Claims taken from 2026 preprints that are not peer reviewed are marked UNVERIFIED and are never used as premises for anything else.

## 1. The first obstacle is that "path length" means four different things

The same mathematical relation is measured in at least four incompatible ways, and almost every incomparable number in this subject comes from mixing them.

| System | Moves at rank 2 | Conjugation by one generator letter | Multiplication by the other relator's inverse |
|---|---|---|---|
| `ac-r2-v1` (this competition) | 14 | 1 move | 1 move (ids 3 and 5) |
| standard AC (Andrews-Curtis; Havas-Ramsay; Shehper et al. "AC moves") | 12 | 1 move | 2 to 3 moves |
| `Step` in `AC.lean` (Proof Track) | n + n(n-1) + n move *types* | 1 step for conjugation by an arbitrary free-group word | 1 step |
| Bridson's "dihedral AC-move" | - | folded into one move | folded into one move |

Sources: the 14-row table is `upstream/competition/tools/verifier/README.md` under "AC moves"; the conjugation convention there is `r_i -> g r_i g^-1` with `g` a single letter, matching `upstream/competition/tools/verifier/core.py` (`apply_move`, ids 6 to 13). The 12-move count at rank 2 is Havas and Ramsay, Section 2: "there are 3n^2 AC-moves", and they state explicitly "Normally, conjugation by an arbitrary word is allowed in AC3, but we adopt a more restrictive definition to facilitate counting AC-moves" (https://staff.itee.uq.edu.au/havas/2003hr.pdf, DOI 10.1142/s0218196703001365). The same 12-move space, with the 14-move variant called AC', is in Shehper et al., Section 3.1 (https://proceedings.neurips.cc/paper_files/paper/2025/file/ea8c9cd935dc62e0288bbf33a15e65e9-Paper-Conference.pdf): AC' replaces inversions and right multiplication by `r_i -> r_i r_j^{+-1}` plus conjugation, and they prove in their Appendix F that the two systems have the same reachability. `Step` in `AC.lean` has `conj` over the whole free group, one step per arbitrary conjugating word (https://github.com/SAIRcompetition/Andrews-Curtis/blob/a0fd6e6f52d82c93ccc06ab91d81e8fa3678256e/competition/tools/lean/AC.lean). Bridson counts `r_j -> r_j (u r_i^{+-1} u^{-1})` as one move and calls it a dihedral AC-move, with `AC*(P)` the minimum number of them (https://arxiv.org/abs/1504.04187, page 2).

The transfer rules are one-directional and worth stating once. A path in a smaller move set is a path in a larger one, so upper bounds transfer from the 12-move system to `ac-r2-v1` but not conversely. A lower bound transfers in the other direction only: a lower bound proved for a larger move set (Bridson's dihedral moves) is stronger, and a lower bound proved for the 12-move system gives nothing useful for `ac-r2-v1`. In Section 6 I check that the gap is not academic: on Havas and Ramsay's own shortest example the 14-move system is shorter by 2.

## 2. Exact classification at small total length stops at 13

The total length (sum of relator lengths) of a balanced rank-2 presentation is the standard measure of instance size, and it is finite at every length because no relator of a trivial-group presentation is empty (stated in Lackenby, Section 1, https://arxiv.org/abs/2606.06122).

Miasnikov and Myasnikov, Theorem 1.1: every balanced presentation of the trivial group on two generators with total relator length at most 12 satisfies the Andrews-Curtis conjecture (https://arxiv.org/abs/math/0304305; journal version in Groups and Computation III, de Gruyter 2001, pages 257 to 263, DOI 10.1515/9783110872743.257). Their Theorem 1.2 is the lemma that makes the enumeration possible: if `|r| + |s| <= 12` and the abelianisation is trivial then the group is trivial or is the perfect group of order 120 with presentation `<x,y | yxy = x^2, xyx = y^4>`.

Havas and Ramsay extend this one step, Theorem in Section 4: let `G` be defined by a balanced two-generator presentation with total relator length at most thirteen. Then (i) if the abelianisation is trivial, `G` is trivial or is the unique perfect group of order 120; (ii) if `G` is trivial, the presentation is AC-equivalent to the standard one or to `<x,y | x^3 = y^4, xyx = yxy>`. Their canonical list sizes for total length 10, 11, 12, 13 are 20, 104, 204, 1400. At length 13 they reduce all but twelve presentations to the standard one, the twelve fall into two orbits, with representatives `(a^3 = b^4, aba = bab)` and `(ab = bbaa, ba = aaabb)`, and ACME shows the twelve are pairwise AC-equivalent (https://staff.itee.uq.edu.au/havas/2003hr.pdf, DOI 10.1142/s0218196703001365). Note that the paper writes "L2(5), the unique perfect group of order 120"; the group of order 120 is `SL(2,5) = 2.A5`, while `L2(5) = A5` has order 60, so the label looks like a slip (elementary arithmetic, not a citation).

Consequence, and this is the sharpest statement the literature supports: in rank 2, unconditional verification stops at total length 12, and at length 13 the only obstruction left is the AC-equivalence class of AK(3) = `<x,y | x^3 = y^4, xyx = yxy>`. AK(3) is therefore the unique minimal potential counterexample up to AC-equivalence. This is also how the 2026 literature states it (for instance https://arxiv.org/abs/2607.23611, a preprint).

Nothing exhaustive is published at total length 14 or beyond. I found no paper claiming a classification of the length-14 stratum; a 2026 preprint asserts that this stratum "has never been exhaustively classified" (https://arxiv.org/abs/2607.23611, Section 1; preprint claim, UNVERIFIED by me). The reason is visible in Havas and Ramsay's own numbers: their canonical list grows from 204 rows at length 12 to 1400 at length 13.

What this means for the scored pool, checked here against `manifest.json` at the pinned commit: the 10,115 scored presentations have total relator length between 9 and 40; 13 of them have length at most 13, 27 at most 14, 1342 at most 20, and 3563 at most 25. So the exhaustively classified range covers 13 of 10,115 scored instances. The scored pool also contains all 550 MS-1190 instances whose status at freeze is "open", which by the data guide means "no known trivialization" (https://github.com/SAIRcompetition/Andrews-Curtis/blob/a0fd6e6f52d82c93ccc06ab91d81e8fa3678256e/competition/tools/verifier/data/README.md); for those 550 no path of any length is published.

I also checked by canonical form (relator order, cyclic rotation, inversion, as in the data guide) that AK(3) and AK(2) = `<x,y | x^2 = y^3, xyx = yxy>` are both in the scored pool. I did not search either of them, and no move sequence for them appears in this file.

## 3. The only published exact minimal lengths

Havas and Ramsay are, as far as I can find, the only source that proves a specific Andrews-Curtis path length is minimal. Two instances.

First, the length-10 presentation with relators `BabAA` and `AbaBB` (upper case means inverse, so `B = b^-1`, `A = a^-1`, that is the relations `b^-1 a b = a^2` and `a^-1 b a = b^2`). They give an eleven-move chain, observe that the first three moves and the final move are nonessential, and write: "exhaustive testing using all possible cyclically permuted or inverted forms of the relators (100 possibilities in all) establishes that a proof of (essential) length seven is the shortest possible" (https://staff.itee.uq.edu.au/havas/2003hr.pdf, Section 2).

Second, AK(2). They report that no proof is possible if intermediate presentations are limited to total length at most 12; that with length 13 allowed a proof in 19 essential moves exists; that with length 15 allowed a proof in 14 essential moves exists; and that a bidirectional search from `(aaBBB, abaBAB)` and from `(a,b)`, run unconstrained, "established that no proof is possible in less than fourteen essential moves", in 37 minutes of CPU time and about 2 GB of memory (same paper, Section 3). Their concluding section calls this proof a shortest proof.

Three qualifiers apply to both results, and they matter for us. The move set is the 12-move one, a strict subset of `ac-r2-v1`. The count is of *essential* moves, which quotients out moves that only cyclically permute or invert relators; those cost real moves in the ordered competition setting, where the target is exactly `(x, y)`. And their objective is AC-equivalence, not the ordered target. So both numbers are evidence, not bounds, for `ac-r2-v1`.

A third notion exists and is not comparable: recalcitrance. Burns, Herfort, Kam, Macedonska and Zalesskii define an elementary M-transformation as replacing `r_i` by any element of the normal closure of the other relators, and the recalcitrance of an annihilating tuple as the least number of such transformations needed to reach a generating tuple (DOI 10.1017/s0004972700036388, with corrigendum DOI 10.1017/s0004972708000658). One M-transformation can be worth many AC moves, so recalcitrance is a coarser metric. Havas and Ramsay report that AK(2), which needs fourteen essential AC moves, has recalcitrance 2 (their Section 5). A recalcitrance result therefore says nothing about AC move counts in either direction.

## 4. General lower bounds exist, but only away from rank 2

Bridson's Theorem A: for `k >= 4` one can construct explicit sequences of k-generator balanced presentations `P_n` of the trivial group such that (1) each `P_n` is AC-trivialisable; (2) the sum of the relator lengths is at most `24(n+1)`; (3) the number of dihedral AC moves required to trivialise `P_n` is bounded below by `Delta(floor(log2 n))`, where `Delta(0) = 2` and `Delta(m+1) = 2^{Delta(m)}` (https://arxiv.org/abs/1504.04187, Theorem A). This is a tower of exponentials in the length, measured in a move system that is more permissive than ours, so it is a genuinely strong lower bound. It begins at rank 4. Bridson draws the methodological moral explicitly: "Theorem A shows that one has to exercise extreme caution when interpreting an experiment that fails to find a trivialising sequence of AC-moves" (same paper, Section 1).

Lishak proves a very similar statement with slightly different constants (B. Lishak, "Balanced finite presentations of the trivial group", Journal of Topology and Analysis 9(2):363-378, 2017, cited as reference [13] in https://arxiv.org/abs/2606.06122; I did not obtain the DOI, so the bibliographic data is UNVERIFIED beyond that citation).

Lackenby gives the only general upper bound of this kind that I found. Let `AC(P)` and `SAC(P)` be the least numbers of ordinary and stable AC moves taking a balanced trivial-group presentation to the standard one. Theorem 1.2: for a thickenable balanced presentation of the trivial group with length `l`, `SAC(P) <= 2^{2^{c l^2}}` with `c = 2 * 10^6` (https://arxiv.org/abs/2606.06122, June 2026 preprint). Thickenable means the presentation 2-complex embeds in some 3-manifold, and the proof uses the Poincare conjecture. The same paper restates Bridson's and Lishak's lower bounds as a bound on `SAC`, notes that we have "very little to say about `AC(P)`" other than finiteness and computability for thickenable presentations, and records the logical point that `AC(P)` is finite and computable for every balanced trivial-group presentation if and only if the conjecture holds together with an algorithm detecting the trivial group, which is Magnus's Problem 1.12.

There is one published impossibility result in a restricted move system, and it is about a scored presentation, so I state it without any path: Lisitsa reports that simplifying AK(3), if possible at all, "really needs conjugation with both generators a and b", using Mace4 countermodels of sizes 12 and 6 for the subsystems that omit one of the two conjugation types (https://aitp-conference.org/2019/abstract/paper%2024.pdf, Proposition 5).

A fourth technique, which would give lower bounds on move count if it could be pushed through, is the closed-set certificate: exhibit a finite set `S` of presentations containing the start, disjoint from the target, and closed under every move whose result stays inside a stated length budget. Then no path that respects that budget can leave `S`. The idea is elementary and sound; I know of no peer-reviewed instance of it for AC. A 2026 preprint hosted at https://ideosphere.ai/papers/andrews-curtis-v1.pdf applies it to AK(2) and states peak-length bounds of 13 and 12; that preprint is not peer reviewed, I have not checked its certificates, and its bounds concern the peak relator length along a path, not the number of moves, so they are UNVERIFIED and do not bear on path length.

## 5. Published path lengths are upper bounds found by search, never shown minimal

The longest published sequence I found: Lisitsa, 2025, a trivialisation of `MS_9(w_*)` consisting of 8634 elementary moves, described in the abstract as "the longest AC-simplification sequence found by any computational method to date (as of January 2025)", produced by Prover9 after about 74 days and more than 56 GB of memory (DOI 10.2139/ssrn.5100345, SSRN preprint, abstract read through the OpenAlex record; UNVERIFIED in the sense that I did not replay it).

Lisitsa, 2024: previously unknown trivialisations for the parametric family `MS_n(w_*)` for `n = 3,4,5,6,7,8`, plus two conjectures on the shape of the sequences (DOI 10.1016/j.exco.2024.100168, Examples and Counterexamples 6, article 100168).

Shehper et al. build the 1190-presentation Miller-Schupp benchmark `MS(n,w)` with `n <= 7` and `|w| <= 7` up to identifications, of maximal presentation length 25, and publish the trivialisation paths for every presentation their algorithms solve; the best PPO agent solves 457, greedy search 533, and no minimality is claimed anywhere (NeurIPS 2025, https://proceedings.neurips.cc/paper_files/paper/2025/file/ea8c9cd935dc62e0288bbf33a15e65e9-Paper-Conference.pdf, Sections 4.1 and 5.2). The follow-up campaign reports greedy search with substitutions at 640 of 1190 and 550 still unsolved even at a 10 million node budget, again with reported path lengths and no optimality claim (https://arxiv.org/abs/2606.21611, ICML 2026).

Bowman and McCaul's BFS is the classical negative-result generator: their account of AK(3) is that they exhaustively enumerated the constrained search space for individual relator lengths from 10 to 17, enumerating 85 million presentations over 93 hours on an IBM z800, without finding a solution (reported with those numbers in https://arxiv.org/pdf/1606.01412v1, Section 2; their own paper is DOI 10.1080/10586458.2006.10128962, and the code is https://github.com/rsbowman/ac-mem). A search that fails under a length or memory cap is not a lower bound, because the cap is exactly what has to be excluded.

The upstream training data is a useful calibration and is easy to misread. `prototype_path_length` in `ms1190_metadata.csv` is documented as the "Original 12-move path length, certified rows only"; in the 424 certified rows it takes values from 6 to 155, with 22 rows at 14, 18 at 11, 17 at 12 and a tail up to 155 (computed here from the CSV). Since `ac-r2-v1` is the 14-move space, these numbers are upper bounds for the competition metric and are not competition path lengths.

## 6. What brute force actually certifies, checked here

All of this was recomputed in this VM. My move engine was written from the published 14-row table alone and then compared with the upstream `verifier.core.apply_move` on 1,260,000 (state, move) pairs with zero mismatches; the upstream reference is at https://github.com/SAIRcompetition/Andrews-Curtis/blob/a0fd6e6f52d82c93ccc06ab91d81e8fa3678256e/competition/tools/verifier/core.py.

First, the published shortest suffixes. The verifier README publishes a `canonicalization_table` described as "exhaustively verified shortest suffixes" from the eight signed permutations of `(x,y)` to the target. All eight published path lengths (0, 1, 1, 2, 4, 4, 4, 5) are exactly the true minimum: I reproduced each listed sequence and ran a separate breadth-first search to depth 5 from each starting state. The claim is correct. The same search shows the shortest sequences are already not unique at these trivial sizes: the numbers of shortest move sequences to the target are 1, 1, 1, 2, 3, 3, 2, 10.

Second, how common are shortest paths at slightly larger distance. Running breadth-first search outwards from the target, restricted to states of total relator length at most 10, the numbers of states at exact distance 1 to 7 are 10, 77, 554, 3349, 12580, 29767, 42598, and among those states the fraction having a unique shortest move sequence is 100, 67.5, 56.7, 44.7, 27.1, 16.2 and 9.1 percent, with the largest number of shortest sequences rising as 1, 3, 9, 24, 76, 216, 440. Up to relator order, cyclic rotation and inversion, only 1101 distinct presentations lie within 7 moves of the target inside this length cap. Two caveats: the distances are exact only inside the sublevel of states of total length at most 10, because a shorter path might leave that sublevel, and the counts measure move sequences, not distinct states.

Third, whether the 14-move system really beats published 12-move counts. Take Havas and Ramsay's length-10 example above, which is not in the scored pool (checked by canonical form). In `ac-r2-v1` the exact distance to the ordered target `(x,y)` is 10, and the exact distance to `(b,a)`, the endpoint their eleven-move chain reaches, is 9. So the two extra moves of `ac-r2-v1` save 2 on this instance, and their "provable shortest" seven essential moves corresponds to nothing like a seven-move lower bound in our metric.

## 7. What nobody has published

No lower bound on the number of AC moves is published for any rank-2 presentation of total relator length 14 or more, hence none for any of the 10,102 scored presentations with length at least 14. The shortest-path question for the scored pool is therefore entirely open from the literature side.

No proof exists in the literature that any path produced by the reinforcement-learning, greedy-search, SAT or theorem-proving lines is shortest, and no uniqueness result of the form "the shortest trivialisation is this one" is published for any presentation beyond the two small Havas-Ramsay instances.

For the 550 scored MS-1190 instances that are open at freeze, nothing of any length is published, so a single verified solution there has no public baseline to beat.

Whether AK(3) is AC-trivial remains open, and AK(3) is a scored instance. The strongest published statement I found either way is that AK(3) is AC-equivalent to the Miller-Schupp classes exhibited in the 2026 preprint https://arxiv.org/abs/2607.23611 (UNVERIFIED, not peer reviewed).

## 8. Sources, in one place

Andrews and Curtis, Free groups and handlebodies, Proc. AMS 16 (1965) 192-195, DOI 10.1090/s0002-9939-1965-0173241-8. Akbulut and Kirby, A potential smooth counterexample in dimension 4, Topology 24 (1985) 375-390, DOI 10.1016/0040-9383(85)90010-2. Miasnikov, Genetic algorithms and the Andrews-Curtis conjecture, IJAC 9 (1999) 671-686, DOI 10.1142/s0218196799000370. Miasnikov and Myasnikov, arXiv:math/0304305, journal version DOI 10.1515/9783110872743.257. Havas and Ramsay, IJAC 13 (2003) 61-68, DOI 10.1142/s0218196703001365, full text https://staff.itee.uq.edu.au/havas/2003hr.pdf. Myasnikov, Myasnikov and Shpilrain, On the Andrews-Curtis equivalence, Contemp. Math. 296 (2002), DOI 10.1090/conm/296/05074. Burns, Herfort, Kam, Macedonska and Zalesskii, Recalcitrance in groups, Bull. Austral. Math. Soc. 60 (1999) 245-251, DOI 10.1017/s0004972700036388. Bowman and McCaul, Fast searching for Andrews-Curtis trivializations, Experimental Mathematics (2006), DOI 10.1080/10586458.2006.10128962, code https://github.com/rsbowman/ac-mem. Panteleev and Ushakov, Conjugacy search problem and the Andrews-Curtis conjecture, Groups Complexity Cryptology 11 (2019) 43-60, DOI 10.1515/gcc-2019-2005. Bridson, arXiv:1504.04187. Lishak, J. Topol. Anal. 9 (2017) 363-378, as cited in arXiv:2606.06122. Lackenby, arXiv:2606.06122. Lisitsa, Examples and Counterexamples 6 (2024) 100168, DOI 10.1016/j.exco.2024.100168; SSRN 2025, DOI 10.2139/ssrn.5100345; AITP 2019 abstract, https://aitp-conference.org/2019/abstract/paper%2024.pdf. Shehper et al., NeurIPS 2025, https://proceedings.neurips.cc/paper_files/paper/2025/file/ea8c9cd935dc62e0288bbf33a15e65e9-Paper-Conference.pdf. Two-Hump campaign, arXiv:2606.21611. Gilman and Myasnikov, Andrews-Curtis groups, JGCC 16 (2025), DOI 10.46298/jgcc.2025..15972, for the framing of AC moves as a group acting on tuples. Miller and Schupp, Some presentations of the trivial group, Contemp. Math. 250 (1999) 113-115, DOI 10.1090/conm/250/03848, for the family the 1190 benchmark draws on.

## What this changes for our entry

- Exact minimal lengths are published only for total length at most 13, and only in the 12-move metric. Our 14-move metric is strictly shorter (verified: 10 versus 11 on Havas and Ramsay's own shortest example), so no published path length can be used as a target without recomputation.
- 13 of the 10,115 scored presentations lie in the exhaustively classified range; for those, existence is settled by Miasnikov-Myasnikov and Havas-Ramsay up to the AK(3) class, so the only work there is length.
- There is no rank-2 lower-bound technology at all. We can certify a shortest path only by a search whose state space is closed or by a bidirectional exhaustion at tiny size, so plan minimality claims for small instances only.
- Ties, not path uniqueness, split the points. Shortest move sequences are already numerous at distance 6 (16 percent unique, up to 216 sequences), so assume other teams reach our length and compete on the length value itself.
- For the 550 open MS-1190 instances nothing of any length is published, so a single verified solution there is a full point with no public baseline to beat.


---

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
