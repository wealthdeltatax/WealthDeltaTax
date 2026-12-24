# 213c: fund waterfall, the L backstop and the failure events (report)

Brief 213c, `model-specs/swf-redesign.md` sections 3, 4 and the year of 6; test cases of `OA-20261130-04`. Branch `brief/213-fund-waterfall`. Switch: `revenue(..., waterfall=dict)`, off by default; the 207c `design=` and `fund()` are unchanged.

## 1. What was built
- `core/waterfall.py` (layer 1.5, numpy and `fund_design`): the year as steps 1 to 6 of the specification, on **gross receipts and gross refunds as separate (T, P) arrays**: refunds due (carried first) from S then L, the rest unpaid (fund failure, carried; paid from the next cash first); receipts; operating costs `o` (cash, then L); S restored (from the residual, then L); replacement of `D_t` (cash, then L; a shortfall is a political failure); L refilled to `L* = max(l A, n (D + Delta))`; the surplus above the cap `S* + L*` released (flag `cap`, default true; false keeps it in L above target and reports `L_above`).
- Records per path and year: refunds due, paid from S, paid from L, unpaid, carried and repaid from cash; S, L, targets, cap; L draw **for refunds, for S, for replacement and for the planned cut, apart**; costs paid and unpaid; replacement due, paid, unmet; surplus, release, extra cut used; the yearly flag and first year of each event of the table (`s_empty`, `l_backstop`, `l_tops_s`, `s_below`, `l_below`, `refund_unpaid`, `cost_unpaid`, `political`); the fill years of S, of L and of both. S-only accounting is named in the module text.
- 208c's interface as a no-op: `hook.demand(t)` gives (D, Delta), `hook.after(t, residual, S, L, surplus)` gives the planned and extra draws. With no hook D = Delta = 0 and L* = 3 A.
- Fix of the 207c flaw: `s_b` with no usable refund series now raises ValueError in `capped_fund` and the waterfall (it set the target to zero silently, so the household "0 breaches" of 207c meant nothing). The A3 guard stays.
- Household arm: refused with a clear error naming 214c. Register rows I-D8k to I-D8n (switch, `n`, `o`, `cap`); register 309 to 313 rows; tripwire hash re-pinned.

## 2. Accounting choices that the specification left open (labelled)
1. The year's return revalues the opening S and L; it is **not cash**. A first version put fund income into the cash residual; a loss on a large stock then made cash negative (found in the cap-off case, where the stock reaches 2,800% of GDP) and broke the waterfall. A refund is paid from the balance as revalued: an intra-year timing simplification, labelled.
2. Operating costs are paid from cash, then L; S is for refunds only. `o` is zero until 218r.
3. A carried refund is paid from the year's receipts before anything else; the failure is counted when a refund is unpaid after S and L (step 1), even if cash pays it later in the year.
4. S above its target (A fell) goes to the residual; L above its target (cap true) is released. A = 0 (option A1 in a loss year) gives a cap of 0 and releases the stock: the procyclicality of section 5, seen in section 4.
5. `R` for `revenue()` is release plus replacement paid; operating costs are not relief (zero here).
6. Step 5 before step 6 as written: on a constant path 5-then-6 and 6-then-5 leave S, L and the release identical (test). They differ only in how a scarce year's L draw splits between replacement and refill; no change recommended.

## 3. Early check (legacy arm, `median_mid`, 200 paths, seed 20261118, the 207c schedule, plain 3 A, no hook, `o` = 0; `early_check.py`, `early_check_legacy.json`)
Against 207c (fill year 6, short fill 3, cap 41, 31, 23, 16.5% of GDP at years 10, 25, 50, 100):

| design | S fills | L fills | both fill, median (P10 to P90) | cap, % of GDP at y10, 25, 50, 100 | event paths after the fill (of 200) |
|---|---|---|---|---|---|
| waterfall plain 3A, cap | 3 | 6 | 6 (6 to 7) | [40.8, 31.4, 22.6, 16.5] | s_empty 1, l_backstop 1, l_tops_s 182, s_below 3, l_below 195 |
| waterfall cap off | 3 | 6 | 6 (6 to 7) | [40.8, 31.4, 22.6, 16.5] | s_empty 1, l_backstop 1, l_tops_s 182, l_below 9 |
| waterfall s_b=1.5 | 1 | 4 | 4 (3 to 5) | [29.3, 21.5, 14.4, 8.7] | s_empty 200, l_backstop 200, l_tops_s 193, s_below 28, l_below 197 |
| waterfall A1 | 4 | 6 | 6 (3 to 9) | [104.7, 77.2, 49.4, 17.0] | s_empty 182, l_backstop 126, l_tops_s 200, s_below 196, l_below 200, refund_unpaid 177 |
| waterfall s=6 | 6 | 10 | 10 (8 to 10) | [61.2, 47.0, 33.9, 24.7] | l_tops_s 192, s_below 4, l_below 199 |

**Central (plain 3 A, cap on).** S fills in year 3, L in year 6, both in year 6 (P10 to P90 6 to 7), the same as 207c; the cap is the same (40.8, 31.4, 22.6, 16.5%). Paying refunds gross and first moves neither the fill years nor the cap, because the legacy refunds are small against the receipts. No refund is ever unpaid (0 of 200), no cost, no political failure. **One path of 200 has S empty and L paying refunds (year 91): the L backstop that 207c recorded as a breach is now a dated flag, not a failure.** After the fill: L tops S up in 182 paths (about 3.5 years each), L is below its target in 195 (about 5.7 years each: its target moves with A), S is below its target in 3. Neither stop condition holds (fill later than 12: no, 6; S empty in more than 10% of paths: no, 1 in 200).

**Variants.** `s_b` = 1.5: S* is small in the early years, S is empty and L pays refunds in every path (year 4, after the fill 5.5 years a path on average), and no refund is unpaid: under the new rule the 207c "164 of 200 breaches" are L backstop flags. A1: refunds go unpaid in 177 paths after the fill (fund failure): A1 empties the cap in a loss year, as section 5 says; A2 is the design to keep. `s` = 6: no S-empty and no failure, both fill in year 10. Cap off: the surplus stays in L; the stock is 82.6, 232, 653 and 2,809% of GDP at years 10, 25, 50, 100 (not a feasible fund; shown to report the L above target as the specification asks).

## 4. Acceptance criteria
| criterion | result |
|---|---|
| Switch off and the 207c design: byte-identical to main | Met, with one stated difference. `--size rough` (household, 20 paths, `--run-date 2026-01-01`), main against the branch: identical except `inputs_sha256`, which changes because the register has four new rows. Not run at `quick` size. The 207c design is reached only through `design=`, which no run passes. |
| The six cases of OA-20261130-04 as tests | Met: `test_waterfall.py` cases 1 to 6 (ordinary year; S below target; S empty; persistent weak receipts; severe shock, carried and paid first; L draw for replacement apart from L draw for refunds, and a political failure that is not a fund failure). |
| Cap invariant with `cap` true; with it false the surplus is in L and reported; release never negative | Met: tests on random paths for both flags (budget identity: nothing leaves but refunds, costs, replacement and release); 0 cap violations and minimum release 0.0 in 200 paths. |
| Register rows pass the checklist and the tripwire passes | Met: checklist run; `move_tripwire.py` PASS on a full-history clone. |
| Run time against the ledger; the walk with the hook | The walk alone, T = 100, P = 1000, best of 3: `fund()` 36.9 ms, `capped_fund` 11.8 ms, waterfall 30.5 ms, waterfall with a stub hook (D, Delta, planned draw all non-zero) 21.5 ms (ad hoc timer; the hook run fills less cash through the early exits, so it is not a cost of the hook). The off path is unchanged. Ledger row added. |

## 5. For the guru and the author
1. Wiring: no run reaches `waterfall=` yet (runner is 216c); the household arm needs 214c.
2. The fund starts empty and refunds are paid before tax arrives, so a refund in year 1 would be unpaid; the legacy refunds start later (0 of 200 paths have an unpaid refund in this check), the household arm may differ.
3. A1 is not a usable option under the waterfall (177 of 200 paths fail); A3 needs a refund series and is untested on simulated paths here.
