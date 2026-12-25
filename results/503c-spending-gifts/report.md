# 503c: spending, gifts and family splitting. Stage S1 (read, hand cases, plan)

No model run and no model change. Hand figures: `hand.md` (from `hand.py`, the model's kernel). Plan: `run.py --plan`.

## The two examples

Both reproduce. The reviewer's figures are not on the study's schedule (top rate 90%, threshold ratio 0.5): they match top rate 70%, ratio 1.0, tau_0 4%, k_ln 1. That schedule was found by fitting, not stated in the source; it gives 42.1, 0.667, 0.096, 0.483, 4.21 and 3.11 against the quoted 42, 0.67, 0.10, 0.48, 4.21 and 3.11. The source also mixes rules: 42 is end-point, the recipient's 0.10 is area ("on the curve").

"Nine heirs" is read as 10m to each of nine from 100m, the only reading that gives 42m.

**Why they differ (GBP m, study schedule, end-point / area).**

| case | donor refund | recipients pay | net to the family |
|---|---|---|---|
| 100 gives 10 to each of 9 heirs | 61.2 / 75.0 | 61.2 / 44.1 | 0 / 30.9 |
| 100 gives 1 to a holder of 0.3 | 0.87 / 0.87 | 0.26 / 0.18 | 0.61 / 0.70 |

- The donor's refund is at the donor's rate (near the top). The recipient pays at the recipient's rate. The family gains by the difference.
- The nine-heirs offset under end-point is an identity of that case: the donor ends at 10, the same wealth as each heir, so 90 x tau(10) is both sides. Any other split does not cancel. Under the area rule it does not cancel either (30.9).

So "gifts are neutral" holds only for that one end-point case.

## What the model can represent

| behaviour | today | what it needs |
|---|---|---|
| spending a return | the household arm has one saving ratio of income; 496c's arms shift it in points. Holding gains are kept | a lever: top lines consume a share of the year's gain |
| spending capital | the kernel takes a consumption share of units | the same lever with an extra share of wealth |
| one heir | `step_death` passes a whole line to one heir, taxed from zero | nothing |
| lifetime gift | no transfer between lines | a new lever: value leaves a donor line and reaches a recipient |
| splitting among 9 | lines are representative adults; a line cannot divide | recipient lines carved out of a line, with their own weight |

Within a year, consumption happens before the declaration, so a gain spent in the year is assessed at zero (`hand.md`).

The refund is capped by what was paid: a donor who held 100 at launch and has paid nothing gets nothing back on a gift, though 0.87 is assessed. The reviewer's "if that much had been paid" is this condition.

## Proposal for S2

- **Spending lever** (`spend_return`, `spend_capital`, top lines): a wrapper of the household year. Straightforward.
- **Gift lever:** carve each recipient group out of a low or high line as its own line (same class mix, weight = donors x recipients each), so each recipient has its own rate, refund cap and history, and total wealth is conserved. The alternative, spreading the gift over a whole existing line, is much less code but dilutes it, so the recipient's rate and the revenue left would both be wrong. Recommended: carve out.
- **Sizes not set by the brief** (proposed): top lines are D10b and the three rich-list tiers; capital spending is the whole return plus 2% or 5% of wealth a year; a gift is 10% of the donor's wealth, once in year 1 or every year; a low recipient holds 0.3m and a high one 10m.
- **Run:** 17 arms x 2 centrals x 2 rules x 3 seeds = 204 cell-seeds, about 12.5 runner-hours at 220 s each. 505c's lever is on main, so nothing blocks it.

## Transfers that may not be real (S4, listed only)

Kept control or use (the donor still votes, lives in or draws from the asset); circular gifts that return, directly or through a third party; reciprocal gifts between families; gifts to trusts, foundations or companies the donor directs; loans to family never repaid or recalled; sales below price to relatives; gifts to people outside the tax (non-residents, unidentified owners); gifts just before an assessment and reversed just after. Each is a question of who owns the wealth and of checks, not of the rate.

# Stage S2 (levers and study run)

Proposal accepted by the author (2026-12-25). Built in `runner/transfers.py`; levers `top_spending`, `top_gift`, both off by default. Read-out below.

One departure from the accepted sizes: **only the three rich-list tiers give.** D10b donors (520 thousand adults) with 9 recipients at 10m need about 47 trillion, more than the model holds. Spending arms use D10b and the rich list, as proposed.

How the levers work, and what to read the results with:

- "Return" is the year's holding gain on property, financial and physical assets, when positive. Capital arms spend all of it plus 2% or 5% of wealth.
- Spending and gifts come out of those three classes pro rata. Pension is never spent or given. They happen before the year's assessment.
- A gift is 10% of the donor line's wealth, shared equally among its recipients. Recipients of one rich tier are a line of their own, carved from D8 (0.3m) or D10b (10m); adults and total wealth are unchanged.
- The untaxed comparator paths ("untaxed" concentration columns) carry no spending or gifts.
- Recipients keep the host line's income, consumption and decile label, so decile rows mix them with the host.
- Control arm: compare with 505c's `endpoint` and `area` rows (same seeds). 488c's M1 families differ since 497c.

Run: `run.py`, 68 cells x 3 seeds = 204 cell-seeds, workflow `503c-spending-gifts.yml`, 24 jobs.

## Read-out

Run 51776271559: 204 cell-seeds, no failed jobs. Rows `rows.csv`, yearly `series.csv.gz`, every arm in `tables.md` (`tables.py`). The control rows equal 505c's `endpoint` and `area` rows in every model column (only run time and memory differ). These are model results under two named central scenarios, not forecasts.

### Spending by the top lines (D10b and the rich list, 22% of household wealth)

Change against control, end-point rule (area rule much the same):

| arm | receipts y1-30, central a / b | 31-100 | 101-300 | retirement later, years a / b | fund y100 a / b |
|---|---|---|---|---|---|
| half of return | -16% / -31% | -11% / -11% | -2% / -4% | 4 / 6 | -4% / -7% |
| all of return | -29% / -46% | -18% / -15% | -3% / -6% | 6 / 9 | -8% / -10% |
| return + 2% of wealth | -48% / -53% | -25% / -16% | -6% / -6% | 10 / 10 | -14% / -12% |
| return + 5% of wealth | -59% / -57% | -27% / -16% | -7% / -7% | 13 / 11 | -17% / -13% |

- **Early receipts carry the loss; late receipts barely move.** By years 101 to 300 the fall is 2 to 7%.
- **The fund still completes.** Unfinished is at most 0.1% of paths; paths short by more than 0.5% of GDP stay under 0.2% in every arm.
- **Concentration falls.** Top 1% share at year 30, central a: 14.0% control, 10.8% spending all the return, 3.5% with 5% of capital (central b: 13.3, 6.6, 3.1). By year 300 the arms are close (2.0 to 2.8%).

### Gifts from the rich list (350 adults, 5.5% of household wealth)

- **Little effect on the totals.** Receipts in years 1 to 30 fall by at most 0.08% of GDP (end-point) or 0.11 (area); later windows move under 0.1% of GDP except central b years 101 to 300 (at most 0.11 on 40). Retirement year is unchanged, the fund at year 100 within 1%.
- **The donors' own burden falls a great deal.** Net tax over mean wealth for the rich lines, cumulative, central a, end-point:

| arm | years 1-30 | years 31-100 |
|---|---|---|
| control | 157% | 467% |
| once (any split) | about 153% | about 464% |
| yearly (any split) | about 47% | about -41% (refunds exceed payments) |

  This is the donors only. What recipients pay is in the totals, not in this row, so it is not the family's burden.
- **Number of recipients and their starting wealth matter little** beside whether the gift is once or yearly.
- **Yearly gifts raise tier 1** (the threshold rises for refunds, nothing unpaid) by 1 to 2 points in central a.
- **Top shares do not fall** with gifts: top 1% at year 30 is level or up by at most 0.2 point. A likely reading, not tested: recipients are taxed at lower rates than the donor, so the families keep more.

### Limits

- Only the rich list gives. A gift habit across D10b would be far larger than anything here (the model cannot hold 9 recipients at 10m for it).
- Spending does not feed back into output, other taxes or returns.
- Each arm is applied to every top line in every year, with no response to the tax.
