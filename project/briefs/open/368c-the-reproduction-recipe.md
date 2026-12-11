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
- **Done:** S1 written: `project/tools/reproduce_point.py` (mirrors `pace_map_tranche.py` at 200 paths, compares political failure, six and nine medians from the start of replacement and the never shares with the stored x 10, N1 row, tolerance three standard errors; exit 0 or 1); `.github/workflows/reproduce.yml` (clean checkout, fresh venv with numpy only; second job runs the move tripwire in a fresh venv with numpy, pyyaml, pytest); `project/reproduce.md` (needs, steps, tolerance, checked in against generated, headline-claim table with run ids, missing items); three entries in `project/brief-suggestions.md` (one pin file; per-seed rows of 359c; 356c names no run).
- **Next:** read the clean-clone run when the author says; fill "Last test" and the missing-items list in `reproduce.md` from its log (runtime, any missing package or file); fix the recipe or add suggestions for each gap; then the change report and the PR.
- **Decisions:** the script mirrors `pace_map_tranche.py` instead of calling it (that script has only `--smoke`, 40 paths; `results/` is outside Touches); the tolerance is derived from the stored P10 to P90 and the two-seed, 1,000-path mean; the tripwire is a second job so a missing package shows as a failure there.
- **Gotchas:** no local run (Actions only); the headline claims table lists what is on `main`: the 288c headline run is not stored, the page is a dry run on 268c output.
- **Resume:** run 48856066101 (commit 5ba09b27) failed in both jobs, as the test is for: the cell stopped at `ModuleNotFoundError: No module named 'yaml'` (numpy alone), the tripwire passed `inputs` (0.0 s) and `legacy` (59.3 s) and stopped at `No module named 'openpyxl'` in the pack step. Both fixed in the recipe and the workflow (numpy and pyyaml for the cell; plus pytest and openpyxl for the tripwire). Run 2 (48857724259, commit 2ccacaa5): the cell REPRODUCED (six median 86.0 against 87.5, nine 212.0 against 213.0, never shares 1.0% and 17.5% against 0.9% and 17.1%, political failure 19.0% against 18.1%, all inside three standard errors; about 10 s of compute); the tripwire stopped in the pack step at `pdftotext` not found (poppler-utils, apt). Fixed in the recipe and the workflow. Run 3: 48858717685 (commit 357adfd5) started, not read; read it when the author says.
- **Not run:** the clean-clone test and the tripwire job (started), `check_agent_docs.py` passes.
- **State:** S1 pushed, clean-clone run started, waiting for the run
<!-- progress:end -->
