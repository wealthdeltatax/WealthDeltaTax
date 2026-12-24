# 256c, a council tuned to a long wealth stall

Household arm, net financial and pension reinvestment at the 255c corrected shares (s = 68.64% for 1.1% growth, 98.17% for 2.1%), E0, n 3, p 0.75, o 20 bp, the 217c schedule, seed 20261118. Stage 1: 200 paths, x of 2, 3, 4, 5, 6, 8, scenarios none, A1 (zero growth years 30 to 49), A2 (30% fall, year 40), A3 (growth 0.5% a year, years 20 to 59), A4 (20% falls in years 30 and 60). Stage 2: 1,000 paths for P0, G1 and the best new rule (the driver chose S4: fewest fund failures over A1 to A4) at the three x nearest the passive boundary. Commit `26660cad`; study run 47327672594 (read through read run 47332482575, tables from its log). Data: `table_all.csv` (750 runs, every measure), `boundary.csv`, `tables.md`. Driver `stall.py`, rules in its header.

"Success" is the political line (failure share at most 25%). **A rule that holds new cuts also holds back the commitments that could be missed, so its success is near 100% by construction; read it only beside delivered replacement (phi6 at years 30, 50, 100, years to complete the six).** No pace is recommended.

## Checks and deviations

- With each rule set never to bind, 0 differences against passive (ten checks: S1 to S5 at both growths, x 5).
- **S3 is partial.** The brief's "pay refunds and running costs from L only" needs a change to the waterfall's draw order (`model/`), which is out of scope. S3 here is: new cuts stop in a detected stall and phase two stays frozen until five years after it clears.
- **Detector smoothing.** The 5-year growth of payer wealth over GDP uses three-year means at both ends. Unsmoothed, the year-by-year spread of that growth is wide (p10 −1.5 to −5% a year, p90 +3.5 to +7%), so a 0.5% threshold fires on market noise. A 10-year version (S1L, S1LG1) is run beside the 5-year one; it is an addition.
- **x at 1,000 paths.** The three x nearest the passive boundary (3.17 at 1.1%, 4.94 at 2.1%) are 2, 3, 4 at 1.1% (the brief said 3, 4, 5) and 4, 5, 6 at 2.1%.
- Only S4 was run at 1,000 paths; one seed.

## Stage 1 (200 paths): success % / fund failure % by scenario

x 3 at 1.1%, x 5 at 2.1% (the grid x nearest each passive boundary). Columns: none, A1, A2, A3, A4. Then phi6 at year 30 (none) and median years to complete the six (none; A3, blank where the six are not completed in most paths).

**1.1% growth, x 3**

| rule | none | A1 | A2 | A3 | A4 | phi6 y30 | years (none; A3) |
|---|---|---|---|---|---|---|---|
| P0 | 78 / 0.0 | 42 / 0.0 | 58 / 0.0 | 10 / 2.5 | 56 / 0.0 | 0.74 | 34; 34 |
| G1 | 83 / 0.0 | 48 / 0.0 | 65 / 0.0 | 16 / 1.5 | 62 / 0.0 | 0.63 | 37; 37 |
| S1 | 100 / 0.0 | 100 / 0.0 | 100 / 0.0 | 100 / 0.0 | 100 / 0.0 | 0.30 | 72.5; 88 |
| S1G1 | 100 / 0.0 | 100 / 0.0 | 100 / 0.0 | 100 / 0.0 | 100 / 0.0 | 0.23 | 74; 89 |
| S2 | 78 / 0.0 | 42 / 0.0 | 58 / 0.0 | 10 / 2.5 | 56 / 0.0 | 0.74 | 34; 34 |
| S2G1 | 83 / 0.0 | 48 / 0.0 | 65 / 0.0 | 16 / 1.5 | 62 / 0.0 | 0.63 | 37; 37 |
| S3 | 100 / 0.0 | 100 / 0.0 | 100 / 0.0 | 100 / 0.0 | 100 / 0.0 | 0.30 | 72.5; 88 |
| S4 | 100 / 0.0 | 100 / 0.0 | 100 / 0.0 | 100 / 0.0 | 100 / 0.0 | 0.23 | 74; 89 |
| S5 | 100 / 0.0 | 100 / 0.0 | 100 / 0.0 | 100 / 0.0 | 100 / 0.0 | 0.33 | 63; none complete |
| S1L | 100 / 0.0 | 100 / 0.0 | 99 / 0.0 | 100 / 0.0 | 100 / 0.0 | 0.41 | 59; 86 |
| S1LG1 | 100 / 0.0 | 100 / 0.0 | 100 / 0.0 | 100 / 0.0 | 100 / 0.0 | 0.30 | 66; 87 |

**2.1% growth, x 5**

| rule | none | A1 | A2 | A3 | A4 | phi6 y30 | years (none; A3) |
|---|---|---|---|---|---|---|---|
| P0 | 74 / 1.5 | 36 / 1.0 | 57 / 1.5 | 6 / 2.0 | 54 / 1.5 | 1.00 | 20; 20 |
| G1 | 82 / 0.5 | 45 / 0.5 | 66 / 1.0 | 10 / 2.0 | 62 / 1.5 | 0.99 | 24; 24 |
| S1 | 100 / 0.0 | 96 / 0.0 | 96 / 0.0 | 96 / 0.0 | 96 / 0.0 | 0.62 | 38; 75 |
| S1G1 | 100 / 0.0 | 99 / 0.0 | 98 / 0.0 | 100 / 0.0 | 99 / 0.0 | 0.51 | 42; 79 |
| S2 | 74 / 1.5 | 38 / 0.5 | 57 / 1.5 | 6 / 2.0 | 55 / 1.5 | 1.00 | 20; 20 |
| S2G1 | 82 / 0.5 | 45 / 0.5 | 66 / 1.0 | 10 / 2.0 | 62 / 1.5 | 0.99 | 24; 24 |
| S3 | 100 / 0.0 | 97 / 0.0 | 97 / 0.0 | 96 / 0.0 | 96 / 0.0 | 0.62 | 38; 75 |
| S4 | 100 / 0.0 | 99 / 0.0 | 98 / 0.0 | 100 / 0.0 | 99 / 0.0 | 0.51 | 42; 79 |
| S5 | 100 / 0.0 | 98 / 0.0 | 100 / 0.0 | 94 / 0.0 | 100 / 0.0 | 0.64 | 36.5; 20 |
| S1L | 98 / 0.0 | 90 / 0.0 | 90 / 0.0 | 77 / 0.0 | 89 / 0.0 | 0.75 | 30; 69 |
| S1LG1 | 100 / 0.0 | 97 / 0.0 | 98 / 0.0 | 96 / 0.0 | 98 / 0.0 | 0.62 | 36; 74 |

At 200 paths "0.0" means under about 0.5%. The 1,000-path rows below carry two decimals.

## Stage 2 (1,000 paths): P0, G1, S4

Fund failure % to two decimals and success % (none / A1 / A2 / A3 / A4), at the nearest x.

| growth, x | rule | fund failure % | success % | phi6 y30 / y50 / y100 | years to complete (none) | reversals per path (none / A1 / A3) | forced pauses, share of paths (none / A1 / A3) |
|---|---|---|---|---|---|---|---|
| 1.1%, 3 | P0 | 0.00 / 0.60 / 0.20 / 1.60 / 0.20 | 79.8 / 42.5 / 64.7 / 11.2 / 61.5 | 0.74 / 1.00 / 1.00 | 34 | 0.26 / 0.73 / 1.09 | 0.21 / 0.61 / 0.91 |
| 1.1%, 3 | G1 | 0.00 / 0.20 / 0.00 / 1.10 / 0.00 | 86.1 / 52.0 / 71.0 / 16.5 / 68.0 | 0.63 / 1.00 / 1.00 | 37 | 0.26 / 0.69 / 1.06 | 0.16 / 0.52 / 0.86 |
| 1.1%, 3 | S4 | 0.00 / 0.00 / 0.00 / 0.00 / 0.00 | 100.0 / 100.0 / 99.9 / 100.0 / 99.9 | 0.23 / 0.49 / 0.94 | 75 (71% complete) | 4.30 / 3.66 / 2.76 | 0.00 / 0.00 / 0.00 |
| 1.1%, 4 | P0 | 0.30 / 1.60 / 0.80 / 2.50 / 1.20 | 67.7 / 27.1 / 49.5 / 4.2 / 45.8 | 0.98 / 1.00 / 1.00 | 25 | 0.43 / 0.93 / 1.14 | 0.33 / 0.75 / 0.96 |
| 1.1%, 4 | G1 | 0.00 / 0.80 / 0.30 / 2.00 / 0.40 | 76.2 / 35.1 / 59.6 / 7.6 / 55.2 | 0.84 / 1.00 / 1.00 | 29 | 0.39 / 0.88 / 1.12 | 0.26 / 0.68 / 0.94 |
| 1.1%, 4 | S4 | 0.00 / 0.00 / 0.00 / 0.00 / 0.00 | 99.9 / 100.0 / 99.4 / 99.9 / 99.8 | 0.31 / 0.63 / 0.98 | 63 (90% complete) | 4.17 / 3.60 / 2.78 | 0.00 / 0.00 / 0.00 |
| 1.1%, 2 | S4 | 0.00 in all five | 100.0 in all five | 0.15 / 0.33 / 0.76 | 85 (18% complete) | 4.33 / 3.62 / 2.76 | 0.00 |
| 2.1%, 5 | P0 | 0.20 / 1.30 / 0.60 / 1.80 / 1.90 | 78.9 / 35.5 / 63.2 / 4.8 / 59.5 | 1.00 / 1.00 / 1.00 | 20 | 0.45 / 0.97 / 1.26 | 0.25 / 0.69 / 0.96 |
| 2.1%, 5 | G1 | 0.10 / 0.80 / 0.30 / 1.50 / 0.80 | 85.7 / 46.9 / 72.0 / 9.8 / 68.0 | 0.99 / 1.00 / 1.00 | 24 | 0.34 / 0.89 / 1.20 | 0.17 / 0.58 / 0.93 |
| 2.1%, 5 | S4 | 0.00 / 0.00 / 0.00 / 0.00 / 0.00 | 99.6 / 98.7 / 98.4 / 99.5 / 98.4 | 0.51 / 0.86 / 1.00 | 42 (99.5% complete) | 3.88 / 3.54 / 2.76 | 0.01 / 0.02 / 0.01 |
| 2.1%, 4 | S4 | 0.00 in all five | 99.1 to 100.0 | 0.41 / 0.78 / 1.00 | 51 | 3.96 / 3.58 / 2.76 | 0.00 to 0.01 |
| 2.1%, 6 | P0 | 0.70 / 2.60 / 1.20 / 2.10 / 3.20 | 71.4 / 26.4 / 55.1 / 2.7 / 49.7 | 1.00 / 1.00 / 1.00 | 17 | 0.55 / 1.12 / 1.27 | 0.32 / 0.77 / 0.98 |
| 2.1%, 6 | S4 | 0.00 in all five | 97.0 to 99.0 | 0.59 / 0.91 / 1.00 | 37 | 3.81 / 3.52 / 2.80 | 0.01 to 0.04 |

Full rows (P14a to P14d, L over L* lowest point and recovery, all x) are in `table_all.csv`. L over L* at its lowest point has a median of 7.0 to 13.1 under S4 in every stage-2 cell, against 0.0 to 0.4 under P0 and G1 in A1 and A3 at x of 3 and above; the share of paths with L at zero from year 30 is 0 to 3% under S4 against 10 to 97% under P0 and G1 at x of 3 and above.

## What the stall detector gets wrong

- **False alarms.** In the none scenario the 5-year detector (S1, S3, S4, S5) fires in 99.9 to 100% of paths: wealth over GDP has a 5-year growth below 0.5% at some point in almost every path even with no stall. Detector active years and the share of paths where it is still on in year 100 are in `table_all.csv`: under S4 the detector is still on in year 100 in 37 to 50% of paths in the none scenario too, so "never resumes" (also 37 to 50% in A1 to A4) is a property of the detector's noise, not of the stall.
- **S1L (10-year window)** fires in 99 to 100% of paths as well, but delays less: 59 years to complete the six at 1.1% x 3 against 72.5 for S1, and 30 against 38 at 2.1% x 5; its success in A3 at 2.1% is 77% (fund failure 0.0).
- **S2 (receipts slope)** fires in 5 to 17% of paths in none and, in the stall scenarios, changes nothing: its success, fund failure and replacement equal P0's (S2) and G1's (S2G1) within noise. The receipts slope is not an early enough signal.
- **S5 (smoothed pace)** has far fewer stops and starts (reversals per path 0.04 to 0.14 in A1 at 1.1%) than S1 (about 4), but at 1.1% x 3 it completes the six in fewer than half the A3 paths and the detector is still on in year 100 in all A3 paths at 1.1% (the factor f halves and never returns).

## Is the aim met? Fund failure, pauses, replacement

- **Fund failure at zero:** yes for the S1 family (S1, S1G1, S3, S4, S5, S1L, S1LG1) at 200 paths in every scenario and growth (under about 0.5%), and for S4 at 1,000 paths in all five scenarios at all three x per growth: 0.00% in every one of 30 cells. P0 has 0.1 to 3.2% in the adverse scenarios and G1 0.0 to 2.0%; in A3 (the 40-year slow stall) both have 1.1 to 2.5% at the boundary x. S2 and S2G1 do not reach zero.
- **Clean pauses:** forced pauses (L under 0.75 L*) drop from 12 to 98% of paths under P0 and G1 (x of 3 and above) to 0 to 4% under S4. But the holds are not clean: S4 stops and restarts 2.8 to 4.4 times a path (P0 0.1 to 1.3). S5 stops and restarts far less.
- **What it costs (delayed replacement).** In the none scenario, time to complete the six at the boundary x: 34 (P0) and 37 (G1) years against 75 (S4) at 1.1% x 3, with 71% of paths completing; 20 and 24 against 42 at 2.1% x 5. In the stall scenarios S4 completes in 68 to 91 years at 1.1% (x 2 to 4) and 43 to 83 at 2.1% (x 4 to 6), with 12 to 61% of 1.1% paths completing by year 100 at x 3. At 1.1% x 2 only 18% of paths complete the six in the none scenario and 3% in A1. phi6 at year 30 is 0.23 (1.1%, x 3) and 0.51 (2.1%, x 5) against 0.74 and 1.00 passively.
- So S4 buys a zero fund failure in all four stall scenarios and keeps L near or above target, by delaying replacement by roughly 2 to 4 times and by holding in about every path; the near-100% success is the absence of missed commitments, not delivered replacement.

## Plain statement

At either growth and in all four stall scenarios, a council that holds new steps when growth of payer wealth over GDP falls (S1, S4, S5) brings fund failure to 0.00% in the runs here, at a delay to complete the six taxes of about 2 to 4 times the passive time (more at 1.1% than at 2.1%). The detector as specified fires in almost every path even without a stall, so the council is in effect running slow in most paths in all scenarios; a longer window (S1L) cuts part of that cost (59 against 72.5 years at 1.1% x 3). A rule on the receipts slope (S2) does nothing. G1 alone does not reach zero in A1 to A4. This is a test of the hypothesis (OA-20261203-01) within 100 years, one seed, one reinvestment reading; it shows that holding can keep the fund whole, not that WDT then delivers replacement.

**Not shown:** the detector's cost in a world where it can tell noise from stall (the 5-year detector's false-alarm rate is about 100%); S3's draw-order part (refunds and running costs from L only); a detector that resumes sooner and the delay it would save; other seeds, other x for the 1,000-path stage, other new rules at 1,000 paths; the 'high' 254c reinvestment reading; whether holding for decades is politically sustainable in itself; replacement delivered by year 100 below x 3 where S4 completes the six in fewer than a fifth of the paths.
