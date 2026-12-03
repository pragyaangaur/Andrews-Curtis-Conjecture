# Andrews-Curtis-Conjecture

[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.24035724-blue.svg)](https://doi.org/10.5281/zenodo.24035724)

This repository holds two pieces of work on the Andrews-Curtis conjecture, both run in November 2026 by Pragyaan Gaur with multi-agent swarms on Open Math OS and checked by independent referees inside each swarm. The first is the full entry to the Andrews-Curtis Conjecture Challenge of the SAIR Foundation and Caltech, in `competition/`. The second is a computational research campaign on the conjecture itself, in `research/`.

The challenge closed on 30 November 2026. Its solution paths had to stay private until then, so the work lived in two repositories during the competition. This repository now holds the history of both, and the private working repository was merged into it in December 2026.

## competition/

The challenge asks for short sequences of Andrews-Curtis moves that carry each of 10,115 balanced two-generator presentations of the trivial group to the standard presentation. `competition/README.md` explains the layout. `competition/runs/best.tsv` holds 6,230 verified solution paths with their lengths, and `competition/submission/` holds every uploaded part file with its verifier receipt and the upload log. `competition/acc/` holds the search engines, which are written in C with an independent Python implementation of the same fourteen moves for cross checking. `competition/lean/` holds Lean 4 proofs that the verifier's move set generates the same reachability relation as the published statement. `competition/paper/acc.tex` describes the method and the measured results, and `competition/REPORT.md` is the full report of the run.

The entry scored 0 on the Discovery Track, because other teams held shorter paths on every id it solved. The swarm measured why before it stopped. On 2,627 of the 2,672 ids that no team solved, every solution must first raise the total relator length. Two Proof Track entries were submitted, ACC-P000021 and ACC-P000022, and `competition/proof_track/PROOF_TRACK_SUBMISSIONS.md` records them. Both entries point at commit `eb176c8f56ba092f68543d99e384f437fdac280b` on the `proof-track` branch of this repository, a trimmed snapshot under the 20 MB submission limit. That branch is kept unchanged.

## research/

A separate four-day research campaign on the conjecture, with no reference to the competition. It measured the neighbourhood of the conjecture and makes no claim for or against it. Its main results are a census of the balanced two-generator presentations of total length at most 14 (at length 14, 50 presentations are left undecided), an exact-peak ledger for 51,766 of 57,115 presentations from the AC-19 dataset, bounds on paths from AK(3), and a Lean 4 archive in `research/toolkit/lean/` whose axiom reports name only `propext`, `Classical.choice` and `Quot.sound`. `research/paper/andrews_curtis_census.pdf` is a 22-page paper on these results, published on Zenodo as [10.5281/zenodo.24035724](https://doi.org/10.5281/zenodo.24035724). `research/FINAL_REPORT.md` is the full report, `research/REPORT.md` is the ledger of results with their checks, and `research/directions/README.md` describes each working folder.

`research/directions/autattack/` holds a later search done by hand on 10 November 2026. It searches pairs of cyclic words up to automorphisms of the free group. It reduced the 50 undecided length-14 presentations from nine triviality classes to four, with five merge certificates that pass an independent checker, and `out-quotient.md` reports it. No class fell, and the conjecture is untouched.

## Reproducing

The official challenge repository is expected at `competition/upstream/` and is not tracked. Clone it from github.com/SAIRcompetition/Andrews-Curtis. The engine builds with a C compiler and needs no dependencies:

```
gcc -O2 -o competition/acc/engine competition/acc/engine.c -lm
```

A part file is checked with the official verifier as follows. An exit code of 0 means every line replayed to its target.

```
cd competition
PYTHONPATH=upstream/competition/tools python3 -m verifier --manifest upstream/competition/tools/verifier/data/manifest.json --submission submission/ac/part-01.txt --pretty
```

The competition Lean files are checked directly, without building Mathlib:

```
LEAN_PATH="$PWD/competition/lean:$LEAN_PATH" lean competition/lean/Axioms.lean
```

## Licence

MIT. See `LICENSE`.

## Use of AI tools

The code, the Lean proofs and the prose were produced by Open Math OS agents under the direction of the author. Pragyaan Gaur checked the work and is the sole author.
