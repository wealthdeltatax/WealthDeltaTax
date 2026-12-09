# 335c: why the lowest wealth lines grow faster than the threshold

Brief 335c, run 48148754244 (stages `contrib` and `replace`), commit 3a7ed65e on `code/335c-threshold-growth`. Analysis only: nothing under `model/` changes and no default changes. The 268c council, household arm, fixed threshold, seed 20261118. Every figure is in `tables.md` (all tables), `growth_parts.csv` (the contribution table, lines D1 to D10a) and the run's `contrib.json` and `replace.json` (printed in the run log).

## Result

**It is a construction of the household arm and its assumptions, not a code defect and not a data feature.** In the pack's raw lines, with no reinvestment boost, D1 to D5 already grow 5.6, 3.8, 2.9, 2.6 and 2.2% a year against the index's 1.57%. Between 52% (D5) and 85% (D1) of that growth is the saving and the pension accrual that the arm pays every line out of income; the class returns are -0.7 to 1.1 points. The 307c explanation (one return path on every line, so the gap is class mix and leverage) was only right for D1.

| Where D1 to D5 growth comes from, mean of years 1 to 100, points a year (untaxed mean path) | D1 | D2 | D3 | D4 | D5 |
|---|---:|---:|---:|---:|---:|
| **Raw lines (no reinvestment boost)** | | | | | |
| class returns at year-1 weights | -0.69 | 0.31 | 0.65 | 0.95 | 1.06 |
| drift of the class weights | 1.53 | 0.52 | 0.23 | 0.05 | 0.02 |
| debt rule (a negative balance earns 0) | 0.03 | 0.00 | 0.00 | 0.00 | 0.00 |
| new saving (1% of income) | 0.85 | 0.51 | 0.35 | 0.27 | 0.20 |
| pension accrual (5% of income) | 4.06 | 2.44 | 1.69 | 1.30 | 0.96 |
| total | 5.78 | 3.78 | 2.92 | 2.58 | 2.24 |
| **Situation a** (1.1%, s 68.64%): the same parts, plus reinvested yield | +1.07 | +1.22 | +1.32 | +1.29 | +1.42 |
| total | 6.56 | 4.65 | 3.89 | 3.55 | 3.33 |
| **Situation b** (2.1%, +3.509 pp on every class): class returns | 2.82 | 3.82 | 4.16 | 4.46 | 4.57 |
| total | 7.92 | 5.98 | 5.34 | 5.22 | 5.08 |

(a: the other parts are the raw ones within 0.1 point, except saving and accrual which fall 0.05 to 0.3 as wealth grows faster; `tables.md` has all of them.)

**The mechanism.** Each line is one representative adult who earns the band income, saves 1% of it and pays 5% of it into a pension, every year for 100 years, and never leaves the line. D1 to D3 all take the same income (£28.6k, the low bound of I-D9a); their wealth is £2.7k, £15k and £38k per adult. The same flow of about £1.7k a year is 63% of D1's wealth in year 1 (growth in year 1: 63%), 11% of D2's and 4.6% of D3's. The growth rate of a line is therefore roughly flow over stock and falls as the stock builds, while the index rises at a fixed 1.57%. D1's 5.6 to 6.4% a year over 100 years is a rate falling from 63% to 2% (raw) or 4% (a), averaged. D1 also has a net financial balance of -105% of its wealth (debt netted inside the class): as it pays down, the mix drifts and adds 1.5 points; the debt rule adds 0.03.

**What the other lines show.** D6 to D10a grow 1.7 to 2.2% raw (above the index too) from class returns of 1.1 to 1.2 points plus saving and accrual (0.5 to 1.1 points). The tail lines (D10b and RL) grow 1.4% raw: no income flow, class returns only. So the gradient across lines is the income flow over wealth, not the returns, which are the same on every line to within the class mix.

**Situations a and b lift every line, not only the lowest.** In a the 255c reinvested yield (`max(s y W - R, 0)` on net financial and pension, with the overlap with saving taken out) adds 1.1 to 2.1 points to D1 to D10a, most to the rich lines. In b the +3.509 pp on all four classes makes the class return 4.5 to 4.8 points on D4 and up. The mean-path growth of all wealth-weighted lines is 1.8% raw, 3.3% a and 5.0% b, against GDP per head 1.57%: the arm's wealth over GDP drifts by about +0.3, +1.7 and +3.4 points a year in the three cases (a different measure from 237c's calibration to 1.1 and 2.1; not compared further here). D1 sits 3 to 4 points above those averages and D5 at them.

**Same in the raw lines and after the scenario?** The ranking and the cause are the same (flow over stock, D1 to D5 above the rest); the level is not. Raw: D4 crosses the threshold in year 56 on the mean path, 43 in the kernel median, D5 in 21 and 16; D1 to D3 never on the mean path (the kernel: 55%, 51% and 39% of paths never cross). a: D1 78 (26% of paths never cross), D5 17. b: D1 47, D5 6, no line fails to cross.

**Check.** The split closes to 1e-15 in raw and b. In a it leaves the reinvested yield as the residual (up to 2.6 points), which is the 255c wrapper's term and is reported as such. The kernel's own 200-path run reproduces 307c: a, median growth 6.15, 4.40, 3.57, 3.18 and 2.88% for D1 to D5 (307c: 6.2, 4.4, 3.6, 3.2, 2.9). The mean-path walk is 0.1 to 0.5 points above the kernel median for D1 to D5 (path deviation and, for lines that have crossed, tax).

## Artefact, assumption or data feature

- **Construction (an artefact of the arm).** A line is a person, not a cross-section. A decile's membership turns over in any population: those who accumulate move up and new low-wealth adults come in. The arm keeps the same representative adult in D1 for 100 years, saving into the line, so the line's wealth grows far faster than the distribution's. This is why the lowest lines can pass an index that the whole distribution does not. This is a reading of how the code is built (`line_state` and `HouseholdHook` in `arm.py`: no leaver and no decile reset; heirs inherit the line), not something the run tested. The death phases pass wealth to the heir inside the same line.
- **Assumption (labelled in the register).** The saving ratio (1% of income) and the pension accrual (5%, I-D1k) are the same for every line and the income of D1 to D3 is one value. The accrual is the larger part and the household step is called with no pension withdrawal (`pen_out` is not set), so the lowest lines never draw down. Nothing in `research/notes/OA-20261208-01` supports these as rates for low-wealth groups: it finds no saving rate or reinvestment share by wealth group, only a gradient (the lowest income quintile added £80 of liquid saving over the pandemic against £4,200 in the highest, and a 0% passive return in the bottom wealth quintile, 2018-20 to 2020-22). The 1% saving ratio gives D1 about £290 a year, the same order as the £80; the accrual of £1.4k a year is not in that evidence.
- **Data feature (small).** The very low starting wealth of D1 to D3 (ratio to the threshold 0.02, 0.10, 0.25) is the pack's. It is what makes a fixed flow a large share. D1's negative net financial balance is the pack's too.

So the 100% payer share of `fixed` in 307c follows from the lines' construction, not from the pack's distribution or the class returns. It does not tell what a threshold at GDP per head does to the real distribution.

## A more defensible rate and its effect

In the model's terms a line that stands for a decile should keep its place in the distribution: its wealth grows at the aggregate rate, which on the evidence note's anchors is GDP per head (1.57%) plus the drift of wealth over GDP of 0, 1.1 or 2.1% a year, i.e. 1.57, 2.7 or 3.7%. That is a reasoning step, not an estimate: the note finds no payer-specific rate. The brief's rates, 1.57% and 2.1%, are applied as the total yearly growth of the capped lines. Median payer share over 1,000 paths; "nine never" is the share of paths in which the nine taxes are never fully replaced. The cap shifts the yearly growth of the chosen lines by the mean-path excess over the rate, applied on every path (class balances scaled together, account kept closed; a driver patch, off in the model).

| Situation, lines capped | rate | payers, year 20 / 50 / 100 | nine never | political failure |
|---|---|---:|---:|---:|
| a, none (model) | D1 to D5: 6.3 to 3.3% | 60% / 70% / 100% | 43.6% | 21.2% |
| a, D1 to D5 | 2.1% | 50% / 54% / 60% | 50.3% | 18.1% |
| a, D1 to D5 | 1.57% | 50% / 50% / 50% | 50.5% | 18.2% |
| b, none (model) | D1 to D5: 7.7 to 5.1% | 70% / 100% / 100% | 3.8% | 18.4% |
| b, D1 to D5 | 2.1% | 50% / 59% / 60% | 6.4% | 24.7% |
| b, D1 to D5 | 1.57% | 50% / 50% / 50% | 6.4% | 24.7% |

- The payer share stops at 50 to 60% instead of reaching 100%: at the index's own rate D4 and D5 never cross (ratios 0.50 and 0.83), at 2.1% D5 crosses and D4 does not. D1 to D3 are not payers in any capped case.
- The nine's never-finish share rises by 7 points in a (43.6 to 50.3 and 50.5) and 2.6 points in b (3.8 to 6.4), the same at both rates: the payers D1 to D5 would have added are few and late.
- A sensitivity, not the answer: capping D1 to D10a (the whole body) changes the scenario's own aggregate growth, so a and b stop being the 1.1% and 2.1% cases. It takes the nine's never-finish share to 76 and 85% in a (2.1 and 1.57%) and 36 and 33% in b, and the payer share to 40 to 60%. D6 sits at 1.08 of the threshold and falls out on many paths once its growth is capped.

## Limits

One seed, 1,000 paths for the capped runs, 200 for the kernel cross-check. The class rates are the arm's scenario values, not paths (the mean-path walk). The mean-path split ignores tax and death; the kernel run adds both. The first-year-above figures on the mean path and the kernel median differ (D4 raw 56 against 43) because of path deviation. Nothing here is a claim about the real world.

## Proposal (no default changed)

If the author wants the lowest lines not to outgrow the distribution, the least invasive options for a brief are: (1) one saving and accrual rule that scales with the line's own wealth rank (or caps the line's growth at the aggregate rate), (2) the same flow for D1 to D3 replaced by a flow in proportion to their wealth, (3) leave as is and state the payer share of `fixed` as a property of the arm's lines. Under (1) or (2) the payer share would be 50 to 60% by year 100, not 100%, and the nine's never-finish share higher by about 7 points in a. Any change is a design decision for the guru and the author.

## Verification

- Run 48148754244, both stages green; the `contrib` header says commit 3a7ed65e, 200 paths; `replace` 1,000 paths. The tables of this folder were rebuilt from the printed `contrib.json` and `replace.json` with `tables.py` (a presentation change after the run, one extra column; no effect on the run); the printed `tables.md` of the run holds only the `replace` stage because the two stages write one file in separate jobs.
- No model test, tripwire or lever smoke: no file under `model/` or a lever file changed. `standard-checks` on the pull request: not yet read.
