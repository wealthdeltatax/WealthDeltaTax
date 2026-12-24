# 430c S1: the majority block, definition and design

Stage S1 (no run). Sources read: the brief, `AGENTS.md`, the code guide, `model/model_v3/core/support.py` (`bloc`, `burden`), `model-specs/metrics.md` (M4a, M8, M16, M16b, M17), `core/base.py`, `core/schedule.py`, `results/273c-non-payers/report.md`, `results/260c-nine-taxes/report.md`, the pack's CSV files, `project/decisions.md` (354c, 2026-12-04, 2026-12-16). Nothing was run except one build of the base at four thresholds (below). Where I did not read or test a thing it says so.

## 1. The definition, in plain words

**The block** is the set of adults (households, see 1.5) whose total tax each year, with the WDT counted, is smaller than the total tax they paid before the reform. For one of them:

    net tax before = their share of the nine taxes + the taxes outside the nine
    net tax after  = the taxes outside the nine + their WDT bill
    in the block   <=>  net tax after < net tax before  <=>  their WDT bill < their share of the nine

The taxes outside the nine cancel, so only two numbers matter per person: **the nine's tax they paid** (the saving) and **the WDT they pay**. Both are per adult per year, in base-year pounds.

1. **The steady state.** All nine taxes are retired and replaced; the fund is in balance (its yield and the WDT receipts together meet what the nine raised, so the WDT is at a constant rate schedule); no transition (no phase, no refunds of past losses).
2. **The threshold is all adults.** Every adult is a WDT taxpayer in principle. The WDT bill is then not zero for anyone; it is small at low wealth and large at high wealth.
3. **The nine.** The model's nine retired taxes: the six of phase one and the three of phase two (31.46% of GDP at year 1; `results/260c-nine-taxes/report.md`). The list is the model's; I did not re-derive it.
4. **The complement** is everyone else: WDT bill at least as large as their share of the nine. Their net tax is the same or higher.
5. **Unit.** The pack and every M16 share are per **household** (income deciles of equivalised households, 2,699,100 each; the pack has no adults by decile). The brief asks per adult. Adults per household (1 to 2, `build_base`) turns households into adults; I propose to report households first (as M16 does) and adults second, weighting each line by its adults, and to name which is which.

## 2. What the model has, and what is missing

| Piece | Status | Source |
|---|---|---|
| The nine's tax by income decile, and the rescale to the household bill (one factor 0.927) | **Have** (measured with one rescale: the nine's receipts £24,924 a household against the pack's £23,106) | `household_incidence.csv`; 354c, `incidence_scope: nine` |
| Total tax and gross income by income decile | **Have** (measured, ONS 2023-24) | `household_incidence.csv` |
| Wealth by wealth decile, and the top tail (the Rich List tiers) | **Have** (measured, ONS WAS R8 2020-22) | `wealth_distribution.csv`, `wealth_tail.csv` |
| The WDT bill per line of that wealth distribution, in life, net of refunds | **Have in the model**: `wdt (T, N, P)` is what `bloc` reads. The model builds at thresholds far below D1's wealth: `build_base` at ratio 0.5, 0.13, 0.05 and 0.01 all succeeded (W_min £150k, £39k, £15k and £3k per adult; I ran this once, locally, nothing kept). D1 to D3 take income and liquid assets from the register's LOW rows when W_min is at or below their wealth (319c, 337r), so the 260c floor (ratio about 0.13) is gone | `core/base.py` lines 144 to 150 (read); my four builds |
| A threshold of exactly zero | **Not a model state**: `w_min` must be positive. Use a threshold at or below the poorest line's wealth (D1 holds £13.9bn over 2.7m households, about £5,100 a household; **S2 sets the ratio so that W_min is at or below D1's wealth per adult and checks from the built base that every line is a payer**; my ratio 0.01 build gave W_min £3k per adult, which I did not compare with D1 per adult) | `core/base.py` line 88 |
| Wealth and income are independent | **Assumed** (the author ruled it; the pack has no joint table). Every income decile then holds the same wealth mix, so a household's WDT bill does not depend on its income decile | `bloc` docstring, M16 |
| Joint income-by-wealth table | **Missing.** The pack's age-wealth table is a cross-section (Table 2.11) with no income | `results/273c-non-payers/report.md` section 1 |
| The WDT bill by income decile at threshold zero | **Missing as a table, derivable**: with independence it is the same for every income decile (the mean WDT over all lines), so the block's share per decile moves only through the decile's saving | derived |
| The steady-state schedule | **Missing.** The schedules in use (217c: tau_0 0.04, tau_m 0.9, k_ln 1, ratio 0.5) are anchored at a threshold of £150k and are not the rate for a threshold at zero. See 2.2 | `core/schedule.py` |
| The fund and its yield in the steady state | **Missing as a single number.** The fund's size comes from the model's paths (the year the nine are retired; 55% of (a) and 96% of (b) paths by year 100 under 354c); run 10's return cases are 3.5%, 4.74%, 5.5% (brief; I did not open 415c). 426c (fund size from actuarial rules) is open and would give a size without a path | decisions 2026-12-10; 426c title only |

### 2.1 The one real design issue: a threshold at zero is a schedule, not a number
With the logistic and knots forms the rate is zero (knots) or tau_0 (logistic) **at W_min** and rises with ln(W / W_min). If W_min is set to a tiny number and the schedule kept, every line sits far up the curve and pays near tau_m (0.9 of its gain): that is not "the 217c WDT with a zero threshold", it is a different and absurd tax. So the steady state needs a **schedule chosen for the block**, and that choice moves the answer more than any other input. The block's share is a function of the schedule.

### 2.2 The steady-state rate
Condition, in the brief's words: the WDT at its steady rate, the fund in balance. As an equation, per year in the steady state:

    WDT receipts (the schedule's yield on the wealth base) + the fund's retained yield  =  the nine's receipts

I propose, and the guru approves or changes:
- **One shape, one scale.** Take the knots curve (397c, `knots_function`) with a fixed shape (rate rising in ln(W), flat beyond the last knot) and solve **one scale** so that the condition above holds. This is what `solve_rate` in `support.py` already does for a target (it bisects a scale; I read its signature, not its body).
- **Which shape.** Not chosen here: it is a policy choice (author). I propose the S2 table shows three shapes: (i) proportional (one rate for all wealth, the simplest reading of "everyone is a taxpayer"), (ii) the 217c curve rescaled to W_min at the lowest wealth, (iii) the council curve in `results/268c-council-scenario/`. The block's share is reported for each. If the author prefers one, S2 reports that alone.
- **Fund input.** The fund's retained yield is the **fund-return case times the fund** (fund as % of GDP, read from the model's paths at the year the nine are retired, or the 426c figure when it merges). S2 reports it as an input per case, not as a result.

## 3. Proposed computation (the smallest way)
**Correction after S1 (2026-12-16, S2 reading): the "all adults" cell already exists.** Brief 319c (`results/319c-threshold-map/`) ran an end threshold of GBP 1,500 an adult (ratio 0.005, below D1's mean wealth, every line a payer from year 1) in the 268c council walk, situations a and b, and read the bloc (M16) and `maj50` (M16b) for the six and for the nine retired (`support_record` in its `run.py`). It is a transition walk to year 300 under the council's rate, not a steady-state definition, and it has no fund-return axis and one schedule. Its stored tables are the nearest existing answer (a: `maj50` first reached in year 41, held for 10 more years in 12% of paths; b: year 32, held 4%). A new run is still needed for the brief's three shapes, the fund-return cases and the steady-state reading, but it can reuse that driver (`cs.context`, `cs.ct.core`, `support_record`) instead of calling `core/` from scratch. It does **not need a new lever**: the existing levers cover it.

1. Build the base at a ratio below D1's wealth (every line a payer; `build_base` accepts it, shown above).
2. Run the model's WDT per line at the steady-state schedule with a knots curve (397c) and `incidence_scope: nine` (354c), in the steady state: phase fixed at 1, no replacement path (`phi` = 1 for all nine taxes) and the fund-return cases of run 10. The existing `run.py` levers decide whether this can be a run of the model or whether a small driver in `results/430c-ldw-majority/` calls `core/` directly (as `results/273c-non-payers/crossing.py` and `results/260c-nine-taxes/` do); I have not tried either. **S2's first step is that decision, with the neutral check below.**
3. Feed `wdt` (T, N, P), `phi = 1` (T, K, P), `inc` (K, 10), `bill`, `income`, `hw` and `payer0` = all True to `support.bloc`. It returns the share, the half-bill share, the mean net position and the share by income decile (`dec`). The block is `share`; the complement is `1 - share - (exactly zero)`.
4. Adults: reweight households by adults per line (`base.adults`), reported beside the household figures.
5. Median, p10 and p90 over paths, three seeds, situations a and b, the three return cases (3.5%, 4.74%, 5.5%): as the brief's S2.

If the driver needs a model switch, it is **off by default**, with a neutrality test (off equals today, byte for byte), a `lever_smoke/430c-ldw-majority.json` and the 407c checklist. I expect none: the work is a driver.

## 4. What the answer will depend on (so S3 can say it)
- **The schedule's shape** (2.1): the largest effect; the block's share is not defined without it.
- **Independence of wealth and income** (the author's ruling). Without it the poor are also asset-poor and the block is larger than reported; the sign is toward more people in the block, not fewer. I cannot size it: no joint table.
- **The fund return and size** (2.2): a smaller fund means a higher rate for everyone; the block's share falls.
- **The replacement completing.** The steady state assumes the nine are retired. The nine-taxes study found that in the 217c design they are never fully replaced within 100 years in every growth case, and 55% (a) and 96% (b) of the paths under 354c's settings; the block is a statement about the end state, not about any year the model reaches.
- **The 0.927 factor** (one rescale, `assumptions-ledger.md` once 358c has written it) enters the saving of every household: a 7% change in the saving moves the block by the share of households near the boundary.
- **The paper's 99% against 52.4%.** The 99% is the old £2m threshold (decisions 2026-12-04); 52.4% is the share of adults at or above £150k (I-D4b). Under the present brief neither is the block: the block is not the share below a threshold but the share who pay less net tax. S3 sets the two beside it once, as the brief says.

## 5. Open points for the guru
1. **The schedule shape (2.1).** The one real choice. I propose the three shapes above, reported side by side. Say if one only.
2. **Adults or households first.** I propose households (the pack's unit, M16's), adults second.
3. **The fund size in the steady state.** From the model's paths (available now) or from 426c (open). I propose the paths, with 426c's figure added if it merges first.
4. **Early check for S2 (the brief's).** Reproduce 354c's median worker D5 saving (99.1% etb) with the code as it stands. Not done in S1 (no run); it is the first step of S2.
5. **I did not read:** the LDW paper in full (only its headline lines), `papers/legacy/19`, `415c`, `results/268c-council-scenario/report.md` beyond its size, or the body of `solve_rate`. If one of these changes the design, S2 starts by saying so.

**Status: S1 pushed; waiting for the guru's approval before S2.**
