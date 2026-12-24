# 307c: the pace-rule jump and two 298c anomalies

Brief 307c, run 47816931264 (stages `jump`, `trace`, `payers`, `n60`), commit bafcfa56 on `code/307-pace-rule-anomalies`. Analysis only; nothing under `model/` changes. Every figure is in `tables.md` of this folder (copied from the run log; the run's artifacts cannot be downloaded from here). Situation a, the 268c council, scenario none.

## Result

| Finding | Class | One line |
|---|---|---|
| 1. Fund and political failure jump between x 16.6 and 16.94 | intended behaviour (a rounding step of the one-at-a-time order), worth the author's eye | a tax takes ceil(1 / x) years, so the six take 6 x 7 years below x = 100/6 = 16.667 and 6 x 6 above it |
| 2. `fixed` reaches 100% of adults as payers | intended behaviour of a threshold indexed to GDP per head; why the lowest lines grow so fast is unexplained | four lines grow 3.2% to 6.2% a year against an index growing 1.57% |
| 3. N60 above `fixed` from year 60 | intended behaviour | same payers from year 59, 20% more wealth taxed at a 26% higher mean rate |

No defect found; no fix brief is written.

## 1. The jump is a rounding step in the order, not a path-level switch

**The step is at x = 100/6, not between 16.6 and 16.94.** The finer grid puts it between x 16.66 and 16.67 (3,000 paths each; table 1):

| x | fund failure | political failure | six fully replaced, median year | cut-years of the six (mode) |
|---:|---:|---:|---:|---:|
| 16.5 | 34.9% | 21.8% | 60 | 43 |
| 16.66 | 35.1% | 21.9% | 60 | 43 |
| 16.67 | 41.9% | 30.7% | 54 | 38 |
| 16.94 | 42.1% | 30.9% | 54 | 38 |

Below 16.66 the curve is flat (34.9% to 35.1% over x 16.5 to 16.66); above 16.67 it is flat again (41.9% to 42.2% to x 16.94). Nothing happens at 16.6 or 16.94 themselves. The same step shows at 100/7 = 14.29 (fund failure 28.1% at x 14.2, 32.6% at 14.3) and at 100/5 = 20 (46.7% at 19.9, 55.2% at 20), the other two integer reciprocals in range.

**The code.** `council_two.py` line 92, `Council.demand`: `step = np.minimum(1.0 - self.phi, self.spec['m'][:, None] * self.spec['x']) * self._open(self.phi)`. The 268c order (`Scenario._open` in `268c-council-scenario/run.py`) opens one tax of the six at a time. A tax at share phi takes `min(1 - phi, m x)` a year, with m 1 for the six, so it needs ceil(1 / x) cut-years, and in the last of them the step is only the remainder: the rest of that year's x is not handed to the next tax. The model's own `Replacement` has a `pounds` pace that does hand it on, but the council drivers set no `order` or `pace`, so the default parallel hook with the 268c `_open` runs. At x = 16.66, 1 / x = 6.002 and each tax needs 7 years (the seventh moves 0.2%); at x = 16.67, 1 / x = 5.998 and it needs 6. Six taxes: 42 cut-years against 36, a difference of six. The table agrees: the median year the six are done falls from 60 to 54, and the modal cut-years of the six from 43 to 38 (6 x 7 + 1 and 6 x 6 + 2, the extra years being pauses at the start). The other steps match: x 14.2 gives 1 / x = 7.04, 8 years a tax, mode 49; x 14.3 gives 6.99, 7 years, mode 44; x 20 gives 5 years, mode 32.

**Which paths flip.** Per 3,000 paths, 206 paths fail at x 16.67 that did not at 16.66, and none the other way (table 2); the neighbouring steps near 16.7 to 16.94 move 1 to 3 paths each. So it is not a switch inside paths at 16.6; it is a 6-year shift of when the six finish, and with it when phase two (the larger taxes, 0.1 x) opens. Failures before the six are done are unchanged (about 655 paths at x 16.66 and 654 at 16.67); failures after they are done rise from about 298 to 492 (28.4% to 39.1% of failing paths, table 3). The first failing year does not move (P10 / P50 / P90 2 / 4 / 92 against 2 / 4 / 94): the added failures are late ones. Of the failing paths, 97.8% to 98.3% have an empty L at the start of the failing year at both x; L at or above L* is 0.0% in every row, so the pace rule is not holding in any failing path (301c's third cause does not occur here). The split between slow fill and loss-year runs was not made in this run.

**The traced paths** (seed 20261118, 1,000 paths: 344 fail at x 16.6, 419 at 16.94, 344 at both, 75 only at 16.94, none only at 16.6; tables in section 4):
- Path 35: six done in year 53 at x 16.6 and year 48 at 16.94. By year 92 the share of all taxes replaced is 0.6853 at 16.94 and phase two is running; L is empty and `unmet` first positive in year 94. At x 16.6 the same path is still solvent in year 100.
- Path 27: at x 16.6 the six reach 0.6534 in year 44 and are 1.0 in year 80; at 16.94 they reach 0.9364 in year 44, then 0.9821 by year 88, when S is 1,038 and L is 0 and the first unpaid cost appears (year 88). In both runs `planned` is 0 from year 45 to year 74 while `paused` is False and L is far above L* (9,901 against 1,446 in year 45 at x 16.6): a 30-year hold on new steps. The council's hold (256c, detector 272c) is the likely cause; the flag itself is not in the trace, so that part is not verified. What the trace shows: the faster schedule enters the hold with 24.1% of the base replaced against 16.8%, and the fund pays that revenue loss for 30 years; S falls from 10.5e3 (year 45) to 7.2e3 (year 58) at 16.94, against 11.4e3 to 9.7e3 at x 16.6.

**Class: intended behaviour.** The 268c docstring defines the step as "x % of that tax's original receipts a year", and the code does exactly that, without carrying the remainder. It is not a defect in the code; the finding for the author is that x 16.94 (the brief's upper value) sits 0.27 above a cliff at 16.667. A smaller x just below the cliff (16.66) has 9 points less political failure and 7 points less fund failure than 16.94, and the six finish 6 years later. If the author wants the rule smooth in x, the remainder should carry to the next tax (the `pounds` pace); that is a design decision, not a fix, and is for the guru to brief.

## 2. Every line passes the threshold: the wealth of the lowest lines grows faster than GDP per head

Payers stage (x 23.7, 200 paths, 10 phases; table 5). A line pays when its wealth is at or above `w_min x idx`, idx the GDP-per-head index, growing 1.57% a year on average. Median ratio of each line's wealth to that threshold:

| line | year 1 | year 50 | year 100 | wealth growth a year | median first year above | paths never above |
|---|---:|---:|---:|---:|---:|---:|
| D1 | 0.02 | 0.52 | 1.38 | 6.2% | 70 | 26.0% |
| D2 | 0.10 | 0.60 | 1.51 | 4.4% | 63 | 20.1% |
| D3 | 0.25 | 0.76 | 1.70 | 3.6% | 53 | 13.0% |
| D4 | 0.49 | 1.15 | 2.35 | 3.2% | 37 | 3.5% |
| D5 | 0.82 | 1.52 | 2.91 | 2.9% | 14 | 0.5% |
| D6 to D10a | 1.06 to 3.80 | 1.88 to 5.66 | 3.49 to 9.20 | 2.5% to 2.8% | 1 | 0.0% |

Every line from D6 up is above the threshold in year 1 (payers 50% at year 1 in the n60 stage's `fixed`) and grows faster than the index. D1 to D5 start below it and grow 2.9% to 6.2% a year against 1.57%, so each crosses it at its median year (14, 37, 53, 63, 70). The payer share in `fixed` is therefore 50% at year 1, 70% at year 50 and 100% at year 90 (median over 200 paths; the line weights make it move in steps of 10 points). Two limits on "100%": it is the median path, since D1 never crosses on 26.0% of paths and D2 on 20.1%; and the 14 lines are ten equal-weight bands, so the share is exact only to a band. The tail lines D10b and RL1 to RL3 fall relative to the threshold (growth 1.1% to -4.4%); not isolated here.

**Class: intended behaviour of the threshold as specified** (an index of GDP per head applied to lines whose wealth walks at the model's returns and the consumption share, `line_flows` in `core/burden.py`: no line is held back and the threshold is not tied to the wealth distribution). The result follows from arithmetic the run shows and no code path forces it. Unexplained: why the lowest lines grow 6.2% a year while D10a grows 2.5%. The walk applies one return path g to every line, so the difference comes from the lines' asset-class mix and fixed balances (leverage); the table 5 ratios do not separate those and I did not isolate it. A follow-up brief could split the growth of D1 by class; whether 100% payers is wanted is a design question for the author.

## 3. N60 above `fixed`: the same payers from year 59, more wealth taxed at a higher rate

N60 (`w67_n60`, the 298c descent over 60 years) against `fixed`; situation a, seed 20261118, 200 paths, medians (table 6):

| year | payers % fixed / N60 | wealth taxed £bn fixed / N60 | eps fixed / N60 | net £bn fixed / N60 | ratio net |
|---:|---|---|---|---|---:|
| 20 | 57 / 1 | 16,493 / 3,558 | 0.171 / 0.168 | 57.3 / 10.8 | 0.19 |
| 40 | 60 / 20 | 27,252 / 20,243 | 0.151 / 0.120 | 68.6 / 31.6 | 0.46 |
| 55 | 70 / 60 | 41,055 / 48,742 | 0.153 / 0.159 | 82.1 / 100.0 | 1.22 |
| 59 | 70 / 70 | 46,401 / 55,839 | 0.152 / 0.183 | 126.1 / 189.8 | 1.51 |
| 60 | 70 / 70 | 46,561 / 56,931 | 0.156 / 0.195 | 549.3 / 846.6 | 1.54 |
| 80 | 90 / 90 | 85,413 / 97,827 | 0.168 / 0.198 | 200.3 / 302.7 | 1.51 |
| 100 | 100 / 100 | 149,465 / 161,940 | 0.196 / 0.212 | 2,527 / 4,201 | 1.66 |

N60 net is above `fixed` in 49 of 100 years and first from year 51 (median), not year 60; the brief's year 60 is the year it is already 1.54 times `fixed`. Cumulative net minus `fixed`: -3,820 £bn in years 1 to 59 and +11,346 £bn in years 60 to 100. From year 59 the payer set is the same as in `fixed` (ratio 1.000), so the difference is the base and the rate on it: net = eps x wealth taxed, and at year 60 the ratios are 1.223 and 1.256, product 1.536 against the measured 1.541. The cause is the schedule: during years 1 to 59 the descending threshold leaves almost everyone untaxed (payers 0% to 1% to year 30), so the wealth compounds without tax, and when the threshold reaches its final level the same lines carry about 20% more wealth, at a mean marginal rate about 25% higher. Not tested by a matched run (a path with the same compounding untaxed): the explanation is the ratio arithmetic above and the payer sets.

**Class: intended behaviour.** The schedule is the 298c phase in `phase(T, s)`: the threshold falls from w_start to 1 over `years`, and the tax is eps x g x wbase. Higher receipts after year 60 are what a 60-year tax holiday on growing wealth produces; the price is the 3,820 £bn forgone in years 1 to 59 (the lighter N20 schedule is above `fixed` from year 21 and has -73 £bn behind it).

## What was tried

- Jump: a 16-value grid of x (14.2 to 20.1) over three seeds x 1,000 paths, per-path six completion year, first cut year, failure year against both, L against L* at the start of the failing year, and a year-by-year trace of the paths that fail at one x and not the other. Not tried: the 256c hold's flag in the trace (the stall years of path 27 are inferred, not read); a rerun at x 16.667 exactly (the tests on both sides of it settle the rounding).
- Payers: median wealth over threshold per base line at seven years, first year above, growth against index. Not tried: splitting a line's growth by asset class.
- N60: per-year payers, wealth taxed, eps, net, death flows. Not tried: a matched counterfactual.

## Verification and limits

- Run 47816931264, four stages, all green; the `jump` header says commit bafcfa56, 3 seeds x 1,000 paths; `trace` 1,000 paths (the first seed); `payers` and `n60` 200 paths (x 23.7 in the payers header).
- `meta_payers.json` and `meta_n60.json` (copied to `run-47816931264/`) list the jump stage's paths (1,000) and x grid; they are inaccurate for these two stages (a driver slip: `meta_<stage>` always writes the jump's settings). The tables state the right paths. Not changed: it does not touch a figure.
- The run's artifacts cannot be downloaded from here; figures are from the printed tables.md of each stage.
- Standard checks on PR 90: not yet read when this was written.
