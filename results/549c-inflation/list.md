# 549c S1: what `inflation_tax` deflates, and the rule

Read from `code/546-batched-tranches` (5ffe7fa), before the code. Built in S2 (`kernel.deflate`).

## Rule
Lever `inflation_tax`: p, a rate a year (0 to below 1), default 0.

At the start of each year, before the year's payments, a stored sum is divided by (1 + p) when it is **a past cash amount or value that a nominal law would read unchanged**. It is not divided when any of these holds:
- it carries a stated real return or rate (indexed by construction: liens, loans);
- it is a quantity (units, shares, assets) or a current price or value;
- it is recomputed within the year;
- it is indexed by the brief (threshold, bands);
- it is only a record for reporting (model outputs stay in real terms).

p = 0 skips the step, so it is byte-equal by construction. A death falls in the same year as that year's assessment, so it deflates nothing more.

## Deflated
| Stored figure | Where | What it is | Effect at p > 0 |
|---|---|---|---|
| `Wp` by route (and `Cv`) | `Book.R` | last declared value, the basis | gain since = value less basis / (1 + p) |
| `penp` | `Book` | pension basis (already net of the kernel-netted lien) | same |
| `Up` | `Book` | unit holding's basis value | same |
| `LBp`, `LDp` | `Book` | lien balance in the last net worth | deflated with the basis, so the net basis is deflated once; the live lien `LB`, `LD` is not |
| `bp` | Route D under `reset` | basis per unit, also the declared value until a reset | declared D value falls in real terms until reset; the gain is billed then |
| `ppu` | `Book.R` | last declared price per unit (`verify_down reset`) | the write-down credit is measured in cash |
| `E_cash` | `Book` | refund cap: tax paid in cash less refunds | tighter cap |
| `EC` | `Book` | refund cap: value of shares received | tighter cap |
| `tr_R`, `tr_p`, `sold` | share tranches (`refund_cap_shares lower`) | value received, price at receipt, sale proceeds | both `tr_R` and `tr_p` are divided, so the cap stays the lower of cash received and cash value now |
| `start` | unit floor | floor's starting wealth (unit start value) | floor `F(now) - F(start)` keeps more |
| `inc_paid` | `b_mode income` | income paid in, caps the refund to income | tighter cap |
| `A_D` | Route D, `annual` timing | accrued bill, unpaid, no rate | erodes until settled |
| `dsum` | assessment window, `delta` base | sum of the window's yearly changes | dividing each year gives end value less start value / (1 + p)^n |
| `U` (carried unpaid refunds), `Dq` | `waterfall.py` | refunds owed to holders, fixed in cash | erode |
| `deferred` | `units.py` | redemptions L could not pay yet | erode |

## Not deflated
| Stored figure | Why |
|---|---|
| `LB`, `LD`; pension lien `PL`, `PK`, `PG` | carry the deferral rate, a real rate (`lien_rate`, default 2%), as now |
| window `b`, `dacc`, `lsum`, `agr` | the unpaid balance carries a real deferral rate; `lsum` and `agr` are compared with it |
| government loan (`owed`, `cost`), backstop claim `GD` | stated real rates; between government and fund, not a holder record |
| `uo`, `U` (holder's fund units), `n`, `vint` | quantities |
| `V`, `dd` (A, B, C), `pen`, unit price, household classes `q`, state's `ledger`, S, L | current values, real |
| `floor_w`, `floor_now`, income allowance | threshold and allowance are indexed |
| `keep`, `cut`, `lien_room`, `to_lien`, `inc_left` | recomputed or used within the year |
| `paid`, `refunded`, `lost_refund`, `written_off`, `unpaid_*`, `u_issued`, `u_paid`, `inc_total`, `state_cash` | reporting records; no rule reads them |
| unpaid running cost `Uo`, flow-cap carry, council records | not owed to a holder under the tax |

## Choices that differ from the brief's wording
1. The brief names "paid records". The paid records a rule reads are the caps (`E_cash`, `EC`). `Book.paid` and `Book.refunded` are read only by outputs (`core/support.py`), so dividing them would change the real measures, not the tax.
2. Route C's unit cap (`uo`, `c_cap units`) is a count of shares, so it does not erode. Under it a Route C refund can exceed the cash-deflated amount received.

## Settled in S2
- `refund_claim` (313c, only with a promise cover): the taxed fall for a real fall phi is phi - p/(1+p), floored at 0.
- Identity I3 (`revenue.identity`, read by tests only) sets the tax against the rate times the **real** gain. At p > 0 the taxed base is larger, so I3 does not hold; it is left as it is.
- `burden.py` M3 stays tax over real gains: that is the measure the sensitivity is for.
- Comparators (stock tax, gains tax) stay as they are: not this tax.

## Hand case for S2
One line, Route A, flat 10% rate, no threshold, p = 4%, start 100, returns +10%, -1%, -30%. Tax and refunds are paid from the holding.

| Year | Value | Basis / 1.04 | Taxed change | Bill (+) or refund (-) | Cap after | Holding after |
|---|---|---|---|---|---|---|
| 1 | 110.0000 | 96.1538 | 13.8462 | 1.3846 | 1.3846 | 108.6154 |
| 2 | 107.5292 | 104.4379 | 3.0914 | 0.3091 | 1.6405 | 107.2201 |
| 3 | 75.0541 | 103.0962 | -28.0422 | -2.8042 due, -1.1759 paid | 0.4015 | 76.2300 |

Year 2 is a real fall taxed as a rise. In year 3 the state's stake on the route (1.1759 after the fall) binds, below the deflated cap 1.6405 / 1.04 = 1.5774; the cap left is 0.4015.
