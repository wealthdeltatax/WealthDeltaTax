# 338: Lines that keep their place in the wealth distribution

- **Status:** ready
- **Agent:** 6
- **Needs:** none
- **Length:** 3
- **Asks:** none; the author ruled the headline uses the fix
- **Author/date:** K. Ogata with the guru, 2026-12-08
- **Depends on:** 335c (the finding), 307c, 255c, 268c
- **Read:** `results/threshold-growth/report.md` (335c, the Result, the Mechanism and the Proposal); `model/model_v3/core/arm.py` (`line_state`, `HouseholdHook`); `model/model_v3/core/base.py`; `model-specs/lever-register.md`

## Goal
335c found the lowest wealth lines (D1 to D5) grow 2.2 to 6.3% a year (raw 5.8 to 2.2) against an index at 1.57% because each line is one representative adult who saves 1% of income and pays 5% into a pension every year for 100 years and never leaves the line (a 'person', not a cross-section). This makes `fixed` reach 100% payers by year 100 in (a) and (b). Capped at the aggregate rate, payers stop at 50 to 60% and the nine's never-finish share rises about 7 points in (a) (43.6 to 50.3) and 2.6 in (b). The author ruled: fix it, scale growth with rank, and make the fixed lines the headline point with the old behaviour as a labelled row ('lines as persons').

## Design
Lever `line_growth`: `persons` (the current behaviour, byte for byte, the model default) or `cohort` (a line keeps its place: the line's yearly wealth growth, saving and pension accrual included, is held at the situation's aggregate rate, GDP per head plus the drift of wealth over GDP of the situation, so a line cannot outgrow the distribution; the part of saving and accrual above that rate is not added to the line's wealth). Decide in S1, with the 335c driver patch as the reference, how the cap acts on the class balances (scaled together, account kept closed, as the 335c patch did) and on D6 to D10a (the whole body must not shift the scenario's own aggregate: 335c found that capping the whole body breaks (a) and (b) as 1.1% and 2.1% cases; so apply the cap only to lines whose raw growth exceeds the aggregate rate, and check the wealth-weighted aggregate still equals the situation's rate). Defaults stay `persons`; 288c sets `cohort` for the headline point and shows `persons` as one labelled row.
Report for both lever values, both situations, `fixed` and the 319c threshold paths if merged: payer share by year, the six and the nine (median years, never-finish share), political failure, `maj50`. Say what the choice does to the headline.

## Stages
- S1: the lever and the cap in the household arm; the invariants (the aggregate growth of all lines equals the situation's rate to a tolerance; a line below the threshold at year 1 stays below it unless the aggregate rate lets it cross); tests; a lever smoke row; the spec
- S2: the study, both situations, 1,000 paths, `persons` against `cohort`
- S3: the report and the change report; update the lever register and the 288c brief's description of the point

## Touches
`model/model_v3/core/arm.py` (or the hook), `levers.json`, `lever_smoke.json`, `tests/model/model_v3/`, `model-specs/` (the household arm spec), `results/line-growth/`.

## Acceptance criteria
- `persons` is the old run, byte for byte; the tripwire holds.
- With `cohort`, the wealth-weighted aggregate growth equals the situation's rate (1.1% and 2.1% over GDP per head's anchor as 255c) within a stated tolerance; D1 to D5 grow at no more than the aggregate rate.
- The report gives payer shares, the six, the nine, political failure and `maj50` for both values and both situations, and states what the fix does to the headline.

## Checks to run
The model test suite, `tests/project`, the tripwire, the lever smoke.

## Out of scope
Any change to a default; the headline run; replacing the arm with a cohort model.

## Open questions
None.

## Implementation notes
<!-- progress:start -->
- **Done:** S1 (commit 98bba98): lever `line_growth` (`persons` default, `cohort`), `runner/line_growth.py` (layer 3.55), tests, smoke row, spec `model-specs/line-growth.md`, budget rows, tripwire `levers_sha256` re-pinned. S2 driver, tables and workflow pushed with `[run]`.
- **Next:** read run 48284252316 (`gh run view 48284252316 --log > run.log`, `python -I project/tools/decode_read.py run.log outdir`); S3: `results/line-growth/report.md`, change report here, lever register and 288c brief text, PR via `gh api`; confirm on Actions the model tests, `tests/project`, tripwire and lever smoke.
- **Decisions:** plain cap (a line above the aggregate grows at the aggregate; nothing added above it); raising the low lines rejected (invents returns). The aggregate after the cap sits a little below the one before it: tolerance stated 0.4 pp in any year, 0.2 pp over 100 years; S2 reports the measured values. 319c is not merged: fixed threshold only.
- **Gotchas:** files outside Touches: `runner.py` (one field), `tests/model/model_v3/conftest.py` (layer), `architecture.md` budget rows and totals, tripwire baseline, the caller workflow: flag in the change report (NEEDS THE AUTHOR).
- **Resume:** branch `code/338c-line-growth`.
- **Not run:** nothing run locally by rule. The study run 48284252316 is started, not read. Model tests, tripwire and lever smoke not yet seen green.
- **State:** wip
<!-- progress:end -->
