# 353: Reproduce-first diagnostics from the triage

- **Status:** ready (secondary, read-only; interruptible)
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
- **Done:** S1 driver `results/triage-diagnostics/run.py` and workflow `triage-diagnostics.yml`: items 1 to 3 run the stated commands on main (items 1 and 2 through the existing study scripts, item 3 a direct M1 against the mean).
- **Next:** read the run; S2 (items 4 and 5, the report `results/triage-diagnostics/report.md`).
- **Decisions:** the brief's header says Agent 2; taken on the author's word.
- **Gotchas:** none yet.
- **Resume:** read the run's tables.md.
- **Not run:** items 4 and 5.
- **State:** underway
<!-- progress:end -->
