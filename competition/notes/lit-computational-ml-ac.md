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
