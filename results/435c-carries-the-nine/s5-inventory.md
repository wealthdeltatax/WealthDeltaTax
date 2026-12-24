# 435c S5, step 1: inventory and hypotheses (read only)

Nothing under `model/` changed. The guru approves before step 2. Two local read-only probes (20 paths, 60 years) were run for the size of `mu`; their numbers are in section 2.

## 1. What the breach measures
- `unmet` (core/waterfall.py `replace()`): the year's replacement target `D + Uc` minus the cash paid (`c`, the WDT receipts left after the earlier steps) minus what the fund's L pays (`rL`, limited by the flow ceiling where set). A breach is `unmet > BREACH` in some year, `BREACH = 0.01` in percent of GDP (`results/364c-proactive-council/run.py`; 288c's materiality tier; `292c-headline/run.py` states 0.01%). **The brief and my report said "1% of GDP": that is wrong by a factor 100 and is corrected in the report; the data are unaffected.**
- `fail_pct` is the share of paths with any breach year; `first_breach_med` the median first year. It is a path-level, any-year event: one year in which cash plus the fund's draw falls 0.01% of GDP short.
- Terms that move with growth: the take T (cash from the WDT; grows with wealth), D (the nine's replacement, set by the council's pace and R), the fund's draw (limited by L, itself filled from the residual after replacement).

## 2. How `raise` (and `external`) scale the realised gain
- `line_anchor.Anchored._year` computes the factors `lam` (saving, accrual) and `mu` (gains) from the **scenario rates** (`gm`, no market deviation) and then runs the year once with `scale = (lam, mu)`; `arm._year` multiplies the year's gains `gn` by `mu`: `{k: v * mu for k, v in gn.items()}` (arm.py, the `scale` line).
- `gn` is the realised gain: the scenario rate **plus the path's market deviation** (`HouseholdHook.dv`: net financial and pension carry the path's deviation, per line and path). So `mu` multiplies the mean and the deviation together: the suspect is confirmed by the code, not yet by a measure.
- Only the year in which an adverse scenario fixed the gains (property's gain differs from the scenario rate) is left unanchored.
- Size of `mu` (a, x 10, 20 paths, median over lines): W 1.5: 1.12 in year 1, 1.0 from year 30; W 3: 1.9, 1.77 (y10), 1.35 (y30), 1.23 (y59); W 6: 3.5, 3.2, 2.2, 2.0 (maximum 4.4). A market deviation of d in a year becomes `mu x d`: about 3.5 times at W 6 in the early years.
- Under `external` below the arm's own growth (1.74 a) the same code runs the other way: the `flows` branch (lam < 1, mu = 1: shocks unscaled) for modest cuts and the `returns` branch (lam = 0, mu < 1: **shocks scaled down**) for deep cuts. So a lower anchor shrinks the volatility and a higher one inflates it.

## 3. Hypotheses
- **H1 (435c, breach rises with W):** `raise` scales the shocks by `mu` (up to 3.5): a negative deviation year is amplified, cuts the lines' wealth and the next years' take (and the fund), and a year of cash plus draw below D follows. Prediction: breaching paths in the `raise` cell breach within a few years of a large negative deviation; a paired run that scales the mean only does not show the rise.
- **H2 (the transition):** the breach is the take being below D in the early years, before wealth has grown (fund-free: the fund L is empty at the start). Prediction: these paths breach in both the `raise` and the mean-only run, in the first years, with no deviation needed; they fall with W (T rises faster).
- **H3 (415c, lower growth lowers breach):** the same scaling the other way: under `external` a lower anchor means `mu` < 1 (returns branch), so the deviation shrinks and breaches fall; at the arm's own growth and above nothing is scaled. Prediction: the breach differences across W 0.5 to 1.5 follow `mu` on the deviation.
- **H4 (415c, the dip):** around the arm's own growth the mix of branches (`below`, `flows`, `returns`) across the lines changes with W, and the groups that still sit above a ceiling of 2.0 to 3.0 differ; a threshold effect of the mix, or a pairing effect of the council's lag on a rare event, not a defect. Prediction: the dip follows a change in the share of lines in each branch, and does not appear in the mean-only run. If it appears in both, it is not the scaling.
- **H5 (a defect):** `mu` applied to a negative balance or a floored debt line (`returns` zeroes a negative property or net financial balance's gain before the scale, but the scale then acts on a deviation that the floor already removed in one place and not another). To check in the trace: no line-year gain below -100%.

## 4. The cells and the trace (step 2, small, paired, three seeds)
- **A (435c):** a, x 10, fund-free (r = g), the proactive council (lag 1), W 6 `raise`; with W 3 and W 1.5 as the comparison and W 6 mean-only. 200 paths x 3 seeds (the first 200 of each seed's paths), 300 years.
- **B (415c):** a, x 20, fund return 2.5%, `external` at W 1.5, 2.0, 2.5 and 3.0 (the brief's six values read 1.6, 9.5, 11.3, 13.4, 8.1, 13.7 for 0.5 to 3.0, so the dip is the fifth value, 2.5 if the grid steps 0.5; the guru's pair is 2.0 against 1.5 and 3.0: both are traced), each with its mean-only pair.
- **Per cell and year (mean over paths and by path):** T, D, the fund draw `rL`, L, `unmet`, the realised class gain and `mu` by line group, the market deviation, the year and path of each breach, and the first breach year against the deviation path.
- **Decomposition of the breach (paired on the same paths):** breaches in `raise` and in mean-only (the transition, H2); in `raise` only (the amplified shock, H1); in mean-only only (other).
- **Diagnostic switch (needs the guru's approval to keep):** `line_anchor_shocks`: `scaled` (default, today's behaviour) or `kept` (the scale multiplies the scenario rate only: `gn' = gm x mu + (gn - gm)`). Implemented in `arm._year` and `line_anchor.Anchored` (about 6 lines), a lever with a register row and a smoke entry only if kept; for the trace it can instead live in the study driver as a wrapper of `arm._year` with no model change, which I propose (nothing is kept in the model, nothing needs approval).

## 5. Questions for the guru
1. **415c's cell:** its driver is not in my tree (its branch is not on `origin`; `project/progress/415c.md` reads "not started"). Which council, schedule and lien does the run-10 cell use, and which W values (is the dip at 2.0 or 2.5)? Without them I rebuild the cell from the 435c driver (x 20, fund 2.5%, proactive lag 1, `external` at W) and say so.
2. **The diagnostic switch:** the driver wrapper (no model change), as proposed, or a model lever?
3. **The breach unit:** confirm 0.01% of GDP (not 1%); the brief's S5 text should be corrected.
