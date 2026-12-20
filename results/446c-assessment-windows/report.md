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

- **n3 sync, situation b: explained by the trace of ruling 1 (below, section 5a).** Breach any year is 0.90% at pace x 34 and 4.74 (A0 0.03%, n2 0.03%, n5 0.07%), 7.8% at the fund return 3.5 (A0 2.33%, n2 2.03%, n5 2.5%, n7 2.6%), and in every seed. Situation a is ordinary at 4.74.
- **Single-year readings are window-phase dependent.** T at year 100 is exactly 0 for n3 sync because no line closes a window that year. Quote multi-year means, never a single year, for tax, receipts or refunds under windows. The year-100 breach column above is a threshold check on a year-100 state, not a flow, and is safe, but read it beside the any-year figure.
- The paths are normal paths only. Nothing here speaks to the stresses.

## 5a. Ruling 1: the n3 trace (run 50587309401 on ca1230a4, `[run3]`, one seed, 1,000 paths, pace x 34, proactive council; `diag.md` sha256 07de96f657cd96b85b402d35594eeca53b515f2e191465f12c6e1e14cb0a784b)

**Verdict (read 2026-12-20, then ruled by the guru the same day: a death-calendar artefact; section 5b is the test): the mechanism below is real inside the model, it is not a phase artefact and not a code fault, and it comes from the model's three-year death spacing.** Section 5 above is superseded on one point: the earlier hypothesis (windows that divide the 30-year generation lock the heirs) is wrong, because n2 and n5 also divide 30 and show nothing. The mechanism is the death calendar.

1. **The model's deaths fall only in years divisible by 3.** The walk has 10 death phases over a 30-year generation, so one tenth of the lines dies in each of years 3, 6, ..., 30 and again each generation; in all 18 traced cells the death years mod 3 are {0} and nowhere else (`deaths` column).
2. **An heir's window starts the year after the death** (spec line 16, `window.py`; the code matches the spec). A synchronised heir therefore closes at death year + n. For n = 3 that is a year divisible by 3 again, for every death phase, so after the first generation every line still closes in the same year, every third year. In years 34 to 60 n3 sync closes 100% of the lines in 9 of 27 years and nothing in the other 18. For n = 2 and n = 5 (traced) and n = 7 (not traced, same argument: it shares no factor with 3) the heirs of the ten death phases close in different years: n5 sync closes at most 20% of the lines in any year, n2 sync at most 50%. So **n2, n5 and n7 "sync" are synchronised only for the first generation (about 30 years) and are staggered after it; n3 sync is the one arm that stays fully synchronised.** n3 stagger closes at most 57% in a year (the death restart partly realigns it).
3. **Not a phase artefact.** Shifting the originals' first windows by 1 or 2 years (`#ph1`, `#ph2`) breaks up only the first generation (gaps of 1, 2, 3 years until year 33); from year 34 the heirs are back on the death calendar and close together every third year. Breach is unchanged: 77, 79, 83 paths (b, 3.5) and 7, 12, 7 (b, 4.74); a at 4.74: 0, 0, 1. There is no worst phase to find for n3 sync inside this model.
4. **Where the breach falls.** At the fund return 3.5 (b), 145 breach path-years: none before year 60, 6 in years 61 to 100, 139 after year 100; 110 at year mod 3 = 1, 31 at 0, 4 at 2. In the listed first breaches the fund's long reserve L is 0.0 and, in the off-years, the receipts are 0: the fund is empty in the year after a lump and the replacement of cut taxes has nothing to draw on. A lump every third year meets a fund whose reserve is exhausted on those paths. At 4.74 it is 7 paths (b) and 0 (a).
5. **The year mod 3 skew is not the windows' own.** The annual arm (n1) has it too (37 of 42 breach path-years at year mod 3 = 1): the death calendar already puts the revenue in every third year. n3 sync adds the window cash to the same years: 77 paths against 29 (n1), 19 (n2), 30 (n5) and 23 (n3 stagger) at 3.5, b.

**What this changes in the study.** (i) The sync against stagger contrast is clean only for n3; for n2, n5, n7 (n7 by the same argument) and the sync part of `even` it holds for about the first 30 years, after which the sync arms behave as staggered ones. Read the 30-year figures as the sync effect, and say so beside every sync result that reaches past year 30. (ii) The n3 result is a property of the model's three-year death spacing as much as of the window: I expect it to weaken with a finer death calendar (more phases) and to be absent for a window length sharing no factor with 3 (n2, n5 here agree); I did not test the first (no lever; a death-phase count change is a model change) (no lever; a death-phase count change is a model change). (iii) No default moved, no ledger row.

**Ruled (guru, 2026-12-20):** the n3 result is a calendar artefact until a finer calendar says otherwise; no heir-clock switch; the test is section 5b.

## 5b. The death-calendar test (run 50607815315 on 0a5a6eb, `[run4]`; `tables-phases.md`)

The same arms with `switches.N_PHASE` at 10 (the model), 15 and 30, pace x 34, proactive council, both situations, fund return 4.74 and 3.5, three seeds, 1,000 paths, 180 cells, none failed (four jobs on three CPU types, the numerics flag pinned as before). The 10-phase cells reproduce section 1's n3 sync figures in b (7.8% and 0.90% breach any year, A0 2.33% at 3.5). The window and A0 were checked to get the phase count (the walk holds 1,000 lines a type, so the check is phases x paths up to that cap). A0 equals n1 in every cell.

| situation b, mean of 3 seeds | 10 phases | 15 phases | 30 phases |
|---|---|---|---|
| breach any year %, fund 3.5: n3 sync | **7.8** | 0.17 | 0.03 |
| n3 stagger / n5 sync / A0 | 2.3 / 2.5 / 2.33 | 0.27 / 0.23 / 0.17 | 0.10 / 0.07 / 0.17 |
| breach any year %, fund 4.74: n3 sync | 0.90 | 0 | 0 |
| peak refund p95 (% GDP): n3 sync / n3 stagger | **6.14** / 4.01 | 2.55 / 2.69 | 2.51 / 2.54 |
| situation a, fund 4.74: n3 sync / n3 stagger | **7.83** / 4.68 | 4.09 / 2.99 | 4.05 / 2.80 |
| unpaid refund balance at year 100 (% GDP, a): sync / stagger | 0.68 / 0.31 | 0.53 / 0.48 | 0.53 / 0.50 |

**What it says.**
1. **The n3 sync breach is the calendar.** In b at 3.5 it falls from 7.8% to 0.17% at 15 phases and 0.03% at 30, level with the other arms; at 4.74 it is 0. The excess peak refund goes with it (6.14 to 2.5 in b; 7.83 to 4.05 in a). The mechanism of 5a is real at 10 phases and does not survive a finer calendar.
2. **Cash and PV do not move.** Refund y1 to 30 (% GDP) is the same to three digits at 10, 15 and 30 phases (n3 sync a 0.215, 0.211, 0.209) and the PV of receipts less refunds against n1 moves by 0.1 point or less (n3 sync a, fund 4.74: -4.56%, -4.47%, -4.47%; n5 sync -8.7% at all three). Every PV and cash result of the normal-paths report stands.
3. **Sync against stagger past year 30 at the finer calendar.** n3 sync's peak refund is 1.4 times n3 stagger's in a (4.05 against 2.80 at 30 phases) and equal in b (2.51 against 2.54); the owed balance at year 100 differs by 0.03 (a). So the sync contrast that remains is a modest peak-refund lump in a, not a liquidity or solvency effect. n5 sync is the same at all three counts (peak 3.3 in a, 0.76 in b), as 5a predicted.
4. **A side finding, not 446c's.** A0 itself breaches far less at the finer calendar in this setting: b at 3.5 2.33% at 10 phases, 0.17% at 15 and 30; a at 3.5 1.73%, 0.07%, 0. At 4.74 it is about 0 throughout. 441c found the headline's breach stable across 10, 15 and 30 phases; this is a different cell (x 34, the proactive council, fund return 3.5). The absolute breach levels at 3.5 in the normal-paths report are therefore calendar-sensitive in all arms; the ranking of arms and every gap in cash and PV are not. I did not extend this to other studies.

**Consequence for the stresses (my proposal; the ruling is "the calendar the test supports").** 15 phases and 30 agree to within seed noise on every measure above, and 15 costs about half the time, so run the stresses at 15; run n3 sync and n3 stagger once more at 10 as a labelled comparison only if the budget allows. 441c's rule stays for the headline papers (10 phases for levels). No default moved, no ledger row.

## 5c. The stresses (run 50617431779 on f643726, `[run5]`; one seed, 1,000 paths, pace x 34, proactive council; read 2026-12-20)

Three jobs, 364 cells, none failed: `stress-a` (110) and `stress-b` (110) at 15 death phases (arms n1 sync, even stagger, even sync, long stagger, n3 sync, n5 sync, plain and with the premium d 2, phi1 0.5; crashes none, A1 to A4; fund return 4.74 and 3.5), and `stress-10` (144) at 10 phases (n1, n3 stagger, n3 sync; A1 to A4 each shifted 0, 1, 2 years; labelled comparison). Shift 0 equals the scenario code to the digit (dry run 50616938201, `equivalence_ok`). **One seed**: differences of a few tenths of a percentage point in breach are within noise (0.1% is one path in 1,000). Every crash also cuts the fund's return, so refunds up, receipts down and the reserve down come together; a fall of the return alone is untested (ruling 8). Logs decoded with `decode_read.py`, all sha256 OK (`tables.md`: stress-a c67846f7, stress-b 4af492e3, stress-10 d50da840). Files: the artifacts cannot be downloaded from the workspace; the tables below are quoted from the decoded logs.

**What it says.**
1. **No crash makes the reserve breach at 15 phases.** Situation a, both fund returns: breach any year 0 in every arm and crash (0.1% in two cells at 3.5). Situation b: 0.1 to 0.5% at 3.5 for every arm, crash or none (no crash 0.1 to 0.5; the crashes do not move it beyond one-seed noise); at 4.74 at most 0.1%. By year 100: 0.
2. **Windows cut the peak refund in a crash, against annual settlement.** Peak refund p95 (% GDP), a, 4.74: A2 (30% fall, year 40) n1 29.1, even stagger 13.9, long stagger 9.7, n3 sync 8.8, n5 sync 4.8; A4 (20% falls, years 30 and 60) n1 21.9, even stagger 10.3, n3 sync 6.4, n5 sync 3.5. Situation b is larger: A2 n1 38.1, even stagger 17.3, n3 sync 10.7, n5 sync 5.4. Under A1 and A3 (slow growth, no sharp fall) the peaks are 2 to 5% of GDP and in a the sync arms n3 and n5 are unchanged from no crash (3.8 and 3.1): their pulse falls on windows the slow-growth crash does not reach (I did not test why).
3. **The premium does not change the stress result.** With d 2 and phi1 0.5 the peak refund moves by at most 0.4 (n5 sync A2 4.83 to 5.24), the unpaid balance at year 100 by at most 0.015, and PV against n1 stays at the premium's own gain (+3.1 to +6.6%, the same in every crash to 0.2 points). Without the premium PV is +0.0% in every crash: the window moves cash, not present value.
4. **The fund's floor and the unpaid balance are ordered by the arms, not by the crash.** Fund L at year 100 (% GDP, a, 4.74): none 927 to 997, A1 277 to 301, A2 499 to 529, A3 192 to 201, A4 424 to 457; the arms are within 9% of each other in every crash. Owed balance at year 100 is lower under a crash than without one for every arm (even stagger 0.42 with no crash, 0.28 to 0.35 in the crashes); n5 sync owes the most (0.71 with no crash, 0.50 to 0.61).
5. **At 10 phases the n3 sync calendar lump comes back, and the crash shift does not decide it.** Situation b, 4.74, breach any year (A1 to A4): n3 sync 2.2, 1.6, 0.8, 1.5% at shift 0; 1.6, 1.7, 0.9, 1.7 at shift 1; 1.6, 1.7, 0.8, 1.5 at shift 2; n3 stagger and n1 0.1 to 0.6 throughout. In a: n3 sync 0 to 0.2. Its peak refund is the highest of the three in A1 and A3 (a 6.3 and 5.8 against n3 stagger 3.6 and 3.5 and n1 4.2 and 3.9) and between stagger and n1 in A2 and A4. Across shifts 0, 1, 2 the n3 sync peak moves within 20% (a A2 25.9, 23.5, 23.1; b A4 20.1, 23.2, 21.4); the worst shift is not the same in every cell (b A4: shift 1; a, b A2: shift 0). So the crash year against the pulse is not a large lever once the calendar is as the model has it; this agrees with 5a (the phase shift did not change breach) and 5b (the lump is the 10-phase calendar).

**Conclusion for the guru.** The normal-paths conclusions stand under the four crashes in the shapes tested: the window does not create a reserve breach, it lowers the peak refund against annual settlement, and the premium adds PV without changing the stress. Not shown: a fall of the return alone, other crash shapes, three seeds (the stress stage ran one seed by the scoped plan), the stalls ng5, ng10, ng20 (a different harness). Size to repeat at three seeds: about 3 times the 2.4 h of the two jobs.

## 6. Open points for the guru

- The model has no feedback from the deferral to the household balance sheet (ruling W2). Delta against overlay shows how much the tax side moves under that approximation (small).
- N41 and N43 cover this study's numbers. I added no ledger row; the dashboard count is the author's.
