# 214: Household arm: report refunds as their own series

- **Status:** underway; Agent 5 (2026-12-01), runs in parallel with 219c; branch `brief/214-household-refunds`
- **Agent:** 5
- **Needs:** none
- **Length:** 1
- **Author/date:** K. Ogata with the guru, 2026-11-30
- **Depends on:** 207c (the finding), 213c (the consumer)
- **Read:** `model-specs/swf-redesign.md` section 3 (refunds gross and first); `results/fund-cap/report.md` sections 2 and 3; `model/model_v3/core/revenue.py` lines 170 to 180, 280 to 290 and 405 to 425 (`run['refund']`, `wdt`); `model/model_v3/core/household.py`, `model/model_v3/runner/arm.py` (329 of 330 lines: read only)

## Goal
The household arm books refunds inside its tax line, so `run['refund']` is zero there and the waterfall (213c), A3 and `s_b` cannot read gross refunds on the arm the headline uses. Make it report refunds as their own series with the tax line gross, changing nothing else.

## Design
First confirm the finding with a short diagnostic (does the household `tax` hold negative lines, and how large are they as a share of gross tax?) and report it; if refunds are absent by construction (nothing is ever refunded on that arm) say so and stop: the waterfall then has nothing to read and 213c needs a rule for it.
- Find the one place the arm nets. Split the line: `refund` the negative part per path and year (the legacy arm's sign convention, negative), `tax` the positive part, so `tax + refund` is unchanged to rounding.
- No change to any output at default: M1a and everything downstream equal to main.

## Touches
Where the netting is found (expected `model/model_v3/core/household.py`, `core/kernel.py` or `runner/arm.py`; arm.py has one line of room and switches.py five: if the change needs more, stop and report; the guru amends the budget), `tests/model/model_v3/` (a test that `tax + refund` equals the old line and `refund <= 0`), `results/household-refunds/` (diagnostic and report), `results/speedup/ledger.md`, `project/lane-plan.html` and the agent table in `project/STATUS.md` (generated; only if this header changes).

## Acceptance criteria
- All outputs byte-identical to main (rough size, household, 20 paths, `--run-date 2026-01-01`, `cmp`) except any file the brief names.
- `run['refund']` non-zero where refunds exist; its sum with `tax` equals the old tax line (test).
- The diagnostic reports refunds as a share of gross tax by year for one `median_mid` run.

## Checks to run
`tests/model/model_v3` subset (`test_household*`, `test_revenue`, `test_ledger`, `test_m2_total`, legacy digest), `tests/model/data`, `tests/project`; the `cmp`.

## Out of scope
Any change to how refunds are computed, to M1a, or to the fund.

## Open questions
Whether the arm has refunds at all (the diagnostic decides).

## Implementation notes
<!-- progress:start -->
- **Done:** diagnostic, report, one test; no model code changed
- **Next:** author and guru rule on the household ledger and setting (report section 4); then merge by pull request
- **Decisions:** nothing to split: `run['refund']` already holds the negative part on this arm
- **Gotchas:** refunds exist only with `paths` on; the waterfall refuses the arm for its ledger
- **Resume:** branch `brief/214-household-refunds`; `export NPY_DISABLE_CPU_FEATURES=X86_V4`; `python -I results/household-refunds/diagnostic.py 200` (2 min)
- **Not run:** see the change report
- **State:** NEEDS THE AUTHOR
<!-- progress:end -->
