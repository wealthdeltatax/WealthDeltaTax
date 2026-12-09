# 340c: how the fund's targets are built, how often S is short, and why L grows

Run 48385009320, commit e1595068, both situations, fixed threshold, the author's point (reserve 0.5%, government pays the running cost 20 years, carry on, `etb`), levy N 3, 2 and 1, `line_growth` `persons` and `cohort`, 200 paths by three seeds (20261118 to 20261120), 300 years. Full tables: `tables_a.md`, `tables_b.md`. The figures below are the levy N 3 cells; N 2 and N 1 move them by a few points and change no reading. Medians are over the pooled 600 paths. Nothing under `model/` changed.

## Answer in brief
- **S is rarely short; L is not bounded.** After S has first filled, S is below S* at the year end in 2.7% (a) and 0.1% (b) of path-years, and empty at the refunds in 0.5% and 0.0%. L tops S up in 17% of years in every path, and L stands 9 to 37 times its target (a) and 5 to 207 times (b) in the median path.
- **L\* is bounded until about year 250; L is not.** L\* rises to 94.4% of GDP by year 100 (a) and 50 (b), set by the replacement part, and holds there. It takes off after about year 250, to 1,469% (a) and 16,019% (b) of GDP at year 300. The stock L grows from the surplus all the way: the model holds the surplus in L here (the cap flag is off).
- **What drives it is the arm's aggregate wealth growth.** All wealth rises from 5.7 times GDP to 595 (a) and 5,862 (b) times GDP at year 300: 3.5% (a) and 4.1% (b) a year over the horizon against 1.57% for GDP. Receipts and A follow the base.
- **The lines' construction explains little.** `cohort` lowers wealth over GDP by 14 to 16% (a) and 16 to 23% (b) from year 150 and leaves the 10-year growth at 3.54% and 4.14%, the same as `persons`.
- **Calibration:** S\* is sized on a series that includes the levy and the spikes of the gains; it fits what S is used for only by accident. The proposal is at the end.

## 1. How the targets are built (for the author)
`core/waterfall.py` `waterfall_fund` (line numbers of the file as merged), `core/fund_design.py`.
- **Receipts and refunds.** The fund gets gross receipts `rec = WDT + levy + refunds` and pays gross refunds `ref` (`core/revenue.py:461`, `rec = wdt + lev - run['refund']`). The WDT is a tax on the year's gain, so a year of falls pays refunds.
- **A, the reserve unit** (`fund_design.py:46`, `reserve_unit`; `waterfall.py:105`): A2 (the default, `DEFAULT` at `fund_design.py:20`), the mean over the last w = 5 years of the positive part of the net receipts `rec - ref`. The levy is in it.
- **S\*** = s A, s = 3 (`waterfall.py:106`; the alternative `s_b` is s_b times the largest refund of the last ten years, `fund_design.py:56`, not used).
- **L\*** = max(l A, n (D + Delta)), l = 3, n = 3 in these runs (`waterfall.py:159`). D is the revenue of taxes already cut and replaced, Delta the cost of the next planned step (the replacement hook, `waterfall.py:158`). The register's central n (I-D8l) is 0; the council context sets 3, and the run's own record says 3.
- **The cap** C = S\* + L\* and what leaves (`waterfall.py:178` to `194`): with the cap flag on, everything above C leaves the fund the same year; with it off (the extra-cut case E0, which the council runs: `fund_switches.py:64` to `65`; the run record says `cap on False`), cash above target stays in L (`waterfall.py:192` to `193`). The release `fund_cap` (336c, `waterfall.py:200` to `204`) is off.
- **The year** (`waterfall.py:123` onward): the return revalues S and L (124); 1 refunds are paid from S, then L, the rest unpaid and carried, a fund failure (131 to 134); 2 receipts arrive, a carried refund is paid first (139 to 141); 3 the running cost: the government's grant first, then cash, then L (142 to 149); 4 S is restored: what S holds above S\* goes to the residual, a shortfall is filled from cash, then from L (the "L tops S up" flag, 150 to 157); 5 the replacement D is paid from cash, then L, what L cannot meet is a political failure (161 to 167); 6 L is refilled from the residual to L\* (169 to 173); then the surplus.
- **What the mechanism implies.** S\* and L\* both scale with A, so a rising A raises both. A is a mean of the positive part of receipts, so a few years of large gains lift it for five years and nothing lowers it faster.

## 2. How often S is short (levy N 3; after S has first filled)
| | a persons | a cohort | b persons | b cohort |
|---|---:|---:|---:|---:|
| S below S\* at the year end: share of paths ever | 52.8% | 53.3% | 21.0% | 31.8% |
| the same, share of path-years | 2.7% | 2.9% | 0.1% | 0.3% |
| S empty at the refunds (L at work): paths | 48.3% | 48.0% | 5.5% | 8.7% |
| L pays a refund: paths | 33.8% | 33.0% | 5.5% | 7.5% |
| L tops S up: paths; share of years | 100%; 16.8% | 100%; 16.6% | 100%; 16.6% | 100%; 15.6% |
| first year of S below S\*, median (P10 to P90) | 101 (2 to 157) | 101 (70 to 160) | 79 (3 to 247) | 84 (53 to 229) |
| refund unpaid (fund failure), paths | 21.8% | 21.5% | 0.0% | 1.3% |
| largest top-up in a year, multiple of S\*: median, P90 path | 0.85, 1.00 | 0.83, 1.00 | 0.70, 0.91 | 0.67, 0.92 |
| largest shortfall of S below S\*, % of GDP: median, P90 path | 1.3, 14.4 | 2.4, 13.0 | 0.0, 4.2 | 0.0, 9.8 |

Read: the worst year of a median path takes 70 to 85% of S\* out of S, and 1 in 10 paths empties it. S is not "rarely if ever dry": in situation a, S is empty at the refunds in about half of the paths and a refund goes unpaid in 22% of them (29% at N 1). The unpaid refunds come with L at zero (the P10 of L over L\* is 0.00 from year 100 on in a): L is spent on the replacement D, 50% of the a paths end in a political failure. In situation b S holds in 94% of paths and no refund goes unpaid under `persons`. The first year of S below S\* is the opening years in the all-years figures (94 to 99% of paths, the fill) and late for the after-fill figures. L tops S up in every path, in a sixth of the years (about 49 years of 300): S is routinely drawn on and refilled from L, not only in a crisis.

## 3. Why the fund grows (levy N 3, `persons`; medians)
| Year | all wealth / GDP a | payers' wealth / GDP a | A % GDP a | L\* % GDP a | L % GDP a | all wealth / GDP b | A % GDP b | L\* % GDP b | L % GDP b |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 5.65 | 5.06 | 4.3 | 12.9 | 0 | 5.65 | 6.7 | 20.2 | 0 |
| 25 | 6.39 | 5.77 | 7.9 | 23.8 | 233 | 10.06 | 14.6 | 43.9 | 317 |
| 50 | 8.05 | 7.41 | 7.1 | 38.9 | 555 | 16.96 | 18.3 | 94.4 | 515 |
| 100 | 14.88 | 14.88 | 9.5 | 94.4 | 940 | 41.26 | 25.7 | 94.4 | 1,841 |
| 150 | 35.0 | 35.0 | 10.5 | 94.4 | 1,119 | 138.5 | 26.4 | 94.4 | 6,518 |
| 200 | 89.8 | 89.8 | 8.1 | 94.4 | 2,000 | 517.2 | 25.1 | 94.4 | 26,359 |
| 300 | 594.9 | 594.9 | 489.8 | 1,469 | 23,094 | 5,862 | 5,340 | 16,019 | 445,145 |

GDP in the run is a constant 1.57% draw. The arm's 10-year aggregate wealth growth is 2.0% at year 25 rising to 2.8 to 3.6% (a) and 3.5 to 4.1% (b) after year 50: the base outgrows GDP by 0.4 to 2.0 points a year (a) and 1.9 to 2.6 (b) (the record for 341c). Payers go from 50% to 100% of adults by year 100 (a) and 50 (b).
- **The two parts of L\*.** The n (D + Delta) part is bounded: it reaches 94.4% of GDP (three times the nine taxes' revenue) by year 100 in a and 50 in b and stays; Delta is at most 3.3% of GDP. The 3 A part is 13 to 31% of GDP (a) and 20 to 85% (b) until about year 200 and 69% (a), 507% (b) at year 250, then follows A to 1,469% and 16,019% at year 300. So L\* is bounded at 94.4% of GDP by the replacement part until the 3 A part passes it, after about year 250, because A does.
- **What A is.** Over years 25 to 200 median A is flat (7 to 10% of GDP in a, 15 to 28% in b) while all wealth over GDP rises 15-fold in a. A includes the levy (its share was not recorded separately) and the WDT, which is a tax on the year's gain: the single-year gross WDT take is 0.0 to 15% of GDP in most years and a spike (10.3% at year 75 and 14.7% at year 150 in a, 46% and 60% in b), with a common year pattern in every cell. A is a mean of those, so it is held down in typical years and carried up by spikes. The rate on payers' wealth is 0.04 to 4% year by year (it is a rate on gains); the base grows 100- to 1,000-fold, so the receipts at year 300 are 2,230% of GDP (a) and 25,170% (b).
- **Which driver.** The base (the arm's aggregate growth above GDP); the payer set (50 to 100%) in the first 100 years; the rate (on gains, tied to the return draw) for the spikes. The descent plays no part: the threshold is fixed.
- **L, not L\*, is the fund's growth.** With the cap flag off the surplus stays in L: L is 233% of GDP at year 25 and 940% at year 100 in a, while L\* is 24 and 94%. L over L\* is 9 to 37 (a) and 5 to 207 (b) in the median path.

## 4. `persons` against `cohort` (levy N 3)
`cohort` lowers wealth over GDP by 14 to 16% (a) and 16 to 23% (b) from year 150, A by up to 17% (a; 3% higher at year 200) and 11 to 21% (b), L by 41 to 80% (a) and 29 to 32% (b) in the median path. It does not change the growth: 10-year aggregate growth at year 300 is 3.53% against 3.54% (a) and 4.14% against 4.14% (b). The lines' construction (335c) is a level effect of 15 to 20%, not the cause of the explosion. `cohort` raises the failures: political failure 51.8% against 50.0% (a) and 40.8% against 33.5% (b), refund unpaid 1.3% against 0% (b).

## 5. Are the targets mis-calibrated?
- **S\*:** the level is roughly right for what S does in a median path (the worst year takes 70 to 85% of it) but S\* is sized on A, which contains the levy and the spikes of the gains, and the drain of S is the refunds. So S\* is too high in the receipts' boom years and has no link to the refund that S is for. In situation a it is too low where it matters: half the paths run it empty and a fifth fail a refund.
- **L\*:** bounded by n D at 94% of GDP until about year 250, so not mis-calibrated as a target until then. After that the 3 A part inherits the arm's base growth and becomes 15 to 160 times GDP at year 300 (1,469% a, 16,019% b). The fund L is mis-sized only in the sense of the cap: with it off it is a sink.
- **A proposal, not a change:** (1) size S\* on the refunds it pays: `A3` (the mean annual refund over w years, already in `reserve_unit`) or `s_b` (a multiple of the largest refund of ten years): the study of that setting is the follow-up; (2) bound the 3 A part of L\* by a multiple of GDP or take l A from A3, so L\* is at most max(n (D + Delta), a multiple of GDP); (3) keep the cap flag on, as the register central (I-D8n 1) does, so the surplus leaves instead of piling in L. Evidence for (1) and (2) is the table above, not a run of the alternatives; A3 and `s_b` were not tested here.
- **Do not read the explosion as a calibration problem.** It follows from the arm's aggregate growth above GDP (3.5% and 4.1% against 1.57%). Any calibration that tied A to GDP would hide that; 341c is the place to settle the external rate.

## Limits
Three seeds of 200 paths, one point; single-year medians of the gross receipts are spiky and common across paths and cells (a common year pattern of the draw, not investigated here), so read A and the 10-year growth, not the single-year gross. The levy's own share of A was not recorded separately. The comparison in section 4 uses the medians of the same year across variants. The tables for levy N 2 and N 1 and the P10 and P90 of S and L over their targets are in `tables_a.md` and `tables_b.md`.
