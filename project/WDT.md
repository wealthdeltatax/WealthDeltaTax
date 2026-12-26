# The Wealth Delta Tax: what it is doing

**Draft 4, 26 December 2026.** A structure for future papers, with the author's corrections of draft 1 (OA-20261226-06 to -08). Built from recent rulings and briefs; the legacy papers are not used as a source. Correct by point number. It takes over from the loose project documents once the author says it is right.

Marks: **[council]** a setting the council holds, **[model]** an assumption made so the model can run, **[testing]** under study, **[open]** not decided.

## 1. What it is for
1.1 Tax changes in net worth. When a change is assessed and settled depends on the assessment window and the asset's route.
1.2 Use what it raises to build a fund, then retire today's taxes.
1.3 Progressive on changes, with no one-off levy on existing wealth. The author's view is that spreading wealth steadily beats sharp redistribution; the mechanism does not guarantee it.
1.4 Success is the good that reaches households as taxes are retired, weighed against how far replacement gets and what the fund or its backstop risks.

## 2. Principles
2.1 The calculation is mechanical and reads no intent. Dishonest behaviour still exists as a concern: what matters is behaviour that makes a taxpayer richer at the state's expense.
2.2 Each assessment uses the previous assessment record and the current submission to calculate the change in net worth. Historical assessment records are preserved in an encrypted, authenticated form controlled by the taxpayer, with independent backup and recovery arrangements. The administrator authenticates what was submitted, but does not need routine access to the underlying history. Disclosure may be required by a body with appropriate jurisdiction, such as during a fraud investigation. Historical tax rates paid are not used in the calculation.
2.3 No way of declaring should be the winning one across holdings and futures. Some holders gain in some futures.
2.4 Judged against today's system, not against a perfect tax.
2.5 Fund units give their holders a stake in the fund's health. The alignment is partial: not everyone holds them.
2.6 Detection costs money and trust, and either side can use it strategically.
2.7 A taxpayer can be rich in assets and short of cash. Not being able to pay at once is not being poor.

## 3. Base, threshold, rate and windows
3.1 The base is the change in net worth. Existing debts, unpaid liens among them, reduce it. The bill being assessed is not deducted first. WDT payments and refunds are left out of the change.
3.2 A gift or inheritance is a rise for the recipient, who is taxed, and a fall for the giver, who is refunded under the usual rules. Spouses included. Splitting among several recipients lowers the tax, and that is wanted. The result is a heavier charge on inheritance than today's, on purpose.
3.3 Rate. The entry rate is **[council]**; 4% is the model's illustration and a coherent policy suggestion. The ceiling is **[open]**; 50, 70 and 90% have been tried.
3.4 **[open]** How a change is rated: the area under the marginal-rate curve between old and new net worth, or the whole change at the new wealth's rate (end-point). Area brings an honest round trip back to where it started. End-point keeps qualities the author values. **[testing]**
3.5 Threshold: half the median house price per adult (about £150,000). **[council]** may start it higher and bring it down.
3.6 No bill or lien takes net worth below the threshold; the rest is written off. While net worth is below it, nothing is assessed; if it rises above, assessment resumes at the next window. **[open]** watching people near the threshold without charging them.
3.7 A household elects one window of 1, 2, 3, 5 or 7 years for its whole portfolio, annual by default. The change is assessed and settled at the window's end, at the rate read there. Route D keeps its own events. **[open]** any charge or premium for longer windows.

## 4. Valuation, routes and payment
4.1 Two yes-or-no questions place an asset at each assessment. Is it fungible? Does the owner accept an independent, competitively tendered professional valuation, or declare their own value?

| | accepts the professional value | declares their own |
|---|---|---|
| **fungible** | Route A | Route C |
| **non-fungible** | Route B | Route D |

4.2 An asset may change route at any window, with no history carried from the old one; the difference in value simply enters the change in net worth. If no professional valuation can be produced, the asset cannot use Route A or B.
4.3 Route A is paid in cash, from the asset if wished.
4.4 Route B bills: the taxpayer chooses how to find the money, cash for preference. Sell the asset; take a lien until a price is realised; borrow privately; or borrow from a state liquidity facility against it. Separately, at an assessment window any non-fungible asset may move to Route D: the owner declares their own value and settles under Route D when a price is realised (4.6).
4.5 Route C is paid in shares, which are then gone. It can be auctioned; a part sale values the whole holding.
4.6 Route D carries a basis. A bill arises when a price is realised: a sale, an auction (even if the owner keeps the asset), a soft or hard reset, or death. A voluntary reset bill is due at once.
4.7 A corrective auction that raises a value makes tax due; one that lowers it refunds nothing.
4.8 Death forces an auction of unreset Route D assets. A reset within a council grace period avoids it. A reset at an old high value can cost the holder; a hard reset and gifts are other choices, so this is a trade-off, not a fault.
4.9 Pensions are inside the base; tax they cannot pay is a lien.
4.10 A state liquidity facility is still being designed. **[council]** its price, likely the time value; default ends in liquidation under bankruptcy rules; funded from L or a separate ring-fenced fund that can fail alone; its loan counts as debt.

## 5. Refunds
5.1 A fall in net worth is refunded, within the cap, the floor and the route's rules. Liens are reduced first.
5.2 A and B choose cash or units. C gets units. D chooses after a sale, hard reset or death auction, and gets units after a soft reset.
5.3 Cap: refunds never exceed what the fund received from that person. For Route C, shares not yet sold count at the lower of their value when received and at the refund.
5.4 Floor: the fund keeps at least F(current net worth + tax paid and not refunded) - F(start), F being the area under the marginal-rate curve and start the earlier low.

## 6. The fund
6.1 Two reserves. The short one (S) is liquid, earns a safe rate and is for refunds only. The long one (L) is invested, tops up S, and pays toward retired taxes.
6.2 S is set at six times the reserve unit A. **[model]** A is the five-year average of positive net receipts.
6.3 A fund needs something to start with. **[model]** a government loan of 5% of GDP, held back from releases until repaid. Private loans, grants, donations or a one-off tax would also do; the real choice is **[open]**.
6.4 The fund sells what it receives under its own mandate, and may try to sell into a hot market.
6.5 Growth for its own sake is not the goal, though size may be needed.

## 7. Fund units
7.1 A claim on L only. Each assessment day, after the year's return and before its tax, refunds and releases, the price is struck: L's net assets over the number of units.
7.2 Fixed supply, splittable; new issue needs a vote of holders. The state starts with all of them.
7.3 A unit pays WDT (no other tax) at once, at the official price.
7.4 Cash redemption comes after a vesting period **[council]**, from L only, and waits if L cannot pay. S does not back it.
7.5 The market price is its own. When it is below the official price, using units to pay WDT gives a reason to buy them. After vesting, redemption can hold down a premium, for holders L can pay. Both effects are conditional: neither pegs the price, and discounts remain possible.
7.6 Units count in net worth.
7.7 They are both an investment in L and a form of refund that spares the fund's cash. How many take them matters a lot for its safety. **[testing]** what would encourage it.

## 8. The council
8.1 Modelled levers: the fund target, the pace of retiring taxes, rates, the threshold and the reserve settings, with a fixed order of retirement. **[open]** which of these the constitution actually gives it.
8.2 Policy now selected in the model: cut as fast as the fund allows, toward a fund that can carry the finished plan, holding 40 to 80 years of runway.
8.3 Responses to strain in the model: pause, lower the threshold, raise the rate, raise the levy, reinstate a tax.

## 9. Replacing today's taxes
9.1 First six: corporation tax, council tax, business rates, capital gains tax, inheritance tax, stamp duties.
9.2 Then, if the fund allows: income tax, National Insurance, VAT.
9.3 Refund shortfalls, and any borrowing to cover them, are measured and kept small; an unpaid refund is an outcome, not a single definition of failure. A tax not retired after 300 years is not a breach.
9.4 **Under development:** a corporate levy on listed companies' gains, credited to UK holders against their WDT, with separate treatment of holdings abroad.

## 10. Accepted residuals
10.1 Holding an old declared value: the same tax later, with no interest. The state cannot tell hidden growth from none.
10.2 Declaring high at the starting (grandfathered) valuation: a concession to existing wealth, regulated only by valuation standards. It puts the holder higher up the rate curve. A holder who keeps to the high figure can also shelter later growth up to it. Two separate tests show it:
- 512c (hand case, Route C): declared at double at the opening and every year after, on an asset rising steadily from £10m to £20m, then sold. The holder ends £5.35m better off than declaring truly, with no loss of value, but £1.13m worse off discounted at 4.74%: the tax is paid early and comes back late.
- 506c (grandfathered control, end-point rule): the largest final wealth at death across the declarations tried is about 29% above honest, at five times the true value. It is not a present-value figure, nor the effect of a small error.

## 11. Open
11.1 Area or end-point (3.4); the rate ceiling (3.3); window charges (3.7); the start-up source (6.3).
11.2 The liquidity facility (4.10).
11.3 A time charge on corrective auctions.
11.4 Units for other government bills.
11.5 How heavily each decile is affected against today.
11.6 Not yet covered: leaving the country, trusts and charities, how the council is constituted, the valuation profession's rules, pilot and launch.

## 12. Where the model differs today
| Point | Model |
|---|---|
| Area rule, new refunds and cap, lien rules, Route D timing | built, off by default until the full rerun (508c) |
| Route C auction | not in the population runs; a check rate stands in |
| Windows | only the timing of cash changes; household wealth does not feel the deferral |
| Unit take-up | assumed, not predicted |
| Unit market price | not modelled; the rerun tests discounts; no redemption queue beyond deferral |
| Liquidity facility | not modelled |
| Start-up loan | a model assumption |
| Corporate levy | a flat yield unless switched |
| Households | representative groups, not people |
