# 510c: end-point and area side by side

Levers: `refund_form units` now runs under either `assessment_rule`; `refund_cap_shares` (`received` default, `lower`) with `refund_share_sale` (`never` default, or years). Hand cases: `hand.py` → `hand.md`. Population study: `run.py`, run 51911061050 (read-out below; `tables.md`). The first run, 51847627570, is discarded: its `area` cells ran under end-point because the driver did not set the rule.

## Readings taken
- **End-point floor:** the fund keeps (now + paid and not refunded − start) × tau(now + paid and not refunded), when positive. No hand case in `hand.md` fails it: units never leave the holder with less than today's refunds under end-point. It can only limit a refund.
- **Lower-of cap:** a refund uses up shares at what they count for when it is made; what is left counts at the lower of receipt and the value now. Counting refunds already made at their old value instead would refuse a holder, after one partial refund and a later fall, what today's share refunds pay back.
- **Cap and floor are two limits; the tighter binds.** Neither can raise a refund.
- **Sale after 0 years** is the cap at receipt (today's build): the proceeds are the value received.

## Hand cases
The table is in `hand.md`: 16 cases, both rules, four refund forms, today's capital gains tax and an annual wealth tax; a second table gives what reaches the heir, with today's inheritance tax.

- **End-point:** declaring double before a known fall loses in every form (before a fall, after a part sale, after spending or a gift).
- **Area, units with the cap at receipt:** the spike gains in all three (6.85 against 5.86; 7.83 against 7.24; 9.11 against 8.59), and a round trip 10, 100, 2 leaves the holder 16.6.
- **Area, lower-of cap:** the spike no longer gains, and the hand results are those of today's area refunds.
- **A round trip under end-point** (10, 100, 10) ends at 9.13: the refund is at the lower rate, and cap and floor cannot raise it.
- **Today's system** leaves the holder far more in every rising case, and nothing is charged at death.

## Today's system: sources
- Rates: higher rate 24%, annual exempt amount £3,000, 2026 to 2027 ([GOV.UK](https://www.gov.uk/capital-gains-tax/rates)).
- Losses carried forward ([GOV.UK](https://www.gov.uk/capital-gains-tax/losses)); losses in the year of death carried back three years ([CG30430](https://www.gov.uk/hmrc-internal-manuals/capital-gains-manual/cg30430)). Neither binds in these cases.
- **Inheritance tax is included** in the second table: 40% above £325,000 ([GOV.UK](https://www.gov.uk/inheritance-tax)); the residence band is tapered away at these estate sizes ([GOV.UK](https://www.gov.uk/guidance/inheritance-tax-residence-nil-rate-band)). With business relief: 100% on the first £2.5m and 50% above, from 6 April 2026 ([GOV.UK](https://www.gov.uk/government/news/inheritance-tax-reliefs-threshold-to-rise-to-25m-for-farmers-and-businesses)), assuming the whole holding qualifies. Single person, no spouse or charity.
- At death the WDT leaves the heir less than today's system in most rising cases: the heir is taxed on the whole receipt (top holder, 200: 14 to 22 against 106 to 161).
- No charge to capital gains tax at death; the heir takes market value ([HS282](https://www.gov.uk/government/publications/death-personal-representatives-and-legatees-hs282-self-assessment-helpsheet/hs282-death-personal-representatives-and-legatees-2026)).
- The annual wealth tax comparator (1% above the threshold) is an assumed rate with no source.

## Limits
- Hand cases are one holder, one asset, tax in shares, no verification, and the holder knows the future.
- The sale in "sells half" is cash held outside the asset. A gift's recipient is not followed.

## Population read-out

The two central scenarios (a / b), 3 seeds of 1,000 paths each; 48 cell-seeds. The `today` cells equal 505c's `endpoint` and `area` rows in every model column. Model results under named scenarios, not forecasts.

| | end-point, today's refunds | end-point, units | area, today's refunds | area, units |
|---|---|---|---|---|
| receipts net of money refunds, years 1-30, % GDP | 2.79 / 4.67 | 3.08 / 4.75 | 2.44 / 4.17 | 2.74 / 4.25 |
| years 31-100 | 3.79 / 10.03 | 3.87 / 10.08 | 3.68 / 10.04 | 3.69 / 10.07 |
| years 101-300 | 6.22 / 39.69 | 6.02 / 39.44 | 6.37 / 41.79 | 6.24 / 41.84 |
| money refunds as % of tax | 29.6 / 13.0 | 4.1 / 0.9 | 31.6 / 12.3 | 9.9 / 1.4 |
| paths reaching tier 1, % | 26.8 / 0.9 | 2.3 / 0.0 | 39.3 / 1.7 | 11.8 / 0.0 |
| retirement year, median | 89 / 68 | 87 / 67 | 91 / 69 | 89 / 69 |
| fund at year 100, % GDP | 1354 / 1668 | 1383 / 1672 | 1311 / 1641 | 1332 / 1644 |
| units held, years 101-300, % GDP | 0 | 0.31 / 0.15 | 0 | 0.91 / 0.27 |
| top 1% share, year 30, % | 14.0 / 13.3 | 13.6 / 13.2 | 14.7 / 14.1 | 14.3 / 14.0 |

- **The two rules are close as whole designs.** Area raises less in years 1 to 30 (by 0.35 to 0.50% of GDP), about the same to year 100, and more after (0.15 to 2.4). It retires 0 to 2 years later.
- **Units help both rules:** fewer paths reach tier 1, more early money, retirement 0 to 2 years sooner. Unfinished is 0 in every cell. Area holds about two to three times the units.
- **The lower-of cap changes almost nothing in the population:** the same receipts and retirement year to the figures shown, and the fund at year 300 within 0.1%, sold after 3 years or never. Only Route C tax is in shares, and the model's holders do not game declarations, so this does not measure what the cap stops; the hand cases do.

So on these figures the cap is cheap to add, and the choice between the rules turns on early receipts against later ones and on the hand cases. No rule is chosen here (out of scope).
