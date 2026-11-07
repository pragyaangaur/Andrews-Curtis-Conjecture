# A Zenodo note from the research campaign

Written 7 November 2026. This is a plan for the author to decide on. Nothing has been written or uploaded.

## Is there real work in it?

Yes, but it is computational and modest. The campaign did not prove or disprove the conjecture. What it has that is probably new is measurement: a census of balanced two-generator presentations to total length 14, exact AC peaks for most of the AC-19 benchmark up to length 18, and exhausted search boxes around AK(3). Published work stops at length 12 for a complete census (Miasnikov and Myasnikov) and at length 13 for the classification modulo AK(3) (Havas and Ramsay), and the most recent paper on length 14 (Carreras, arXiv:2607.23611) treats only six hard cases. A search on 7 November found no published complete classification at length 14. A careful literature pass is still needed before calling anything new in print.

## What the note would contain

1. Introduction, setting and the move calculus (1 page).
2. The census to length 14: method, counts per length, the 50 undecided presentations in at most 9 classes with their lower bounds (3 pages).
3. The AK(3) boxes to cap 25, and class C (2 pages).
4. The exact-peak ledger on AC-19 to length 18 (2 pages).
5. Methods and checks: independent replayers, exhausted boxes, the Lean archive and what it certifies (2 pages).
6. Limits and open questions, AI-use statement (1 page).

About 10 to 12 pages plus tables, with the certificates and code as a separate Zenodo data upload.

## What is missing before it can be written

- **The data.** 26 of the 32 direction folders came down empty from Open Math OS. The census certificates for length 14 are partly here (`directions/c14/`), but the resister certificates (`directions/resisters/`), the cap-24 and cap-25 work, the AC-19 sources and most reports are not. The large binary state dumps are not needed, but the reports, the certificate text files and the scripts are. Ask the Open Math OS agent for an archive of every file under `directions/` and `.ultramath/` smaller than 5 MB, split into parts that download fully.
- **A literature check** against the full texts of Carreras (arXiv:2607.23611), Fagan et al. (arXiv:2606.21611) and Shehper et al. (arXiv:2408.15332), to confirm the census and the ledger are not already published.

## The published errors the campaign found

All are minor, so none is worth a note or an email:

- Lisitsa (arXiv:2501.18601): a one-letter misprint at step 81 of a 160-move sequence. With the fix, the sequence replays.
- Bridson's Fibonacci bound on the complexity of balanced presentations: the printed form fails at m = 1, a boundary case, and the additive constant should be 3.
- Havas and Ramsay write L₂(5) for the perfect group of order 120, which is SL(2,5).
- BLM Fact 1.2 and a few citation details.

The one substantive published issue, the misprint that undermines the stable AC-triviality of AK(3), was already withdrawn by Shehper et al. in their v2.
