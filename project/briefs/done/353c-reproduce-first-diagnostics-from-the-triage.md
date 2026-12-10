# 353: Reproduce-first diagnostics from the triage

- **Status:** done (PR 134, PR 136 merged 2026-12-10)
- **Agent:** 2
- **Needs:** none
- **Length:** 2
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-10
- **Depends on:** 343c (done), 345c (done)
- **Read:** `project/suggestions-triage.md` group D

## Goal
Entries the triage could not reproduce from a read. Each ends in a drop or a real brief; no model change.

## Design
For each, reproduce on main with the stated command; if it no longer holds, say so with the evidence and propose drop: (1) F1 and CK1 on a constant path with the current 10 phases; (2) the account residual and I1 under `gdp_paths` with market paths (`model/studies/household-arm-run/run_grid.py`); (3) O1e: M1 constant in the generator mean (read `RET['mean']`); (4) the household arm's neutrality to added zero-wealth adults in decile 1 (`results/population/driver.py`); (5) the 0.16 pp gap in decade 1 between decomposed and realised wealth growth (low value).

## Stages
- S1: items 1 to 3
- S2: items 4 and 5, the report `results/triage-diagnostics/report.md`

## Touches
`results/triage-diagnostics/` (new).

## Acceptance criteria
- Each item: reproduced or not, the command, the output, a proposed status.

## Checks to run
The model tests, `tests/project`, the tripwire, the lever smoke, `python3 project/tools/check_agent_docs.py`.

## Out of scope
Any change to a default or a result; the 288c run.

## Open questions
None.

## Implementation notes
<!-- progress:start -->
- **Done:** S1 and S2: all five items reproduced on main by their stated commands; report `results/triage-diagnostics/report.md` with a proposed status each (1, 2, 3, 5 drop; 4 keep, conditional).
- **Next:** the guru takes or changes the statuses in the triage and the suggestions file.
- **Decisions:** the brief's header says Agent 2, taken on the author's word; the workflow file `triage-diagnostics.yml` is outside Touches (a study needs one).
- **Gotchas:** `f1_household.py check` needs `results/household-arm-run/grid_results.csv`, not in the repo; item 3 uses the `quick` size.
- **Resume:** none.
- **Not run:** the checks in the brief ran as `standard-checks` on the PR.
- **State:** done, merged
<!-- progress:end -->

## Change report
**Done.** Five items reproduced on Actions (study runs 48547774257 and 48623851832), each with the command, the output and a proposed status in `results/triage-diagnostics/report.md`. No model change, no default or result touched.
**Findings.** 1: the F1 and CK1 constant-path failure is gone (relief first below M1d at year 61 to 63; P3 0.00 at amplitude 0). 2: residual 2.4e-11 and I1 held. 3: M1 moves with the generator mean (and is not monotone). 4: not neutral, up to +13.5% on the L backstop draw. 5: the gap is unchanged.
**Outside Touches.** `.github/workflows/triage-diagnostics.yml`.
**Verdict: NEEDS THE AUTHOR** (the workflow file is outside Touches); `standard-checks` green on the earlier head, read after the push.
