# The mechanism as now ruled: routes, refunds, liens and fund units

The current design where it has moved past the legacy papers, which are not edited. Rulings and their dates are in `project/decisions.md`; update this page when a ruling changes. "Model" says what is built; defaults are unchanged unless said.

## Assessment
- Tax on the change in net worth as the area under the marginal-rate curve across the change: **open** against the end-point rule, which the author values too (26 December; 510c, 508c); built (505c), the model's default is unchanged. WDT payments and refunds are left out of the change.
- No WDT bill takes net worth below the threshold; the rest is written off (built, off, 500c).

- An assessment uses the last assessment and this year's figures. Carried totals (tax paid and not refunded, starting value, what the fund received) travel with the last assessment (guru's reading).

## Self-declared routes
- **Route C** is taxed in shares. Shares paid are gone: sold or moved under the fund's mandate, never returned. It can be auctioned like Route D, a part sale setting the value of the whole holding (author, 25 December; the paper says otherwise; not in the population model).
- **Route D** carries only a basis. Self-values each window create no bill. A bill arises at a sale, a soft or hard reset, a flagged auction or death, and a voluntary reset bill is due at once (built, off, 500c).
- **Corrective auction:** a rise makes tax due that year and sets a new basis. A council time charge on it is optional and uncalibrated.
- **Gifts and inheritances** are a rise in the recipient's wealth and are taxed; the giver is refunded for the fall (author, 26 December).
- **Death** forces an auction of unreset Route D assets; a hard or soft reset within a council grace period avoids it. A lien on a forced reset is a council option.

## Liens
- All existing debts, unpaid Route B liens (the pension lien is one) among them, reduce net worth. The bill being assessed is not subtracted first. Refunds reduce a lien first.

## Refunds (built, off, 499c)
- The form follows how the value was established. Route A and B holders choose cash or units. Route C is refunded in units only.
- Route D: after a sale, a hard reset or a death auction, the holder chooses; after a soft reset, units only (not yet built, 507c; 499c pays all of D in units). A corrective auction that lowers a value refunds nothing.
- **Cap:** never more than the fund received from that holder; shares count at their value when received, and unsold shares at the lower of that and their value now (author, 26 December; a lever, off).
- **Floor:** the fund keeps at least F(wealth + tax paid and not refunded) - F(start), F the area under the rate curve.
- **Start:** the earlier low (of declared wealth plus what the fund holds).

## Fund units (507c builds the fund's side)
- A claim on the **long reserve L only**: priced at L's net assets over supply, redeemed only from L, never from the short reserve S.
- The price is struck on assessment day, after the year's return and before its tax, refunds and release.
- A fixed supply, splittable; new issuance takes a vote of unit holders, apart from the council. The state holds all units at the start; its running out is the fund failing.
- Units pay WDT bills only (author, 26 December), not other taxes; wider use is an open idea.
- Units pay tax at the unit price at once. Redemption for cash waits for a council vesting period and is deferred, and counted, if L cannot pay. Units count in the holder's net worth.
- The market price is left to the market (509r, later).
- **Model assumption** (not a required part of the design): the fund starts with a loan the government owes, paid in as capital; its cost counts against tax relief. Its size is 5% of GDP (author, 26 December), term as 507c swept it; fund top-ups and surplus releases keep back what is unrepaid.

## Known residuals
Accepted, so not to be argued again without new evidence. The author has made this case several times.

**Holding an old declared value (self-declared assets).** An owner keeps declaring the old figure and pays on the whole rise at sale, reset or death: the same tax, later, with no interest (502c: worth 34% of it over ten years, 74% over thirty, at 4.74%).

- The state cannot tell an asset that has not grown from one whose growth is hidden, and a rule against the second would hit the first.
- The owner can use only the declared figure in the open: the register shows it to lenders and counterparties, it reads as a poor investment, and borrowing far above it is a signal for a valuation flag (the check of last resort).
- Cash and other observable returns are taxed as usual.
- It takes an owner who does not need the balance sheet to grow, does not use the asset's full value for credit, and can wait decades, with no assurance the value will still be there.
- The full tax is collected in the end; today a capital gain held to death is never taxed.
- **The case to watch:** a wealthy holder with liquid wealth elsewhere who leaves a long-held, unborrowed family company, estate or collection flat. How many large holdings look like that is unknown.

The corrective auction's optional council time charge stands as ruled; no charge is added for late declaration as such.

**Declaring high at the grandfathered opening.** A high opening value lowers later tax (506c: up to 29% more at death in the two central scenarios). Only conventional valuation standards regulate it. Accepted (author, 26 December) as the price of bringing existing wealth in during bootstrapping.
