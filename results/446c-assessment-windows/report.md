# 446c S3: assessment windows, the normal paths

Run 50544559007 on 5b49f4ab. Two jobs: `arms` (492 cells, 0 failed, 194 min wall) and `premium` (240 cells, 0 failed, 77 min wall), 4 workers each. The pre-run estimates (70 and 35 min) were low by about 2.3 times: a loaded pool is slower than the dry's two-cell timing. Both stages are 1,000 paths, 300 years, the proactive council, 3 seeds. Situations a and b are never pooled. Full tables: `tables.md` (per situation, pace and fund return), cells in `cells.csv`. No model default moved. The stresses (A1 to A4, stalls) are not run.

Breach is unmet replacement above 0.01% of GDP in some year. Every breach figure is given as year 100 beside any year (any year includes late-horizon breaches in years 101 to 300).

## 1. What a window does (pace x 34, fund return 4.74)

Gross cash refunds in years 1 to 30 (% GDP a year), the p95 peak refund, the unpaid refund liability (owed) and the delayed receipts (due) at year 100 (% GDP), the open balance at year 100 (bn), breach at year 100 / any year (%), fund assets L at year 100 (% GDP).

| arm | refund y1-30 | peak p95 | owed | due | open | breach 100 / any | L100 |
|---|---|---|---|---|---|---|---|
| **a** n1 (A0, annual) | 0.52 | 5.52 | 0.00 | 0.00 | 0 | 0.03 / 0.07 | 849 |
| a n2 sync | 0.31 | 4.12 | 0.34 | 1.17 | 87 | 0.07 / 0.13 | 816 |
| a n3 sync | 0.22 | 7.83 | 0.68 | 2.33 | 173 | 0.00 / 0.13 | 790 |
| a n5 sync | 0.11 | 3.28 | 0.73 | 3.96 | 340 | 0.00 / 0.10 | 746 |
| a n7 sync | 0.06 | 2.26 | 0.75 | 4.93 | 439 | 0.00 / 0.17 | 726 |
| a even stagger | 0.27 | 3.12 | 0.51 | 2.61 | 221 | 0.00 / 0.07 | 784 |
| a even sync | 0.27 | 3.43 | 0.49 | 2.38 | 198 | 0.00 / 0.07 | 789 |
| a short stagger | 0.43 | 4.47 | 0.18 | 0.81 | 66 | 0.00 / 0.03 | 824 |
| a long stagger | 0.21 | 2.89 | 0.53 | 3.40 | 301 | 0.00 / 0.07 | 757 |
| **b** n1 (A0, annual) | 0.17 | 6.46 | 0.00 | 0.00 | 0 | 0.00 / 0.03 | 1401 |
| b n2 sync | 0.07 | 3.80 | 0.41 | 3.42 | 316 | 0.00 / 0.03 | 1358 |
| b n3 sync | 0.03 | 6.14 | 0.81 | 6.81 | 631 | 0.03 / **0.90** | 1302 |
| b n5 sync | 0.01 | 0.78 | 0.69 | 12.39 | 1230 | 0.00 / 0.07 | 1239 |
| b n7 sync | 0.00 | 0.97 | 0.65 | 15.65 | 1576 | 0.00 / 0.07 | 1218 |
| b even stagger | 0.06 | 2.85 | 0.49 | 8.15 | 805 | 0.00 / 0.07 | 1307 |
| b even sync | 0.06 | 3.09 | 0.53 | 7.53 | 735 | 0.00 / 0.13 | 1310 |
| b short stagger | 0.13 | 4.64 | 0.20 | 2.91 | 285 | 0.00 / 0.07 | 1362 |
| b long stagger | 0.05 | 2.41 | 0.46 | 10.95 | 1102 | 0.00 / 0.13 | 1259 |

- Gross cash refunds in the first 30 years fall with window length: against A0, a falls 40% (n2), 59% (n3), 79% (n5), 88% (n7); b falls 58%, 79%, 94%, 97%. Receipts in the same years fall 5% to 28% (a) and 5% to 17% (b). The unpaid refund liability stays small (under 0.8% of GDP at year 100); the delayed receipts are larger, and much larger in b.
- Breach at the fund's return 4.74 is at noise level (0 to 0.17% any year), including A0. Predictions 4 (synchronised windows raise early breach) is not seen here. At the fund return 3.5 breach is 1.6 to 2.0% (a) and 2.0 to 3.1% (b) against A0 1.73% (a) and 2.33% (b): no window arm is clearly worse, except the case in section 5.
- The fund holds less with longer windows (L at year 100: a 849 at A0, 726 at n7), because the delayed receipts earn nothing until settled.
- Stagger against sync on the even mix: similar totals; the sync open balance is lower (198 against 221 bn, a), the sync peak p95 refund is higher (3.43 against 3.12, a).
- `delta` against `overlay` (even stagger): the same cash and open balance; the tax line differs by 0.5 to 1 point and L at year 100 is higher (a 798 against 784, b 1340 against 1307). Breach is noise.

## 2. Present value to year 300, apart from solvency

PV of receipts less refunds to year 300 with the open balance discounted, against A0, at the fund's return 4.74, no premium (cash and PV depend only on the household arm, so they are the same at every pace and both fund returns):

| arm | a | b |
|---|---|---|
| n2 sync | -2.3% | -2.3% |
| n3 sync | -4.6% | -4.5% |
| n5 sync | -8.7% | -8.6% |
| n7 sync | -12.3% | -12.1% |
| even stagger | -4.4% | -4.5% |
| even sync | -4.7% | -4.7% |

The cost is the return times the mean delay, as predicted (prediction 3). At the safe return 2% the gaps are -1.0% to -5.8%. The two situations give almost the same percentage. At a charged deferral rate d equal to the discount rate (d = 1 or 2, discounted at the same s) the gap is 0.00% on every arm in both situations: the equivalence holds on the full normal paths.

## 3. The premium break-even

The gap to A0 (PV to year 300 with the open balance at 4.74, pace 34), by the deferral charge d (% a year real) and the levy phi1 (per window year beyond the first):

| arm | phi1 | d = 0 | 1 | 2 | 3.5 | 4.74 |
|---|---|---|---|---|---|---|
| a n3 sync | 0 | -4.56 | -3.61 | -2.65 | -1.21 | 0.00 |
| a n5 sync | 0 | -8.68 | -6.92 | -5.12 | -2.35 | 0.00 |
| a n7 sync | 0 | -12.35 | -9.89 | -7.36 | -3.41 | 0.00 |
| a even stagger | 0 | -4.37 | -3.48 | -2.57 | -1.18 | 0.00 |
| a n3 sync | 0.5 | -3.48 | -2.52 | -1.55 | -0.09 | +1.13 |
| a n5 sync | 0.5 | -6.72 | -4.92 | -3.08 | -0.25 | +2.15 |
| a n7 sync | 0.5 | -9.58 | -7.05 | -4.44 | -0.37 | +3.15 |
| a even stagger | 0.5 | -3.27 | -2.36 | -1.43 | -0.01 | +1.19 |

Situation b matches a to within 0.2 points on every row (b n5 phi1 0.5: -6.77, -4.98, -3.16, -0.36, +2.02). Break-even: with no levy, d equals the fund's return (4.74). With phi1 = 0.5 it is about 3.6 for n3, n5 and n7 sync (3.59, 3.63, 3.63 in a) and about 3.5 for even stagger. The levy alone (d = 0, phi1 = 0.25 or 0.5) is in `tables.md`, section 4. Premium paid is a transfer: the break-even says the fund is whole when the charge covers the fund's return on the delayed pounds, not that households are indifferent.

## 4. `volatile` beside `even` (pace x 34, 4.74, even stagger)

The `volatile` election is annual for 5 years, then the most volatile lines (by the standard deviation of delta over wealth) take the longest windows.

| measure | a | b |
|---|---|---|
| owed y100, change (% GDP) | +0.13 | +0.06 |
| due y100, change | +0.7 | +2.2 |
| open balance y100, change (bn) | +61 | +226 |
| peak p95 refund, change | -0.03 | -1.04 |
| breach any year | 0.07 both | 0.00 against 0.07 |
| PV300 gap vs even, overlay | +0.2% | +0.1% |
| PV300 gap vs even, delta | +4.6% | +5.2% |

Same cash order of magnitude as `even`, more delayed on the volatile lines, no breach signal either way. The delta base differs from the overlay base because the delta settlement takes credited pounds at face value (ruling W2's labelled approximation).

## 5. Flagged, not explained

- **n3 sync, situation b.** Breach any year is 0.90% at pace x 34 and 4.74 (A0 0.03%, n2 0.03%, n5 0.07%), 7.8% at the fund return 3.5 (A0 2.33%, n2 2.03%, n5 2.5%, n7 2.6%), and in every seed. Situation a is ordinary. I have no tested mechanism. A hypothesis only: with n = 3 and 30-year generations the heirs' clocks stay locked to the original, so the cash lumps every third year. n2 and n5 also divide 30 and do not show it, so I do not claim it.
- **Single-year readings are window-phase dependent.** T at year 100 is exactly 0 for n3 sync because no line closes a window that year. Quote multi-year means, never a single year, for tax, receipts or refunds under windows. The year-100 breach column above is a threshold check on a year-100 state, not a flow, and is safe, but read it beside the any-year figure.
- The paths are normal paths only. Nothing here speaks to the stresses.

## 6. Open points for the guru

- The model has no feedback from the deferral to the household balance sheet (ruling W2). Delta against overlay shows how much the tax side moves under that approximation (small).
- N41 and N43 cover this study's numbers. I added no ledger row; the dashboard count is the author's.
