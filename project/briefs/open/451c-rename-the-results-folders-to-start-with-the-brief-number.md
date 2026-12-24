# 451: Rename the results folders so each starts with its brief number

- **Status:** hold (author, 2026-12-21): run in the author's own time; nothing waits for it and it waits for nothing; 461c is retired; do not open it while a run whose driver imports `results/415c-run10/` is open (the council-design runs do import it, through `results/484c-pilot/engine.py`)
- **Agent:** none
- **Needs:** none
- **Length:** 2
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-19
- **Depends on:** none
- **Read:** `results/INDEX.md` (the folder to brief map); `project/agents/agent-code.md` (the folder rule of 2026-12-19)

## Goal
The author navigates `results/` by brief number. About 170 folders are named by topic. Rename each to `results/<NNNc>-<name>/` using the Brief column of `results/INDEX.md`, so the folder list sorts by brief, and make every reference follow.

## Rules
1. One brief: `git mv results/<name> results/<NNNc>-<name>`. A folder made by several briefs takes the **first** brief's number and INDEX lists the others. A folder with no brief in INDEX ("—", or a name rather than a number) is listed for the author, not renamed. Folders that already start with a brief number stay.
2. Every reference changes with it: code and drivers (`results/<name>/`), workflows, tests, `model-specs/`, `project/`, `papers`-side links, the dashboard build, `results/INDEX.md` and `findings-digest.md`. Find them with `git grep` on each old path before the move; the old path must not occur anywhere after it (a test `test_results_folders.py` fails on a folder of `results/` that does not start with `<digits>c-` or `<digits>r-`, `<digits>w-`, apart from `INDEX.md`, `findings-digest.md` and an allowed list the brief names).
3. Stored hashes and run ids that cite a path (`meta.json`, provenance, the claims ledger) are updated and re-hashed only where a hash covers the path; the numbers do not change. If a rename would change a pinned output, stop and report.
4. Do it in one PR in stages (about 40 folders a stage), green on `standard-checks` each time, from a fresh `main`.

## Acceptance criteria
`results/` sorts by brief; `git grep` for any old folder name finds nothing outside history; the dashboard and the pinned tests are unchanged; INDEX regenerated.

## Out of scope
Changing any report's content; the progress files (already `<brief>.md`).
