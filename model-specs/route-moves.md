# Route moves: route changes, Route B payment, Route D events

Brief 527g. Design only. Rules cite `project/WDT.md` by point; a case it does not settle is marked **[A*n*]** and listed in section 5 with the author's ruling (2026-12-27). All are ruled.

## 0. Conventions

**Examples.** Amounts in £m. One holder whose listed asset is all their net worth, unless said. Study schedule (threshold 0.15, entry 4%, ceiling 90%, `logistic_ln`) under the **area rule**; 3.4 is open, and under end-point the amounts differ but not the steps. F(W) is the area under the rate to W: F(6) 2.346, F(8) 3.577, F(9) 4.229, F(10) 4.901, F(12) 6.292, F(14) 7.734. "Paid" is tax paid and not refunded; "start" is the floor's earlier low (5.4). A refund is the least of what is owed, paid (5.3) and paid - max(F(net worth + paid) - F(start), 0) (5.4, as `kernel.assess` reads it).

**One balance sheet.** The bill or refund is on the change in the whole net worth (3.1), at the rate read on the whole. A route decides only the valuation, when a change is billed, and the form of payment or refund.

## 1. Route change at a window (4.2)

**Which changes exist.** Fungibility is a fact about the asset; only the valuation answer is the owner's (4.1). So a holder can move **A ↔ C** or **B ↔ D**, nothing else. An asset for which no professional valuation can be produced must be on C (fungible) or D (4.2), by the same rules as a chosen move. So a holder on A at 12 whom no valuer will now value declares on C, and at 9 is treated exactly as in 1.1.

**The rule.** The leaving side is the figure on the previous assessment record; the arriving side is the figure in the current submission. The difference enters the change in net worth (4.2, 2.2). No history moves with the asset.

**Which route's rules apply to that window's bill or refund [A1].** Those of the route named in the current submission.

**What stays with the person, not the asset.** The refund cap (5.3) and the floor (5.4) are per person. A move adds nothing to the cap and removes nothing from it. Unpaid liens remain debts (3.1) and are still reduced first by any refund (5.1).

| Move | Figure that leaves | Figure that arrives | Bill or refund |
|---|---|---|---|
| A → C | professional value | declared value | cash becomes shares; refunds in units (4.5, 5.2) |
| C → A | declared value | professional value | cash (4.3); refunds cash or units (5.2) |
| B → D | professional value | declared value | a soft reset **[A2]** |
| D → B | D basis | professional value | Route B rules (4.4, 5.2) |

### 1.1 A → C
Record 12 (opened at 10, paid 1.391 on the rise). The owner moves to C.
- Declares 12: nothing is due.
- Declares 9: a fall of 3. Owed 2.063; floor keeps 0.267; **refund 1.124, in units**. If the shares are later worth 12 on the record again, the rise from 9 is taxed: the low figure buys time and nothing else under the area rule. An auction can raise it (4.5, 4.7).

From record 10 to a declared 12: bill 1.391, paid in shares worth 1.391 at the declared price, 11.6% of the holding.

### 1.2 C → A, and shares the fund still holds
Record 10 on C, professional value 12: bill F(12) - F(10) = 1.391, in cash.

Shares already paid are gone (4.5) and stay with the fund whatever route the rest takes. Unsold ones count toward the cap at the lower of value when received and value at the refund (5.3). **[A6]** "Value at the refund" is the figure per share on the same submission: after a move to A, the professional one. Example: shares taken at 1.391 are now worth 1.2, and the owner, now on A, records a fall from 12 to 9. Owed 2.063; cap counts 1.2; floor allows 1.124; **refund 1.124, cash or units** (the A rules), where on C it would have been units only.

### 1.3 B → D
4.4 allows any non-fungible asset to move to D at a window, settling when a price is realised. **[A2]** The entry declaration is treated as a soft reset: it is the new basis, the difference from the record is billed or refunded on that assessment **[A16]**, a refund is in units (5.2), and it starts the death grace period (4.8).
Record 10, professional value now 12, paid 1.324 (start 8).
- Declares 10: nothing is due now; basis 10. The rise to 12 is taxed when a price is realised, with no interest (10.1).
- Declares 12: bill 1.391, due on that assessment; basis 12.
- Declares 9: owed 0.672; the floor keeps 1.546, more than was paid, so **no refund**; basis 9.

### 1.4 D → B
The professional value replaces the basis and the difference is assessed like any other (4.2). The bill can be paid any Route B way (4.4).
Basis 10, paid 1.324 (start 8).
- Professional value 12: bill 1.391.
- Professional value 8: owed 1.324; floor allows 0.456; **refund 0.456, cash or units**.

A move off D is not a corrective auction, so the no-refund rule of 4.7 does not reach it. A high figure declared at the start (10.2) and dropped this way can return only tax actually paid (5.3), which a downward soft reset already can (4.6, 5.2).

### 1.5 Unpaid lien when the asset moves
A lien is a debt of the person (3.1). It stays when the asset moves to D, and falls due as in 2.3.
Value 12 with a lien of 1.391 (net worth 10.609). Move to D declaring 12: net worth is still 10.609, nothing new is due, the lien stands.

### 1.6 Part holdings
**[A7]** Part of an asset may follow its own route: the share the owner declares on a route follows that route. Nothing tracks whether the whole asset is on one route, and several owners may each declare their share differently.
A holding recorded at 10 on A: the owner keeps 6 on A, still valued at 6, and moves 4 to C declaring 3. The record reads 9, a fall of 1.
**[A15]** An auction or sale of one part prices that part only: a value depends on its time and circumstances.

## 2. Route B payment (4.4)

A rise on B from 10 to 12 gives a bill of 1.391. Cash is preferred; the owner chooses (4.4). WDT payments are left out of the change (3.1), so after cash, a lien or a loan the record reads the same: **10.609**.

### 2.1 Cash
Paid from other holdings. The holding of cash falls by 1.391 and that fall is not refunded (3.1).

### 2.2 Sale of the asset
The price replaces the professional value: the asset leaves and the cash arrives, and any difference enters the next window's change (3.1, 2.2). Route B has no event of its own at the sale. Until the price arrives the bill is a lien (4.4).
Sold at 11.5 and the bill paid from the proceeds: net worth 10.109 against a record of 10.609. Owed 0.343; the 1.391 just paid is within the cap; floor allows more; **refund 0.343**.

### 2.3 Lien
- **Balance:** recorded on the assessment record; it reduces net worth (3.1). No bill or lien takes net worth below the threshold; the excess is written off (3.6).
- **Refunds reduce it first,** from any route (5.1). **[A5]** The reduction is not limited by the cap or floor: it moves no money, and adds nothing to the cap.
- **Due [A4]:** when a price for the asset is realised: sale, auction or hard reset (settled at that window's end), or death (from the estate, 3.10). Not at a soft reset or a route change, which produce no price. A sale of part pays the lien from the proceeds as far as they go. After a gift of the asset the lien stays the giver's debt and falls due then.
- **Interest [A3]:** at the fund's return, counted as part of the WDT bill, so left out of the change. At an illustrative 3% a lien of 1.391 is 1.433 a year later, and the 0.042 is neither a fall nor refunded.
- **Money received** when a lien is paid counts toward the cap (5.3).

Example: lien 1.391, asset later 9 (net worth 7.609, record 10.609). Owed 1.991. The first 1.391 cancels the lien; the remaining 0.600 could be refunded only up to what was paid, here nothing, so **no cash**.

### 2.4 Private loan
An ordinary debt: it reduces net worth (3.1) and the WDT payment it funds is left out. Its interest is an ordinary cost, so it is a fall. The fund is paid at once and the amount counts toward the cap.
Loan of 1.391 at 5% (0.070 of interest): net worth 10.539 against 10.609. Owed 0.048; **refund 0.048**.

### 2.5 State liquidity facility
Still being designed (4.10, 11.2). The other parts need only this from it:
1. The amount lent against the asset pays the WDT at once: a WDT payment, counted toward the cap.
2. The loan is a debt (4.10), treated as 2.4: balance on the record, interest a cost.
3. It is not a lien: a refund does not reduce it unless the holder pays it over (5.1 names liens).
4. A repayment changes no net worth; default ends under bankruptcy rules (4.10) and the WDT receipt already made is not reversed.

With the loan in 2.4's example at the facility's price, the steps and numbers are the same.

### 2.6 Move to D
Elected in the submission (1.3): declaring the old figure, 10, leaves no bill now. **[A8]** A B bill already assessed is not undone by a later move: it is paid or stands as a lien, and the move takes effect from the submission that makes it.
Example: assessed at 12, bill 1.391 on a lien; next window moves to D declaring 12: the lien of 1.391 stays (1.5).

## 3. Route D events (4.6, 4.7)

D carries a basis (4.6). An event sets a value P; the change P - basis enters the whole net worth on the next assessment, at the rate read at the window's end (3.7), and P becomes the basis. D needs no valuation each window: a basis can stand for years (3.7, 4.6). A sale is assessed at the end of the window in which it happens: the asset leaves the record, the price is recorded and price - basis is the change **[A9]**; what is delayed carries interest at the fund's return (3.7). A voluntary auction or hard reset is assessed the same way, at the window's end, whether the owner sells or keeps **[A10]**. A soft reset is a declaration made on assessment day **[A16]**. An auction can be held at any time of year: if the asset is kept, its figure is the new basis on the next assessment; if sold, the cash appears on the record as an asset on a route. So nothing short of death is billed before a window's end; this replaces "due at once" in 4.6. Any lien is reduced before anything is paid out (5.1); then cap and floor (5.3, 5.4). A bill takes net worth no lower than the threshold (3.6). Bills can be paid in units (7.3).

**Examples:** basis 10, paid 1.324, start 8, no other holding.

| Event | Value used | Bill or refund | When due | Refund form (5.2) |
|---|---|---|---|---|
| Sale | price | price - basis | window's end **[A9]** | cash or units |
| Voluntary auction, hard reset **[A10]** | winning bid; no bid, nothing | bid - basis | window's end | cash or units |
| Corrective auction | the bid **[A13]** | rise billed; a fall moves the basis only | window's end **[A11]** | none |
| Soft reset | declared | declared - basis | window's end **[A16]** | units only |
| Death, auctioned | winning bid; no bid, nothing | bid - basis | with the estate's tax (3.10) | cash or units |
| Death, within grace | the reset figure (4.8) | none on this asset | - | - |

### 3.1 Sale
- At 14: bill F(14) - F(10) = **2.833**, from the proceeds.
- At 7: owed 1.953; floor allows **1.115**.
- At 7 with a lien of 1 (record net worth 9, after the sale 6): owed 1.883; 1 cancels the lien **[A5]** and **0.883** is paid, within the 1.324 the floor allows.

The amounts are before window interest. A sale also makes any lien on the asset due (2.3).

### 3.2 Voluntary auction and hard reset
One event **[A10]**: the auction sets the figure, and who calls it is the only difference between these; what a corrective auction may not do is in 3.3. Selling or keeping, the figure and the change go on the assessment at the window's end. How a keeping owner takes it back is a valuation rule (4.11), not part of the calculation.
- Bid 14, kept: bill **2.833**, with no sale proceeds; the owner may use any Route B choice, a lien included **[A12]**. The same holds after a corrective auction.
- Bid 7: owed 1.953, **1.115** allowed.
- No bid: the asset is worth nothing (4.7). Owed 4.901; **1.324** refunded, all that was paid; basis 0.

### 3.3 Corrective auction
- Bid 13: bill **2.107**; basis 13.
- Bid 7: nothing is refunded (4.7) and **the basis moves to 7** **[A13]**. A later sale at 10 is billed F(10) - F(7) = **1.953**. This is the cost of overstating, with no fine.
- No bid: the asset is worth nothing (4.7); nothing is refunded and the basis moves to 0. A later sale at 10 is billed 4.901.
The fall is left out of the next window's change, so it is not refunded there.
The council's time charge is zero (4.7).

### 3.4 Soft reset
- To 14: bill **2.833**, at the window's end.
- To 7: **1.115**, in units.
- To the old figure: nothing. It still starts the grace period (4.8).

### 3.5 Death (3.10, 4.8)
The estate is valued at the next assessment (heirs may bring it to the nearest year). Every unreset D asset is auctioned; one reset, soft or hard, within the council's grace period keeps its reset figure. The deceased's final net worth gives the bill; all their tax, liens included, comes from the estate. A refund due from the final valuation joins what the heirs split. Each heir is then taxed on what they receive, from nothing. The passing itself refunds nothing.
- **Auction 14:** bill 2.833; heirs split 11.167. One heir pays F(11.167) = 5.706.
- **Auction 7:** refund 1.115; heirs split 8.115; one heir pays 3.651.
- **Within grace, true value 14:** no auction, no bill; heirs receive the asset at 10; one heir pays F(10) = 4.901.
- **Auction 14 with a lien of 1.391** (record net worth 8.609, final 12.609): bill 2.755 and the lien 1.391 come from the estate; heirs split 9.854; one heir pays 4.802.

The heir's first submission elects the route; a D basis is the figure the heir received (3.10, 4.2). The heir's cap and floor start clean, both being per person (5.3, 5.4).

### 3.6 Gift in life
4.6 does not list a gift, yet the gift needs one figure for the giver's fall and the recipient's rise (3.2). **[A14]** The handover is a reset by the giver at a figure both sides agree (soft, or hard), and the recipient's record takes the same figure.
Basis 10, handed over at 14: the giver pays 2.833 on the reset, then records a fall of 14: owed F(14) = 7.734, refunded up to the 4.157 paid in all (3.2, 5.3). A recipient with nothing is billed 7.734.

Under the area rule the giver ends the same at any figure (the reset bill and the fall cancel; at 10 or at 14 the net is a refund of no more than was paid before the gift), so the giver's net worth and rate afterwards are the same. With 10 of other wealth, giving at 10 or at 14 nets the giver a refund of 7.366 either way (14: bill 3.139, refund 10.504), where enough was paid before. Where the floor binds, a higher figure can cost the giver. So mainly the recipient cares, and wants it low. The recipient's total up to a later sale is the same either way; a low figure only delays it (10.1). Under end-point, the same case nets 6.805 at 10 and 6.354 at 14, so there too the giver does not gain from a high figure.

## 4. What the model should carry

The model holds representative lines with a fixed share of each route (household arm). `route_d_timing reset` is the design's D (a basis); `annual`, which accrues a balance at every assessment, is not.

### 4.1 Spec against code

| Point | Code today (`kernel.py`) | Design says |
|---|---|---|
| 4.2 | route mix fixed for the run | section 1 |
| 4.4 | `sale`, `lien` or `income` for everyone; no loan, no move | section 2 |
| 4.6 | reset and death only; reset is a calendar rule; no sale or voluntary auction | section 3 |
| 5.1 | `_route_tax`: a B or forced D lien is reduced only by its own route | any refund (2.3) |
| 4.4, [A3] | `LB *= 1 + r_def` before `assess`, so lien interest enters the change and is partly refunded; central `r_def` is 0 | left out, if A3 is taken |
| 4.6 | a window delays a D reset bill (516c) | window's end for every reset and auction (A10, A16) |
| 4.7 | `declare`: with auctions on a high value is never moved down; with them off (`annual`) it moves down and refunds; no corrective no-bid | basis moves to a lower bid with no refund (3.3) |
| 4.2 | - | a part of a holding may move (1.6) |
| 4.8 | `death_waiver` default `none` | any reset within grace (3.5) |
| 4.6, 4.7 | `forced_lien`: a council option in the code, not in WDT.md | no rule here; death tax comes from the estate (3.10) |

### 4.2 Which change aggregates, and the holder rule each needs [model]
No size below is measured.

| Behaviour | Expected to move | Model it? | Holder rule **[model]** (an input, not a prediction) |
|---|---|---|---|
| Refunds reduce B and D liens | cash refunds, lien balance | yes, small | none |
| D and corrective bills not windowed | timing of receipts | yes, small | none |
| B → D move | timing of receipts; death bills | yes: B is the larger non-fungible share | a share of B holdings moves at each window, declaring the previous record |
| D sale | earlier D receipts; matters most with `route_d_resets death` | yes | a share of each D holding is sold each year at the true value; the cash joins other wealth |
| Lien due at sale | lien balance, receipts | yes, with a B sale share | the same, for B |
| A ↔ C, D → B | form of payment and refund; nothing else while declared values are true | later, with declarations | a share moving each window, with a declared ratio on C and D |
| Private loan, facility | the fund is paid at once; the holder carries a debt | not until 11.2 is settled | a share of B bills borrowed |
| Voluntary auction | as hard reset | no new behaviour | `hard5` |
| Gift of a D asset | not separately visible | no | - |

### 4.3 Smallest build order
Each is a lever, off by default, with off equal to today byte for byte.
1. `lien_refunds_routes`: any refund first reduces the B and forced D liens.
2. Nothing for D bills under windows: A10 and A11 put them at the window's end, as the code does. Soft resets the same (A16).
3. `route_b_to_d_share`: the share of B holdings moving to D each window; needs `route_d_timing reset`.
4. `route_d_sale_share`: the share of D sold each year, billed at the window's end, and the same for B with a lien falling due.
5. Later: A ↔ C and D → B with declarations; borrowing once the facility is designed.

Item 1 is a fix, already in brief 534c. The rest is drafted as brief 536c. Items 3 and 4 need the line to carry value moving between routes with its basis, the one new mechanism.

## 5. Rulings (author, 2026-12-27)

| # | Question | Ruling |
|---|---|---|
| A1 | Whose rules take the bill or refund at the window of a move? | The new route's. |
| A2 | What is the declaration on entering D? | A soft reset. |
| A3 | Lien interest? | At the fund's return, part of the bill. |
| A4 | Which events make a lien due? | Any realised price, and death. |
| A5 | Is cancelling a lien by refund limited by cap and floor? | No. |
| A6 | Value of unsold shares after their owner leaves C? | The figure per share on the same submission. |
| A7 | May part of a holding change route? | Yes. The declared share follows its route; nothing tracks the whole asset. |
| A8 | Can a move to D undo a B bill already assessed? | No. |
| A9 | When is a D sale's bill due? | At the window's end. "D keeps its own events" means only that no valuation is needed each window. |
| A10 | Voluntary auction and hard reset: one event? | One, treated alike and assessed at the window's end, sold or kept. |
| A11 | When is a raising corrective auction's bill due? | At the window's end. |
| A12 | May an owner who keeps the asset after an auction use the Route B choices? | Yes. |
| A13 | Basis after a lower bid or no bid in a corrective auction? | Moved to the lower figure, with no refund: the cost of overstating. |
| A14 | Gift of a D asset? | A reset at the figure the two sides agree. |
| A15 | Does one part's price set the other parts'? | No; it prices that share only. |
| A16 | When does a reset take effect? | A soft reset is a declaration on assessment day. A hard reset needs an auction, at any time of year; its figure is the basis on the next assessment, and a sale's cash appears there. |
