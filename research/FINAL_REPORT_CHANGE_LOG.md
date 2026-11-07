# Change log: the round-10 draft finalised (round 12, swarm smw5n5txi, member m1;
CF1-CF5 and EX1-EX6 appended by the coordinator at the final read of 7 November)

**What this is.** The record of every edit between the round-10 draft of the final
report and the finalised version delivered beside it, so that the round-12
verification pass (direction M3) and the 8 November delivery can check the editing
rather than trust it. Nothing here is a claim for or against the Andrews-Curtis
conjecture.

| | file | bytes | lines | sha256 |
| --- | --- | ---: | ---: | --- |
| source (untouched) | `.ultramath/smw5c6gb0/m1/final-report.md` | 121128 | 1640 | `92f9e075471a65ce8da6398f0349a5bc40df1a92eab0483524bfd67bfc4ad442` |
| output | `.ultramath/smw5n5txi/m1/final-report.md` = `FINAL_REPORT.md` | 172768 | 2286 | `44a55aad7cafb1c1…` |
| the patch script | `.ultramath/smw5n5txi/m1/patch.py` | 129260 | 1827 | `5f45d29e8b21f240…` |

**How to reproduce the output.** From the repository root:

```sh
python3 .ultramath/smw5n5txi/m1/patch.py            # writes the finalised report
python3 .ultramath/smw5n5txi/m1/checks/r11_recount.py   # Appendix C.5's recount
python3 .ultramath/smw5n5txi/m1/checks/static_checks.py # the 'verified' column below
python3 .ultramath/smw645wry/m2/fix_change_log.py  # regenerates this file
```

The tool that generated the first version, `make_change_log.py`, regenerates only
the 99-row body: its description table holds no entry for CF1-CF5 or EX1-EX6 and it
stops at section 7, so a run of it now writes a 237-line file that omits the two
coordinator sections. The command above is the round-13 replacement (swarm
smw645wry, member m2), which recomputes the whole file including the header.

The script reads the draft and writes the output; it **never writes the draft**. It
asserts that every replacement's `old` text occurs **exactly once** in the text it
is patching, so a patch that no longer applies makes the script fail rather than
silently skip. 134 replacements, applied in the order below: the 99 of section 1, the five
coordinator fixes CF1-CF5 of section 5, the six delivery fold-ins EX1-EX6 of
section 6, the eight close and final corrections EX7-EX14 of section 7, and the
sixteen fifth-referee fixes FX1-FX19 of section 8 (FX7, FX11 and FX18 target the
three sites EX12-EX14 had already fixed and are not duplicated). The order matters only where one patch's text is later patched again
(R2 and S51 are composed that way, and six of section 1's rows were re-edited by
the EX fold-ins); those locator cells say so.

**Nothing else was edited.** No repository file, no other member's directory, and
not the draft: `static_checks.py` re-hashes the draft and compares it with the
round-10 value. The finalised report is a new file in this member's own directory.

**Regeneration note (round 13, swarm smw645wry, member m2 — the installation check).**
This log was generated when the chain held 99 patches and was not regenerated after
CF1-CF5 and EX1-EX6 were appended. Its header table and its `line` column therefore
described the 99-patch output (168 110 bytes, sha256 `2c9f1afb…`), not the delivered
110-patch file; 97 of 97 locators were exact against the former and 4 of 97 against
the latter. This revision recomputes the header's three rows and section 1's `line`
and `section` cells against the delivered file, renumbers the two appended sections
(5, 6) ahead of the assessment sections (7, 8, 9) and moves the closing sentence to
the end. **No description, source item, disposition or claim is changed**; the
`what changed` and `src` cells are byte-identical to the original. The delivered
copy of the report at the repository root, `FINAL_REPORT.md`, is byte-identical
(`cmp`) to the chain's output row above.

---

## 1. The table

`src` names the patch-list item (m1-r11's E1–E14, m7's D1–D12, m3's D-1…D-7 and
P-1..P-7, m2's Q28/Q29, m9's D-m9-1/D-m9-2, m10's addenda with PD-7, P1/P2, the
round-11 fold-in, or `—` for the finalisation's own edits). `line` is the line of
the replacement's first line in the finalised report, and `section` the heading it
sits under — both read from the file, not typed.

| id | src | line | section | what changed |
| --- | --- | --- | --- | --- |
| F1 | — | (composed by a later patch — EX10) |  | the campaign paragraph: twelve rounds, 97 accepted reports, 18 drafts, 829-file archive, 94-entry ledger |
| F2 | — | line 15 | The Andrews-Curtis campaign: final report | this document's provenance: drafted in round 10, finalised in round 12 by the merged patch list; the change log and patch.py named |
| F3 | — | line 31 | The Andrews-Curtis campaign: final report | cut-off and record states: the corrected round-9/10/11 windows, the PD-7 finding, and what is another direction's item |
| F5 | E14-follow-on | (composed by a later patch — EX1) |  | summary item 6: the ledger's universe and the round-11 extension to length 18 |
| F6 | E2 | line 64 | The Andrews-Curtis campaign: final report | summary item 7: geodesic *derivations from the standard pair*, direction stated |
| F7 | m3 D-1/D-2, E4-follow-on | line 68 | The Andrews-Curtis campaign: final report | summary item 8: the archive as one installed 829-file tree, 3 140 axiom reports |
| F8 | m3 P-1, m2 Q29 | line 73 | The Andrews-Curtis campaign: final report | summary items 9–10: one wall removed (cap 17), one standing; LP no longer listed as a frontier gap |
| F9 | — | line 81 | The Andrews-Curtis campaign: final report | contents line: §5 covers rounds 10–12, Appendix B 94 entries, Appendix C both check rounds |
| L1 | P1, E9-follow-on, m7 D8-follow-on | line 109 | 0.1 Labels | §0.1: AUDITED (r11) and AUDITED (r12) labels added; the mapping to OPEN_QUESTIONS.md's label names made explicit |
| R1 | E9 | (composed by a later patch — EX4) |  | §1.1 rounds table: round 9's corrected window and duration; rounds 10, 11, 12 added |
| R2 | E9, PD-5 | (composed by a later patch — CF1) |  | totals through round 11: 97 accepted, 8 cycles, 18 drafts; the corrected STATE.md citation, by text as well as line |
| R3 | E14 | line 205 | 1.3 The ledger | §1.3: 94 numbered entries with their round split; Appendix B.2 for 85–94 |
| S1 | m3 P-6 (pointer) | line 271 | 3.1 The kernel archive | §3.1 head: the archive is one installed tree of 829 files, all 3 140 reports standard |
| S2 | E1-follow-on, r10/r11 fold-in | line 307 | 3.1 The kernel archive | §3.1 closed-set layer: the slot-array cap-17 certificate [r10] and the full-conjugator upgrade [r11] |
| S3 | r11 fold-in | line 324 | 3.1 The kernel archive | §3.1 bridge: round 9's "only renaming" gap closed by the language bridge |
| S4 | r11 fold-in (3-cycle) | line 341 | 3.1 The kernel archive | §3.1 Metzler: round 8's last [Open] item closed by the twelve-move 3-cycle |
| S5 | E13 | line 411 | 3.3 The AK(3) class boxes, class C, and the T-deficits | §3.3: the CENSUS25.md §6 caveat at the pointer (codes authoritative; determinants 1, −1, −1) |
| S6 | r11 fold-in (entry 90) | line 421 | 3.3 The AK(3) class boxes, class C, and the T-deficits | §3.3: the w24/w25 key counts decoded — no discrepancy |
| S7 | E2 | line 546 | 3.5 Explicit derivations, certificate algebra, and the geodesic archive | §3.5: the geodesic archive's direction, with the both-ways replay result |
| S8 | E2 | line 560 | 3.5 Explicit derivations, certificate algebra, and the geodesic archive | §3.5: the certificate-length distribution is standard-pair-to-row |
| S9 | m7 D10 | line 595 | 3.6 The topology layer: KS, PTT, downward propagation, wall consumption | §3.6: the invariant bullet's missing label supplied |
| S10 | E12 | line 457 | 3.4 The AC-19 peak ledger | §3.4: the ledger's quantifier restricted to AC19.txt plus the 109 length-17 rows |
| S11 | E12 | line 466 | 3.4 The AC-19 peak ledger | §3.4: the 273 rows of length ≤ 16 outside the ledger stated once |
| S12 | E3 | line 473 | 3.4 The AC-19 peak ledger | §3.4: 13 477 at peak 17 (73.1 %), 20 at peak 18, 13 497 exact |
| S13 | r11 fold-in (entry 93) | (composed by a later patch — EX2) |  | §3.4: the ledger to total length 18 and the rewritten honest limit |
| S14 | E1, r11 fold-in (entry 92), m2 Q28 | (composed by a later patch — EX6) |  | §3.7: LP stated with reduced u and reduced w, the round-10 kernel refutation cited, the round-11 kernel theorem and the computational upgrade added, the remaining instantiation named |
| S15 | r11 fold-in (3-cycle) | line 633 | 3.7 The Q** and Metzler layer | §3.7: the relator-order bridge as a bullet |
| S16 | m7 D7 | line 755 | 3.8 The literature layer | §3.8: "Kupers' live PDF's Proposition 4.3" |
| S17 | m3 P-1 | line 792 | 3.9 Structural results that came out of the audits | §3.9 item 6: the cap-17 wall removed in round 10, rebuilt in round 11 |
| S18 | E2 | line 828 | 4. Round 9: the last full round | §4 table: 186 649 shortest derivations (std → row) |
| S19 | — | line 849 | 5. Rounds 10 and 11, and the round-12 finalisation | §5 restructured into 5.1 (round 10), 5.2 (round 11), 5.3 (this finalisation) |
| S20 | E5, m7 D9-follow-on | line 873 | 5.1 Round 10: consolidation | §5.1: what the draft did not claim, re-scoped to round 12's directions |
| S21 | E5 | (composed by a later patch — EX3) |  | §5.1 item 1: 22 files / 931 prints / 13 of 17, with the contradiction named |
| S22 | m7 D8 | line 997 | 6.1 Corrections to the literature | §6.1 item 1: "AUDITED r10 by inheritance" replaced by the round-11 rerun's result |
| S23 | E10 | line 1002 | 6.1 Corrections to the literature | §6.1 item 6: survey/computational.md, not survey/automated.md |
| S24 | m7 D9 | line 1008 | 6.1 Corrections to the literature | §6.1 item 12: the status split into SETTLED (computation) and REPORTED |
| S25 | m7 D11 | line 1094 | 6.4 The audit findings D1–D9, and how this report disposes of them | §6.4 D6 row: the 1 718 is the Round5 namespace's share (1 718 + 83 + 33 = 1 834) |
| S26 | m10 N07 | line 1013 | 6.1 Corrections to the literature | §6.1: the unsupported "twenty-one" counter cross-referenced to the corrections log |
| S27 | m3 P-3 | line 1123 | 6.5 Corrections to the round-9 inventory itself (found in round 10) | §6.5 item 4: the declaration convention widened to no-attribute-prefix, with m5's differing convention named; §6.6 added |
| S28 | D7-follow-on | line 1174 | 7. The open questions at the round-11 close | §7 head: the repository file's state, round 10's rebuild, round 12 M4's scope |
| S29 | m2 Q28, E1 | line 1217 | 7. The open questions at the round-11 close | §7 Q28: SETTLED (kernel) for the corrected lemma; the computational upgrade; the instantiation open |
| S30 | m2 Q29, m3 P-2 | line 1218 | 7. The open questions at the round-11 close | §7 Q29: SETTLED (kernel), with the statement, the axioms and the round-11 rebuild |
| S31 | m2 Q29-follow-on | line 1231 | 7. The open questions at the round-11 close | §7: third structural remark on the two closed kernel gaps |
| S32 | m2 Q28/Q29, E1 | line 1786 | 11. Where the campaign stops: the frontier, ranked | §11 items 4–5: the frontier re-ranked, one wall removed, LP no longer a gap |
| S33 | m3 P-3 | line 1246 | 8.1 Inventory of the 17 core layer files (measured in round 10) | §8.1 heading and caption: the 17 files' status inside the 829-file tree; the convention with attribute prefixes |
| S34 | E7 = m7 D1 = m3 D-4 | line 1275 | 8.1 Inventory of the 17 core layer files (measured in round 10) | §8.1 table: ACTree.lean 10, total 9 137 |
| S35 | E7, m3 D-4 | line 1279 | 8.1 Inventory of the 17 core layer files (measured in round 10) | §8.1 note: line 17 identified; the recount named |
| S36 | E8 = m7 D2 | line 1330 | 8.2 Round-10 recompile: the axiom audit, file by file | §8.2: audit_r9.lean is 37 lines and prints 18 sets |
| S37 | — | line 1334 | 8.3 The kernel files outside the 17 core files | §8.3 heading: the files outside the 17 core files |
| S38 | E6 = m7 D4 = m3 D-3 | line 1342 | 8.3 The kernel files outside the 17 core files | §8.3 table: ACInstances.lean and aneg/qneg get smw48or9f |
| S39 | E4, m7 D5, m3 P-4, m7 D6 | line 1356 | 8.3 The kernel files outside the 17 core files | §8.3 count: 17 + 8 + 10 = 35 at the round-9 close; 37 in the installed tier 1; the round-10 manifest's 34 and the missing ACPack row |
| S40 | m3 P-5 | line 1391 | 8.4 Exact build, and the two facts a reader needs | §8.4 fact 2: historical; plus the one-command build and the refusal-on-drift install |
| S42 | m3 D-7 | line 1422 | 8.4 Exact build, and the two facts a reader needs | §8.4 resource note: round 11's 34–142 s counter-measurement |
| S43 | m7 N1, r11 fold-in | line 1453 | 8.5 What the kernel layer does and does not certify | §8.5: the 28-of-40 scope note; §8.6 added (the consolidated archive) |
| S44 | E7 | line 1535 | 9.1 What I verified myself in round 10 | §9.1 item 3: 9 137 declarations, the draft's 9 138 named |
| S45 | — | line 1546 | 9.2 What I did not verify (inherited, and extended to rounds 11–12) | §9.2: round-12's own limits added above the inherited ones |
| S46 | m3 D-7, m3 P-1 | line 1583 | 9.3 Resource facts, stated as limits | §9.3: the 34–142 s counter-measurement, the tree's 3 min 50 s, the 26 h wall attributed to the single-reduction form |
| S47 | PD-5, PD-7 sharpening | (composed by a later patch — EX5) |  | §10.7: the corrected timeline with rounds 10–12, the 92-second finding and the fourth-episode lesson |
| S48 | — | line 1759 | 10.7 Timeline and model use | §10.7 model use: rounds 10 and 11 budgets, round 12's own |
| S49 | PD-7 sharpening | line 1688 | 10.5 The coordinator's own recorded failure modes | §10.5: the timestamp failure mode extended to the round-9/10 boundary |
| S50 | m3 P-5 | line 1821 | A.1 The kernel archive | Appendix A.1: the one-command archive build first; the round-10 commands marked historical |
| S51 | E14 | (composed by a later patch) |  | Appendix B preamble: 94 entries with the round split, and the pointer to Appendix B.2 |
| S52 | E2 | line 2011 | Appendix B. The ledger: entries 1–74 and the round-9 reports | Appendix B R6: shortest derivations (std → row), with the direction audit |
| S53 | m7 D12 | line 2013 | Appendix B. The ledger: entries 1–74 and the round-9 reports | Appendix B R8: the audit cell scoped to ACPack and its import chain; ACQ16b*/C17data not recompiled in round 10 |
| S54 | m3 P-7 | line 2003 | Appendix B. The ledger: entries 1–74 and the round-9 reports | Appendix B entry 72: all sixteen rebuilt in round 11 |
| S55 | E14 | line 2019 | Appendix B.2 The round-10 and round-11 entries (85–94) | Appendix B.2: entries 85–94 tabulated |
| S56 | — | line 2039 | Appendix C. The round-10 and round-12 checks, with commands and outputs | Appendix C heading and preamble: C.1–C.4 round 10, C.5 round 12 |
| S57 | r12 | line 2148 | C.5 The round-12 checks (this finalisation) | Appendix C.5: the round-12 recount, verbatim |
| S58 | — | line 2209 | Appendix D. The file map | Appendix D: the file map with the installed tree, rounds 11–12, and the OPEN_QUESTIONS.md states |
| S59 | — | line 2259 | Appendix D. The file map | Appendix D: this finalisation's inputs and its own checks named by path |
| S60 | — | line 2265 | Appendix D. The file map | the end note: drafted in round 10, finalised in round 12 |
| S61 | E4-follow-on | line 44 | The Andrews-Curtis campaign: final report | summary item 1: 97 accepted reports, 18 drafts |
| S62 | D7-follow-on | line 1095 | 6.4 The audit findings D1–D9, and how this report disposes of them | §6.4 D7 row: the repository file's state and round 12 M4's scope |
| S63 | — | line 1188 | 7. The open questions at the round-11 close | §7 table caption: status at the round-11 close |
| S64 | m3 P-6 | line 1208 | 7. The open questions at the round-11 close | §7 Q19: the installed 829-file tree with 3 140 reports |
| S65 | — | line 264 | 3. Results, by layer | §3 preamble: the r9/r10/r11/r12 markers explained |
| S66 | — | line 187 | 1.1 Rounds | §1.1: five budgets, not two |
| S67 | m7 N9 | line 721 | 3.8 The literature layer | §3.8 label paragraph: round 11's metadata check, bodies unopened |
| S68 | m7 N9 | line 728 | 3.8 The literature layer | §3.8 first bullet: the v2 record, the abstract-carrying-no-withdrawal point, the Lisitsa v1 assertion, math/0302080's journal data |
| S69 | m7 N1 | line 1445 | 8.5 What the kernel layer does and does not certify | §8.5: the closed-set axiom audit's 28-of-40 scope, stated |
| S70 | E9-follow-on | line 811 | 4. Round 9: the last full round | §4 preamble: round 9's corrected window and the anchor-based citation |
| S71 | r11 fold-in | line 845 | 4. Round 9: the last full round | §4 closing paragraph: the lemma was found false in round 10 and proved corrected in round 11 |
| S72 | — | line 985 | 6. Corrections | §6 preamble: five classes of correction, §6.6 named |
| S73 | — | line 1021 | 6.2 Corrections to the campaign's own artifacts (dated notes, rounds 2–9; round 11's in section 6.6) | §6.2 heading: round 11's notes are in §6.6 |
| S74 | E11 | line 446 | 3.4 The AC-19 peak ledger | §3.4: the rows-versus-records convention stated once |
| S75 | E11 | line 1058 | 6.3 The round-9 corrections in detail | §6.3 C2: 113 source records and 78 distinct rows, per the fix text |
| S76 | — | line 1604 | 9.5 What this document is not | §9.5: the three referee passes and round 12's M3 named |
| S77 | m7 N9 | line 1569 | 9.2 What I did not verify (inherited, and extended to rounds 11–12) | §9.2: the literature limit, extended to rounds 11–12 |
| S78 | E9 | line 1657 | 10.3 Abandoned directions (two) | §10.3: the abandonment's citation is STATE.md line 159 |
| S79 | — | (composed by a later patch — EX9) |  | §10.1: eighteen carried drafts |
| S80 | — | line 1644 | 10.2 The rejection-fix cycles (eight) | §10.2: rounds 3, 6 and 9–12 without a rejection cycle |
| S81 | r10/r11 fold-in | line 1674 | 10.4 The referee programme, round by round | §10.4: referee rows for rounds 10, 11 and 12 |
| S82 | E14 | line 1914 | Appendix B. The ledger: entries 1–74 and the round-9 reports | Appendix B heading |
| S83 | E14 | line 1925 | Appendix B. The ledger: entries 1–74 and the round-9 reports | Appendix B preamble: the audit column's scope, with the r11/r12 notes |
| S84 | E7, m7 D1 | line 2082 | C.1 `checks/recount.py` — the round-9 counts, recomputed | Appendix C.1: the looser convention's 9 138/9 137 and 2 749/2 747 explained |
| S85 | m3 P-6 | line 2249 | Appendix D. The file map | Appendix D: the kernel archive row is the 829-file tree |
| S86 | P2 | line 1950 | Appendix B. The ledger: entries 1–74 and the round-9 reports | Appendix B entry 19: the `cd .ultramath/smw2opo0o/m1/ak-ladder` prefix |
| S87 | E6 | line 1995 | Appendix B. The ledger: entries 1–74 and the round-9 reports | Appendix B entry 64: .ultramath/smw48or9f/m6/, the non-existent directory named |
| S88 | E9, PD-5 | line 171 | 1.1 Rounds | §1.1: the STATE.md citation by text as well as line, in the 180-line file |

---

## 2. Patch-list items that are not applied, and why

Three items do not apply as stated. Each was checked, and the check is in
`checks/static_checks.py`; the measured values quoted below are that script's

| item | as stated | what the file shows | disposition |
| --- | --- | --- | --- |
| **m7 D3** | §8.2 prints the theorem name `packCheck_C_flatten`, which does not exist | the draft already reads `packCheckC_flatten`; `packCheck_C_flatten` occurs **0** times in it; `ACPack.lean:252` declares `packCheckC_flatten` | **rejected as spurious** — no edit made, because an edit would introduce the error the item reports |
| **m7 D6** | `m5/MANIFEST.tsv` omits `ACPack.lean` | true of that file; false of the installed tree, whose `toolkit/lean/MANIFEST.tsv` has 37 rows including `ACPack.lean` | **moot** — m3's consolidation added the row; §8.3 records the round-10 manifest's omission |
| **m9 D-m9-1 / D-m9-2** | `DERIVATIONS.md`'s length-25 novelty claim is false; `BUILD_RECIPE.md`'s copy counts are convention-dependent | both documents now carry dated round-11 corrections | **nothing to apply to this report** — it quotes neither sentence; §6.6 records both |

Two items are moot for the same reason as D6 and are recorded rather than applied:
m3's **D-1** (`ACPack.lean` in no manifest) and **D-2** ("34 named kernel files" is
not the extent) — the installed tree answers both, and §8.3 and §8.6 state the new
counts. m3's **D-5** (the copy command skipping on existence) and **D-6** (the
"97 copies" count) are properties of m3's own scripts and of a sentence this report
does not quote; §8.4 records the `cmp -s` refusal that replaced the copy command.

## 3. Where the patch lists disagree, and how it was resolved

| disagreement | lists | resolution in the report |
| --- | --- | --- |
| the number of named layer files | **E4** and m7's **D5** say 17 + 8 + 10 = **35**; m3's **P-4** says 17 + 7 + 10 + 3 = **37** | §8.3 states **both, dated**: 35 at the round-9 close (8 support files, `QSoundAudit.lean` among them) and 37 in the installed tree's tier 1 (35 + `ACSlot.lean` + `audit_r9.lean`, with `QSoundAudit.lean` counted as a tier-1 layer). The two lists are both right about their own date; the report says so rather than picking one. |
| the ledger's size | **E14** says `REPORT.md` holds **90** entries (the state the round-11 referee could see) | the task's merged list and the file agree on **94** (1–74, 75–84, 85–89, 90–94). §1.3, the Appendix B preamble and Appendix D say 94; the 90 is recorded here as the intermediate state, not as an error of E14. |
| Q29's wording | **m2** proposes "SETTLED (kernel): `Row17.row_T_c17`, 136 576 states, axioms …"; m3's **P-2** gives a longer cell with the statement and the 512-chunk, 26-minute facts | §7 uses **m3's P-2 text** (it is the measured one and carries the statement), with m2's axioms-and-count wording inside it. No content of m2's is lost. |
| the closed-set axiom audit | **m7 D5** treats `QSoundAudit.lean` as a layer file in one place | §8.3 counts it as a support file at the round-9 close and as a tier-1 file in the installed tree — the same dating device as the row above. |

One further pair agrees but is worth recording: **E7 = m7 D1 = m3 D-4** are the
same defect (the `ACTree.lean` cell), and **E6 = m7 D4 = m3 D-3** are the same three
paths; **E4 = m7 D5** are the same count. The merged list deduplicates them to one
edit each, and the ids are given together in the `src` column.

## 4. The round-11 fold-in, entry by entry

| entry | result | lands at |
| --- | --- | --- |
| 90 | w24/w25 decoded | §3.3 (S6), §5.2 table, Appendix B.2 |
| 91 | the seventeen full-conjugator negatives | §3.1 (S2), §3.7 (S14), Q28 (S29), §11 item 4 (S32), §5.2, Appendix B.2 |
| 92 | the corrected LP in the kernel, with the language bridge | §3.1 (S3), §3.7 (S14), Q28 (S29), §5.2, Appendix B.2 |
| 92's round-mate | the Metzler 3-cycle bridge (m4) | §3.1 (S4), §3.7 (S15), §5.2, §6.6 |
| 93 | the peak ledger to total length 18 | §3.4 (S13), summary item 6 (F5), §5.2, Appendix B.2 |
| 94 | the consolidated 829-file archive | §3.1 (S1), §5.2, Q19 (S64), §8.6 (S43), Appendix A.1 (S50), Appendix B.2, Appendix D (S58) |
| the audit trail (m10) | 67 rows, 52/7/5/1/1/1 | §5.2, §6.6, §10.4 (S81) |
| the PD-7 sharpening | round 9 ended 18:55:40, round 10 started 18:57:12; no idle gap | §5.2, §6.6, §10.5 (S49), §10.7 (S47) |

## 5. Coordinator round-12 fixes (7 November, ~01:45 UTC)

Five further patches (CF1-CF5 in patch.py, bringing the total to 104), applied by the
coordinator from the two round-12 verification deliverables that ended at their step
budgets, both referee-verified before application:

| id | source | what it fixes |
| --- | --- | --- |
| CF1 | m6's B1 | "**1 direction abandoned**" contradicting lines 9, 44 and section 10.3 (all say two) — now 2, with the note |
| CF2 | m6's B2 | "the third and fourth consecutive rounds" — the no-rejection run is rounds 9 to 12, so rounds 10 and 11 are the second and third; now stated with the run |
| CF3 | m3-r12's H3a | section 8.5's "instances at caps 14 and 16" — the installed tree's instance chains span caps 14, 16 and 17 |
| CF4 | m3-r12's D11c | Appendix B row 50's "(the '1 718' is a subset — D6)" — the pre-D11 form surviving in the appendix; now the Round5-namespace share |
| CF5 | m6's B3 | a preamble under Appendix B stating the round-9 audit's own split (42 rerun, 5 partial, 1 failed, 24 examined-not-rerun, 2 documents) and qualifying rows 47 and 63 |

After application, m3-r12's calibrated passage check gives **127 checks, 126 PASS, 1 WARN,
0 FAIL** (the WARN being the dated "170 .lean files" statement about the round-9 member
directories, which is accurate as dated). m6's B4 to B8 (the failed-ideas list's location
and count, eleven undefined label cells, eleven rows without commands, section 9.2's
missing LP-instantiation clause, and the em-dash style) are recorded here as known
documentation items rather than fixed — each is a wording or scope matter that does not
change a claim, and late edits to a verified document carry their own risk.

## 6. The delivery fold-ins (coordinator, 7 November ~08:00 UTC, the final read)

Six further patches (EX1-EX6, the chain now 110 patches, byte-reproducible), applied by the
coordinator during the final read. Sources: REPORT.md entry 95 (m7-r12's cap-25 push,
coordinator-rerun at its verdict: verify_extension.py checks A-F PASS, crossreplay 267/267
under the third replayer, the direct TSV count), the swarm record and directory birth time
for the launch stamp (both 00:04:39), and m2-r12's S-reducedness check (coordinator-rerun at
the m4-r12 verdict).

| id | what it does |
| --- | --- |
| EX1 | the executive summary now carries the cap-25 push: the stratum 22 920 of 23 322 (98.28 %), the ledger 51 766 of 57 115 (90.63 %), 402 open with lower bounds |
| EX2 | section 3.4 gains the dated [r12] extension paragraph (entry 95): 267 newly exact with the peak histogram, the three-replayer agreement, the 402 lower bounds with their split, the 173 budget-stopped and 56 unrun resumable rows |
| EX3 | ledger table row 93 carries the extension alongside the round-11 close numbers |
| EX4 | the round table's round-12 row: the corrected launch 00:04:39, the close 02:10, 4 accepted / 0 rejections / 4 drafts, 2 h 05 |
| EX5 | the timeline: the corrected launch (with the estimate note), the round-12 close, the final-read entry |
| EX6 | the honest-limits staleness m6 flagged as B7: the S-reducedness of BOTH slot arrays is now verified (check_reduced.py, 0 non-reduced over all 145 456 states, coordinator-rerun); what remains open is only the per-instance compilation (m2-r12's Upg_* terms, written but not compiled) |

B-item review at the delivery: B1, B2, B3 fixed (CF1-CF3); B7 fixed (EX6); B4, B5, B6 and B8
remain recorded, not fixed — each is a wording, scope or style matter that changes no claim
(the failed-ideas list's location and count, eleven undefined label cells, eleven rows
without commands, and the em-dash style), and m6's audit verdict was READY FOR DELIVERY with
them. After the fold-ins: static_checks 24 PASS 0 FAIL; the calibrated passage check 127
checks, 126 PASS, 1 WARN (the dated "170 .lean files" statement), 0 FAIL; the rulebook scans
clean.

## 7. The close and final corrections (coordinator, 7 November, from m3-r13's CLOSE.md, m5-r13's audit and m6-r13's FIXES.md)

Eight further patches (EX7-EX14), each verified from the primary artifacts before application:

| id | source | what it fixes |
| --- | --- | --- |
| EX7 | m3-r13 defect 4 | the round table's round-12 row: the end 03:20:10 (m7's last transcript write; an estimate said 02:10) and the duration 3 h 15 m |
| EX8 | m3-r13 defect 4 | the timeline's round-12 close row, with the estimate note |
| EX9 | m3-r13 defect 5 | section 10.1's draft count: twenty-two runs (11 + 6 + 1 + 4 = 123 members minus 101 accepted), not eighteen (the rounds-1-to-11 count) |
| EX10 | m3-r13 defect 6 | the front matter's "ledger of 94 results" names the fold-in (entry 95 as dated notes at three sites) |
| EX11 | m6-r13 D2 | the per-instance LP compilation is DONE: m6-r13 recompiled all eighteen upgrade terms (18/18 exit 0, 51 axiom lines standard, statements identical 16/16, coordinator-rerun) — the last open residue of the conjugator story |
| EX12 | m6-r13 D1 | the appendix-B description names the 94 rows and the fold-in |
| EX13 | m6-r13 D1 | the E14 supersession note carries both counts (95 in REPORT.md, 94 at the round-11 close) |
| EX14 | m6-r13 D1 | the file map's ledger count: 95 entries |

After application: static_checks 24 PASS 0 FAIL; the calibrated passage check 127 checks,
126 PASS, 1 WARN (the dated 170-file statement), 0 FAIL; FINAL_REPORT.md reinstalled at the
repository root, byte-identical to the chain output. The header table above carries the
delivered values as measured on disk at the regeneration.

## 8. The fifth-referee fixes (coordinator, 7 November ~10:05 UTC, from m1-r13's pass)

Sixteen further patches (FX1-FX19, less FX7/FX11/FX18 which targeted the three sites
EX12-EX14 had already fixed), from the fifth referee's defect list: D1's three stale
S-reducedness sites (the Q28 row, section 11 item 4, the section 1 cut-off); D2's
ledger-size and entry-95 statements (the broken EX10 sentence, the fold-in descriptions at
section 1, 1.3, 6.6, Appendix B and B.2, and the appendix row 93's extension); D3 the
section 3.4 honest limit updated for the cap-25 push; D4 the [r12] label's definition
extended to the delivery fold-ins; D5 the failed-ideas count; D6 the file map naming
FINAL_REPORT.md and rounds 1-13; D8 the front matter's draft count. After application the
full battery passes: static_checks 24 PASS 0 FAIL, the calibrated passage check 126 PASS
0 FAIL, the rulebook scan exit 0. Evidence: .ultramath/smw645wry/m1/report.md and
defects.tsv, each site verified by the coordinator before application.

## 8. What is verified, and by what

The `verified` claim for each kind of edit:

* **Substantive items (E1, E2)** — verified by applying the referee's own replacement
  text, not by paraphrase. E1's fix is quoted into §3.7; E2's into §3.5, §3.9's
  table row into §4 and Appendix B. The referee words are the report's.
* **Counts and paths (E3, E4, E6, E7, E8, E10, E11, E12, E14, m7 D1/D2/D4/D5/D7,
  m3 D-3/D-4)** — every one is re-measured in `checks/static_checks.py` (24 PASS, 0
  FAIL; the output is `checks/static_checks.out`), or recounted in
  `checks/r11_recount.py` (Appendix C.5). `ACTree.lean` = 10 and the total
  **9 137** are my own recount of all 17 rows, not a quotation.
* **The round-11 numbers (entries 90–94)** — recounted from the shipped data files:
  the 829-file tree and its three manifests, 23 322 / 22 653 / 669 and 57 115 /
  51 499 / 5 616, 33 297 984 and 22 849 848 conjugate instances with 0 failures, the
  67-row audit trail, the 36 LP axiom lines. What I did **not** do is recompute any
  of them from scratch, recompile the tree, or rerun a certificate replay
  (Appendix C.5 says so, and §9.2 of the report says so).
* **Round-9 numbers already in the draft** (33 793 / 27 124 / 6 669, 15 210, 186 649 /
  2 617 043 / 96 / 129 288, 113) — recounted in the same script, because the draft
  headlines them and a recount is cheap.
* **Items about other documents (m10's addenda beyond PD-7, m9's two)** — the
  report only *records* them (§6.6); applying them to `CORRECTIONS.md` and
  `PROCESS_RECORD.md` is round-12 direction M5's job, and this report says so.

## 9. What this log does not establish

The log establishes that **the editing is faithful to the merged patch list**: every
item is applied or its non-application is documented above with a checkable reason,
the script is deterministic, and the output's hash is recorded. It does not
establish that the *report* is now free of defects — that is direction M3's verdict
— and it does not re-verify any mathematical claim. The three items where the patch
list itself was wrong or dated (D3, D6, E14) are the reason a finalisation needs the
file, not only the list, in front of it.

## 10. Stopping point

The deliverable is complete: the finalised report, this change log, the patch
script, and the two check scripts with their outputs. If a later reader finds a
passage they believe is mis-patched, the row for it is in §1 with its id, and the
remedy is a new patch id appended to `patch.py`, not an edit to the report by hand.

*Nothing in this file is a claim for or against the Andrews-Curtis conjecture.*
