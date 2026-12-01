# 214: Household arm: report refunds as their own series

- **Status:** review; ruled by the guru 2026-12-01: the household ledger and setting rules (`results/household-refunds/report.md` section 4); branch `brief/214-household-refunds`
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
- **Next:** merge by pull request; report section 4 ruled by the guru 2026-12-01, carried in 216c
- **Decisions:** nothing to split: `run['refund']` already holds the negative part on this arm
- **Gotchas:** refunds exist only with `paths` on; the waterfall refuses the arm for its ledger
- **Resume:** branch `brief/214-household-refunds`; `export NPY_DISABLE_CPU_FEATURES=X86_V4`; `python -I results/household-refunds/diagnostic.py 200` (2 min)
- **Not run:** see the change report
- **State:** done, merging
<!-- progress:end -->

Change report
- Task: brief 214c, household arm refunds; ruled by the guru 2026-12-01. brief 214c merged, ready to retire.
- Files changed: `results/household-refunds/` (driver, JSON, CSV, report); `tests/model/model_v3/test_household_refunds.py`; `project/brief-suggestions.md`; this brief; `project/lane-plan.html` (generated). No file under `model/`.
- What is different now: nothing in the model. The brief's premise does not hold: `run['refund']` already holds the household arm's refunds, apart from `tax`. The run default has none at any grid point; with per-path market returns they are 25.3 to 37.3% of gross tax.
- New or changed interfaces: none.
- Acceptance criteria:
  1. Met. Rough size, household, 20 paths, `--run-date 2026-01-01`: `outputs.json` identical to main abc87cc1 (`cmp`).
  2. Met, by existing code: the new test (2 tests) holds `refund` and `tax` to the walk's line assessments; non-zero with `paths` on, zero with fixed gains.
  3. Met. `median_mid`, 200 paths: by year in `refunds_by_year.csv`; all years 35.4% with `paths` on, 0 under the run default.
- Deviations from the brief: no split made (none to make). The brief's stop rule applies to the run default, not to `paths`. Diagnostic covers 5 points and 4 settings. `project/brief-suggestions.md` is outside Touches.
- Risks / follow-ups:
  1. ruled; carried in 216c (report section 4).
  2. Three error messages say refunds are booked inside the tax line (suggestion entry).
  3. `death_D` is negative in 2 path-years at `min_mid` with `paths` on: refunds outside the `refund` series.
  4. `gdp_paths` `hist`, `pension_withdrawal` and `heir_floor` not run.
- Instruction friction: none.
- Verification: model subset (`test_household*`, `test_revenue`, `test_ledger`, `test_m2_total`, legacy digest, plus rules and budget) 100 passed; data 118; project 51; the `cmp`; document and lane plan checks. On the final commit 020a5684: `test_household_refunds` 2 passed, `tests/project` 51 passed, document and lane plan checks; CI on pull request #8 passed (fast job), and the checks and site deploy on main passed. The rebase brought in documents only, so the model checks above were not rerun. Not run: the big runs (CI skips them: rough, converge, smoke, accept, split, speed, noise).
- Overview sections likely needing an update: the SWF redesign status (214c finding).
- Commit / branch: 020a5684 on main, from `brief/214-household-refunds` (pull request #8).
