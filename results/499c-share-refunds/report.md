# 499c: refunds in fund units, with the cap and the floor

Lever `refund_form` (`today` default, every number unchanged; `units`), built for `assessment_rule area` and the household arm; refused otherwise. Hand cases: `hand.py` → `hand.md`. Population study: run 51786244660 (`rows.csv`, `series.csv.gz`, `tables.md`).

## What the lever does
- A refund is paid in fund units at the unit price (Route C and D always; Route A and B the share `refund_unit_share`, the rest in cash). Lines in deferred balance are reduced first. Shares paid as tax are not returned.
- Cap: refunds come only out of what the fund has received from that holder (cash, and shares at their value when received).
- Floor: the fund keeps at least F(now + held) − F(start). F is the area under the rate, and held is what the holder has paid and not had back.
- Units count in net worth, move with the path's return, and pay later bills first. The heir inherits them.

## The floor needed a reading of "now"
The brief says the fund keeps F(now) − F(start). Read as F of the wealth left after payment, the floor did nothing: a holder who declared high handed over most of the shares, so "now" fell below the start and everything came back. Counting what has been paid and not returned as part of "now" fixes this. An honest rise 5 to 8 then costs the honest tax whatever was declared. Please confirm the reading.

## Hand cases (one Route C holder, £m, one-year spike)
| True 5 then 8, declared | today, end-point | today, area | units | uncapped cash |
|---|---|---|---|---|
| 8 (honest) | 6.08 | 6.20 | 6.20 | 6.20 |
| 15 | 5.83 | 6.73 | 6.20 | 6.73 |
| 50 | 5.28 | 8.00 | 6.20 | 10.26 |
| 150 | 6.28 | 8.00 | 6.20 | 19.86 |

The guru's reconstructed figures were uncapped 14.1 and 34.4, cap alone 8.0, cap and floor and honest 6.8. The cap-alone figure matches; the others differ in level (schedule), not in the pattern.

## Largest gain over honest declaration
Grid: entry 5; declared 1.5 to 30 times true in year 1; true growth 0.5 to 4; verification 0% and 5%.

| Rule | Largest gain | Where |
|---|---|---|
| today, end-point | 11.63 | 30 times, growth 4, no verification |
| today, area | 10.49 | 30 times, growth 4 |
| units, start entry or low | 0 | nowhere on the grid |

Outside the grid, one case still gains with start `entry`: true 10, 5, 8, declared 6.25 times in the recovery year, gains 1.80, the whole tax on the recovery. With start `low` it gains nothing, and no tested case does. **I suggest `low`**; here "low" is the lowest of declared wealth plus what is held by the fund.

## Honest holders: a result to look at
| True values | today, end-point | today, area | units |
|---|---|---|---|
| 10, 100, 10 | 9.14 | 10 | 18.09 |
| 10, 100, 2 | 2 | 2 | 16.64 |
| 10, 100, 0.15 | 0.03 | 0.15 | 16.21 |

Under `units` a holder taxed in shares at the top ends well above a holder whose wealth was never taxed: the shares handed over do not fall with the market, and the refund returns value fixed when they were received. It is what a cash payer at the top would get. A holder left at the threshold has the whole amount in units and no later bill, so it is worth only what a sale or a redemption gives.

## Population study
Two central scenarios, area rule, 3 seeds of 1,000 paths; no job failed or left unsettled. The `today` cells repeat 505c's area rows on the figures compared (receipts, tier 1, retirement). Model results, no behaviour modelled. "a / b" below is central a / central b.

| | today's refunds | units (A and B: none, half, all in units) |
|---|---|---|
| Money receipts, years 1-30, % GDP a year | 2.44 / 4.17 | 2.74 / 4.25 to 4.26 |
| Years 31-100 | 3.68 / 10.04 | 3.69 / 10.05 to 10.07 |
| Years 101-300 | 6.37 / 41.79 | 6.23 to 6.25 / 41.71 to 41.87 |
| Paths where the reserve pays a refund (tier 1), % | 39.3 / 1.7 | 27.4, 11.8, 0 / 0.3, 0.03, 0 |
| Retired year, median | 91.3 / 69.3 | 89.3 to 89.7 / 68.7 |

- **Early receipts recover.** Central a returns to about the end-point rule's 2.79% in years 1-30; central b recovers less (end-point 4.67).
- **Units stay small against the fund.** Held units average at most 3.2% of GDP (95th percentile path 12.9%, all units), against a fund of over 1,000% of GDP at year 100. Most units come back as tax.
- **A vesting period leaves less to redeem:** with all A and B refunds in units, central a, years 101-300, held 3.2% of GDP, older than 5 years 2.2%, than 10 years 1.9%. The vesting figures take units as first in, first out, at value.
- **Start `low` makes no material difference** to the population figures.
- **Short paths stay at or under 0.1%**, tier 2 at zero.

## Questions for the author
1. The reading of the floor above.
2. Start: `entry` (the brief's first form) or `low` (suggested).
3. Unsold shares count at their value when received. Sale proceeds were not tested.
4. Is the 10, 100, 10 result wanted?

## Not modelled
- Unit supply, sale to another holder and redemption for cash (507c's side). Vesting is only measured in the study, from the units issued in the last 0, 5 or 10 years.
- Part sales and consumption do not scale the starting value; dilution and splits are not modelled.
- The household arm's pension-secured lien is not reduced by a unit refund.
- Declarations can be inflated only on Route C and D in the kernel; the hand cases use C. Spikes longer than one year were tried only in the cases listed.
- The unit price follows the path's return, a stand-in for the fund's return. A market price is out of scope.
