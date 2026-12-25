# 507c S1: fund units in the fund and the council (read and plan)

Read at `origin/main` 839f633. No model code changed.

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

**Smoke only** (test cell: 40 paths, 90 years, an uncalibrated schedule; not a result): median outside share at most 3% of supply, 90th percentile of a path's peak up to about 0.3 with all A and B refunds in units.

**Not built yet:** the study (S3).

**Choices to confirm:** the two guards on the unrepaid loan above. Outside holders gain with every rise in L, so their share of the fund's growth includes tax receipts as well as returns.

## S2, second part: the holders' side (built)

- **Route D** (with `route_d_timing reset`): the holder chooses cash or units after a hard reset (`hard5`) or a death auction, units only after a soft reset (`soft5`, `fall`). The population model has no Route D sale event; under the default annual timing D stays units only.
- **Lien first:** with `lien_refunds on`, a unit refund pays the pension lien before any units are issued. No cash moves; the ledger shows it with the write-offs.
- **`unit_holders`** (`off` by default): share of bills paid in units, vesting years (first in, first out), share of vested units redeemed a year, and in a crash year. Redeemed cash joins the household's net financial balance.
- **Redemption** is paid from L only; what L cannot pay is deferred and counted, and comes off the next price's assets. The holder is credited at once, so the deferred amount is the fund's debt to holders. It is deducted from M1c so it does not count as relief.
- With a supply fixed at the state's whole, a redemption lowers L and so the price for everyone, as a cash refund does.
