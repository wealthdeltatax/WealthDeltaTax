# 521c: who gains and who pays, by decile, on the new design

Run 53129860021 (brief 521c, commit 992d48a1; 12 cell-seeds, none failed; 3,000 paths a cell). `tables.md` sha256 cd9e0b0f..., `deciles_period.csv` f7ba787e.... Fast T2 band 40 to 80, situations a and b, area and end-point, on the switched defaults with 508c's unit settings. Model results under named scenarios, not forecasts. Pounds a household a year, base-year money, median over paths of the decile mean. Defined-benefit pensions, annuities and the State Pension are not covered.

## Answer

- **For the first 30 years nobody is relieved of anything and everybody pays something**, on the typical path: no tax is retired yet. By wealth decile the WDT is nil for D1 to D9 in years 1 to 10 and for D1 to D4 in years 11 to 30; the loss to the others is the levy, and it grows with wealth. D10 pays £10,000 to £14,000 a year in years 1 to 10.
- **After all nine taxes are gone, situation a: every wealth decile is ahead on average.** Position, case A, D1 to D10: £14,100, £13,900, £17,900, £16,400, £16,800, £16,100, £16,700, £12,600, £15,700, £8,500 (area). Share ahead falls from 100% (D1) to 56% (D10).
- **Situation b: the lower four deciles are ahead and D5 to D10 are behind.** Area: D1 +£14,000, D4 +£5,000, D5 -£6,700, D8 -£41,900, D10 -£39,000. The WDT paid is far higher than in a (D7 about 10 times, D10 over 3 times).
- **515c's expectation (small differences low down, growing with wealth) holds for the years 1 to 30, not after retirement.** Then the difference is large low down (relief of £14,000 against no WDT), and it does not rise steadily with wealth.
- **Nine retired:** all paths; median year 87 (a) and 67 (b) under area, 84 and 66 under end-point.

## By wealth decile, after retirement, area (ONS join of wealth and income)

| | D1 | D3 | D5 | D7 | D8 | D9 | D10 |
|---|---|---|---|---|---|---|---|
| a: relief | 14,105 | 18,995 | 21,502 | 24,602 | 24,602 | 35,587 | 35,587 |
| a: tax paid | 0 | 135 | 2,004 | 4,305 | 8,552 | 15,380 | 21,193 |
| a: of which written off (not in paid) | 0 | 0 | 0 | 0 | 208 | 3,044 | 4,151 |
| a: position A | 14,096 | 17,889 | 16,831 | 16,721 | 12,605 | 15,718 | 8,545 |
| b: relief | 14,080 | 18,961 | 21,462 | 24,557 | 24,557 | 35,522 | 35,522 |
| b: tax paid | 0 | 7,798 | 27,012 | 44,796 | 64,732 | 65,142 | 70,574 |
| b: position A | 13,958 | 9,974 | -6,730 | -21,652 | -41,867 | -32,016 | -38,964 |

- **End-point** gives the same picture; in b the losses from D5 up are a little smaller (D5 -£2,200 to -£3,500, depending on the measure).
- **The incidence case matters little after retirement** by wealth decile (A and B within about £2,000). It matters by income: in a, years 31 to 100, D10 is ahead under relief by published shares and behind under relief in proportion to income.
- **Spread:** p10 to p90 and the share ahead are in `tables.md`. It is the spread over income deciles and paths only: the model holds one household a wealth line (550c), so it is not the spread between households.
- **Income deciles come in pairs** (D1 and D2 and so on show the same tax): the join to wealth does not separate them.
- **Liens:** nil or near it through year 100. After retirement, part of the tax of the upper deciles is carried as a lien, and some is written off (`tables.md`).

## Against 434c and 515c

Neither is like for like, and the differences are not split by cause.

- **434c** (after retirement, a, at 8% of GDP, income fixed at the middle decile): D1 to D4 +£16,000, D5 +£15,600, D7 +£12,800, D9 +£5,500, D10a +£600, D10b -£206,000. Here D1 to D7 are within about £4,000; D9 and D10 are much better off. Three things differ: income is mixed by wealth decile here (so relief rises with wealth, from £14,000 to £36,000, where 434c held it at one income); the design is 508c's with the switched defaults, not annual charging on the old household arm; and D10 here is one decile mean where 434c split D10a from D10b.
- **515c** compares one household's tax at death on a named holding with today's. This study averages over households and years. Both show little or nothing paid low down and a charge higher up; 515c's turns at D9 and D10 against today's inheritance tax has no counterpart here, because the relief here is of nine taxes by income, not of inheritance tax by estate.

## Limits

- The median over paths of a decile mean; D10's mean includes the top tail lines.
- "Tax paid" is assessed net of refunds, with tax carried as a lien and its interest, less write-offs: collected or still owed. This corrects S1's table, which took write-offs of lien-carried tax off a figure that did not include it.
- "After retirement" is after all nine taxes are retired, not after a person stops work (author, 2026-12-29).
- Every year is in `deciles_year.csv` (read by run 53138138948, sha256 35faa9c1...); `tables.md` prints selected years.
- The incidence of the relief and the levy is an assumption (two cases).
