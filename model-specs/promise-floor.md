# The standing coverage floor: the refund promise for the whole life of the system (313c)

Brief 313c; the author's ruling of 2026-12-07 (`project/decisions.md`): the refund promise holds for the whole life of the system, not for 30 years. 310c's opening reserve holds years 1 to 30 only, because a seed is fixed and the liability grows with the base. This note fixes the liability, the rule and the study before the code. **Nothing here chooses a design**: the rule is a lever, off by default; the study reports the smallest cover that holds and what it costs.

## 1. The liability `Lambda_t` (exact, from the kernel)
Every year t, in billions of pounds (real), the refund owed if every payer line fell by the reference share `phi` of its wealth at the start of year t: `Lambda_t = sum over lines n of wt_n x min( tau(W_n (1 - phi) / thr_t) x phi x W_n , E_cash_n )`, scaled to billions as the walk's other flows are (`agg`).
- `W_n` is the line's start-of-year assessed wealth (`family_true + pension`, the walk's `W0`); `thr_t` the factor the rate reads (the threshold's index times its phase, as `step_year` passes it); `tau` the schedule's rate at the fallen wealth (zero below the threshold, so a line that has left the base owes nothing); `phi` the lever `promise_fall`, 0.30 (A2's reference fall, 309c; a judgement constant in `levers.json`).
- `E_cash_n` is **the kernel's own cash envelope** (`Book.E_cash`: cumulative tax paid in cash less refunds paid, reset at death). It is exposed by one accessor, `kernel.refund_cap(book)`, and `kernel.refund_claim` uses it. `_refund_cash` pays a refund at most `E_cash` (and at most the state's stake), so `Lambda_t` is the refund the code would pay, up to the stake cap: **an upper bound only by the stake**. 309c's claim capped by the cumulative net tax paid (`paid - refunded`, which does not reset at death and counts in-kind payments); the kernel's envelope is at most that, which a test checks (`refund_cap <= paid - refunded`).
- Unlike 309c, `Lambda_t` is read **before** the year's step (state at the start of year t), because the fall it tests happens in year t.
- Computed in `revenue.run_lines` only when `promise_cover > 0` (the walk's cost and bits are unchanged otherwise); the series (T, P) is handed to the replacement rule.

## 2. The rule `promise_floor` (lever `promise_cover` = c)
A planned replacement step in year t is made only if, **after the step is paid**, the refund reserve is at least `c x Lambda_t`:
`reserve_t = S + L' + c'`, with `L'` = L less the part of the step cash could not pay, `c'` the cash left after the step, all capped by the fund's cap `C = S* + L*` when the cap binds (what is above the cap leaves the fund and is not a reserve).
- **The refund reserve is S plus L**, not S plus a "cash part" of L: the waterfall pays refunds from S then L (step 1), so both are refund money; L also funds replacement, which is why the step is tested after its draw. The brief's "the part of L that is cash" is read as this; say so in the report.
- A step that fails the test **waits** (it is the existing pause: `PAUSED` and the pause counts include it; no cut, no loss of the share replaced). The extra draw (surplus above the cap) waits with it. The opening of the replacement (the fill of S and L, `started`) is not gated: the first step is.
- Refunds and the running cost are paid first, as today (steps 1 to 4 of the waterfall); the floor reads the reserve after them.
- `promise_cover = 0` is today's rule: the gate is not built, every number and byte is unchanged (a test). c in {0.5, 1, 1.5, 2} in the study.
- **The author's earlier ruling** (the reserve fill and the refund guarantee come before replacement, 2026-12-01 to 12-02, `decisions.md`) needs no other gate: this one puts the guarantee ahead of every step, and the reserve fill already is (`started`). No different gate is proposed.

## 3. What the rule cannot do (said before the study)
A step that waits does not shrink the liability or fill the reserve faster; it only stops the reserve falling by a payment. If the reserve is below `c x Lambda` and stays there (the take too small, a one-year shock larger than any reserve the rule lets fill), replacement stalls for good and the refund still fails in the crash. The study names every cell where no c holds and what would hold (a stated backstop line, an early refund cap), as a separate labelled cell, **never a recommendation** (out of scope: choosing one).

## 4. Study (S3)
Both situations, the 268c council, 1,000 paths by three seeds, 300 years (295c's route), A1 to A4 and `none`, the 299c descending paths and `fixed`, tranche N 1, 2, 3 and the constant levy, `fund_cost` own and government, the opening seed as 310c found it. Per cell: the smallest c with no unpaid refund in any year of the 300 on any path; unpaid refunds (count, total, peak, run, 310c's severity), the cost of the rule (the six's and the nine's median time and never-share, the delay against c = 0, the reserve as % of GDP), and political failure. The neutral check: c = 0 reproduces the 268c counts and 310c's rows.

## Not in
A backstop or an early refund cap as a rule; the coupled retirement rule (317c); the late-claim floor (316c); any change to `o`.
