# The cost of stopping (309c)

Definitions for `results/309c-cost-of-stopping/`. Analysis only: nothing under `model/` changes. If the WDT halts at the end of year N, what does it still owe, and what has to be put back? Every quantity is per path, in per cent of that year's GDP unless said, read at year N (1, 2, 3, 5, 10, 20, 30, 50, 100), under the 268c council at the scenario `none`, the tranche levy at net 1% of GDP and the paces of 299c (`cell()` of `results/299c-phased-design/run.py`), situations a and b, 200 paths, for `fixed` and the descending paths of 299c (log-linear: GBP 10m over 100 years, 1m over 20, 2m over 100).

## No refund stock exists in the code; what is read instead

The waterfall (`core/waterfall.py`) holds one refund stock: the carried unpaid refund `U` (what S and L could not pay, paid from the next receipts first). Its per-year record is `fund['unpaid']` (U1: unpaid after S and L, before receipts pay the carry). The kernel (`core/kernel.py`) keeps no stock of future refunds: each line's tax is `L = rate x delta` on the change in declared wealth since the last assessment, with the basis rebased every year, so a refund falls due only in the year a line's wealth falls, at `tau x loss` (C1 item 9) and capped by what the line has paid (`book.E_cash`, the pooled cash envelope, reset at death; `book.paid`, `book.refunded`). There is no lien-like claim to read at year N, so (a) is derived from that rule, as the brief's item 3 allows, and not from a new accessor.

## (a) The refund liability outstanding

`liab_phi(N) = unpaid(N) + claim_phi(N)`, in % of GDP, for a stated fall `phi` of every payer line's wealth at the start of year N + 1:

- `unpaid(N)`: `100 x fund['unpaid'][N-1] / gdp[N-1]` (the carried refund the fund could not pay in year N).
- `claim_phi(N)`: `sum over lines n of wt_n x payer_n(N) x min(tau(W_n (1 - phi) / (idx_N x phase_N)) x phi x W_n, paid_n(N))`, times `adults_k`, over GDP. `W_n` is the line's start-of-year wealth `fl['w0'][N-1]`; `tau` is `raw.rate` (the schedule's rate, read at wealth over the threshold factor `idx x phase`, as `kernel.step_year` passes `thr`); `payer_n(N)` is `w0 >= w_min x idx x phase` (the walk's payer test, `threshold.py`); `paid_n(N)` is the line's cumulative net WDT to year N (`fl['net']` summed over years 1 to N, floored at 0). `fl['net']` is tax less refunds, death flows included, so the cap is an upper bound of the pooled cash envelope `E_cash` (which resets at death): the claim is "at most". The uncapped value (the rule before the cap) is kept beside it as `claim_phi_unc`.
- `phi`: 20% (A4's fall, each of years 30 and 60) and 30% (A2's fall, year 40). A1 (growth zero) and A3 (growth 0.5%) are not falls in wealth: the rule refunds nothing for them (delta is not negative), so their claim is zero by the code; what they cost is receipts and the fund's return, not claims. Stated here and in the report; no number for them.

Approximations, all labelled in the report: the line's `w0` is total wealth, the kernel assesses declared wealth; the fall is applied to every line at once at the start of N + 1 (one shock, no recovery); the cap ignores the death reset.

## (b) Coverage

`cover_phi(N) = stock(N) / liab_phi(N)`, `stock = fund['stock'][N-1]` (S + L, closing) in % of GDP (`S_gdp`). A path with zero liability has no ratio: the report gives the share of paths with `liab = 0` and the ratio over the others, and the share of paths with `stock >= liab` (covered).

## (c) The hole: the tax to restore

`D(N) = 100 x fund['D'][N-1] / gdp[N-1]`: `D_t` is the revenue of the taxes already cut that the fund replaces in year N (`hook.demand`, waterfall step 5; `sum phi_k x base_k`). It is what must come back if the cut taxes are reinstated. Not included: the cost of re-collecting, or taxes that were cut and whose bases moved.

## (d) Households that have paid WDT

`ever(N)`: the weighted share of households in lines that were payer lines in some year up to N (`w0 >= w_min x idx x phase` in any year 1 to N), `sum_n hw_n x ever_n`, `hw` the line weights `households_k / sum`; the number is that share of the households of the base (`base.households_k.sum()`). A line is a representative household of a band, so this is a count of lines, labelled so in the report. `payers_now(N)` (`B1a`, % of adults) is kept beside it. Check: the share of adults the lines give (`sum wt x payer`) against `B1a`, the largest difference over years and paths, reported in the run's meta.

## (e) The share of the lost revenue that WDT receipts still carry

`carry(N) = gross_wdt(N) / D(N)`, with `gross_wdt` the year's gross WDT receipts, taxes and death flows less nothing (`100 x (wdt_bn - refund) / gdp`, as `record()` of 299c), over `D(N)`. It is the share of the replacement bill that WDT receipts were paying in year N: what stops with the WDT; the rest is carried by the levy and the fund. A path with `D(N) = 0` (nothing yet cut) has no value; it is left blank and counted.

## Reading

For each cell (situation, path) and N: mean, median, P90 and maximum over paths of `liab_20`, `liab_30`, `cover_30`, `D`, `ever`, `carry`. The worst year across N is the N with the largest mean, and the one with the largest P90, of each of `liab_30` and `D`; the path-wise worst over the nine N is reported for the mean and P90. The comparison of the high starts with `fixed` is by differences of those numbers, with the sampling noise of 200 paths said (a bootstrap interval of the mean over paths).
