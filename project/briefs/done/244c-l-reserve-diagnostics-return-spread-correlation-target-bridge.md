# 244: Why L drains, further diagnostics: return against GDP, correlated fund returns, the L target bridge, timing, costs

- **Status:** done; retired 2026-12-03 (L drain diagnostics: real depletion by committed replacement; brief premise on fund return corrected (base fund already earns the taxpayer market path))
- **Agent:** 3
- **Needs:** none
- **Length:** 2
- **Author/date:** K. Ogata with the guru, 2026-12-02 (from OpenAI's hypotheses, OA-20261202-04)
- **Depends on:** 217c, 233c, 235c (retired); runs beside 237c, 238c (different questions)
- **Read:** `research/notes/OA-20261202-04-l-reserve-behaviour-hypotheses.md` (the six hypotheses and their checks); `results/rate-trace/report.md` (235c: payer wealth over GDP, the rate, the cohort split already done, receipts when L is zero); `model/model_v3/core/waterfall.py`; `model-specs/swf-redesign.md` sections 1, 4, 6; `results/screening/sweep_series3.py`

## Goal
235c explained the receipts side (the rate on gains falls as the top lines slide down the schedule; no fault). OpenAI proposes four more mechanisms for the L drain that no brief yet tests. The guru agrees on three and sets the fourth aside: (1) L against GDP, (2) the covariance of the fund's return with taxpayer returns, (3) the L target bridge, (4) waterfall timing and (5) running costs. The cohort bridge (OpenAI's third) is largely 235c section 2 (entrants and incumbents) and is not repeated. Analysis only: no change to `model/`.

## Design
Base point (household, x 5%, E0, n 3, p 0.75, o 20 bp, 200 paths, seed 20261118) and x 1%; same paths throughout so only the assumption under test changes; implemented in a driver (as 229c, 235c).
1. **L in pounds and as share of GDP.** Plot both for the median and mean path; decompose the annual change of L into fund return, receipts, refunds, costs, S restoration, committed replacement, refill, release. Repeat with the fund return less GDP growth held at -1, 0, +1 percentage points (fund return as a driver override). Say whether the zero crossing is a relative-denominator effect or a real-terms depletion.
2. **Correlated fund return.** The household screen gives taxpayers market paths but the fund the safe-fund default. Compare (a) safe (now), (b) market fund return independent of taxpayers, (c) fund return sharing the taxpayer market shock (same path draw), (d) the same with a one-year lag. Report joint lower tail: M1a, refunds, fund return, L backstop draws, L over GDP, unpaid refunds, political shortfall (240c measure if merged, else cumulative unmet over GDP). Say whether the 217c quantiles are adequate or the fund and the base share a downside.
3. **L target bridge.** Show L, L*, L/L* and the parts 3A and n(D + Delta) separately; attribute each change in L/L* to the asset stock or the target; n = 0, 1, 3. Say how much of the pause time is target growth, not asset loss.
4. **Timing sensitivity.** Keep annual totals; compare the current within-year order (refunds, receipts, costs, S, replacement, L refill) with receipts before refunds, and a one-year lag on receipts. First check that the receipt series is not already net of a lag. Report annual L draws and cumulative shortfall. Not a change of rule.
5. **Costs.** o of 0, 5, 20, 55 bp: cumulative cost over opening assets, over cumulative receipts, and total L drawdown; costs switched off against base.
For each, a plain verdict: material, small, or cannot tell (and why).

## Touches
`results/l-diagnostics/` (driver, report, small csv). Nothing under `model/`.

## Acceptance criteria
- The base point reproduces the saved `household_series*.npz` (a count of differences, expected 0).
- Each of the five has its table and a verdict; the L bridge components sum to the L change to 1e-9.
- The report states what each check cannot show (one seed, 200 paths, safe-fund approximation).

## Checks to run
`tests/project`; the equality check.

## Out of scope
A commitment brake (238c), wealth growth cases (237c), model or register changes, a final run.

## Open questions
None.

## Implementation notes
<!-- progress:start -->
- **Done:** all blocks: driver, equality check, five items, tables, two figures, report.
- **Next:** the guru reviews (criteria with numbers, status, decisions entry); the OpenAI note's premise for hypothesis 2 needs correcting (below).
- **Decisions:** x 5 base and x 1 beside it; the base fund return IS the taxpayer market path (`rr == gr`), so case (a) "safe" is a new, worse case and the base is case (c); spread override is deterministic; timing `net` and `lag` are driver devices with A kept from the unchanged series; pause attribution at the onset year.
- **Gotchas:** the register's return mean is in percent (4.74): a driver that builds a return fill must divide by 100 (a first version did not: caught by the 30-year geometric return, outcomes unchanged).
- **Resume:** none; finished.
- **Not run:** `rough` and the model suites (nothing under `model/` or `tests/` changed).
- **State:** finished

```
Change report
- Task: brief 244c, five L-drain diagnostics (L against GDP, fund return against taxpayers', L target bridge, timing, costs)
- Files changed: results/l-diagnostics/ (diag.py, tables.py, report.md, results.json, eight csv, two png); this brief's progress block
- What is different now: a diagnostic study on the 217c household base (x 5, and x 1 beside it, E0, n 3, p 0.75, o 20, 200 paths). No model change.
- New or changed interfaces: none (NPY_DISABLE_CPU_FEATURES=X86_V4 python -I results/l-diagnostics/diag.py --items 0,1,2,3,4,5; then tables.py)
- Acceptance criteria:
  1. Base reproduces household_series*.npz: MET. 0 differences in 96 fields (x 5 and x 1, 48 each).
  2. Each of the five has its table and verdict, L bridge sums to the L change to 1e-9: MET. Bridge error 5.5e-10 at worst (share of GDP: 6e-12). Verdicts: (1) real depletion, replacement draws 130.8 of the 146.1 points of GDP of L lost peak to zero, growth of GDP 28.7, and a denominator cannot make a zero; (2) the base fund already shares the taxpayer shock fully, safe 98.5% failure, independent 82.5%, lagged 71% against 75% at x 5; (3) pauses start by asset loss (77% of onsets) not target growth (0.6% at n 3); n does not change the failure (75%); (4) within-year order and a one-year lag move failure by 0 and 1 point; (5) costs off: 70% against 75% at 20 bp, 78% at 55 bp.
  3. Report states what each check cannot show: MET (report section 7).
- Deviations from the brief: the brief's premise for item 2 is wrong (the base fund is not the safe default; it earns the taxpayer market path, I-D14f = 0), so cases (a) safe, (b) independent, (d) lagged are run and the base is (c); x 1 added beside x 5; the pause attribution is at the onset year because the whole-spell version does not discriminate.
- Risks / follow-ups: the OpenAI note OA-20261202-04 states the safe-fund premise and should be corrected; the lag-1 and independent-fund differences (4 and 7.5 points) were not traced; spread cases are deterministic (no return risk); bridge is E0 only.
- Instruction friction: the brief says the household screen gives the fund the safe-fund default; the code and the register (I-D14f central 0) say otherwise.
- Verification: tests/project 93 passed; check_agent_docs and build_lane_plan --check exit 0; equality 0 of 96; bridge 5.5e-10. Not run: rough and the model suites (nothing under model/ or tests/ changed).
- Overview sections likely needing an update: none
- Commit / branch: brief/244-l-diagnostics (see git log)
```
<!-- progress:end -->
