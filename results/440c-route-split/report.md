# 440c: the route split as a range. Final report

Study run 50272352774 (brief 440c, driver commit 83966c86, rerun of 50267378004, whose merge step refused a row count; the parts' numbers are the same). Tables: `tables.md`; data `honest.csv`, `zone.csv`, `block.csv`. The register-mix cell reproduces the stored base (`results/436c-fund-rules/runs.csv`, `uncapped`, a, x 34, seed 20261118): 162 fields compared, 0 differ (`check` job of the run). No default and no register row moved.

**Bases (G1).** Honest cells, fund, breach, the nine and tax by period: the proactive council at lag 1, pension-gain lien on, tranche levy N1, 1,000 paths a seed, three seeds. Tolerant zone: 428c's unreactive council, lien on, 999 paths. Block: 434c's household block, unreactive council, 200 paths, three seeds (as 434c).

**Mixes** (A/B/C/D, % of non-pension wealth): register 50/25/8/17; UK household survey (f 0.22, ONS WAS 2020-22) 19/46/3/32; UK with business wealth (f 0.33, Wealth Tax Commission paper 1) 28/40/5/27; UK little self-declaring (sC = sD = 0.1) 30/60/3/7; UK all self-declared 0/0/33/67; and a sweep, f 0.33 with sC = sD at 0, 0.25, 0.5, 0.75. The self-declared shares of the UK rows are the register's own take-up or a bracket: no UK data say what people would choose.

## The headlines as ranges

"UK-anchored" below is the three UK mixes with a take-up (household survey, with business, little self-declaring). The all-self-declared bracket is shown apart; it is an upper bound on self-declaring, not an estimate.

| Headline | Situation a | Situation b | Extremes (mix pair) |
|---|---|---|---|
| **Tax, years 1 to 30**, % of GDP, any x | UK-anchored 4.14 to 5.06; register 4.67; with the bracket 2.83 to 5.06 | 5.94 to 7.13; register 6.63; 4.26 to 7.13 | all self-declared (low), little self-declaring (high) |
| Tax, years 31 to 100 | 3.62 to 3.91 (register 3.74; 4.34 at the bracket) | 9.55 to 10.07 (9.76; 10.79) | the same pair, reversed |
| Tax, years 101 to 300 | 11.8 to 12.6 (12.15; 13.7) | 62.5 to 68.6 (65.1; 75.8) | the same pair, reversed |
| **The nine's year**, x 10 | 233 to 234, all mixes | 198 to 201 (register 199; 195 at the bracket) | no spread in a |
| The nine's year, x 34 | 212 to 234 (register 224; bracket 266) | 104 to 114 (109; 121) | little (early) and all (late) |
| The nine's year, x 70 | 165 to 183 (170; 210) | 90 to 97 (93; 102) | the same |
| Seed range of the nine, x 34 | 14 to 29 years a cell | 1.5 to 4 years | |
| **Fund, year 100**, median % of GDP, x 34 | 207 to 236 (225; 165) | 371 to 449 (410; 310) | the same pair |
| Fund, x 10 | 1,560 to 1,793 (1,698; 1,257) | 2,775 to 3,102 (2,965; 2,361) | |
| **Breach** (paths in a gap), year 100 | at most 0.1% in every one of 180 cells | | |
| Breach, year 300 | at most 1.1% (UK-anchored 1.0%) | at most 1.7%, all self-declared, x 34 | |
| Unpaid | 0 in every cell | | |
| **Block**, % of households, receipts 8% of GDP | 93.4 (UK-anchored and register); 90.5 at the bracket | 93.4 to 94.3; 93.4 at the bracket | all self-declared (low); the schedule scale needed is 8.9 there against 2.8 on the register |

Statements the papers can carry (author to approve):
- **Tax in years 1 to 30:** "4.1 to 5.1% of GDP in situation a and 5.9 to 7.1% in b across UK-anchored route mixes (register 4.7 and 6.6); years 31 to 100 move the other way and by less."
- **The nine:** "The nine's completion year moves by 22 years in a and 10 in b across UK-anchored mixes at the base council pace (x 34), and does not move at x 10 in a; the seed range is 14 to 29 years in a and 1.5 to 4 in b."
- **Fund:** "The fund at year 100 moves by about 15% across UK-anchored mixes (207 to 236% of GDP in a at x 34) and up to 35% with the all-self-declared bracket."
- **Breach and unpaid:** "No path is unpaid and the breach stays under 0.1% of paths at year 100 on every mix."
- **Block:** "The block is 93 to 94% of households on every UK-anchored mix; it is 90.5 to 93.4% when everything is self-declared."

## The tolerant zone and final wealth

Final wealth at first death over the household's own all-honest final wealth, every adult at one alpha with the opening basis at alpha (as 428c S4), x 10 and 34, three seeds. Both x give the same picture; the table is x 10, situation a.

| Mix | α 0.5 | α 0.9 | α 1.25 | α 2.0 |
|---|---|---|---|---|
| Rich List: register | 0.72 | 0.95 | 1.11 | 1.23 |
| household survey | 0.66 | 0.93 | 1.13 | 1.27 |
| with business | 0.68 | 0.94 | 1.13 | 1.26 |
| little self-declaring | 0.83 | 0.97 | 1.07 | 1.14 |
| all self-declared | 0.59 | 0.92 | 1.16 | 1.34 |
| Paying deciles, all UK-anchored and register | 0.995 to 0.999 | 0.999 to 1.000 | 1.000 to 1.002 | 0.999 to 1.003 |
| Paying deciles, all self-declared | 0.990 | 0.997 | 1.007 | 1.019 |

- **Rich List.** The zone's width follows the self-declared share and has no UK anchor beyond that. At α 0.9 only the little-self-declaring mix stays within 5% of honest (0.966, 0.965 in b); at 1.25 none does (6.8 to 16.4%). 428c's finer grid on the with-business mix gave 1% at 0.98 to 1.01 and 5% at 0.92 to 1.08: consistent.
- **Paying deciles.** Within 1% of honest at every alpha on every mix except all self-declared, which reaches +1.9% (a) and +2.3% (b) at α 2.0 and -1.0% at α 0.5.
- **PV of receipts, 300 years, safe rate:** 0.987 to 1.021 of honest on every mix and alpha; the first 30 years move more (0.68 to 1.25, at the all-self-declared bracket).
- **Against the current system** (honest declaration, final wealth over the current system's, x 10, a / b): paying deciles 0.95 to 0.97 (0.99 to 1.00 all self-declared); Rich List 0.15 to 0.67 in a and 0.13 to 0.57 in b. Register 0.24 / 0.21; UK-anchored 0.15 to 0.36 / 0.13 to 0.31. 428c's 0.32 and 0.28 on the with-business mix reproduce here (0.324, 0.279). So **the headline on the Rich List against today's system is a range of 0.15 to 0.36 across UK-anchored mixes, not a point**; it moves with the share that is not on the sale route.
- The zone is read at four alphas, not a dense grid: its edges are not located finer than that.

## Predictions (`predictions.md`, written before the run)

| # | Result |
|---|---|
| 1 | Held: 162 fields, 0 differ |
| 2 | Held: 5.06 (little) to 2.83 (all), register between; spread 48% (a) and 43% (b) of the register's |
| 3 | Held: the other way, by 0.7 to 1.2 points against 2.2 to 2.9 |
| 4 | **Missed at x 34 and 70, held at x 10.** The five named mixes span 54 years (a) and 17 years (b) at x 34; the seeds span 14 to 29 years and 1.5 to 4: the mix range is larger than the seed range in b and, for the bracket, in a only. At x 10 the span is 1 year (a) and 6 (b). I did not expect x to decide whether the mix reaches the nine's year at all; why x 10 pins it is not isolated |
| 5 | **Direction held, size missed:** early tax and fund move together; the fund spread is 32 to 35% of the register's against a predicted 25% |
| 6 | Held at year 100 (0.1% at most); **a year-300 gap reaches 1.7%** (all self-declared, b, x 34), which my wording left open |
| 7 | **Partly missed:** deciles within 1% on four of five mixes; the all-self-declared mix reaches +1.9 to +2.3% at α 2.0. The Rich List parts held |
| 8 | Held |
| 9 | Held: reached in all ten; block 90.5 to 94.3%; named mixes within 4 points |
| 10 | Held: 5.31, 4.68, 4.06, 3.45, 2.83 (a); no turning point |
| 11 | Held for the early tax (it does not depend on x); the nine's order is the same at x 34 and 70 |

## A recommendation on the central split (no default moved)

- **Keep the register's 50/25/8/17 as the model's central value, and always show the range beside it.** It lies inside the UK-anchored range on the tax (4.7 against 4.1 to 5.1), the nine at x 34 (224 against 212 to 234) and the fund (225 against 207 to 236). It is nearer the "little self-declaring" end than the household-survey end, because its fungible share (58%) is higher than the UK's (22 to 33%).
- **The share of the fungible routes (f) does the most work; the self-declared share (sC, sD) the second most.** On the tax in years 1 to 30, f moves the mix 4.14 (0.22) to 4.30 (0.33) at the register's take-up, and the self-declared share moves it 5.31 to 2.83 at f 0.33. So the author's calibration question is the self-declared share, which no UK data answer.
- If a central UK value is wanted: **the with-business mix at the register's take-up** (28/40/5/27): 4.30 and 6.15 on the tax, 229 and 112 on the nine, 213 and 382 on the fund. It sits in the middle of the UK-anchored range on every headline.

## What this cannot show

- The mixes are fixed shares over the whole horizon; nothing models which route a taxpayer would choose.
- Block runs at 200 paths and a target of 8% of GDP at cap 1.0; other targets and shapes are 434c's.
- The nine's year at x 10 against x 34 and 70: the cause is not isolated.
- The zone's alphas are 0.5, 0.9, 1.0, 1.25 and 2.0 (chosen here, not ruled).
- The household survey's account of financial and business wealth as all fungible is generous; ONS has suspended accredited status for the 2020-22 round.

Runs: 50272352774 (commit 83966c86, the study; read); 50267378004 (merge step refused, not used). Brief 440c, branch `code/440c-route-split-range`.
