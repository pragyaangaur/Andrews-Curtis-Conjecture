# Push plan

GitHub is not connected to this project, so nothing has been pushed. This file records what should go where when the two repositories exist. The rule that governs the split is simple. Anything that contains a solution path, or a list of which ids are solved, is private until 1 December 2026.

## Private repository `ACC-Discovery-Private`

Everything. Specifically:

| path | contents | why private |
|---|---|---|
| `runs/best.tsv` | the solved set, one path per id | this is the whole discovery result |
| `results/` | consolidated tables and raw run outputs | contains paths and per-id tables |
| `submission/ac/`, `submission/stable/` | the part files | paths |
| `submission/VERIFY.md` | verifier receipts on those files | paths in the receipts |
| `submission/UPLOAD_PLAN.md`, `submission/UPLOAD_LOG.md` | upload bookkeeping | reveals which ids are solved |
| `data/profile.csv`, `data/ms_hits*.json` | per-id family classification | a per-id table |
| `acc/` | the engine and drivers | not secret, but it is convenient to keep the private copy whole |
| `lean/`, `paper/`, `notes/` | proofs, paper, dossiers | not secret, but the dossiers name scored ids |
| `REPORT.md` | the full report | contains per-id numbers |

## Public repository `Andrews-Curtis-Swarm`

Only files with no path, no solved-id list and no per-id table.

| path | contents |
|---|---|
| `acc/engine.c`, `acc/engine.py`, `acc/crosscheck.py` | the move engine and the three-way check |
| `acc/mkinputs.py`, `acc/consolidate.py`, `acc/merge_best.py` | the drivers, which read paths from a file the public repo does not have |
| `lean/Derived.lean`, `lean/CheckLemma2.lean`, `lean/Swap.lean`, `lean/AC.lean` | the proofs |
| `lean/Axioms.lean`, `lean/Axioms2.lean` | the axiom audits |
| `paper/acc.tex`, `paper/acc.pdf` | the paper |
| `README.md`, `LICENSE`, `.gitignore` | front matter and MIT licence |

Three cautions for the public copy.

1. `notes/literature.md` must not be published before 1 December 2026. One part of the dossier lists 154 scored ids as Akbulut-Kirby or Miller-Schupp members. Those are classification labels rather than paths, but they are still a per-id table.
2. `data/profile.csv` and `data/profile_summary.md` must not be published before that date, for the same reason. The summary contains per-family counts and the per-id table is in the CSV.
3. Do not publish `acc/engine_fixed`, `acc/engine2`, `acc/engine_big` or any compiled binary. They are build artefacts and they are large.

## How to produce the public tree without leaking anything

Build the public repository from a clean copy rather than by copying the private working tree:

```
mkdir /tmp/public && cd /tmp/public
git init
cp -r <project>/acc <project>/lean <project>/paper .
cp <project>/README.md <project>/LICENSE <project>/.gitignore .
rm -f acc/engine acc/engine_fixed acc/engine2 acc/engine_big
git add -A && git status --short    # inspect before committing
```

Then check, before the first push, that the public tree contains no `ac-` or `sac-` id anywhere in the files that carry content:

```
grep -rEn "ac-[0-9]{5}|sac-[0-9]{5}" --include="*.c" --include="*.py" --include="*.lean" --include="*.tex" --include="*.md" .
```

The only permitted hits are inside `acc/consolidate.py` and `acc/merge_best.py` as format strings, for example a prefix test, and none of them may contain a real id.

## Commits

Every commit is authored by Pragyaan Gaur and by nobody else. No `Co-authored-by` trailer, no tool name, no model name, no agent name in the message, the body or any file. Commit messages are plain simple English, one logical change each, and are not hard wrapped.

## After 1 December 2026

The paths can be published. The natural release is `runs/best.tsv` plus the part files as a public benchmark, with the report as the accompanying note.
