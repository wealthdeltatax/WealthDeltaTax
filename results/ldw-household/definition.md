# 434c S1: the majority block on the household arm, definition and inventory

Stage S1 (read only, no model run). Base: `main` at `f1e4a710`. Read: the brief; `results/ldw-majority/` (`definition.md`, `report.md`, `run.py`); `project/progress/done/430c.md`; `results/headline/run.py` (setup, `run_cell`, `extract`); `model-specs/household-arm-paths.md`; `model-specs/limitations.md` (the matching lines); `results/declaration-thorough/measure.py` and `measure.md` on `code/428c-declaration-thorough`; in `model/model_v3`: `runner/arm.py`, `runner/switches.py`, and parts of `runner/runner.py`, `core/revenue.py`, `core/kernel.py`, `core/burden.py`, `core/support.py`, `core/schedule.py`. Where a thing was not run or not read it says so.

## 0. What the guru is asked to approve

| # | Point | Proposal | Section |
|---|---|---|---|
| G1 | The bill | In life net of refunds, plus the death assessments (heir tax included), plus the lien settled; per year over a 30-year window. In-life alone shown beside | 1.2 |
| G2 | The reading | Primary: all nine retired (`phi` = 1) on the household arm's line flows. x 10 and 34 enter only a second reading along the council's path | 1.3 |
| G3 | The lifted cap and the heir | The heir is assessed on the whole estate, so a cap above 1 takes more than the estate. Lift the cap on life assessments only; hold the heir assessment at 1.0 or below | 2.3 |
| G4 | Wealth and income | Re-pair by a Gaussian copula at rank correlation 0, 0.3, 0.5, 0.6, 0.9; the walk's line incomes unchanged | 3 |
| G5 | Incidence and the council shape | `etb` as 430c (headline default is `proportional`); council shape at `tau_m` 0.9, the council's own, not 430c's 0.7 | 4 |
| G6 | The lien | `pension_gain_lien: on` set by the driver (433c is not merged; `main` still has it off) | 4 |
| G7 | 428c's measure | Wait for 428c to merge, or copy its death-wealth capture into the driver | 1.5 |
| G8 | The size of the sweep | Reduced cross, not the full one | 5 |

## 1. The definition

### 1.1 Kept from 430c
A household is **in the block** if its WDT bill is below its share of the nine retired taxes. The other taxes cancel. The saving is its income decile's pounds of the nine (`burden.incidence`, one rescale to the household bill, 0.9381 in 430c). Threshold: every adult (ratio 0.005, £1,500 an adult). Unit: the household, then the adult. The complement is everyone else.

### 1.2 What changes: the bill
430c's bill is one year's in-life WDT on the legacy arm, death assessments excluded (`burden._net(fl, True)`). The brief asks for the death settlement and the lien as well. Proposed, per wealth line and path:

    bill = (1/30) * sum over years 1..30 of (WDT tax - refunds + death assessments + lien settled) / GDP-per-head index
    in the block  <=>  bill x adults per household < saving of the household's income decile

- **Death assessments** are Route C verification, the Route D auction, the deferred Route B balance and the **heir's tax**. The heir is assessed on the whole estate as a gain from zero (`kernel.step_death`), so I expect it to be the largest item (not measured). IHT is one of the nine, so its replacement belongs in the bill.
- **30 years** is one death generation. The household arm has 10 death phases (first deaths at years 3 to 30), so each line dies once per phase. The walk must run **at least 31 years**: a death in the last year of a run is not assessed (`t < T`).
- A bill spread evenly over 30 years treats a death charge as an annual cost. It is a convention, not what a household pays in any year. In-life alone is reported beside it.

### 1.3 The reading
The household arm is a walk, and the council retires the taxes along it, so there are two readings.

1. **Steady state (primary, comparable with 430c).** `phi` = 1 for all nine, the bill from the walk. x does not enter the block.
2. **Along the path (beside).** The council walk at x 10 and 34 with the same schedule: block by year with the walk's `phi` (319c's way, `support.bloc`), and `maj50` as M16b.

I expect the line flows to be the same at x 10 and x 34, since the council is unreactive and does not set the rate. Not tested; S2 checks it before relying on one walk for both.

### 1.4 The target
WDT receipts as % of GDP, mean over years 1 to 30 and the paths, **collected** (the same flows as the bill, lines weighted by adults). The nine's 31.13% is the upper target. S2 checks the lines' sum against the run's ledger (`M1a`).

### 1.5 428c's measure, beside
Final wealth at first death under the WDT over final wealth under the current system (zero WDT, IHT at 40% above £500,000), same paths and death phase. It needs `death_wealth` in `core/revenue.py`, which is on the 428c branch only. Choices: wait for the merge, or capture it in the driver (a wrapper on the hook's death settlement). I have not tried the wrapper.

## 2. What the household arm gives, and how a target is solved

### 2.1 Per wealth line and year
| Item | Where | In the line records today |
|---|---|---|
| Tax paid and refunds | `burden.Tap` fed by `revenue.run_lines` (`net`) | yes |
| Death assessments, terminal settlement | the same (`death`, inside `net`) | yes |
| Start-of-year total wealth, pension included | `w0` | yes |
| Real change in declared net wealth before tax (the assessed quantity) | `delta` | yes, for the yearly assessment only |
| Pension lien: balance, new, accrued, settled, written off | `HouseholdHook.lien()` | **no**: summed over lines in the ledger; a settlement's pension draw is not a kernel flow. The driver must record it per line |
| Saving and holding gain | `HouseholdHook.acct` | no, latest year only |

The driver uses `revenue.run_lines` with a `Tap`, not `burden.line_flows`, which does not settle the lien at a death.

Household-arm facts that shape the result:
- Each line is a representative adult of a wealth band: D1 to D10b and three Rich List tiers (14 lines). No dispersion within a line.
- Only net financial wealth and the pension move with the market path (loading 1), as the council's runs are set up (`run.py` `arm_ctx`; read, not run). Property and physical grow at fixed rates.
- The WDT is paid from the non-pension classes. What they cannot pay is a lien on the pension, settled at death, up to the pension. The rest is written off.
- All-adult threshold: it has run on this arm (319c, `results/threshold-map/`), and D1's non-pension classes are positive in total (59.8% of its wealth in `decile_composition.csv`), which the hook needs to start.

### 2.2 Solving the target
The rate is `min(scale x shape(W), cap)`, with W wealth per adult over the index. It applies to the whole change in wealth, as an average rate. 430c bisects the scale, which assumes receipts rise with it. **That is not safe here:** at rates near or above 100% the tax removes capital over 30 years, so receipts can peak and fall. S2 therefore evaluates a grid of scales, reports the largest receipts reached, and takes the **smallest** scale that hits each target (interpolate, then confirm with one walk). A target above the peak is reported as unreachable, with the peak.

### 2.3 The lifted cap
- `schedule.rate_function` refuses `tau_m` above 1. The driver passes its own callable, as 430c did (the shape from `rate_function`, then scaled and capped). No model change.
- Above 100% the tax takes capital. Collected receipts fall short of assessed ones by the lien write-off. Both are reported.
- **The heir:** a rate r is charged on the whole estate, so r above 1 assesses more than is inherited. That is not a tax on a gain. Proposed (G3): lift the cap on life assessments, hold the heir assessment at min(rate, 1.0). The kernel takes one `rate_fn` for both, so the driver must wrap `step_death`; S2 confirms this is neutral at cap 0.9. The alternative is to lift both and label it.

## 3. Wealth and income

### 3.1 What ONS publishes
Joint tables exist at quintile level. **The author attached ONS ad hoc 15140 (2026-12-17), after S1 was first written**: it is in `data/uk-wealth-tables/434c/`.

| Source | Content | Released | Read |
|---|---|---|---|
| [ONS ad hoc 15140](https://cy.ons.gov.uk/peoplepopulationandcommunity/personalandhouseholdfinances/incomeandwealth/adhocs/15140analysisofhouseholdswithlowincomeandhighwealthwithbreakdownsbycharacteristicapril2018tomarch2020greatbritain) | households by net equivalised income quintile and total wealth quintile, GB, April 2018 to March 2020, 5 x 5 counts | 13 October 2022 | **in the repo** |
| [ONS ad hoc 12301](https://www.ons.gov.uk/peoplepopulationandcommunity/personalandhouseholdfinances/incomeandwealth/adhocs/12301householdwealthbyquintileandbyhouseholdgrossincomequintilegreatbritainapril2016tomarch2018) | wealth quintile by gross income quintile, GB, April 2016 to March 2018 | 1 October 2020 | page description only |
| [Wealth in Great Britain 2012 to 2014, chapter 7](https://www.ons.gov.uk/peoplepopulationandcommunity/personalandhouseholdfinances/incomeandwealth/compendium/wealthingreatbritainwave4/2012to2014/chapter7extendedanalyseswealthingreatbritain2012to2014), Figure 7.5 | 50% of top income quintile households in the top wealth quintile; 42% of bottom in bottom | 18 December 2015 | text figures |

From 15140's Table 1a: **48.9% of top income quintile households are in the top wealth quintile** and 39.6% of bottom income quintile households in the bottom one; 5.1% of bottom income households are in the top wealth quintile and 3.3% of top income households in the bottom one.

What it cannot give: the deciles and 14 lines used here; anything inside a quintile, and so nothing about the top of wealth; Northern Ireland; the very top, which the survey under-covers.

### 3.2 The arm
- **Independence (rank correlation 0)** is 430c's case and stays the reference.
- **Correlated:** households are re-weighted across (wealth line, income decile) cells by a Gaussian copula. Marginals are unchanged, so the nine's total saving is unchanged.
- Under this copula (my assumption) the share of top income quintile households in the top wealth quintile is 34% at 0.3, 45% at 0.5, 51% at 0.6 and 76% at 0.9, against 20% under independence. The copula is symmetric, so it cannot give both tails of the data (48.9% top, 39.6% bottom).
- A least-squares fit of the copula to 15140's 25 cells gives rank correlation **0.49** (largest cell error 1.0 point of all households). 0.5 is the listed value nearest the data.
- **The published table as an arm** (G4): its 25 cells are the joint weights of (wealth quintile, income quintile). Within a cell, wealth lines and income deciles are taken as independent (an assumption: the table says nothing inside a quintile). The lines and deciles are cut at the quintile boundaries by household weight, so both marginals are unchanged.
- **A limit to state:** in the walk a wealth line's income (I-D9, by wealth band) sets its saving, which is part of the taxed change. The re-weighting moves which decile's saving a line's households receive, not their income or their bill. A consistent version would walk 14 x 10 cells with each decile's income. Not proposed.

## 4. What will not reproduce 430c

| Difference | 430c | Here | Direction |
|---|---|---|---|
| Tax base | wealth x ((1+g)(1-c) - 1) | change in net declared wealth, saving from income and pension included | not known |
| Returns | AR(1) on all wealth | market path on net financial and pension only; fixed on property and physical | narrower spread expected |
| Window and wealth | 10 years, legacy flows | 30 years, cohort lines on the external anchor (GDP + 1.1 or 2.1 points), wealth reduced by the tax paid | not known |
| Death | excluded | death assessments and lien settlement in the bill | bill higher |
| Unpaid tax | none | lien, written off beyond the pension | collected below assessed |
| Council shape | `tau_m` 0.7 (not confirmed, 430c report) | the council's `SPEC`: `tau_0` 0.04, `tau_m` 0.9, k 1, ratio 0.5, form `logistic_ln` | higher rate at the top |
| Incidence | `etb`, nine | the same (G5); the headline's `proportional` stored as a second column | none |
| Lien on unit-free lines | none | `pension_gain_lien` on | bill higher |

So the 7.68% cell is rerun and the difference stated, not expected to match. 430c's 0.7 shape is run at that one cell as well, to separate the shape from the arm.

The early check "headline cell unchanged" runs with the driver off and `pension_gain_lien` off, as the stored headline was made.

## 5. S2 cells and cost (G8)
The full cross is 900 schedule-by-target cells a situation (proportional 4 caps x 9 targets; two logistic shapes x 4 x 9 x 4 `tau_0` x 3 k), each needing a solve. I have not timed a walk. Proposed:
- **Main grid:** 3 shapes x 4 caps x 9 targets at `tau_0` 0.04, k 1: 108 cells a situation.
- **`tau_0` x k table:** 12 pairs x 2 logistic shapes x 4 targets (8, 15.4, 25, 31.13) at cap 1.0: 96 cells.
- **Correlation arm:** re-weighting of stored line bills, no extra walk.
- Three seeds, 200 paths, situations a and b. S2 times one walk before `[dry]`.

S4 adds, per line, the implied rate (net bill over net gain across the window, flagged above 100%), the WDT as a share of start-of-year wealth, and the collected gains base (receipts at cap 1.0 at the peak scale) against 430c's 17 to 20% of GDP.

## 6. S2: the driver and the early checks (2026-12-17)

`run.py` walks the lines of the headline point cell again under its own rate, with `pension_gain_lien` on, the heir at min(rate, 1.0) and the guru's rulings G1 to G8 as written. Nothing under `model/` or `results/headline/` changed.

**How it does what sections 1 and 2 define**
- **Bill:** the cash the state receives from the line (the yearly assessments, the death assessments, the lien settled), which is the ledger's `M1a`. In life is what the yearly assessment collects; the rest is at deaths. Per year over years 1 to 30, over the GDP-per-head index.
- **The walk:** the headline cell is run once per situation and seed with every adult in scope; the driver keeps what `revenue.run_lines` was called with and walks it again. The reinvestment wrapper reads a global yield share during the walk (`headline-corrected/corr.py` `MODE`, set per situation), so the driver restores it for every walk.
- **Solver:** 17 scales from 0.02 to 200 (15 up to the cap for the proportional shape), two more around the best, then interpolation in log scale with one confirming walk and at most one correction, on seed 1. Every seed is then walked at the solved scale.
- **Wealth and income:** the ONS table is raked to exact quintile margins before use.
- **Choices the rulings did not cover:** `low_logistic` keeps 430c's `tau_m` 0.7 (G5 moved the council shape only); the cell with both caps lifted is the council shape at cap 2.0, at the largest target it reaches; `proportional` incidence has its own rescale to the household bill; the path reading is made once per schedule and solved scale.

**Early checks** (`run.py --checks`, 200 paths, seed 20261118; all pass)

| Check | Result |
|---|---|
| Walking the captured lines again, under the captured rate, lien off | bit-identical |
| The driver's receipts against the ledger's `M1a` | equal (12.13% of GDP, all adults) |
| Heir wrapper at cap 0.9 | bit-identical with and without |
| Heir wrapper above cap 1 (scale 20, cap 5, council shape) | acts: 12.98% of GDP with both lifted, 11.84% with the heir held |
| Line flows at x 10 and x 34 | bit-identical |
| Path reading against the steady walk, first 30 years | bit-identical |
| Final wealth at first death against 428c's `measure.csv` (register, alpha 1.0), a and b | equal to 6 decimals |
| The headline cell before and after the driver's patches | bit-identical |
| Block arithmetic against 430c's `blocks` | equal |

The lien lever changes receipts by under 0.001 points in the cell tried (11.840358 on, 11.840362 off).

**First numbers (200 paths, three seeds, not the study run)**

At 7.68% of GDP, against 430c's council cell (block 94.5% of households, others pay £52,750):

| Shape | a: block | a: others pay | b: block | b: others pay |
|---|---|---|---|---|
| council, `tau_m` 0.9 | 93.4 | £44,209 | 95.3 | £62,719 |
| council, `tau_m` 0.7 | 93.4 | £43,847 | 94.3 | £52,614 |
| proportional | 93.4 | £20,938 | 93.4 | £20,969 |
| low logistic | 93.4 | £22,435 | 93.4 | £22,022 |

**Receipts have a peak well below the nine's 31.13% of GDP.** Among the schedules tried it is about 11 to 13% in situation a and 14 to 16% in b, so the targets 20, 25 and 31.13 are not reached, and 15.4 only in b by some shapes. These are means over 30 years on a wealth base the tax itself reduces, from the eight main-grid schedules tried (one target each) and the 430c cells; the study run covers all of them.

**Cost:** one walk (200 paths, 31 years) takes 1.25 s on this 2-core machine. I estimate the full run at about 160 core-minutes, most of it the path reading (not measured as a whole). No cell needs dropping.

**Status: S3 started: Actions run 50137441615 (commit `ae10d1ff`), not read. Run 50135602933 failed on import (no scipy on the runner) and produced no numbers.**
