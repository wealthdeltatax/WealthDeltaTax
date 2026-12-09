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
- **Done:** S1, S2 (run 48284252316 read, success), S3 report, register and 288c text.
- **Next:** read the PR's checks (model tests, `tests/project`, tripwire, lever smoke); guru rules on the aggregate-rate question.
- **Decisions:** plain cap; tolerance 0.4 pp any year, 0.2 pp over 100 years (measured 0.20/0.32 year 1, 0.07/0.06 over 100).
- **Gotchas:** none open.
- **Resume:** branch `code/338c-line-growth`.
- **Not run:** after merging main (2026-12-09): local `test_budget`, `test_rules`, `test_arm*`, `test_line_growth` pass (42); a rough point with `persons` equals main's output except `levers_sha256`; tripwire PASS after re-pinning `levers_sha256`. Standard-checks on the merge not yet read.
- **State:** done, waiting for standard-checks
<!-- progress:end -->

```
Change report
- Task: 338c Lines that keep their place in the wealth distribution
- Files changed: model/model_v3/runner/line_growth.py (new: the cap, setting, scenario label, hook); runner.py (Ctx field `lines`, one line); arm.py (two existing lines call the module); levers.json (`line_growth`, default persons); lever_smoke.json (row); tests/model/model_v3/test_line_growth.py (new), conftest.py (layer 3.55); model-specs/line-growth.md (new), architecture.md (budget rows 70/80, totals 8,390/6,266), lever-register.md (row); project/restructure/move-tripwire-baseline.json (levers_sha256 re-pinned); results/line-growth/ (run.py, tables.py, tables.md, line_growth.json, report.md); .github/workflows/line-growth.yml; this brief and the 288c brief (text).
- What is different now: lever `line_growth` = `persons` (default, unchanged) or `cohort` (a line above the wealth-weighted aggregate grows at it). With `cohort` the median payer share at year 100 is 80% (a) and 90% (b) instead of 100%; the nine never finish in 47.9% (a) and 6.2% (b) of paths; political failure in b 24.8% against 18.4%; the six unchanged.
- New or changed interfaces: `--lever line_growth=cohort`; run record's scenario block carries `line_growth` when on.
- Acceptance criteria: persons byte for byte and tripwire: by construction, checks not yet read; aggregate growth equals the situation's rate: PARTLY met (cap moves the aggregate by at most 0.32 pp in a year and 0.07 pp over 100 years, inside the stated tolerance, but the arm's aggregate is 3.24% and 4.92% a year, not index plus 1.1 or 2.1 points; not decomposed); D1 to D5 at no more than the aggregate: met within the tolerance (highest excess 0.20 and 0.32 pp); report content: met.
- Deviations from the brief: aggregate read as the arm's own; see above. Files outside Touches: runner.py, conftest.py, architecture.md budgets, tripwire baseline, workflow.
- Risks / follow-ups: the guru decides whether the aggregate should be an external rate; one seed, 1,000 paths.
- Instruction friction: none new.
- Verification: study run 48284252316 read (commit 41fa5bfe, artifact line_growth.json sha256 fdc1f35bdc38f1d90fd1ef8c9c266ee01f9b74069d2614263330c9b2416c4b95); later commits no effect on the run; model tests, tests/project, tripwire, lever smoke started with the PR, not read.
- Overview sections likely needing an update: lever register (done), 288c line.
- Commit / branch: code/338c-line-growth, PR below. NEEDS THE AUTHOR (diff outside Touches).
```
