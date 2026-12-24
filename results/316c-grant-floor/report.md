# 316c: the late claim and a floor on the government grant

Study run 48241491316, brief 316c, commit 745e6d64 (workflow `grant-floor.yml`), 17 min, 264 jobs, 0 errors. 268c council, both situations, calm fixed path, levy N1, N2, N3 and the constant 2.82%, 200 paths by three seeds (20261118, 20261125, 20261201), 300 years. Cost rule: government pays g 1 of the running cost for Y years (10 or 20), then the floor times the cost, floor in {0, 0.1, 0.25, 0.5, 1}; the reference is `gov_cooperates` false. The 313c promise floor is **off**: 313c found no c that holds anywhere today's rule fails, so there is no holding c. All figures are shares of paths pooled over the three seeds (600 paths a cell). Tables: `tables.md`.

## Answer
**Only a floor of 1 removes the late claim: a standing grant of the whole running cost. Every floor below 1 leaves it nearly as it was.** Lowest floor with no path claiming after year 30, in the tranche levies, both situations and both Y: 1 (the top of the grid). The constant levy needs 0 in situation b (it never claims) and 1 in a (2.0% of paths claim at floors 0 to 0.25, 1.7% at 0.5).

| paths with a claim after year 30 (%) | floor 0, Y 20 | floor 0.5, Y 20 | floor 1 |
|---|---:|---:|---:|
| a, N1 | 53.2 | 50.3 | 0 |
| a, N2 | 45.7 | 41.7 | 0 |
| a, N3 | 48.5 | 46.3 | 0 |
| a, constant | 2.0 | 1.7 | 0 |
| b, N1 | 16.5 | 14.0 | 0 |
| b, N2 | 14.8 | 12.5 | 0 |
| b, N3 | 11.3 | 9.5 | 0 |
| b, constant | 0 | 0 | 0 |

A grant of half the cost forever cuts the share of claiming paths by 2 to 4 points (a) and 2 to 3 points (b); it does not change when the claim comes. Y 10 against Y 20 changes it by under a point.
- **When and how long.** The first claim comes at a median in decade 11 to 12 (years 101 to 120) in a under the tranche levies and decade 9 to 10 in b; the claim then runs a median 26 to 28 years in a and 1 to 2 in b (the constant levy in a: decade 17, one year). With no grant at all (the reference) the first claim comes earlier (decade 4 to 8) and 63 to 67% of a's tranche paths claim at some time, against 46 to 54% with the 304c grant (floor 0).
- **The claim's size.** The peak claim in any year is under 0.05% of that year's net WDT take (median over claiming paths; the table prints 0.000): the claim is a small top-up in the year, long in a.
- **What it costs government.** At floor 1 government pays the whole running cost: as a share of the year's net WDT take (median over paths) 1.2 to 1.6% in decade 1, 33.6% at years 151 to 160 in a, N1. Beyond year 200 the ratio is not read: the take is small in many paths (it rises to 87 to 179% in the last decades) and a median of path ratios does not describe it.

## Is the growth of the cost with the fund the reason?
Partly. The running cost is basis points of assets, so it grows with the fund against a take that does not: the cost as a share of the take is 1.2 to 1.6% in decade 1 and 17 to 34% by years 150 to 160 (a). The claims begin when that share has risen (decades 6 to 12), which is the reason the grant, ending at Y, leaves nothing. It is not sufficient: the constant levy in a has the same rise and 2% of paths claim, because its cash and L cover the cost except in a fall. The claim needs the cost and a shortfall of cash and L together. A cost rule that scales with take or GDP is **not run**: it needs a lever (the cost is `o` basis points of assets in `core/waterfall.py`), outside this brief's "one lever if needed" only with the author's approval.

## Limits
- The grant and claim are recorded, not netted from M1 (304c). Refunds are 313c's; the opening reserve is 310c's at the government-funded rule.
- 310c and 313c's `g100`/`g50` rules set `cooperates` false, which makes the grant 0 (waterfall step 3), so their "government" cells were claim-all cells; here the rules have cooperation on.
- The cost rule variant is not run (above). Peak claim is printed at three decimals and rounds to 0.000.
