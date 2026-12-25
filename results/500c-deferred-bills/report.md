# 500c S1: Route D and Route B liens, paper against code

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
