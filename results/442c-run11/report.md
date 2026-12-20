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
