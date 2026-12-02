# 244: Why L drains, further diagnostics: return against GDP, correlated fund returns, the L target bridge, timing, costs

- **Status:** ready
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
- **Done:** block 0; block 1: `results/l-diagnostics/diag.py` (wrapper on `waterfall_fund` + `Rec` hook, driver only), equality check (0 of 96 fields differ at x 5 and x 1 against household_series*.npz), item 1 (bridge sums to the change of L within 5.5e-10; spreads -1/0/+1; peak-to-zero bridge), item 3 (onset attribution, n 0/1/3). Results in `results/l-diagnostics/results.json`.
- **Done (block 2):** items 2, 4, 5 in diag.py, all in results.json (full rerun 105 s, equality still 0 of 96).
- **Next:** block 3: tables.py (csv), charts, report.md, change report, PR.
- **Decisions:** the fund return in the base IS the taxpayer market path (`rr == gr`, safe share I-D14f = 0), so the brief's "(a) safe (now)" is wrong: the base is case (c); (a) safe, (b) independent, (d) lagged are the new cases. Spread override = deterministic fund return GDP growth + s (taxpayer paths unchanged). Timing `net` = refunds paid from the year's receipts first (A kept from the unchanged receipts and refunds); `lag` = receipts one year late.
- **Gotchas:** the receipts are the same-year assessments (no lag built in, `run_lines`). `bridge()` is E0 only.
- **Resume:** `NPY_DISABLE_CPU_FEATURES=X86_V4 python -I results/l-diagnostics/diag.py --items 0,1,3` (45 s); add items 2, 4, 5 to ITEMS.
- **Not run:** nothing under model/ changed: no rough, no model suites.
- **State:** in progress
<!-- progress:end -->
