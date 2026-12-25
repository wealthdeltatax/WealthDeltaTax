# 500c: Route D resets and Route B liens

## S2: levers and study

Run 51766956381 (24 jobs, 32 cells, 3 seeds of 1,000 paths, none failed or unsettled). Rows `rows.csv`, yearly `series.csv.gz`, tables `tables.md` (`tables.py`). Policy: Fast T2, council runway band 40 to 80, both centrals, `area` rule with `endpoint` beside it. Reset behaviour is an input, so each case is a labelled scenario. These are model results, not forecasts.

**Levers** (household arm; the first value is the default and leaves outputs unchanged): `route_d_timing` annual | reset; `route_d_resets` death | soft5 | hard5 | fall; `death_waiver` none | hard | any; `waiver_years` 5; `forced_reset_lien` off | on; `settlement_floor` off | on; `lien_refunds` off | on; `route_b_payment` sale | lien.

**The five S1 questions** were built as proposed: sale stays the Route B default with a labelled deferring cell; refunds against the pension lien are a lever, default off; an heir's Route D tax under `reset` is due at once; the refund cap is kept; a reset bill is the rate rule applied to total wealth with Route D moved from its old basis to its new one. **Confirm or change them.**

**Checks.** The `annual` cells equal 505c's (12 cell-seeds, no value differs). A soft reset under the hard-only waiver equals no waiver, as it should. Rough run with every lever at default: only `levers_sha256` differs from main.

### Route D as a basis only (`area`, against today's `annual`; central a, central b)
- **Receipts, years 1 to 30: higher**, 2.44 to 2.80-2.83% of GDP (central a) and 4.17 to 4.61-4.82% (central b). Probably because death and heir bills are paid at once instead of waiting on the Route D balance; the run does not separate this.
- **Later years: lower.** Years 31 to 100 by 1 to 2%; years 101 to 300 by 2 to 3% (a) and 8 to 11% (b). Receipts to year 100 are 2 to 3% lower.
- **Tier 1 more frequent:** 39% to 48-54% of paths (a), 1.7% to 5-7% (b).
- **Tier 2 and short paths stay small:** tier 2 at most 0.03%, short >0.5% GDP at most 0.4%. Retirement moves by a year or less.

### Reset behaviour and the death waiver
- How often the owner resets changes little: receipts to year 100 differ by about 1% across death-only, every 5 years and on a fall.
- **The waiver hardly matters here:** allowing a soft reset (the author) or only a hard one (the paper) gives the same totals to 0.1%. Hard and soft resets cost the same in the model; an auction's price effect is not modelled.

### Forced-reset lien, floor, refunds against liens
- **Forced-reset lien:** receipts in years 1 to 30 fall 2% (a) and 7% (b); in central b refunds drop from 23% to 8% of tax, as refunds cancel the lien first.
- **Floor:** write-offs over 100 years are small: GBP 3bn (a) on today's Route D, 10bn (a) with a deferred Route B, at most 0.2bn in central b, none under `reset` with death-only resets. Against receipts of GBP 20,000bn and more.
- **Refunds reducing the pension lien first:** nearly no effect.

### Route B deferred instead of paid by sale
- Receipts in years 1 to 30 are **22 to 23% lower**; to year 100, 5% higher. The fund at year 100 is 3 to 4% smaller and retirement 2 years later.
- Tier 1 falls from 39% to 11% (a) and 1.7% to 0 (b).
- Every Route B household defers in this cell: it is the far end, not a forecast of the choice.

## Not measured
- What the refund cap holds back on a reset refund (question 4) is not a column in `rows.csv`.
- Flagged compulsory auctions and sales: no flag or sale is modelled.

# S1: Route D and Route B liens, paper against code (before the levers)

Agent 3, 2026-12-25. No model code changed and no study run. Hand cases: `hand.md` (`hand.py`). Paths below are under `model/model_v3/`.

## How the code works today

**Route D**
- `runner/runner.py:305` and `core/revenue.py:191,343`: every run passes `alpha_D = 1`, `lam_D = I-D14b` (5% a year) and never `reset_D = True`.
- `core/kernel.py:336` (`assess`): one tax on total declared wealth, shared over routes by their change. D's share is added to `A_D` (`:320`). Refunds cancel `A_D` first (`:322`), then are paid in cash, capped by tax paid and the state's stake (`:236`).
- `A_D` is not netted from net worth and carries no charge. It is settled only at death (`:583`) and the horizon (`:596`), by units at the true price; the excess over the holding goes to `unpaid_D` (`:496`).
- `declare` (`:417`): `lam_D` reveals the true price of a share of D. With `alpha_D = 1` it changes nothing. There is no flag, sale or reset.

**Route B**
- The kernel has a lien mode (`:277`, netting at `:350`), but `b_mode` defaults to `sale` (`:136`) and no runner passes it (`switches.lien_kw` passes only `r_def`).

**Pension lien** (household arm, the only lien in runs)
- `runner/arm.py:224` (`carry`): tax no route can carry becomes `PL`, netted from the pension. The assessment that creates it does not subtract it; later ones do.
- It accrues at `r_def` (`arm.py:155`), is settled at death and the horizon up to the pension, and the rest is written off (`arm.py:246`).

## Where code differs from the decisions and the paper

| | Code | Decisions (25 Dec) | Paper |
|---|---|---|---|
| D1 | Bill accrues at every assessment | Basis only | Agrees with decisions (VAL §4.4, §6.2) |
| D2 | No reset, sale or flagged auction in any run | Reset bill due at once | §6.3, §6.4, §11 |
| D3 | `A_D` left in net worth, settled at death or horizon | No Route D balance | No liability in the holding period |
| D4 | Heir's D tax goes into `A_D` and waits a whole generation (`kernel.py:591`; hand.md, Death) | Heir is taxed | CLOSE §4.1 makes the heir a new entrant with basis = what is received; it states no tax on receipt |
| D5 | Death reveals the price; no auction choice, no waiver | Forced auction, waiver after any reset | §6.4 and CLOSE §4.1.1: **hard reset only** (decisions differ from paper) |
| D6 | No floor at the threshold; a bill can take a holding to zero | Write off below the threshold | Not found in the sections read |
| B1 | Runs pay Route B by selling units | A lien is a debt; deferring is a choice | §4.2: deferred balance with a charge, forced settlement at change of ownership |
| B2 | Pension-lien balance is never reduced by a refund (`core/pension_lien.py:17`); the refund goes to net financial wealth | Refunds reduce the lien first | Not found in the sections read |

Already as decided: liens reduce net worth, the bill being assessed is not subtracted first, and `lien_netting` is `net`.

## What the hand cases show

1. **10, 100, 10, no reset.** Today under `area` the accrued 75.04 cancels to zero. Under `end-point` 17.22 stays owed against a holding of 10, and 7.22 is unpaid. Under the decisions nothing is ever owed.
2. **Soft reset at the top, later 10.** With the bill paid from outside cash, `area` returns all 75.04. With part of the asset sold to pay, the kernel's cap (current value of the state's units) pays 7.50 of the 15.59 assessed: end 10.00, against 18.09 with no cap.
3. **Lien against immediate payment.** Constant value, no lien rate: same net worth and same later bills (criterion 3 holds in the kernel). At 2% the deferrer falls behind (24.34 against 24.96 after three years, `area`).
4. **Moving value.** The deferrer keeps the whole asset against a fixed debt. 10, 100, 200: ends 39.36 against 29.30. 10, 100, 10: the lien (58.86) exceeds the asset (10), and 48.86 is unpaid at the horizon (`area`).

## Questions before S2 (proposals)

1. **Route B in the study.** "Keep `lien_netting` `net`" does not say whether Route B households pay by sale, as today, or defer. Proposal: keep sale as default and add a labelled `b_mode = lien` cell.
2. **Refunds against the pension lien (B2).** Not in the S2 lever list. Proposal: a lever, default off, so that defaults stay as today.
3. **Heir's Route D tax under `reset` (D4).** Proposal: due at once, like other death bills.
4. **Refund cap on a reset refund (case 2).** Proposal: keep the cap, as the refunds ruling does, and record what it holds back.
5. **Rate for a reset bill.** Proposal: the rate rule applied from (other wealth + old basis) to (other wealth + new basis).
