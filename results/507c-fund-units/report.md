# 507c: fund units in the fund and the council

## S3: results

Run 51913216655 (head 0b870b8): two centrals (W0-a and W0-b, r 4.74, l 1), `assessment_rule area`, 3 seeds of 1,000 paths, 300 years. Tables: `tables.md`; rows: `rows.csv`; cells: `run.py`. `base` is units with a 5% of GDP loan over 20 years at 1.5%, half of A and B refunds taken in units, bills paid in units first, never redeemed. `today` is cash refunds under the present rule; `no-ledger` is 499c's units without this ledger.

**The state's share.** Units stay small. The median path holds about none outside; at the 95th percentile the outside share is at most 9% at year 10 (all A and B refunds in units) and under 2% from year 30. Each path's lowest state share, taken at the 5th percentile across paths, ranges from 0.68 (`loan2`, W0-a) to 0.996 by cell. It reaches zero in at most 0.1% of paths; at most 0.1% have a year with no price (L empty) and at most 0.07% a deferred redemption.

**Outcomes, W0-a (W0-b).**

| cell | tier 1 paths % | retired year, median | fund % of GDP, year 100 | money receipts net of refunds, years 1-30, % of GDP a year |
|---|---|---|---|---|
| today | 39.33 (1.67) | 91.3 (69.3) | 1311 (1641) | 2.44 (4.17) |
| no-ledger | 11.70 (0.03) | 89.3 (68.7) | 1333 (1644) | 2.74 (4.25) |
| base | 11.63 (0.03) | 88.0 (67.7) | 1379 (1685) | 2.92 (4.47) |
| share0 | 27.63 (0.33) | 87.7 (67.7) | 1382 (1685) | 2.91 (4.47) |
| share1 | 0.00 (0.00) | 88.0 (67.7) | 1381 (1689) | 2.92 (4.47) |
| loan2 | 11.50 (0.03) | 88.7 (68.7) | 1354 (1657) | 2.82 (4.34) |
| loan20 | 11.63 (0.03) | 84.0 (66.0) | 1458 (1742) | 3.05 (4.67) |
| loan50 | 12.13 (0.03) | 77.7 (62.7) | 1604 (1866) | 3.13 (4.76) |

- **Tier 2, short paths, completion:** tier 2 is at most 0.07% of paths, short paths at most 0.13% and unfinished paths at most 0.03% in every cell.
- **Holders' behaviour** (bills in units, vesting 0, 5 or 10 years, redemption of a part or all, more in a crash) moves tier 1 by under 4 points and the retirement year by under 1.
- **Cash against units in the bad scenarios:** the share of A and B refunds taken in units is what moves tier 1: 27.6% of paths with none, 11.6% with half, 0% with all (W0-a).
- **Units against today** is mostly 499c's rules (cap, floor, start) and the lien setting, which `no-ledger` already carries; `no-ledger` to `base` is what this ledger and loan add.

**The government's loan, beside the fund.** The opening price is borrowed money: 5% of GDP in `base` (2 to 50 in the sweep), which the government repays. The annuity is deducted from M1c. The retirement year and money receipts do not charge it, so a bigger loan flatters both; the fall from 88 to 77.7 at 50% of GDP is not a free gain.

**All refunds in units, never redeemed, against cash** (`compare.md`, one seed, years 1-60):

- **Cash refunds, 41.34 today.** Under the units rule with A and B still in cash they are 14.31, and 1.20 goes out as units (C and D). The fall is 499c's cap and floor, which apply only under `refund_form units`: a holder gets back no more than the fund received from them, less the floor.
- **Form alone** (last column). The 14.31 of cash becomes units: 14.50 more issued. Money tax falls 9.57 while units paid back rise 14.09: bills are paid in units first. Death and heir flows fall 3.61. Together, money receipts net of refunds rise 1.13.
- **Relief** falls 2.51 although M1a rises: 2.65 of price growth on the outside claim is deducted from M1c. The rest of the fund side is -0.99.
- **The fund** ends year 60 3.08 points of GDP larger, of which outside holders claim 2.30 more.
- The death flows and the money tax follow from different household wealth paths and thresholds; that reading was not measured separately.

**Limits.**

- Units cells set `refund_start low` and `lien_refunds on`; `today` uses the defaults. `today` against units is therefore not the form alone (`compare.md` is).
- In this setup `lien_refunds` changed nothing in the comparison run. In the `bills-half` run a pension lien of about 14 million per adult line appeared; why was not traced (see `project/brief-suggestions.md`).
- No market price for units (509r), no new issuance, household refund rules as 499c.

# S1: read and plan

Read at `origin/main` 839f633. No model code changed. Where the S2 parts or the brief's later decisions differ, they replace this plan (units claim L only; redemption is paid from L only).

## 1. How the money moves today

1. **Walk** (`core/kernel.py`, `revenue.run_lines`). A refund goes back to the household as units of its own route's asset at the true price (`_refund_cash`), capped by `E_cash` and by the state's per-line stake (`book.ledger`). The run records it, negative, in `run['refund']`.
2. **Cash** (`revenue.revenue`, `cash()`). Tax, refunds, death and heir flows are summed to `wdt`. The waterfall gets `rec = wdt + levy - refund` and `ref = -refund`.
3. **Fund** (`core/waterfall.py`). S pays refunds first, then L; then receipts, running cost, S top-up, replacement of retired taxes from cash then L, refill of L, release above the cap. It earns the scenario's risky return (S may earn its own, 495c).
4. **Ledger.** The waterfall is called with `led=None`. The household ledger of class balances reaches only the old `fund()`. So under the recommended policy the kernel's "state stake" and the fund's S and L are separate books: the stake caps a refund per line, S and L pay it.
5. **Council.** `council.Control.observe` reads the runway `L / (D - mean cash)`; `council_policy.Policy.see` reads `F = S + L` against the target; `release_hook` spends `S + L` above it; the fill years test `S >= S*` and `L >= L*`.

## 2. Where units enter

| Flow | Where | Change |
|---|---|---|
| Refund taken in units | kernel (499c) gives the units; `run_lines` records them per path and year | leaves `ref`: no cash from S or L; outside units rise |
| Bill paid in units | kernel (499c); recorded | leaves `rec`: no cash in; outside units fall |
| Redemption for cash | kernel (vintages, after vesting) | joins the cash due from S then L; outside units fall |
| Death | heir keeps the units | none for the fund |

`run_lines` needs the three records in both walks (phase loop and batched) and in `stepping.Stepper.feed`. The waterfall takes them as one optional setting, as `couple` does; absent, every number is unchanged. `fund()` and the capped fund refuse units.

## 3. The unit price: net assets over supply (author, 2026-12-25)

- Assessment day (author, 2026-12-25): all market figures are taken on that day, then liabilities are calculated. Price of year t = net assets after year t's return and before year t's tax, refunds, cuts and release (`(S + L)` at the end of t-1, times `1 + r`, less any debt the fund owes) / supply. The waterfall already revalues the opening S and L first.
- The price is struck before settlement, so nothing settled at it changes it: no fixed point. The walk that runs year by year (`council_stepping`, on by default, `core/stepping.py`) passes the price to the walk with each year's levels; the return is the drawn path's, so it is known then. No price lag beyond the flows since the last assessment.
- Where that walk is refused (`stepping.refusal`: `promise_k` above 1, `fund_size_rule`, `ringfence`, the legacy arm and others), units are refused too.
- The supply is then only a scale: the state's share is `1 - outside units / supply`, and it needs no size in pounds.
- Outside holders share in the fund's receipts as well as its return, and lose value when the fund pays for cuts. Report the price's change split by return, receipts, refunds, cuts and release.

## 4. State's share, and which reserve gives up units

- Claim of outside holders `U = outside units x price`. No cash moves when units are issued.
- **L gives up the units (author).** S stays whole for cash refunds. The council reads `L - U` (runway, target `S + L - U`, release, fill of L, cap). Replacement may not spend the part of L that backs `U` (the ring-fence of 431c is the pattern).
- **Failure.** The state's units run out: outside units reach the supply. Report it per path and year.

## 5. Start-up loan (author, 2026-12-25)

The fund starts empty, so the price starts at nothing. The author's answer: an upfront loan, repaid over a fixed period at standard interest, its size swept; not all refunds are in units (A and B may take cash, paid from the loan early on).

- Inputs: loan size (percent of GDP), term, real rate (`debt_real_rate_pct` is the model's existing one).
- The government owes it (section 7): net assets start at the loan, the price at loan / supply.

## 6. Records and tests (S2)

Outside units, state units, price, issued, paid back, redeemed; receipts in money and in units; cover with units as claims. Tests: no units gives byte-identical output; state plus outside equals supply; all refunds in units, never redeemed, against cash refunds, line by line (`ref`, S, L, income, `U`).

## 7. Rulings (author, 2026-12-25)

Price: net assets / supply. Bootstrap: a start-up loan, size swept. L gives up units. The year's growth in `U` from the price is deducted from M1c. A redemption S and L cannot pay is deferred and counted.

**Loan (author, 2026-12-25): the government owes it** and puts the cash into the fund as capital. The price is positive from the start; interest and repayments are a government cost, counted against tax relief.

## 8. Order

S2 needs 499c's lever and its unit records; 499c is still open. The waterfall, council and record parts can be written against the three arrays above, but the acceptance tests need the kernel's units.

## S2, first part: the fund's side (built)

Lever `fund_units` (`off` by default; `core/units.py`): `{loan_gdp, loan_years, loan_rate_pct}`. Needs `refund_form units`, the waterfall with the replacement, and a controlled threshold or rate with `council_stepping` on.

**How the loan reaches L.** It is paid into L as capital at the start. The S top-up takes neither the unrepaid loan nor what backs the units; cash refunds may (S first, then L), and so may replaced revenue above what backs the units. Without that guard the first year's top-up moved the whole loan into S, L was empty, and units priced against nothing ran past the supply.

**Read by the council and the waterfall:** L less the outside claim (runway, target, replacement, refill, planned cuts, fill test). The surplus keeps back the claim and the unrepaid loan. M1c loses the price growth of the claim and the government's annuity. `units_out_year` records outside units passing the supply.

**Smoke only** (S2, superseded by S3; test cell: 40 paths, 90 years, an uncalibrated schedule; not a result): median outside share at most 3% of supply, 90th percentile of a path's peak up to about 0.3 with all A and B refunds in units.

**Choices to confirm:** the two guards on the unrepaid loan above. Outside holders gain with every rise in L, so their share of the fund's growth includes tax receipts as well as returns.

## S2, second part: the holders' side (built)

- **Route D** (with `route_d_timing reset`): the holder chooses cash or units after a hard reset (`hard5`) or a death auction, units only after a soft reset (`soft5`, `fall`). The population model has no Route D sale event; under the default annual timing D stays units only.
- **Lien first:** with `lien_refunds on`, a unit refund pays the pension lien before any units are issued. No cash moves; the ledger shows it with the write-offs.
- **`unit_holders`** (`off` by default): share of bills paid in units, vesting years (first in, first out), share of vested units redeemed a year, and in a crash year. Redeemed cash joins the household's net financial balance.
- **Redemption** is paid from L only; what L cannot pay is deferred and counted, and comes off the next price's assets. The holder is credited at once, so the deferred amount is the fund's debt to holders. It is deducted from M1c so it does not count as relief.
- With a supply fixed at the state's whole, a redemption lowers L and so the price for everyone, as a cash refund does.
