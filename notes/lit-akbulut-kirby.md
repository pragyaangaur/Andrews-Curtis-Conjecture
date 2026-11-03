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
