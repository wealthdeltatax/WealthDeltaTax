# Route moves: route changes, Route B payment, Route D events

Brief 527g. Design only. Rules cite `project/WDT.md` by point; a case it does not settle is marked **[A*n*]** and listed in section 5 with a recommendation. Until the author rules, the text shows the recommendation.

## 0. Conventions

**Examples.** Amounts in £m. One holder whose listed asset is all their net worth, unless said. Study schedule (threshold 0.15, entry 4%, ceiling 90%, `logistic_ln`) under the **area rule**; 3.4 is open, and under end-point the amounts differ but not the steps. F(W) is the area under the rate to W: F(6) 2.346, F(8) 3.577, F(9) 4.229, F(10) 4.901, F(12) 6.292, F(14) 7.734. "Paid" is tax paid and not refunded; "start" is the floor's earlier low (5.4). A refund is the least of what is owed, paid (5.3) and paid - max(F(net worth + paid) - F(start), 0) (5.4, as `kernel.assess` reads it).

**One balance sheet.** The bill or refund is on the change in the whole net worth (3.1), at the rate read on the whole. A route decides only the valuation, when a change is billed, and the form of payment or refund.

## 1. Route change at a window (4.2)

**Which changes exist.** Fungibility is a fact about the asset; only the valuation answer is the owner's (4.1). So a holder can move **A ↔ C** or **B ↔ D**, nothing else. An asset for which no professional valuation can be produced must be on C (fungible) or D (4.2), by the same rules as a chosen move.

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
4.4 allows any non-fungible asset to move to D at a window, settling when a price is realised. **[A2]** The entry declaration is treated as a soft reset: it is the new basis, the difference from the record is billed or refunded at once (4.6), a refund is in units (5.2), and it starts the death grace period (4.8).
Record 10, professional value now 12, paid 1.324 (start 8).
- Declares 10: nothing is due now; basis 10. The rise to 12 is taxed when a price is realised, with no interest (10.1).
- Declares 12: bill 1.391, due at once; basis 12.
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
**[A7]** A holding changes route whole, as a part sale values it whole (4.5).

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
- **Due [A4]:** when a price for the asset is realised: sale, auction, hard reset, or death (from the estate, 3.10). Not at a soft reset or a route change, which produce no price. A sale of part pays the lien from the proceeds as far as they go. After a gift of the asset the lien stays the giver's debt and falls due then.
- **Interest [A3]:** at the fund's return, counted as part of the WDT bill, so left out of the change.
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

## 5. Questions for the author

| # | Question | Options | Recommendation and why |
|---|---|---|---|
| A1 | At the window of a move, whose rules take the bill or refund: old route or new? | old; **new** | New. The submission elects it, and no history of the old route is needed (4.2). It does let a C holder who moves to A take that window's refund in cash. |
| A2 | What is the declaration on entering D? | **a soft reset**; the basis stays the old record and nothing arises until a price | Soft reset. One rule for every self-declared figure. Declaring the old record gives the second option anyway. |
| A3 | Does a lien carry interest, and is it part of the bill or an ordinary cost? | none; **fund's return, part of the bill**; fund's return, a refundable cost | Fund's return, as a longer window does (3.7). A free lien would leave the facility unused (4.10 prices it at about the time value). Against it: a move to D defers free (10.1), so an owner who expects to avoid a death auction will move instead. The model's central rate is 0. |
| A4 | Which events make a lien due? | **any realised price and death**; also soft resets; sale only | A price is what 4.4 names. A soft reset is only a declaration. |
| A5 | Is cancelling a lien by refund limited by the cap and floor? | **no**; yes | No: no money moves, and a lien could otherwise never be cancelled for someone who has paid nothing. The code agrees. |
| A6 | Which value are unsold shares counted at after their owner leaves C? | **the figure per share on the same submission**; the fund's own mark | The submission: 5.3's "at the refund" with no new valuation. |
| A7 | May part of one holding change route? | **no**; yes | No, as 4.5 values a part sale over the whole. |
| A8 | Can a move to D undo a B bill already assessed? | **no**; yes | No. A bill once assessed is a debt (3.1). |
