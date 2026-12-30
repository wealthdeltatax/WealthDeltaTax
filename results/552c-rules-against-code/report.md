# 552c: the 30 December lien, auction and outside-owner rules against the code

**What matters to 508c.** Three differences sit in the central cells.
1. **The pension lien is not reduced as `WDT.md` 5.1 says.** It is the only lien in the central cells. A line with no route units never has a fall set against it, and other cancellations stop at the refund cap and floor. A local check (100 paths, 100 years) left receipts in years 1 to 30 unchanged, and lowered mean wealth-tax receipts in years 91 to 100 by about 0.8 to 1.0 points of GDP (11 to 14%). Retirement year and shortfall paths hardly moved. Long-run receipt figures depend on this; on this evidence the early ones do not.
2. **The lien rate is a flat 2% real, not the fund's return** (4.10). With a flat 4.74% in the r4.74 area cell, years 91 to 100 rose by 0.74 points. It runs against item 1; the two were not run together.
3. **Unlisted companies with outside owners (9.6) are not in the model.** Receipts from them are missing. Not sized.

The auction differences do not change a central 508c figure (central cells run no corrective auction, and every value is positive). No headline verdict (policy choice, retirement year) is shown to change; the runs here are too small to rule it out, and none went past year 100.

## What was read
Code: `origin/code/508-new-design` at 7e976abb. Rules: `project/WDT.md` 4.4 to 4.10, 5.1, 9.6, 10.3 and `project/WDT-auctions.md` draft 1. New arms: `NEW` in `results/508c-new-design/run.py:19`. Short names: K = `model/model_v3/core/kernel.py`, A = `runner/arm.py`, B = `runner/booking.py`, R = `core/revenue.py`, P = `core/pension_lien.py`, S = `runner/switches.py`, L = `core/levy.py` (runner and core under `model/model_v3/`).

Size: **small** is one lever and a few lines with a test; **medium** a new mechanism in one module; **large** new data rows and a new mechanism. These are estimates.

## Lien (4.10)

| Rule | What the code does | Lever | Difference | Build | 508c figures depend on it |
|---|---|---|---|---|---|
| Covers the whole cash bill, Route B, asset kept; optional | K:407 puts a Route B bill on lien `LB` for every holder, or (default) sells | `route_b_payment` `sale`, `lien` | A global setting, no choice by holder; no private lender | Medium (a choice rule) | Central sells. `routeB-lien` is the other extreme |
| Covers Route D after a kept auction or a reset | K:457-467: a reset bill is paid by selling units; only the death auction can go to lien `LD` (`book.forcing`) | none for a reset or a corrective auction | No lien on the two cases the rule names | Small (same `LD`, drop the death condition) | All `soft5` reset bills are sold |
| Repaid at once on change of owner, death included: the death reset bill | `forced_reset_lien on` puts the death reset bill on `LD` to run to the next death (K:462-463) | `forced_reset_lien` | Opposite of the rule: death should repay it | Small | `forced-lien` cell only; label it or drop it |
| Lien only for non-fungible assets (and 4.9 pensions) | The pension lien also takes any bill the route units cannot cover, Routes A and C included (K:`_cap`, A:258) and tax on lines with no units (K:555) | `pension_gain_lien` | Wider than the rule | Medium | Yes, central |
| Carries the fund's return | A:162 and K:791 accrue at `I-D1m`, 2% real flat (S:146-148) | `lien_rate` 0, 2, 3 | Not the fund's return | Medium (path return into `r_def`) | Yes: see item 2 above |
| Refunds reduce it first, not limited by cap or floor: Route B and D liens | K:393-401 takes the fall off `LB` then `LD` before any route (K:548) | `lien_refunds_routes on` | None | - | Matches in the new arms |
| The same, pension lien | A:206-221 sets only a refund already cut by cap and floor against `PL`; K:311 the same for unit refunds (`_room`, K:273). A line with no units gets no refund routed at all (K:543-547), so its fall never reduces `PL` | `lien_refunds on` | **Differs**, both ways above | Small to medium (apply the fall to `PL` before routing, as `_liens_first`) | **Yes**: see item 1 |
| Repaid on change of owner and at death | Route B, D: K:662, K:738 at death and horizon. Pension: R:400, R:415 | - | None at death. No sale event exists, so none on sale | Large (sales are not built) | No further effect |
| Due on leaving; closure bonds | Nobody leaves (R:400, R:415: liens settle only at death and horizon); the migration lever scales receipts | none | Not modelled | Large | No 508c cell uses it |
| Kept auction or reset does not make it due | No settlement of `LB` or `PL` at a reset or corrective auction (K:`step_year`; `settle_D` is annual accrual only) | - | None | - | - |
| Written off below the threshold | B:61-78 each year; K:738, K:662 and A:298-311 at collection | `settlement_floor on` | None | - | Matches |
| No term, no margin call, no limit; counts as debt | No term or cap; netted from the base (K:`assess`, A:162) | `lien_netting net` | None. Collection from the pension is limited recourse, the rest written off (P:29-30) where the rule says bankruptcy rules | Small | Little: the floor binds first |
| Separate ring-fenced lien fund | The lien is a receivable of the one public ledger (R:63) | none | Not built | Medium | Fund-safety figures do not test it |

## Auctions (`WDT-auctions.md`; `WDT.md` 4.7, 4.8)
An auction in the code is a re-pricing to the true value: no bidder, no bid, no sale.

| Rule | What the code does | Lever | Difference | Build | 508c figures depend on it |
|---|---|---|---|---|---|
| Retention: owner keeps at the price or sells (3.2) | Units never move at an auction (K:620-627, K:846-850): always kept | none | No sale. The rise is taxed either way (4.6) | Large (sales) | No |
| Highest bid is the price, above or below (3.1); not a minimum (2.3) | Price is the true value `V`; a share `I-D14b` of holdings is re-priced a year (K:622-627) | `route_d_auctions`, `auction_fall` | No bid spread, so no high rival bid (3.3) | Large | Declaration cells, already labelled worst case |
| Bids below zero stand; owner pays (3.5) | `V` grows by `1 + g` (K:`grow_and_consume`) and stays positive | none | Not represented: an asset cannot become a liability | Large (signed asset values) | No |
| No bid: price zero, fall refunded on death and hard reset (3.4) | No such case: every auction has a price, `V` (K:622-627, K:849) | none | Not represented | Medium | No |
| Corrective fall unrefunded, basis moves down (1.2, 4.7) | K:624-626 lowers `bp` and `Wp` together; annual timing K:637-638 | `auction_fall on` | None with it on. Off (default) a bid can only raise | - | Declaration cells run it on. Matches |
| Death auction: fall refunded under cap and floor | K:846-855 sets `V` and assesses | - | None | - | Matches. A reset within 5 years is waived (K:848), so `soft5` leaves few |
| Hard reset is an auction (1.2) | `hard5` declares `alpha_D x V` like a soft reset (K:621) | `route_d_resets hard5` | No price discovery: a misdeclarer keeps the ratio | Small | No 508c cell uses `hard5` |
| Ban after failing to complete (4.1); open bidding, notice (2) | No bidder exists (K:`declare`, from K:601) | none | Not modelled | - | No |

## Outside owners of unlisted companies (`WDT.md` 9.6, 10.3)

| Rule | What the code does | Lever | Difference | Build | 508c figures depend on it |
|---|---|---|---|---|---|
| Identified outside owner pays the flat foreign rate, no refunds | L charges the listed market cap only (`I-D7e` to `I-D7j`); `model-specs/corporate-levy.md:82` leaves unlisted out | `corporate_levy tranche` (listed) | Missing | Large | Yes, receipts: the model retires corporation tax whole but taxes no outside owner of an unlisted company |
| Every company with UK business has a beneficial owner; nominee taxed as holder | Household classes hold no company entity | none | Missing; how much UK unlisted equity the pack's wealth holds was not checked | Large | Unsized |
| A share nobody takes: maximum rate on rises, professional value, then sale | Only the listed unattributed share pays `I-D7h x I-D7g` | none | Missing | Medium once the above exists | Unsized |
| Outside owner who never sells may never be billed (10.3) | No outside owner modelled (L:1-28) | - | Nothing to differ | - | - |

**What the levy code would need:** register rows for UK-business value of unlisted companies and the outside-owned and unattributed shares of it (no source held); a second base in L with its own gain series (the listed levy uses the path's return), the same `I-D7g` and `I-D7h` rates, no charge in a loss year; phasing with `levy_phase_lines`; and a check that resident holders are not counted again.

## The local check behind items 1 and 2
Not a model change and not a study result. A scratch script patched the kernel in memory for one cell-seed (seed 20261118, 100 paths, 100 years, policy `fast-T2-band40-80`). It added up, by line, a refund the code did not deliver (no route units, or cut by cap or floor) and cancelled that much of the pension lien, through the code's own `A._cancel` (the I1 check passed). It pays no extra cash, and it works year by year.

| Cell | Mean wealth tax net of refunds, years 91-100, % GDP: as built | With cancellation | Years 1-30 | Year six taxes go (median) | Tier 1 paths % |
|---|---|---|---|---|---|
| area, r4.74-l1 | 7.01 | 6.20 | 3.74 both | 77 both | 16 both |
| end-point, r4.74-l1 | 7.42 | 6.52 | 4.15 both | 76.5 both | 7 both |
| area, r3.5-l3 | 8.48 | 7.47 | 3.73 both | 84.5, 83.5 | 13, 14 |
| area, r4.74-l1, lien rate 4.74% (item 2, no cancellation) | 7.01 | 7.75 | 3.74 both | 77 both | 16 both |

The change is mostly in the upper paths: in the first row the average over years 61 to 100 of the yearly 90th percentile fell from 3.75 to 2.85, and of the median from 0.23 to 0.21.

## For the guru and author
- Item 1 is a choice to make: 425c built the no-unit lien so that a loss never reduces it; `WDT.md` 5.1 (26 December) says liens are reduced first. Proposal: a lever that applies every fall to `PL` first, then a rerun of the affected 508c cells.
- `WDT.md` 12 says lien due dates are not checked against 4.10. This report checks them (table above).
