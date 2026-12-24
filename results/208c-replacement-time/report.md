# 208c: planned-cut replacement rule, extra cuts and replacement time

Brief 208c (rewritten 2026-11-30), branch `brief/208-percentage-cut-replacement`, rebuilt on main after 213c and 215c. Legacy arm only: the waterfall refuses the household arm until 214c. The first build of this branch (cash bound `max(0, X - D)`, resume level, maximum pause) was withdrawn by the author; its early check does not carry over and is not used here.

## 1. What was built
- `core/replacement.py` (layer 1, numpy only, 152 of 250 lines): `Replacement`, the hook of 213c. `demand(t)` gives D_t (revenue of taxes already cut) and Delta_t (cost of the next planned step); `after(t, residual, S, L, surplus, St, Lt)` makes the step and returns the planned and extra draws.
- Rule: no cut until S and L are both at 100% of target, once (`started`, never restarted); a year with L (as passed, after step 6 and before the planned draw) below `p L*` is paused and has no planned or extra cut; the planned step is `phi_k += min(1 - phi_k, m_k x)` and its first-year cost is drawn from cash, then L, not bounded by the year's cash; the revenue of a cut tax is replaced from the next year as D_t and what L cannot meet is a **political failure**, never fund debt.
- Extra cut from surplus, pro rata and water-filled (the same share of the original to every eligible tax, a tax at 1 dropping out, phase two opening inside the loop when the six complete): E0 none, E1 all surplus after the planned draw, E2 the five-year mean of the surplus, E3 all of it, or none, by whether L after the planned draw still meets its *new* target `max(L*, n (D + Delta + X))` (`n` is the waterfall's, passed into the replacement spec; `L*` already holds the 3 A floor). E0, E2 and E3 need `cap` false in 213c's settings; `revenue()` sets it from the case unless the caller gives it.
- Council: vector `m_k` (default 1; NI and VAT carry the 0.1 placeholder in the example only) and the phase rule (sequential: the six, then income tax, NI and VAT at theta 1.0; or simultaneous). The nine bases come from `receipts.csv` (`income_tax` 10.6, `nics` 6.53, `vat` 6.22 % of GDP; the six keep the M1e levels). The smallest-first order is the existing M1e trigger, the comparator, not rebuilt.
- 213c's interface change (this brief's): `NoHook.after` and the call in `waterfall.py` now pass the year's `St` and `Lt`; stub in `test_waterfall.py` updated and a test added that a hook sees S* = 12 and L* = 21 on hand numbers. Nothing else in `waterfall.py` changed.
- `revenue(..., waterfall=..., repl=dict(bases=..., x=..., p=..., theta=..., extra=..., phase=..., m=...))`: refused without `waterfall`; takes M1d, M1e and P5 from the shares, P3 from the political failure (unmet, % of GDP summed), and keeps `r['repl']` (shares, started and paused state, planned and extra cuts, T_G(q) for the six, all nine and each tax at q = 0.5, 0.9, 1.0, paused years, longest pause, start year, political size, years and first year, fill year). The output ids are 215c's; this brief returns working names, as the brief says.
- Register rows I-D8o to I-D8t (x, `m` of the phase-two taxes, `p`, theta, extra-cut case, phase rule): 313 to 319 rows; tripwire hash re-pinned. The old rows for `r` and the maximum pause were never on main.

## 2. Early check (legacy arm, `median_mid`, 200 paths, seed 20261118, the 207c schedule, `n` 3, `p` 0.75; `early_check.py`, `early_check_legacy.json`): passed
Steps are made: both reserves fill in year 6 (median; year 7 at x = 10% E1), the first cut is in the fill year, and the six reach 50% replaced in every path. The stop rule did not fire. Year `Phi_six` reaches 0.5, P10 / median / P90 (never: 0% of paths in every case):

| case | `Phi_six` = 0.5 | six reach 100%: share of paths that never do | paths with a pause after the start; paused years median; first paused year | political failure: paths; years a path (mean); first year | paths with an unpaid refund (fund failure) |
|---|---|---|---|---|---|
| x 10% E1 | 6 / 7 / 9 | 12.5% | 100%; 91; 9 | 100%; 79; 13 | 4 |
| x 5% E1 | 6 / 7 / 9 | 11.5% | 100%; 91; 9 | 100%; 80; 13 | 4 |
| x 1% E1 | 6 / 7 / 9 | 11% | 100%; 91; 9 | 100%; 80; 13 | 4 |
| x 10% E0 | 10 / 10 / 12 | 14% | 99%; 81; 19 | 99%; 70; 24 | 1 |
| x 5% E0 | 15 / 15 / 17 | 14% | 95%; 66; 35 | 95%; 56; 39 | 2 |
| x 3% E0 | 22 / 22 / 23 | 11% | 78%; 40; 54 | 77%; 32; 58 | 0 |
| x 2% E0 | 30 / 30 / 31 | 10% | 52%; 2.5; 71 | 50%; 14; 74 | 0 |
| x 1% E0 | 55 / 55 / 56 | 100% | 6%; 0; 76 | 3%; 0.3; 94 | 0 |
| x 5% E2 | 7 / 9 / 10 | 18% | 100%; 89; 12 | 100%; 76; 17 | 2 |
| x 5% E3 | 6 / 8 / 12 | 24% | 100%; 86; 13 | 100%; 73; 21 | 0 |

The six reach 100% in 76% of paths under E3, 82% to 90% under E1, E2 and E0 (none at x = 1% E0, which has not finished in 100 years), and all nine in 0 to 27% (73% to 100% never, by case and x). The author's example (six at x, then income tax at m = 0.1, NI and VAT at the 0.1 placeholder) equals the plain E1 case until the six complete: a shape check, its figures are guesses and not targets.

## 3. What the early check shows (measured, not retuned)
- **E1 spends everything at once.** With all surplus cutting taxes, `x` makes no difference to the six reaching 50% (year 7 at 1% and at 10%); the planned step is small beside the extra cut. The replacement time then depends on the surplus, not on `x`. `x` matters only in E0, where the time to 50% is 5 / x steps after the fill (x = 10%: year 10; 5%: year 15; 1%: year 55).
- **Pauses start early and last.** In 213c's check L was below target in 195 of 200 legacy paths, and `L*` here is `max(3 A, n (D + Delta))`, so each new cut raises the target: L falls below 0.75 L* in the first paused year 9 (E1; the fill ends in year 6) and stays there, 91 of 100 years (E1). This is the case the brief said to expect; `p` is not retuned.
- **Political failure is the usual outcome with E1**: in all paths, from year 13, for about 80 years. With E0 and x of 2% or less it is rarer (50% of paths at 2%, 3% at 1%), and it starts late (year 74 and 94).
- **Fund failure is rare**: refunds go unpaid in 4 of 200 paths (E1) because L is spent on replacement; none at x of 3% or less (E0).
- **E1 is a limit case, not a central case** (author, 2026-12-01: no extra-cut case is central until 217c; `E1` is only the code default). Under E1 at x = 5%, 7 of 200 paths replace all nine taxes by year 10, 3 of them among the first 20 (paths 6, 14 and 15, in years 6, 10 and 7); the other 193 never do within the first ten years. Under E3 (corrected, 0 of 200 by year 10) and E2 (4 of 200) it is rarer.
- **E3 now differs from E1**, as section 6 intends: with `n` = 3 the new target `max(L*, 3 (D + Delta + X))` is rarely met, so the extra cut is mostly withheld. The six reach 50% in year 8 (P10 6, P90 12) against 7 under E1, the first political failure is in year 21 against 13, and no path has an unpaid refund. The first build tested this year's target, which made E3 behave like E1.
- No cap violation in any case; phi is in [0, 1] and non-decreasing in every path.

## 4. Acceptance criteria
| criterion | result |
|---|---|
| Switch off: byte-identical to main | Met: outputs hash `18a9b448a123` on main and on the branch (legacy arm, 40 paths, with no switch, `design={}` and `waterfall={}`). The household arm is not run (the waterfall refuses it until 214c); not run at `quick` size. |
| Constant economy (CK1) | Met (`test_constant_economy_fill_then_exact_steps_no_fund_failure_and_p3_zero`): fill, then a step of exactly `m_k x` = 0.1 of the original a year for the six; phi in [0, 1], non-decreasing; no refund or cost unpaid, no political failure, no cap violation. |
| A test per case E0 to E3 | Met (`test_extra_cut_cases_e0_to_e3`, `test_extra_cut_is_pro_rata_water_filled...`). |
| A shock to L pauses cuts and recovery resumes them without restarting the fill | Met (`test_shock_to_l_pauses_cuts...`, `test_no_cut_before_both_reserves...`). |
| An L-exhausting year records a political failure and no unpaid refund | Met (`test_a_year_that_exhausts_l_records_a_political_failure...`). |
| No cut before both reserves are at 100% | Met (same file). |
| T_G(q) for the six, all nine and each tax; the share that never reach q is a stated marker | Met: `r['repl']['T']`, 0 = never; early check reports the share. |
| Register rows pass the checklist | Met: checklist run, 319 rows, fixture, cards, pins, tripwire PASS on a full-history clone. |
| Time against the budgets | `replacement.py` 152 of 250, `revenue.py` 475 of 520. The walk (T = 100, P = 1,000, best of 3): waterfall 15.8 ms, with the hook 85.2 ms (5.4 times; the hook runs the nine-tax loops each year). No run is timed: the runner does not pass `repl` (216c). Ledger row added. |

## 5. Readings the brief left to me (labelled)
1. The pause test reads L as passed to `after` (after step 6, before the planned draw), as the brief says; it is that year's test, with no resume level.
2. `Delta_t` (cost of the next planned step "if it would be made") is read before the fill and the pause are known, so L* rises with it from year 1, including during the fill and in a paused year.
3. `extra` is an upper bound the hook returns after the planned draw (`surplus - planned`); the extra cut then spends exactly that amount. If a planned draw exceeds the cash and L cannot meet it, X in 213c is larger and `used` is capped by the hook's amount, never above it.
4. E3's new target is `max(L*, n (D + Delta + X))`, all or nothing (guru review, 2026-12-01); the first build read it as this year's target, which does not include the new cut, and is corrected.
5. The planned and the extra cut share one set of shares phi_k and one eligibility rule; the guru's placement of a shared pro rata base is Proposed.
6. P3 under `repl` is the political failure (unmet, % of GDP, summed over the years), not `max(0, M1d - relief)`; M1 keeps its identity `M1a + M1b + M1c - M1d`.

## 6. For the guru and the author
1. Central `x`: I-D8o carries 0.05 as a mid-point label; no extra-cut case is central until 217c (I-D8s says so). Under E1 `x` has no effect on the six reaching 50%; the author's whole-percent grid matters only for E0.
2. The result that the six reach 100% in only about 90% of paths and the early, long pauses is the design's behaviour with `n` = 3 and `p` = 0.75; no tuning was done. 217c's screening sweep is where `p`, `n` and the cases belong.
3. NI and VAT `m`: the 0.1 placeholder stays labelled in I-D8p.
4. Wiring: the runner passes neither `waterfall` nor `repl` (216c); the household arm waits for 214c and its early check is not run.
