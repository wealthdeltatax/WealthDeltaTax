# 368: A reproduction recipe: one headline number from the repo alone

- **Status:** ready (secondary)
- **Agent:** none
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
- **Done:** nothing yet.
- **Next:** S1.
- **Decisions:** none.
- **Gotchas:** none.
- **Resume:** none.
- **Not run:** everything.
- **State:** ready
<!-- progress:end -->
