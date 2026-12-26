# 514c: what could make holders take units

## S1: design (stops here for the author)

Read at `origin/main` 883b987. No model code changed, nothing run. 508c has not run, so every figure here is from 507c (run 51913216655, head 0b870b8, `results/507c-fund-units/`); the brief is marked "hold; after 508c" and S2 should wait for it.

## 1. What is at stake

Share of A and B refunds taken in units, against paths reaching tier 1 (507c): none 27.63%, half 11.63%, all 0.00% (W0-a); 0.33, 0.03, 0.00% (W0-b). Holding, redeeming and vesting behaviour moves tier 1 by under 4 points. So the **choice at the refund** matters most.

## 2. A finding that comes first: the unit earns receipts, not only returns

The price is L x (1 + r) over a fixed supply, and receipts flow into L without issuing units. A unit therefore gains from tax receipts as well as from the market. Median price over GDP, `base`, mean of 3 seeds (from `rows.csv`, `long_gdp_y*_p50`):

| years | W0-a: price / GDP, % a year | real, with GDP at 1.57% | W0-b: price / GDP | real |
|---|---|---|---|---|
| 10 to 30 | 10.4 | 12.2 | 11.3 | 13.1 |
| 30 to 60 | 5.3 | 6.9 | 5.7 | 7.4 |
| 60 to 100 | 2.4 | 4.0 | 2.0 | 3.6 |

The fund's assumed return is 4.74% (arithmetic). These are growth rates of the median level, not of any one holder's return, and the real column uses an approximate GDP growth (the pack's long-run GDP-per-head figure is near 1.6%). L is also net of what was spent on replacement.

So on these runs a unit held through the first decades beats cash invested at the market return, before any new lever. Two consequences:

- A lever that pays holders more may not be needed for a patient holder; what holds them back is more likely risk, the wait to redeem, a need for cash, and whether they believe the rules.
- What holders gain above the market return, the state gives up. 507c's one-seed comparison: at year 60 the fund is 3.08 points of GDP larger with all units, of which outside holders claim 2.30.

507c listed "outside holders share in receipts" as a choice to confirm. It follows from the ruled price (L over a fixed supply), but I found no ruling on the consequence itself (question 1).

## 3. What can and cannot be shown

- **Cannot:** how many holders take units. Take-up is an input; the model has no holder preferences.
- **Can:** what a unit is worth against cash to a stated holder, the value at which the two are equal, and what the fund pays at any assumed take-up.

**Holder's value** of 1 pound of refund taken in units, per path: `v = (price at use / price at issue) / (growth of the holder's own money over the same years)`. Use is a redemption (after vesting, from L, deferred if L cannot pay) or a bill (at the price, at once). Cash is v = 1. Stated inputs, swept: risk aversion (certainty equivalent of v, CRRA 0, 2, 5), years held, chance a year of needing cash before vesting ends (0, 10, 25%; such a holder takes cash or loses a stated share), own return (the path's market return). Tax is left out of v: units and reinvested cash are both in net worth and taxed on their gain alike. A check in S2 that this holds under the lower-of cap and the pension lien.

**Cost to the fund:** (a) per pound, the price growth paid away above the fund's own return; (b) over the whole run, the state's L less the outside claim, tier 1 and 2 paths, retirement year and receipts, at take-up 0, half and all. (a) is a cost and (b) includes the liquidity gain that offsets it.

## 4. Candidate levers

| lever | why a holder might care | effect on the fund | model change |
|---|---|---|---|
| Vesting period | shorter wait, less cash-need risk | earlier redemptions | none (`unit_holders.vesting_years`) |
| Redemption window: yearly cap, crash gate | lowers value (less certain exit) | protects L in bad years | yes (`core/units.py`) |
| Dividend (share of L paid per unit a year) | cash without giving up the unit; lowers risk | d x outside claim a year, leaves L | yes |
| Retention: how much of L replacement and release may spend | spending lowers the price for holders too | trades tax relief for unit value | none for existing fund cap levers; to be checked |
| Bills settled at a premium, (1 + p) x price | a sure extra value for anyone who owes WDT | p x units paid as tax | yes (`core/kernel.py`) |
| Bonus units at issue, (1 + b) per pound | direct | b x units issued | yes; may break "never more than the fund received" (author) |
| Floor at redemption (not below the refund) | removes the downside | a guarantee paid in bad years, when L is weakest | yes |

For each, value to the holder is v above and cost is (a) and (b). A dividend lowers v for a patient holder while the unit grows faster than the market; it helps only the risk-averse or cash-short, so it must be read at γ 2 and 5 and with cash need.

Not levers here: use of units for other taxes (ruled out, WDT bills only, 26 December; this replaces the any-tax reading in OA-20261225-09); the market price (509r); splitting (changes nothing); new issuance (needs a holder vote).

## 5. Proposed S2

1. **After 508c**, on its design central (5% loan, `refund_cap_shares lower`).
2. **Part A, driver only:** save per path the price, return and deferrals; compute v and break-even inputs; cells for vesting 0, 5, 10 and take-up 0, half, all. This answers whether a unit is already worth more than cash, and to whom.
3. **Part B, model change for the levers you pick**, each off by default with a neutrality test and smoke file. My proposal: redemption yearly cap with crash gate, dividend, settlement premium. Not the bonus or the floor unless wanted.
4. Acceptance: each lever's holder value and fund cost, or why not stated.

S2 `Touches` would add `model/model_v3/core/units.py`, `core/kernel.py`, `core/waterfall.py`, `levers.json`, `lever_smoke/`, tests.

## 6. For the author

1. **Should units share in tax receipts?** Proposal: keep the ruled price for S2 and add one arm where only the return moves it (receipts buy the state units), so the cost of the sharing is measured. That arm is a model change.
2. **Which levers in part B?** Proposal: cap with crash gate, dividend, settlement premium.
3. **What counts as "worth taking"?** Proposal: certainty equivalent of v at least 1, shown over the whole grid of γ and cash need, with no single holder named typical.
