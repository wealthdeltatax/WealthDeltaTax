# 486c: the council design, run 2 (the policies)

Run 51052707731 (commit 7b3867d), 594 cell-seeds, 48 of 48 jobs, no unsettled path, 1,000 paths a seed. Baseline: 485c's rows for the same cells and seeds (run 51025376211). Tables: `tables.md`, `frontier.csv`, `sweeps.csv`, `frontier.png` (`tables.py` writes them from `rows.csv`). These are model results under named scenarios, not forecasts.

## Recommendation (the author chooses)

Two policies. Both use the T2 target (`k` x F* on the completed plan, `model/model_v3/core/council_policy.py:7-8`), the rate and levy instruments and the threshold calendar.

1. **Fast with T2.** Retires all nine soonest of the policies that hold, and leaves almost no plan unfinished in the central scenarios. Its cost is some paths short: 3.9% of paths short by over 0.5% of GDP in a central, 2.6% in b, with a 99th-percentile peak of 21% of GDP (a) and 19% (b).
2. **Light with T2 (rate floor 75%).** Almost no path short (0.3% or less in every scenario). Its cost is time: the median year all nine are retired is 71 years later in a central (153 against 82), 58 in b (123 against 65), and 22.5% of paths are unfinished at year 300 in the worst scenario against 5.9%.

The choice between them is a choice between a small chance of a large shortfall and a slower retirement.

**One setting to decide with policy 1.** With the council's runway band at 40 to 80 instead of 10 to 30, Fast with T2 had 0.0 to 0.1% of paths short by over 0.5% of GDP (against 1.0 to 4.2% at the centre, same seed), with the same median years, the 90th percentile within a year and unfinished shares within 0.3 points. This is one seed on four scenarios, so it is not a measured centre. If policy 1 is chosen, 488c should confirm it on three seeds before using it.

## Frontiers

### Situation a, central (W0-a)

| policy | tier 2 % | tier 1 % | short >0.5% GDP % | unfinished % | retired P50 | retired P90 | fund y100, % GDP |
|---|---|---|---|---|---|---|---|
| baseline | 0.0 | 32.1 | 0.0 | 39.1 | 227 | over 300 | 242 |
| **Fast T2** | 0.0 | 30.8 | 3.9 | 0.0 | 82 | 126 | 1,451 |
| **Light 75 T2** | 0.0 | 31.5 | 0.2 | 1.0 | 153 | 203 | 2,111 |
| Light 50 T2 | 0.0 | 34.8 | 0.2 | 0.9 | 153 | 201 | 2,098 |
| Fast T0 | 0.0 | 31.3 | 2.9 | 39.5 | 229 | over 300 | 233 |
| Fast T1 | 8.4 | 24.6 | 86.7 | 8.3 | 86 | 264 | 89 |
| Light 75 T0 / T1 | 0.0 | 39.1 / 39.5 | 0.0 | 98.9 / 98.7 | over 300 | over 300 | 854 / 867 |

### Situation a, worst of the seven scenarios, column by column

| policy | tier 2 % | tier 1 % | short >0.5% GDP % | unfinished % | retired P50 | retired P90 | smallest fund y100 |
|---|---|---|---|---|---|---|---|
| baseline | 0.2 | 77.5 | 0.6 | 65.1 | over 300 | over 300 | 109 |
| **Fast T2** | 0.03 | 73.8 | 3.9 | 5.9 | 160 | 268 | 595 |
| **Light 75 T2** | 0.0 | 74.1 | 0.3 | 22.5 | 236 | over 300 | 597 |
| Light 50 T2 | 0.0 | 74.2 | 0.3 | 22.1 | 235 | over 300 | 597 |
| Fast T0 | 7.4 | 76.2 | 17.2 | 62.2 | over 300 | over 300 | 118 |
| Fast T1 | 42.2 | 49.1 | 99.6 | 11.8 | over 300 (129 at best column) | over 300 | 63 |

### Situation b, central (W0-b, the only b scenario)

| policy | tier 2 % | tier 1 % | short >0.5% GDP % | unfinished % | retired P50 | retired P90 | fund y100 |
|---|---|---|---|---|---|---|---|
| baseline | 0.0 | 1.2 | 0.0 | 0.3 | 105 | 185 | 495 |
| **Fast T2** | 0.0 | 1.4 | 2.6 | 0.0 | 65 | 88 | 1,849 |
| **Light 75 T2** | 0.0 | 1.5 | 0.1 | 0.0 | 123 | 144 | 3,389 |
| Light 50 T2 | 0.0 | 2.2 | 0.1 | 0.0 | 122 | 143 | 3,261 |
| Fast T0 | 0.0 | 0.9 | 2.9 | 0.1 | 108 | 174 | 514 |
| Fast T1 | 0.0 | 0.9 | 38.4 | 0.0 | 65 | 107 | 414 |
| Light 75 T0 / T1 | 0.0 | 1.5 | 0.0 | 100.0 | over 300 | over 300 | 1,278 / 1,313 |

## What each rival loses

- **Baseline (no council policy):** no path short, but 39% of paths unfinished in a central and 65% in the worst. In b it is sound (105 against Fast T2's 65), so the case for a policy rests mostly on a.
- **Fast T0 (runway only):** as slow as the baseline and as often unfinished, with shortfall added; tier 2 reaches 7.4% in the worst scenario.
- **Fast T1:** shortfall in 87% of paths in a central and tier 2 in 8 to 42% across a. Rejected.
- **Light T0 and T1 (both floors):** 96 to 100% of paths never retire all nine. Rejected.
- **Light 50 with T2:** nearly the same as Light 75 T2 on every measure here. It takes less net tax (3.1 against 3.7% of GDP in a central, 10.2 against 12.3 in b, years 91 to 100) and shows more tier 1 in the two central scenarios (34.8 against 31.5, 2.2 against 1.5). Not listed as a third policy; the author may prefer it for the lower tax.

## Sweeps (one seed, one parameter at a time; full table in `tables.md`)

- **x_max (Fast T2).** A pace limit below 30% gave more shortfall at the same speed: 14 to 25% of paths at 5%, 10 to 16% at 10%. For Light T2 a lower limit slows the plan instead; at 5% it does not finish.
- **k = 1.5.** Less shortfall, slower, a larger fund (Fast T2, a central: 0.3% short, median year 94 against 80).
- **slow, fast (the calendar's years a council year moves), lag:** small effects on retirement years and unfinished shares. Fast T2's shortfall share moves by a few points between them.

## Limits

- Seven of the eight scenarios are situation a. The b frontier is one scenario.
- The four worst a scenarios besides X5 (W2, W5, W3, W1) are near-copies and were picked on 1 or 2 tier-2 paths of 3,000.
- Fast T2 had one tier-2 path in 1,000 (seed 20261125) in each of W1, W2, W3, W5 and X5. Light T2 had none: 0 of 3,000 a scenario (at most 3 in 3,000, 0.1%).
- Tier 1 (the long fund covers a refund) stays high under every policy in a: up to 74% of paths in the worst scenario.
- T2 holds a very large fund: 600 to 3,400% of GDP at year 100 across these scenarios. The run does not price that.
- The policies also run the threshold calendar (start 67), rate and levy, and release for Fast T2 (`results/486c-policies/run.py:5-7,32`); the baseline does not. So the difference from the baseline is the whole package, not the target alone.
- The calendar's `r_low` and `r_high` are never read under a policy (`model/model_v3/runner/runner.py`, `_controlled`, line 337 on). The council's runway band was swept instead (`results/484c-pilot/engine.py:160-161`); the 20 to 40 and 40 to 80 bands are 482c's numbers applied to the policy's band.
- The burden on payers of the rate and levy in strain years is not measured here (488c). No behavioural response is modelled.
