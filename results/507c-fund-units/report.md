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

## 3. The unit price: no loop, on one condition

- If the price is a **return index** (1 in year 1, times `1 + r` of the fund each year), it depends only on the drawn path. Households' holdings, redemptions and a crash-driven redemption rule read it without any loop. 499c's setting "unit price moving with the fund's return" is this.
- If the price is literally **net assets over supply** (OA-20261225-04), there is a loop: tax receipts and replacement payments move the price, which moves household wealth and tax. It also fails at the start, when the fund is empty and the state holds every unit, and it would give outside holders a share of the state's tax receipts.

**Plan: return index.**

## 4. State's share, and which reserve gives up units

- Claim of outside holders `U = outside units x price`. S and L stay the fund's assets; no cash moves when units are issued.
- **L gives up the units.** S is the cash reserve for cash refunds and stays whole. The council reads `L - U` (runway, target `S + L - U`, release, fill of L, cap). Replacement may not spend the part of L that backs `U`: the ring-fence of 431c is the pattern to reuse.
- **Failure.** The state's share is `1 - U / (S + L)`. It can reach zero, above all early, when refunds in units are issued against a small fund. Report it per path and year, with the first year at or below zero.

## 5. Records and tests (S2)

Outside units, state units, price, issued, paid back, redeemed; receipts in money and in units; cover with units as claims. Tests: no units gives byte-identical output; state plus outside equals supply; all refunds in units, never redeemed, against cash refunds, line by line (`ref`, S, L, income, `U`).

## 6. To rule before S2

| # | Question | Proposed |
|---|---|---|
| 1 | Price: return index, or net assets over supply? | Return index (section 3) |
| 2 | Supply needs a size for "state plus outside equals supply". | A labelled input, in pounds at price 1; default large against the fund. Failure is reported on the value test (`U >= S + L`) and on units running out, separately |
| 3 | Which reserve gives up units? | L |
| 4 | M1c (the fund's income net of the change in S and L) would count the return owed to outside holders as tax relief. | Deduct the year's growth in `U` due to price |
| 5 | A redemption that S and L cannot pay: a fund failure, or deferred? | Deferred and counted; it is the holder's claim, not a refund due |

## 7. Order

S2 needs 499c's lever and its unit records; 499c is still open. The waterfall, council and record parts can be written against the three arrays above, but the acceptance tests need the kernel's units.
