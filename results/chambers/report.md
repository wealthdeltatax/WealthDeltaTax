# 445c: the DR pool and the TP bond on the household arm (agent 6, 2026-12-19)

Run `445c chambers` 50453910465 on `7ef155e2` (three seeds 20261118, 20261125, 20261201; 200 paths each; situations a and b never pooled; 434c's schedules `council_logistic` and `proportional`, cap 1.0, "434c schedule, rho = 1"; household arm of 434c, heir assessed at min(rate, 1)). Every figure is in `tables.md` (generated from `rows.csv.gz`, 391,060 rows, which with the per-path records `records.npz` lives in the run's artifact `chambers-50453910465`; the repo holds the tables). Brief 445c measures and ranges only: no chamber design, no legitimacy rule, no headline.

**Labels that apply to everything below.** Every TP figure is **idealised: net payers only** (only a type that pays more than it receives can join). The age proxy is the death phase, nothing else (no real ages). No switch has a default: each figure names its switch. The bond grid, the acceptance forms, the materiality cut and the safe return are **assumptions** (no evidence in the model); the stated-net-worth gap and the cash people hold are unknowns. A range is the lowest to the highest over the situations (a, b) and the two shapes unless a seed range is said. Seeds agree within 0.5 points on every pool share (prediction 17).

## 1. Checks
The DR pool with TP empty equals 434c's `share_adults` (difference 0), flat acceptance of 100% equals the pool (0), the FS bound check moves no pool share (3e-15), no net beneficiary is ever in TP (0). The levels reproduce 434c's receipts (council a seeds: 3% target 2.89 to 3.03, 5% 4.89 to 5.09, 8% 7.84 to 8.07, peak 11.47 to 11.62; 434c's peak 11.56). Table 1 of `tables.md` has every level and its seeds. The 434c scales are not stored in the repo, so the driver re-solved them (seed 1).

## 2. DR: the pool
**Pool = adults not in TP and not in FS.** Beneficiary share of the pool, TP empty (idealised: TP removes only payers, so any TP raises it):

| receipts | cut 0 | cut £500 | cut £2,000 | cut £5,000 |
|---|---|---|---|---|
| 3% | 98.8 to 99.0 | 98.6 to 98.9 | 96.4 to 98.0 | 73.7 to 76.6 |
| 5% | 96.8 to 98.1 | 95.9 to 97.7 | 91.8 to 95.1 | 68.5 to 73.5 |
| 8% | 91.7 to 94.2 | 90.3 to 93.2 | 84.2 to 89.5 | 61.8 to 68.0 |
| 12% | 83.5 to 85.3 | 81.9 to 84.0 | 75.5 to 79.4 | 54.9 to 59.6 |
| peak (a 11.6, b 14.6 to 15.8) | 77.9 to 83.5 | 75.2 to 81.9 | 69.6 to 77.0 | 51.7 to 57.9 |

(percent of the pool; materiality cut in pounds a year an adult, an assumption.) The mean gain of a beneficiary is £10,000 to £11,500 a year an adult at every level.
- **Level matters more than anything else the chamber changes.** From 8% to 12% receipts the pool's beneficiary share falls 8 to 11 points; a TP of any size at floor £250k or more moves it by under 2 points at 8% (section 3), and the FS bound check by none.
- **The joint of wealth and income is a larger unknown than the seeds.** On rank correlation 0.6 or the ONS 15140 table the pool share at 8% is 96.2 to 98.1% (independence: 91.7 to 94.2%) and at 12% 91.2 to 93.5% (83.5 to 85.3%): 3 to 9 points, against a seed range under 0.5.
- **Acceptance (serving once drawn).** A flat rate changes nothing (10 to 100%: the serving share equals the pool's, selection 0.00 points): the rate is the first unknown and this arm cannot inform it. Selection by stake raises the serving members' beneficiary share above the pool's: step at £500 +0.7 to +1.0 points at 8%, +1.2 at 12%; step at £2,000 +2.4 to +3.3 at 8% (serving 89 to 93% of the pool), +4.0 to +4.2 at 12%; step at £5,000 +4.0 to +5.5 at 8% (serving 64 to 70%), +8.5 to +8.9 at 12% (serving 60 to 63%). Logistic forms give 70 to 100% of the step's effect. The serving members' mean gain rises with the step (£10,950 to £13,860 at 8% in a, council). Selection never reverses the sign: the larger the stake threshold, the more serving members are beneficiaries.
- **Path reading (G6, DR only).** The pool's beneficiary share by period of the walk (years 1 to 10, 11 to 20, 21 to 30), TP empty: at 3 to 8% it is flat within 3 points in a (council a 8%: 92.9, 93.4, 92.5) and falls over the walk in b (council b 8%: 96.4, 94.8, 91.1); at 12% and at the peak it **rises** in a (council a: 75.0, 86.3, 92.6) and is flat or rising in b (council b 12%: 86.1, 86.5, 84.0; peak 69.8, 81.1, 88.2). At the high levels the pool starts with fewer beneficiaries than the whole-walk figure and ends with more, so the whole-walk share overstates early-years support by 8 to 10 points at the peak. The four time measures are 444c's and are not computed.
- **Age proxy (death phase, labelled).** Beneficiary share of all adults by phase falls with the phase (later first deaths pay more): council a 8% 94.0 (phase 1) to 92.0 (phase 10); 12% 86.0 to 82.5; b peak 84.3 to 74.4. The (line × decile × phase) unit gives the same pool share as the phase-mean unit to 0.2 points (e.g. 93.0 against 93.0), so the phase proxy adds composition, not a different pool.
- **FS bound check (G1).** Taking f = 0.1% of adults from the pool pro rata leaves every pool share unmoved (to 3e-15; pool size 0.9990). An FS member who would sit in TP leaves it: TP moves by at most 0.1 point of adults. The 25% vote share is not modelled.

## 3. TP: the bond (idealised: net payers only)
Base grid: cooling-off c = 1, holding horizon H = 30, u = 0 unless said; 504 settings × 20 cells are in the artifact, the printed tables show corners and cuts. **Who is a payer** (level 8, line's net beneficiaries): D1 to D7 100%, D8 96 to 99%, D9 74 to 84%, D10a 60 to 65%, D10b and the Rich List 0%. So payers are about 6 to 8% of adults at 8% receipts and the model's TP cannot exceed that.
- **Size (share of adults), 8% receipts, safe return 1%, b 0 to 10%.** Floor £50k: 3.6 to 6.1% (strict and loose within 0.2 points); at the peak 11.0 to 13.8%. Floor £250k: 1.0% strict (D10b), 1.0 to 1.6% loose. Floor £1m: **0.001% strict** (only the Rich List can fund it in cash: D10b's non-pension net financial wealth is about £0.76m), 1.0 to 1.2% loose (D10b). Floor £5m: 0.001% strict; 0.1 to 0.8% loose.
- **Share of WDT receipts paid by TP, 8%.** Floor £50k: 35 to 58%. Floor £1m: 25 to 51% loose, 6 to 15% strict (the Rich List alone). The pool share rises by 1 to 5 points: at floor £1m 94.0% (a council, loose) against 93.0% (TP empty); at floor £50k 98.3%.
- **b (share of stated net worth).** No effect up to 10% in any printed cell except floor £50k at the peak and b = 20%, where D10b drops out (TP 5.4% to 4.1% loose, to 0% strict; pool share 98.3 to 96.9% and 93.0%): the floor binds for every line below the top. **u (understatement 0, 25, 50%) has no effect** in any printed cell, for the same reason.
- **Safe return.** The strongest switch among the assumptions: at floor £250k loose, 8%, TP size is 1.0% at 0% safe return, 1.5 to 1.6% at 1%, 3.4 to 3.9% at 2% in a (b: 1.0, 1.0, 1.1 to 1.4%). It rises because a higher safe return lowers the carry. **Cooling-off and horizon:** with H = 10 a cooling-off of 5 years cuts TP at floor £50k by 20% in a (5.3 to 4.1%) and 35% in b (3.5 to 2.3%); with H = 30 by under 8%. At floor £1m loose TP does not move with c or H (D10b's stake is large).
- **Flood test (u = 0, safe 1%, b 5%, 8% receipts, control share q of TP).** One funder: capital = q/(1−q) × TP persons × the members' mean bond. Floor £50k (a): £27.8bn at q 10%, £123bn at 33%. Strict cash: no line can fund either (RL1's cash is about £7.5bn). Loose cash: RL1 (£38.9bn) can fund q = 10% (carry below its bill in 85% of paths: deterrent in only 14.5% of paths in a, 3.3% in b) and no line can fund 33%. Strict cash at floor £1m (TP = the Rich List): £3.8bn at q 10% (one line able, carry below its bill: **not deterrent**), £17bn at 33% (no line able: deterrent). Loose cash at floor £1m (TP = D10b): £67bn at q 10%, no line able. Floor £5m loose: deterrent in 78% of paths in a and 21 to 22% in b (0.2 to 1.6 lines have carry below their bill). **Where TP is the Rich List only, a 10% control share is cheap for the funder; where TP has hundreds of thousands of members it is out of reach of any single line.** Coalitions of lines are not modelled.

## 4. What is no longer comparable with the single-chamber figures
- 434c's block is the share of **all households**; DR's denominator is the pool (adults minus TP and FS): the TP-empty figure equals 434c's adults' share exactly, a TP of any size raises it.
- DR **serving** members are a selected set: the 434c figure is not the share that votes; the serving share and the selection effect (section 2) say how far apart they are, the acceptance rate is unknown.
- TP seats are equal weights, not wealth weights; TP's mean net bill is not a population figure.
- Receipts levels are 434c's (rho = 1); they are not 443c/444c's retired-fraction levels. A rerun on 444c's definition is a follow-up.
- The unit is the line × decile (434c's), the line's persons all alike; no figure here is a person's.

## 5. The real world (G3): what the idealised TP cannot say
The model lets only net payers into TP. A real bond chamber would also draw net beneficiaries (holding a £50k bond, or having it lent) whose stake in keeping the WDT is the opposite sign; the model says nothing about their seats. The model's payers are 6 to 8% of adults at 8% receipts, so **the seats the model cannot speak about are all seats held by the other 92 to 94% of adults**; their share of TP is unknown, not zero, and it grows with a low floor and loose cash. Also outside: forfeiture, funding by a third party's loans, coalitions, and the cost of understating net worth.

## 6. Unknowns, named and not filled
The acceptance rate of DR and its dependence on the stake; data for stated against true net worth; the cash people hold (the line's mean non-pension net financial wealth is a stand-in; negative shares floor at zero); real ages; the safe return and the cooling-off's effect on joining (the carry's return is the line's mean growth of wealth in the walk: a proxy); the size of FS (the Fiscal Sovereign Chamber's 25% share is not modelled). **With real ages these would change:** the pool's composition by age, the phase layer, the path reading's attribution to cohorts. The line-level beneficiary shares and TP's size by line would not.

## 7. Predictions scored (`predictions.md`)
| # | Prediction | Result | Score |
|---|---|---|---|
| 1 | TP empty = 434c `share_adults` | difference 0 | right |
| 2 | pool share, floor ≥£250k, 8%: a 93 to 96, b 92 to 96 | a 93.0 to 94.5, b 94.2 to 95.1 | right |
| 3 | 12% and peak: a 83 to 86 (peak 83 to 85), b 84 to 88 (peak 80 to 86) | a 83.5, peak 83.3 to 83.5; b 85.3 and 83.8; **b peak 78.5 and 77.9** | right except **b peak (78.5, 77.9: below 80)** and b proportional 12% (83.8, just below 84): **wrong** |
| 4 | cut £2,000 at 8% falls 0 to 6 points | council 4.5 (a), 4.7 (b); **proportional 7.2 (a), 7.6 (b)** | wrong for the proportional shape |
| 5 | cut £5,000 falls 5 to 30 | 25.6 to 30.0 | right (b proportional at the edge, 30.0) |
| 6 | step £2,000: +0 to 8 at 8%, +2 to 14 at 12% | +2.4 to +3.3, +4.0 to +4.2 | right |
| 7 | flat acceptance = pool | selection 0.00 | right |
| 8 | TP size, strict cash, floor ≥£1m: a 1 to 3%, b 1 to 4% | **0.001%** | **wrong**: D10b's cash is £0.76m, below £1m; only the Rich List can fund |
| 9 | floor £50k, loose: 10 to 40% | **a 5.4 to 6.1%, b 3.6 to 5.0%** at 8% (11 to 14% at the peak) | **wrong** at 8% (net payers only is a small set); right at the peak |
| 10 | TP's receipts share, floor £1m, 8%: 35 to 80% | loose 25 to 51%; strict 6 to 15% | right for b and a council loose; **wrong** for a proportional (25%) and for strict cash |
| 11, 12 | net beneficiaries in TP | zero by G3 | superseded, not scored |
| 13 | carry against net position by line | not tabulated by line; under G3 D1 to D8 are never members | not scored |
| 14 | flood q 33%, floor £1m: capital below D10b-and-above wealth | £17bn (strict) to £296bn (loose, a), above every line's cash; above RL1's wealth too for loose | **wrong** (seat count and bond size understated by an order of magnitude) |
| 15 | deterrent only at floor £5m and b ≥10% | deterrence depends on q and TP's size, more than on the floor: deterrent in all paths at q 33 and 50% for floors £50k and £1m, in 22 to 78% of paths at £5m loose, and not at q 10% where TP is the Rich List only or RL1 can fund it | **wrong** |
| 16 | u 50%: 0 to 1 point | 0.0 | right |
| 17 | seeds under 3 points | under 0.5 | right |

Wrong calls are findings, not fixes: 8 and 9 show TP under net-payers-only is far smaller than the both-sign guess; 14 and 15 show that who can buy a control share depends on TP's size.

## 8. Deviations and limits
- The grid is printed as corners and cuts; the full 504 × 20 grid, the per-path records and all rows are in the artifact only (15 MB, not in the repo). The b ≥ 10% flood cells and the u rows are not printed.
- The both-sign join rule (optional, G3) is not built: it would add a stage.
- The carry's return is a proxy; strict cash is a line mean (D10a, D10b and the Rich List take the D10 mix).
- A flood funder is one line; coalitions are not modelled.
