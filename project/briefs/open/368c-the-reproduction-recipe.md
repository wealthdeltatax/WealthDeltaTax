# 368: A reproduction recipe: one headline number from the repo alone

- **Status:** ready (secondary)
- **Agent:** 6
- **Needs:** none
- **Length:** 1
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-11
- **Depends on:** 359c (done), 366c (done)
- **Read:** `project/OVERVIEW.md`; `results/council-scenario/pace-map-tranche.md`; `results/ledger-sizes/report.md` (its reproduction table); `results/headline/run.py` (the header); `.github/workflows/`; `tests/model/model_v3/accept.sh`

## Goal
A sceptical outsider should be able to take the repository and reproduce one stored number without help. Make the recipe, test it from a clean checkout, and say what is missing.

## Design
`project/reproduce.md` and a small script `project/tools/reproduce_point.py`: install, then run one small cell (x 10, N1, situation (a), 200 paths, the grounded setting) in a few minutes and compare its political failure and the six and nine median completion years (counted in years from the start of replacement) with the stored row of `pace_map_tranche.csv` within a stated tolerance (the sampling error of 200 paths). Say what the recipe needs (Python and package versions, the data files and where they live, the environment flags the tripwire needs, `NPY_DISABLE_CPU_FEATURES`), what is checked in and what is generated. Test it in a clean clone on Actions and from a fresh `pip install`; list every missing file, unpinned version, unwritten step and broken link found, and fix the recipe or write each as a brief suggestion. A second table: which stored result files each headline claim reads, with their run ids.

## Stages
- S1: the recipe, the script, the clean-clone test, the missing-items list

## Touches
`project/reproduce.md` (new), `project/tools/reproduce_point.py` (new), a workflow for the clean-clone test, `project/brief-suggestions.md`.

## Acceptance criteria
- The clean clone reproduces the row within tolerance, with the log shown.
- Every gap found is fixed or written as a suggestion.

## Checks to run
`python3 project/tools/check_agent_docs.py`

## Out of scope
The model; the full run; the papers.

## Open questions
None.

## Implementation notes
<!-- progress:start -->
- **Done:** S1: `project/reproduce.md`, `project/tools/reproduce_point.py`, `.github/workflows/reproduce.yml` (jobs `point` and `tripwire`), three entries in `project/brief-suggestions.md`. Clean-clone test, run 48858717685 (commit 357adfd5), success in both jobs: the cell (shallow checkout, fresh venv, `numpy==2.5.3 pyyaml==6.0.3`, Python 3.13.18, 200 paths, about 10 s of compute) gives six median 86.0 against 87.5, nine 212.0 against 213.0, never shares 1.0% and 17.5% against 0.9% and 17.1%, political failure 19.0% against 18.1%, all inside three standard errors (tolerances 4.4, 6.1, 2.1, 8.4, 8.6); the tripwire (full clone, numpy, pyyaml, pytest, openpyxl, poppler-utils) PASS in about 1.5 minutes. Gaps found and fixed in the recipe and workflow: the cell needs `pyyaml` (first run 48856066101: `No module named 'yaml'`); the tripwire needs `openpyxl` (same run) and `pdftotext` from apt (run 48857724259). Gaps written as suggestions: no pin file; per-seed rows of 359c not committed; 356c names no run. The claims table (`reproduce.md`) lists each headline claim's stored files and run ids.
- **Next:** guru merges. The guru may want a brief for the pin file and the per-seed rows.
- **Decisions:** the script mirrors `pace_map_tranche.py` rather than calling it (`results/` is outside Touches); tolerance three standard errors from the stored P10 to P90 and the two-seed mean; the workflow runs only on `[run]` or dispatch, as the study workflows do.
- **Gotchas:** the headline page on `main` is a dry run on stored 268c output at x 23.7 (the 288c headline run is not stored), so the claims table points there; one operating system and runner type only; a run of the cell elsewhere is not claimed. `.github/workflows/reproduce.yml` is new: a merge under `.github/` deploys the site (AGENTS.md), the site build is not affected by it.
- **Resume:** done on `code/368-reproduce`.
- **Not run:** no local run (Actions only); `check_agent_docs.py` passes.
- **State:** done, waiting for standard-checks
<!-- progress:end -->
