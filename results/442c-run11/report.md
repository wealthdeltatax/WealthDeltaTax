# 442c S4: run 11, the confirmation run

Provisional, as the model of record is. Tables: `tables.md` (made by `tables.py` from `export/cells.csv.gz` and `export/r1.csv.gz`). Situations a and b are never pooled; the cells are 1,000 paths, 300 years, 3 seeds (20261118, 20261125, 20261201); breach is unmet replacement above 0.01% of GDP in some year (any year), and by year 100.

Stages (all green, 0 failed cells): digit 60 (run 50651482874), base 2,044 (50654244055), p2 120 (50657045651), ph15 240 (50657053841), ph10 120 (50657062119), windows 360 (50657070670); 2,884 cell-seeds. The first digit run (50649646669) stopped on a harness fault in the pair key (`:g` printed two seeds alike), fixed before anything below was read.

## Verdict by headline (run 10 against run 11)

| headline | run 11 against run 10 | verdict |
|---|---|---|
| fund size, the nine, the tolerant zone, the failure axes (all of run 10's 2,044 coarse and 120 refinement cells) | every column both runs have is identical: 2,164 pairs, 0 unpaired, largest relative difference 0 (tolerance 1e-9); the new columns (R3, R1, `kept_pct`) changed no old one | **stable** |
| the block (beneficiary block share) | carried by the R5 series, which is not built (see "Not done") | not read |
| the 15-phase death calendar (R4) | moves the breach at the lower fund return only; see 2 | **moved by**: breach any year at 3.5 falls by up to 3.9 points (b, x 15); at 4.74 by at most 0.7; at 5.5 by at most 0.5; never-nine moves by at most 1.4 points |
| the windows arm | lowers the peak refund in 10 of 11 arms at a PV cost; see 4 | labelled arm, no headline moved |

No input was refreshed in run 11 (it adds arms and reporting), so no input moved a headline. **Nothing here moves a headline materially, so nothing is flagged for the author before the model is frozen,** with one caveat in section 3 (the year-300 fund) that is a range for the author's decision, not a change.

## Predictions, scored (`predictions.md`, written before any dispatch)

1. **Base reproduces run 10 to the digit: held.** 60 digit cells, then 2,044 base and 120 p2 cell-seeds: zero difference in every column.
2. **15-phase arm lowers the 3.5 breach more than 4.74 and 5.5: held for breach any year, not as worded for breach by year 100.** Breach any year, 10 then 15 phases (mean of 3 seeds): at 3.5 situation b x 15 7.73 > 3.87, x 20 5.97 > 1.60, x 30 3.07 > 0.40, x 50 0.53 > 0.00; situation a x 15 5.20 > 2.07, x 30 2.10 > 0.17; at 4.74 the largest drop is 0.66 (a, x 15) and at 5.5 0.47. But breach **by year 100** is already about 0 at 3.5 in both calendars (at most 0.07), so the prediction's "by year 100 at 3.5 falls by at least 0.5 (b, x 34)" is not borne out: the fall is in years 101 to 300. By year 100 the 15-phase arm moves breach by -0.53 to +0.03 at every return. The never-nine share moves by at most 1.4 points (prediction: 2). The 4.74 threshold holds: breach by year 100 stays at or below 0.13% at 4.74 in both calendars.
3. **The fund-size table is wide: held in three of four parts.** At year 100 in a, x 30, 4.74 the 5th to 95th range is 63% to 4,898% of GDP (a factor 78); the share above 3 times F* is not zero in any b cell at x 10 (91.5%); the median multiple of F* at year 100 is 0.97 and 0.88 (a, x 30 and 70) and 1.17 and 0.94 (b), and 7.7 and 9.5 at x 10. **Failed:** the share above 500% of GDP at year 300 is not under 5% at x 70: it is 50.8% in a and 96.2% in b (89% and 100% at x 10).
4. **The windows arm lowers the p95 peak refund against A0 in every arm and cell: failed for n2.** In 10 of the 11 arms the peak falls in all 30 cells (means -0.86 to -4.48 points of GDP). **n2 synchronised raises it in all 30 cells** (mean +1.21, up to +1.91). The PV cost is as 446c (at 4.74: n2 -2.3%, n3 -4.5%, n5 -8.6%, n7 -12.2%) and larger at the higher rate (n7 -9.2% at 3.5; there is no 5.5 PV column). No arm raises breach by year 100 (largest change 0.00); the premium arms (d 2, levy 0.5) add PV to their plain twin (even stagger -4.43% to -1.49%) and move the peak by at most 0.1. Breach any year rises by up to 1.0 point (n2) and 0.7 (n5 with premium).
5. **R1: the burden is small and concentrated at the top: held in part.** Pooled over the 14 lines, the median net cash is at most 0.24% of wealth and the 99th percentile of the mean over years 1 to 30 at most 1.9% (a 1.4, b 1.9); gross is above net at the median and the 99th percentile (the two I read). **Failed:** the annual figure at year 30 has a 99th percentile of 7.8% (a) and 11.1% (b), over the 3% line, and the multi-year mean is not within 30% of the annual one (a, year 30: p99 7.8 against 1.4). The top lines exceed 3% (D10b 3.3, the Rich List lines 5.4). The kept share is not near 100% at x 30 and above: a 35%, 51% (x 30, 100); b 64%, 76%; it is highest at x 10 (a 85%, b 97%). The filter bites hardest where the nine are least often complete.
6. **No input moved a headline: held** for base and p2 (paired change 0 in all 2,164). The 15-phase arm's paired changes are nonzero by design (it changes the death calendar).

## 2. The death calendar (R4)

15 phases against 10 on arm C. The effect is in the lower fund returns and the later years: breach any year at 3.5 falls from 7.7% to 3.9% (b, x 15), from 3.1% to 0.4% (b, x 30) and from 2.1% to 0.2% (a, x 30); at 4.74 and 5.5 it is 0.7 points or less. Arm U (unreactive council) at 4.74 is in `tables.md`. So the claim that 4.74 and above holds is calendar-stable by year 100; the breach at 3.5 is calendar-sensitive, as 446c's single seed suggested (A0 at x 34: 2.33% and 1.73% to 0.17% and 0.07%), and **the 3.5 breach of run 10 is partly an artefact of every death falling in a year divisible by 3.**

## 3. Fund size (R3), a range, no threshold chosen

Arm C at 4.74, 10 phases (table 2 of `tables.md`). Shares above 1, 1.5, 2 and 3 times F* at year 100 are 98, 96, 92, 84% (a, x 10) falling to about 55, 43, 36, 29% at x 30 to 100; above 100% of GDP, 83 to 92% (a), 98 to 100% (b). At year 300 the share above 500% of GDP is 49 to 53% (a) and 96 to 100% (b) at every pace from x 30, and the median fund is 480% to 620% of GDP (a) and tens of thousands of percent (b, x 30 to 100: 39,000 to 53,000%) and over 200,000% at x 10: **at year 300 the median fund is a fiction of compounding at 4.74% against slow GDP growth, not a size anyone would hold.** That is the range for the author's decision on a fund-size condition; run 11 sets none.

## 4. The windows arm

Eleven arms against A0 (n1 sync), 15 phases, paces 10, 34, 70, returns 3.5, 4.74, 5.5 (table 5). The peak refund falls in every cell of ten arms; n2 synchronised raises it in all 30. PV cost rises with length (-1.6% short stagger to -12.2% n7 at 4.74) and with the fund return; the premium (2% a year, levy 0.5) returns about 3 points of it. Breach by year 100 does not move. The 446c n3-synchronised breach in b (which was a lock of every line on one three-year clock because the death grid is every third year) is not in these cells: at 15 phases the deaths no longer fall on multiples of 3, and n3 sync here lowers the peak in all 30 cells with no breach rise above 0.3. **A hypothesis, not tested:** at 15 phases the deaths fall every second year, which would lock n2 synchronised on one two-year clock the way 10 phases locked n3; that fits n2 sync being the one arm that raises the peak refund (all 30 cells). A 15-phase n2 trace (as 446c's) would settle it; the guru's call.

## Not done, and open

- **R5, the chart series (`series.csv.gz`).** It is built from the `.npz` fragments in the stage artifacts, which this session cannot download (the artifact host is not on the allowed list). It needs an Actions job that downloads the six artifacts and runs `export.py --series`; the estimate was 22.1 MB, under the 25 MB commit limit. The block headline is read from it. **The guru's call:** build that job, or run it as a read run.
- R1 is extracted at paces 10, 30 and 100 only; its rows are identical across those three paces to every printed digit (the household arm does not see the pace); not traced.
- The windows PV columns stop at 4.74; there is no 5.5 column, so "larger at 5.5" is read from 3.5 against 4.74.
- Prediction 2's year-100 wording and 3's x 70 clause were my wording and are scored as failed; the finding stands as stated above.

## Addendum (466c): the chart series and the block

**The series.** `series.csv.gz` is 2,187,360 rows, 708 cells, 38,596,172 bytes gz (sha256 `fc3219b2fdd22e6114e412aff1ffe11424c15a509f22380b8da45f23964a05af`): over the 25 MB limit (the dry's estimate, 22.1 MB, rested on 520 cells and 30 dry cells), so the dry's guide would have kept it out, **but the author chose to commit it despite the 25 MB guide (a guide, not a repo limit): it is `results/442c-run11/export/series.csv.gz`**. It was also kept as the workflow artifact `466c-series-50677947080` and, files only, the orphan branch `results/466c-series-50677947080`; `export/manifest.json` carries the hash, the location and the quantity list (schema_version 1). It pools each cell's three seeds; P10, P50, P90 are read from each seed's percentile sketch (approximate with several seeds). Windows cells carry no series; `block_share` exists only for arms U and C at paces 10, 30, 100 (48 cells at year 100: 36 C, 12 U).

**The block (beneficiary block share, % of households, p50 with p10 to p90 in brackets; 10 phases, fund return 4.74, 3 seeds pooled).**

| arm, sit, x | year 10 | year 30 | year 100 | year 300 |
|---|---|---|---|---|
| C a 10 | 0 (0-50) | 46.0 (0-100) | 98.0 (67.7-100) | 100 (89.4-100) |
| C a 30 | 0 (0-50) | 73.9 (41.6-100) | 98.3 (70.2-100) | 100 (78.3-100) |
| C a 100 | 0 (0-50) | 77.8 (0-100) | 95.5 (34.0-100) | 100 (71.1-100) |
| C b 10 | 0 (0-50) | 41.0 (31.0-99.9) | 75.3 (49.5-100) | 100 (86.0-100) |
| C b 30 | 0 (0-50) | 70.9 (50.0-99.9) | 86.0 (61.7-100) | 100 (84.4-100) |
| C b 100 | 0 (0-50) | 79.2 (13.5-99.9) | 85.4 (49.7-100) | 100 (84.2-100) |
| U a 10, 30, 100 | 0 | 46.0, 74.1, 98.5 | 98.0, 99.6, 99.5 | 100 |
| U b 10, 30, 100 | 0 | 41.0, 70.9, 96.1 | 75.3, 92.6, 89.6 | 100 |

**Verdict against run 10: stable, with one limit.** Run 10 stored no block column and its report states no block value, so there is no stored run 10 series to difference. What can be said: the base cells reproduce every column run 10 stored to the digit, with the same seeds and the same extract; the situation b block sits 10 to 23 points below a at year 100 (x 10: 75.3 against 98.0; x 30: 86.0 against 98.3; x 100: 85.4 against 95.5), consistent with 444c's "about 20 points lower" (decisions.md); the unreactive arm U matches C at x 10 and is 1 to 7 points higher at x 30 and 100 in b. The 15-phase calendar moves the block p50 by at most +2.0 points (year 30) and ±1.8 (year 100), and none at year 300, at all three returns: **the block does not depend on the death calendar** (the opposite of the 3.5 breach). The block digit-identity with run 10 itself is not shown; the author's call is whether a re-extract of one run 10 cell is worth it.

## Addendum (472c): the cumulative burden statistic

`net_cumulative_wealth_m1_30` and `net_cumulative_wealth_m31_100` (R1, `export/r1.csv.gz`; table 6 and the by-group tables of `tables.md`): 100 times the window's sum of net cash (refunds negative, the death part included) over the window's mean start-of-year wealth, per line and path, weighted and pooled like the other R1 statistics. **A cumulative-period ratio, not an annual rate.** Re-extracted by run 50744562517 (36 cell-seeds, arms U and C, 1,000 paths, 300 years); the 18,720 old statistics reproduce the stored export to the digit (0 unpaired, maximum relative difference 0); nothing under `model/` changed. Arms U and C and paces 10, 30, 100 give the same figures (the household arm does not see the pace or the council; not traced), so the table is by situation.

All lines pooled, all paths, p50 / p90 / p99, % of average wealth over the window:

| situation | years 1 to 30 | years 31 to 100 |
|---|---|---|
| a | 4.2 / 16.8 / 49.2 | 12.2 / 40.2 / 73.2 |
| b | 7.4 / 23.1 / 65.7 | 36.8 / 70.2 / 103.3 |

Beside the annual mean over years 1 to 30 (a 0.14 / 0.55 / 1.44, b 0.24 / 0.72 / 1.89) it is about 30 times larger, as a sum over 30 years must be: over the first 30 years the median household in a pays 4% of its average wealth, the 99th percentile 49%. By group (situation a, years 1 to 30, p50 / p99): D6-7 6.3 / 18.3, D8-9 11.9 / 32.7, D10 17.6 / 89.4, line D10b 68.3 / 115.0, Rich List lines (RL1 to RL3) 161 / 251 to 253. Over years 31 to 100 the Rich List lines reach 400 to 430% of their average wealth at the median (p99 about 970 to 1,130%) and D10b 89% (a) and 130% (b): **the ratio is large where the line's wealth shrinks over the window, so read it as the share of the line's average wealth transferred, not as a rate on a held balance.** The D1-3 lines pay nothing at the median in either window. Situation b is higher than a in every group above D1-3 and in both windows (D10 years 31 to 100: 64.7 against 37.5 at the median).

## Addendum (473c): is 160% of wealth a denominator artefact? (provisional)

The question: the Rich List lines (RL1 to RL3) pay 161% of their average wealth over years 1 to 30 (situation a, p50, 472c). `export/r1-denominators.csv.gz` and section 7 of `tables.md` answer it; run 50800536707 re-extracted the same 36 cell-seeds (arm C and U, paces 10, 30, 100, 1,000 paths, 300 years): the 21,600 old R1 rows reproduce the stored export to the digit (0 unpaired, maximum relative difference 0), and no death part falls outside the death years (0 breaks). The tables are arm C, x 30, three seeds averaged, p50 / p90; R1 is identical across paces and arms (not traced). A line is one dynasty (the book carries on through a death): about one death in years 1 to 30, two or three in years 31 to 100. **Each figure is a payment over a denominator; none is an annual rate.** Every burden figure is a pair: the wealth-tax equivalent (over wealth) and the income-tax equivalent (over the change in net worth before this tax, the model's own flow: `w0[t+1] - w0[t] + net[t]`, return plus saving less consumption; this is NOT R1's `net_income_*`, which divides by a fixed per-line income from the ONS index). The one model change is additive: the walk now keeps the death part in three (`core/burden.py`; `net`, `w0`, `delta`, `death` byte-identical to main on two walks).

**What the death part is.** The settlement of the deferred balances (`death_B`, `death_D` and the horizon's terminal settlement); the final-period assessment (`tax_death`, `tax_death_C`: `assess` on the change in declared wealth since the last assessment, at the death price, never a deemed disposal of the capital); and the heir's tax (`tax_heir`: the receipt assessed from zero, the heir's own, always shown apart). The year's own assessment has run before the death step, so the final-period assessment is only the price correction: **it is exactly zero in every cell and group (p50 and p90), so it drives nothing here.** The heir's tax is not the line's payment, but R1 and 472c had it in the 161%.

**The answer (RL1, situation a, years 1 to 30, p50; RL3 within 1%, situation b the same pattern, tables 7.1 to 7.4).**

| figure | % |
|---|---|
| ALL payments over mean wealth (the 161%) | 161.7 |
| the heir's tax over mean wealth | 107.8 |
| in life over mean wealth | 34.6 |
| settlement of liens over mean wealth | 7.0 |
| OWN (all less the heir's tax) over mean / start / peak wealth | 41.6 / 28.3 / 26.5 |
| OWN over end wealth | 90.6 |
| OWN over the change in net worth (income-tax equivalent) | 83.2 |
| ALL over the change in net worth | 280.9 |
| wealth at the end over the start | 30.0 |

- **Two things make 161% look large, and neither is the line's own payment.** (1) About two thirds of it (108 of 162) is the heir's tax, a separate tax the heir pays on the receipt. (2) The line's wealth falls to 30% of its start over the window (mean growth -3.9% a year), so the mean is well below the start; the same payments are 104% of start wealth, 98% of peak, 343% of end wealth. **Over start or peak wealth the line's own payments are 26 to 28% over 30 years, about 1% a year; over mean wealth 42%.**
- **Which denominator?** The end-of-window wealth makes the figure largest (343% all-in, 91% own), because the wealth has been taxed down; the start and peak wealth make it smallest. The mean sits between. Years 31 to 100 for RL1: all-in 428% over mean wealth, but 139% over start wealth and 5,841% over end wealth (end wealth is 2.4% of start): the ratio there is dominated by a collapsing denominator, which is why the by-year and lifetime forms below are the readable ones.
- **Out of its own return, its capital, or neither?** Years 1 to 30: the line's own payments are 83% of its change in net worth (below 100%: out of its own gain, which is small, 37% of start wealth over 30 years, because consumption is netted); with the heir's tax in, 281% (out of capital). Years 31 to 100: own payments are 254% of the change in net worth: out of capital. The settlement of the liens is what grows: 315% of mean wealth for RL1 in years 31 to 100 (against 29% in life and 83% the heir's tax), the deferred balances falling due at the deaths. D10b (a): 27.5 own over mean wealth, 43 over the change in net worth, wealth end/start 98%: pays out of its gain, not its capital.
- **Why 5.4% a year (161/30) exceeds the annual mean of 3.5%.** The by-year rows (7.5) show a typical RL1 year at 1.6% of wealth in year 1, 1.1% in year 10, 0.7% in year 30, falling as wealth falls; the payments are larger in the years the wealth is larger, so payments over mean wealth weight the early years more than a mean of yearly ratios. This is read from the table, not traced year by year.
- **Lifetime form (7.6, years 31 to 100, the first complete lifetime between two deaths).** RL1 (a): the line's own payments are 85% of its wealth at death, 82% of its peak, 175% of its change in net worth; the heir's tax at the lifetime's first death is 22% of the wealth at the start of that year (apart); the wealth rises 58% over the lifetime from the heir's start to the death, which points to the falls coming at the deaths. Where fewer than one complete lifetime falls in the window (all of years 1 to 30) the figure is missing, not zero. D10b: 22% (a), 34% (b). The median household (all lines): 2.0% (a), 6.5% (b).

**Not done or not claimed.** The step at each death is read from these ratios, not from the wealth path itself (the household arrays are not kept). Why the final-period assessment is zero everywhere is not traced beyond the death step producing it only for Route D or death verification. The identity of R1 across paces and arms is not traced. Situation b is higher than a in the own-over-mean-wealth column of 7.1 for every line shown. Run 11 is provisional.
