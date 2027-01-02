# The Wealth Delta Tax: what it is doing

**Baseline, 26 December 2026.** A structure for future papers, with the author's corrections of draft 1 (OA-20261226-06 to -08). Built from recent rulings and briefs; the legacy papers are not used as a source. Where a line points to one by its short name, that is where the topic is described until the new papers replace it. Correct by point number. The author took it as the baseline on 26 December; it takes over from the loose project documents.

Marks: **[council]** a setting the council holds, **[model]** an assumption made so the model can run, **[testing]** under study, **[open]** not decided.

## 1. What it is for
1.1 Tax changes in net worth. When a change is assessed and settled depends on the assessment window and the asset's route.
1.2 Use what it raises to build a fund, then retire today's taxes.
1.3 Progressive on changes. The tax has no one-off levy on existing wealth; one could be considered to start the fund (6.3). The author's view is that spreading wealth steadily beats sharp redistribution; the mechanism does not guarantee it.
1.4 Success is the good that reaches households as taxes are retired, weighed against how far replacement gets and what the fund or its backstop risks.

## 2. Principles
2.1 The calculation is mechanical and reads no intent. Dishonest behaviour still exists as a concern: what matters is behaviour that makes a taxpayer richer at the state's expense.
2.2 Each assessment uses the previous assessment record and the current submission to calculate the change in net worth. Historical assessment records are preserved in an encrypted, authenticated form controlled by the taxpayer, with independent backup and recovery arrangements. The administrator authenticates what was submitted, but does not need routine access to the underlying history. Disclosure may be required by a body with appropriate jurisdiction, such as during a fraud investigation. Historical tax rates paid are not used in the calculation. Every transfer or sale of an asset is also recorded privately in a ledger, both sides, as it happens, so an asset moved between assessment dates stays traceable; access is as for the assessment records.
2.3 No way of declaring should be the winning one across holdings and futures. Some holders gain in some futures.
2.4 Judged against today's system, not against a perfect tax.
2.5 Fund units give their holders a stake in the fund's health. The alignment is partial: not everyone holds them.
2.6 Detection costs money and trust, and either side can use it strategically.
2.7 A taxpayer can be rich in assets and short of cash. Not being able to pay at once is not being poor.

## 3. Base, threshold, rate and windows
3.1 The base is the change in net worth. Existing debts, unpaid liens among them, reduce it. The bill being assessed is not deducted first. WDT payments and refunds are left out of the change.
3.2 A gift or inheritance is a rise for the recipient, who is taxed, and, for a gift in life, a fall for the giver, who is refunded under the usual rules. An estate passing at death is not a fall that is refunded (3.10). Spouses included. Splitting among several recipients lowers the tax, and that is wanted. The result is a heavier charge on inheritance than today's, on purpose. Much of what death forces (3.10) can be avoided by giving before death at times that suit the family.
3.3 Rate. The entry rate is **[council]**; 4% is the model's illustration and a coherent policy suggestion. The ceiling is **[council]**; 90% is the illustration, 50 and 70% have also been tried. The shape of the rate curve and its steepness are **[council]** too; a shape may later be derived from logic.
3.4 **[open]** How a change is rated: the area under the marginal-rate curve between old and new net worth, or the whole change at the new wealth's rate (end-point). Area brings an honest round trip back to where it started. End-point keeps qualities the author values. **[testing]** A third rule, peak (a fall is rated at the wealth it fell from), is also under study (563c).
3.5 Threshold. Its level, path and index are **[council]**. Theory sets no lower floor: it goes where the spread of wealth and the sharing of the burden put it, and can fall as wealth evens out. The author's judgement for today's spread is half the median house price per adult (about £150,000), a couple's shares in a median home owned outright, so that only those with a secure home pay. The council may start higher and bring it down.
3.6 No bill or lien takes net worth below the threshold; the rest is written off. While net worth is below it, nothing is assessed; if it rises above, assessment resumes at the next window. A zone below the threshold is likely to be watched, with reporting enforced there, to find anyone who could cross it. **[open]** how wide the zone is and what is reported.
3.7 A household elects one window of 1, 2, 3, 5 or 7 years (fixed by the constitution; the longer lengths are prime, so window ends coincide less often) for its whole portfolio, annual by default. The change is assessed and settled at the window's end, at the rate read there. Route D needs no valuation each window; its events are assessed at the window's end (4.6). A longer window carries interest at the fund's return on what is delayed, bills and refunds alike, and no extra levy.
3.8 Leaving the country is covered in CLOSE. Its closure bonds stand (4.10).
3.9 Trusts, charities and other controlled wealth: whoever can control it carries it in their net worth; a share nobody accepts pays a flat maximum rate on rises, with no refunds, as for an unattributed foreign holder (`project/WDT-attribution.md`). Refunds go only to people.
3.10 Death. The whole estate is valued at the next assessment cycle; the heirs may have that cycle brought forward to the nearest year. The deceased's final net worth is calculated, then all their tax, which is taken from the estate, the estate's manager selling or borrowing as they see fit. The rest is split as the will says. Each heir's change in net worth is calculated on that day and billed, with the normal settlement rules. The passing of the estate itself refunds nothing. A refund due to the deceased from that final valuation is added to what the heirs split, and taxed with it. While an estate is in long dispute the next assessment can be delayed, the assets frozen meanwhile, under the ordinary legal rules.

## 4. Valuation, routes and payment
4.1 Two yes-or-no questions place an asset at each assessment. Is it fungible? Does the owner accept an independent, competitively tendered professional valuation, or declare their own value?

| | accepts the professional value | declares their own |
|---|---|---|
| **fungible** | Route A | Route C |
| **non-fungible** | Route B | Route D |

4.2 An asset may change route at any window, with no history carried from the old one; the difference in value simply enters the change in net worth, under the new route's rules. Entering D is a soft reset. Part of an asset may follow its own route (`model-specs/route-moves.md`). If no professional valuation can be produced, the asset cannot use Route A or B.
4.3 Route A is paid in cash, from the asset if wished.
4.4 Route B bills: the taxpayer chooses how to find the money, cash for preference. Sell the asset; take a state lien (4.10); or borrow privately. Separately, at an assessment window any non-fungible asset may move to Route D: the owner declares their own value and settles under Route D when a price is realised (4.6).
4.5 Route C is paid in shares, which are then gone. It can be auctioned; a part sale values the whole holding.
4.6 Route D carries a basis. A bill arises when a price is realised: a sale, an auction (even if the owner keeps the asset), a soft or hard reset, or death. A sale, auction or hard reset is assessed at the window's end, and a soft reset is a declaration made on assessment day, so nothing short of death is billed before a window's end. A gift is a reset at the figure giver and recipient agree.
4.7 A corrective auction that raises a value makes tax due; one that lowers it refunds nothing and moves the basis down. It is government-backed and run by three Valuation Bodies. They name no correct figure and none sees the declared value; only the Administrator compares. One body seals an estimate. If it differs from the declaration by more than the margin, the other two estimate the asset without being told of the declaration, the first estimate or the flag. Only if both also differ by the margin, in the same direction, is the auction called; its price settles the value. A flag is not a finding of dishonesty. The correction is taxed as a new change: the declared figure, once assessed, is the basis, and earlier bases play no part. Under end-point the change from that basis to the price is rated at the new net worth, and the earlier rise keeps the rate it was charged. A declared figure, however old, is judged against the value predicted today: one that was honest when made and has since gone stale is then a misdeclaration, and the normal rules apply. There may be as many Valuation Bodies as is practical. Each is ideally a black box with its own institutional culture; they share results, and an asset's checks rotate among them (a design requirement still to be detailed). The chance of a look rises with the time since the last declaration. A new figure is looked at as if it were a year old. A lender's valuation is public record and the bodies may use it; borrowing itself sets no price. The opening declaration, made once and in public, gets closer scrutiny and a lower margin, whether the wealth is there at the start or enters later (from abroad, or by crossing the threshold). If the price falls within the margin that triggered the call (1σ at entry, 2σ later) of the declared value, the auction has disproved the bodies and the state pays its cost; otherwise the owner does. The new basis and any tax stand either way. Third parties bid. A bid below the declared value is a valid value: the owner may keep the asset at the new lower figure or take the sale, with no refund either way. The corrective auction is meant to be rare, ideally unused; the auction facility also serves hard resets and the wider valuation system. The **[council]** holds the auction margins and the fee schedule; fees recover cost only, and a change applies only to later declarations. Many estimates that are somewhat wrong are accepted. An auction that draws no bid means the asset is worth nothing. The council may add a time charge; it is set at zero. Bidding and results: `project/WDT-auctions.md`.
4.8 Death forces an auction of unreset Route D assets. A reset within a council grace period avoids it. A move to Route D (4.4) is such a reset: soft with the self-declaration at the transition window, or hard by an owner-directed auction. A reset at an old high value can cost the holder; a hard reset and gifts are other choices, so this is a trade-off, not a fault.
4.9 Pensions are inside the base; tax they cannot pay is a lien.
4.10 The state offers credit through one liquidity facility: liens, closure bonds and liquidity loans. Loans are open to companies and individuals; **[open]** their terms, to be reasoned out in the papers. They are not modelled. The rest of this point is the lien. It is optional, and private lenders compete with it. It covers the whole of a cash bill on a non-fungible asset the holder keeps (Route B; Route D after a kept auction or a reset), with the asset as collateral and no loan-to-value test. It carries the fund's return. It has no term: refunds reduce it before any cash or units are paid, the holder may repay at any time, and it is repaid at once when the asset changes owner, death included. Leaving the country closes the position, so the lien is settled then, and closure bonds let the holder leave before settlement completes (3.8). A kept auction or a reset does not make it due. There are no margin calls and no limit on the total; 3.6 applies. It counts as debt, and default on an amount due goes to bankruptcy rules, except the pension lien, which reaches the pension only: any shortfall is written off. Liens and closure bonds sit in one separate ring-fenced fund that can fail alone, to be better defined by experts.
4.11 The valuation profession's rules are covered in VAL.
4.12 The public valuation register is kept, though the tax no longer needs it to function.

## 5. Refunds
5.1 A fall in net worth is refunded, within the cap, the floor and the route's rules. The basis falls by the whole fall, even where those limit the refund. Liens are reduced first; cancelling a lien is not limited by the cap or floor.
5.2 A and B choose cash or units. C gets units. D chooses after a sale, hard reset or death auction, and gets units after a soft reset. If units have no price (L empty), the refund is paid in cash under the same cap.
5.3 Cap: refunds never exceed what the fund received from that person. For Route C, shares not yet sold count at the lower of their value when received and at the refund. A unit that pays a bill at a premium raises that cap only by what the unit is worth.
5.4 Floor: the fund keeps at least F(current net worth + tax paid and not refunded) - F(start), F being the area under the marginal-rate curve and start the earlier low.

## 6. The fund
6.1 Two reserves. The short one (S) is liquid, earns a safe rate and is for refunds only. The long one (L) is invested, tops up S, and pays toward retired taxes.
6.2 S is set at six times the reserve unit A. **[model]** A is the five-year average of positive net receipts.
6.3 A fund needs something to start with. A government loan, private loans, grants, donations or a one-off levy could provide it, alone or together; **[council]** chooses. **[model]** a government loan of 5% of GDP, held back from releases until repaid.
6.4 The fund sells what it receives under its own mandate, and may try to sell into a hot market.
6.5 Growth for its own sake is not the goal, though size may be needed.

## 7. Fund units
7.1 A claim on L only. Each assessment day, after the year's return and before its tax, refunds and releases, the price is struck: L's net assets over the number of units.
7.2 Fixed supply, splittable; new issue needs a vote of holders. A split is made by the Custodian with the support of a majority of holders by vote. Every issued unit carries a vote; unissued units carry none until issued. The state starts with all of them.
7.3 A unit pays WDT (no other tax) at once, at the official price.
7.4 Cash redemption comes after a vesting period **[council]**, from L only, and waits if L cannot pay. S does not back it.
7.5 The market price is its own. When it is below the official price, using units to pay WDT gives a reason to buy them. After vesting, redemption can hold down a premium, for holders L can pay. Both effects are conditional: neither pegs the price, and discounts remain possible.
7.6 Units count in net worth.
7.7 They are both an investment in L and a form of refund that spares the fund's cash. How many take them matters a lot for its safety. **[testing]** what would encourage it.

## 8. The council
8.1 Modelled levers: the fund target, the pace of retiring taxes, rates, the threshold and the reserve settings, with a fixed order of retirement. The **[council]** sets: the entry rate, ceiling, rate-curve shape and steepness; the threshold, its starting level, path and index; fund target, reserves, fund cap and release; the remit of the fund, its solvency floor and what a breach triggers; the pace of retiring taxes and when a step opens or reverses; vesting period; levy rates, the foreign holder rate included; auction margins, fees and time charge; closure bond sizing; the death grace period; the forfeiture award; whether inflation is taxed; how the fund starts. The constitution fixes: the base, routes, window lengths, refund cap and floor, rating rule (3.4), order of retirement, that net revenue goes to retiring taxes, that reserves do not retire public debt, and that a pension lien is netted from the pension before assessment. The Custodian holds drawdown conditions, stress tests, sales and the portfolio mix. The full list: `project/council-powers.md`.
8.2 Policy now selected in the model: cut as fast as the fund allows, toward a fund that can carry the finished plan, holding 40 to 80 years of runway.
8.3 Responses to strain in the model: pause, lower the threshold, raise the rate, raise the levy, reinstate a tax.
8.4 How the council is constituted is covered in GOV. The three chambers and the executive bodies stand. The council is formed first and then writes the WDT's constitution: all three chambers must want the tax, and nobody is forced into a system made without them.

## 9. Replacing today's taxes
9.1 First six: corporation tax, council tax, business rates, capital gains tax, inheritance tax, stamp duties.
9.2 Then, if the fund allows: income tax, National Insurance, VAT.
9.3 Refund shortfalls, and any borrowing to cover them, are measured and kept small; an unpaid refund is an outcome, not a single definition of failure. A tax not retired after 300 years is not a breach. A fund that runs out of units or of cash is a management failure.
9.4 **Under development:** a corporate levy on listed companies' gains, credited to UK holders against their WDT, with separate treatment of holdings abroad. It collects and attributes the holders' tax; it is not sized to replace corporation tax. Its rates, the foreign rate included, and its pace are council settings, shown as sensitivities. The default phases it in as corporation tax and business rates retire. Unlisted companies are taxed through their owners (9.6).
9.5 The pilot and launch are covered in PHASE1.
9.6 Unlisted companies, however owned: every company incorporated or doing business here, on its UK business, is carried by a beneficial owner, who holds it as any asset (4.1); a resident nominee is taxed as the holder. An identified outside owner pays the flat foreign rate, set by the council as for listed companies, with no refunds. Chains end at the last identified holder. A share nobody takes on pays the maximum rate on rises, as a company liability (3.9), on a professional value; if it is auctioned and nobody decides, it is sold to the highest bidder, which any owner prevents by declaring. A foreign company with no UK link is out of reach.

## 10. Accepted residuals
10.1 A Route D holder may declare once and hold the figure. The tax then comes later, with no interest, and the state cannot tell hidden growth from none. The deferral lasts only while the figure stays believable: it is judged against today's value, and the older it is, the likelier a look (4.7).
10.2 Declaring high at the starting (grandfathered) valuation: a concession to existing wealth. The author counts the tested cases as extreme and as what the independent valuation bodies are there to catch; a check that lowers a figure refunds nothing. It puts the holder higher up the rate curve. With the entry check, declaring high once still pays: in present value about 1.5% of opening value for property, 5% for private companies and 6 to 8% for art and other, and the state loses about as much (543c, single holders, assumed valuation errors). Accepted (author, 2026-12-31). The bounds, with V the true opening value, D the declared one, V_T the later true value, F(W) the area under the rate curve and τ_max the ceiling:

- **Most that can be sheltered:** G = F(M) − F(V), where M is V_T held between V and D. So G is never more than F(D) − F(V), never more than the honest bill F(V_T) − F(V), and never more than τ_max × (M − V).
- **Nothing is gained** if the asset does not rise.
- **All growth is sheltered** once D is at least V_T. Declaring higher still adds nothing.
- **Cost:** while the high figure stands, a gain Δ on other wealth O is taxed as F(O+D+Δ) − F(O+D) instead of F(O+V+Δ) − F(O+V). The extra is never more than Δ × (τ_max − τ(O+V)).

These are for a figure declared once and never reassessed, under the area rule, which pays nothing early, so G is a gain in present value too. Worked on the study schedule (4% entry, 90% ceiling), a £10m asset:

| Declared / true | 10 → 20: sheltered (honest bill £7.4m) | 10 → 100: sheltered (honest bill £75.0m) |
|---|---|---|
| 1.05 | £0.3m (5%) | £0.3m (under 1%) |
| 1.2 | £1.4m (19%) | £1.4m (2%) |
| 2 | £7.4m (all) | £7.4m (10%) |
| 5 | £7.4m (all) | £32.0m (43%) |
| 10 or more | £7.4m (all) | £75.0m (all) |

Declaring the high figure afresh every year does worse than this: tax is paid on it early and returned late. At double on 10 → 20 the holder ends £5.35m ahead but £1.13m behind discounted at 4.74% (512c, Route C). The largest model result, about 29% more final wealth at death at five times true, is 506c's grandfathered control under the end-point rule.

10.3 The WDT stops at the jurisdiction's edge. Profits paid out to outside owners are not a rise in anything the WDT holds and go untaxed by it; an outside owner who never sells may never be billed, or may hold a lien that never falls due. A government can tax payouts by its ordinary means.

## 11. Open
11.1 The rating rule: area, end-point or peak (3.4).
11.2 Closed: a lien on leaving the country (4.10).
11.3 How heavily each decile is affected against today: a household study follows the full rerun.
11.4 A holder near the threshold can declare low, stay under it and never meet an entry check. Not priced (543c). Kept as an unmodelled residual: near the threshold effective rates are very low, so the tax lost is small, and destroying wealth to stay under is no gain (author, 2027-01-01). The watched zone (3.6) is meant to find those who could cross.
11.5 Closed: unlisted companies with outside owners (9.6, 10.3).
11.6 Whether the tax applies to the cash change in wealth or the change after inflation is the council's decision; the sensitivity is to be shown.

## 12. Where the model differs today
| Point | Model |
|---|---|
| Area rule, new refunds and cap, lien rules, Route D timing | new refunds and cap, lien rules and Route D timing are defaults (554c, pull request 369); the area rule is built, off; the 5.4 floor exists only with unit refunds |
| Death (3.10) | the heir is taxed; a fall at the final valuation is refunded first; `estate_refund` (518c, on) also passes on a unit refund that paid the pension lien; no early assessment cycle or disputes |
| Route C and Route D auctions | no effect by default: declared values are true; `declaration` with `route_d_auctions on` makes Route D auctions act, upwards only (518c), and with `auction_fall` also down, with no refund (4.7; 534c, off by default); a no-bid is not modelled; Route C: no effect |
| Declaration checks (4.7) | not built |
| Route B move to D (4.4), Route D sale (4.6) | built, off by default (536c); a move starts the death grace period for the part moved (557c) |
| Other route changes (4.2), private borrowing (4.4), an owner-directed auction (4.6) | not built |
| Lien refunds (5.1) | any refund reduces a Route B or forced Route D lien first (`lien_refunds_routes`, on) |
| Threshold under end-point (3.6) | `settlement_floor` (519c, on): a bill stops at the threshold and the rest is written off |
| Units in net worth (7.6) | counted in tax, refunds, floor, payer counts and wealth records (519c); the threshold's index, the refund claim and the room at a lien's collection count them with `units_in_base` (534c, off by default) |
| Windows | only the timing of cash changes; unit refunds are not delayed; no interest is charged |
| Fund reserve (6.2) | six times A is set by the study driver; the register default is three |
| Selling what the fund receives (6.4) | the fund earns the market return and never sells shares |
| Unit take-up | assumed, not predicted; a set share of each bill is paid in units |
| Unit market price | not modelled; the rerun tests discounts; no redemption queue beyond deferral |
| Lien as the one state credit (4.10) | lien due dates not checked against 4.10 |
| Start-up loan | a model assumption |
| Watched zone below the threshold (3.6) | not modelled |
| Inflation | the model runs in real terms: inflation is not taxed |
| Corporate levy | flat by default; the policy runs charge it in full from year 1 while corporation tax is still collected |
| Households | representative groups, not people |
