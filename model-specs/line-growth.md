# Line growth: lines that keep their place in the wealth distribution (338c)

**Lever.** `line_growth` in `model/model_v3/levers.json`, read through `runner.context` into `Ctx.lines`. Household arm only.

| Value | Meaning |
|---|---|
| `persons` (default) | A line is one representative adult who earns, saves and accrues pension every year and never leaves the line. Byte for byte the behaviour before 338c: `hook` and `scenario` return what they were given. |
| `cohort` | A line cannot outgrow the distribution: a line whose growth before tax exceeds the wealth-weighted growth of all lines grows at that rate instead. Lines at or below it are unchanged. |

**Why.** 335c found the lowest lines grow 2.2 to 6.3% a year against an index of 1.57%. The cause is the 1% saving and 5% pension accrual, a flow of one size over a small stock, applied to a line that stays one person for 100 years. `cohort` is the smallest change that stops it, and it invents no return for any line.

**Rule** (`runner/line_growth.py`, layer 3.55, numpy only).
1. Per path and phase, the aggregate rate is `G = sum(adults x W1) / sum(adults x W0) - 1`, W the total wealth per adult (four classes, pension included), W1 the raw close of the household year. It carries the situation's returns and 255c's reinvested yield, which act first.
2. A line with `W0 > 0`, `W1 > 0` and growth `g > G` is capped: the amount `(g - G) x W0` is removed. Its four class balances are scaled by one factor, so the mix is kept.
3. The account stays closed: `dNW` and `CG` fall by the amount removed.
4. The cap sits inside `HouseholdHook._year`, outermost of the switch classes, so tax, the kernel, the untaxed path `free` and the comparators `system` all see the capped balances.
5. Nothing else changes: debt rule, flows to the state, deaths and heir tax.

**Tolerance, stated.** The lines capped are the small ones, so the aggregate after the cap sits slightly below `G`. Year 1: up to 0.4 pp. Over 100 years: 0.2 pp a year on average. D1 to D5 grow at no more than the aggregate rate. S2 reports the measured values; the tests (`test_line_growth.py`) pin the bounds above.

**Rejected.** Raising the low lines to the aggregate (invents returns); a cohort model replacing the arm (out of scope, 338c).

**Record.** Under `cohort` the run's `scenario` block carries `line_growth` with the rule text. Under `persons` nothing is added, so existing records do not change.

**Tests and checks.** `tests/model/model_v3/test_line_growth.py` (persons is the class itself; hand case; four classes scale together; per-path aggregate in both layouts; the real lines). Lever smoke row `338c line growth cohort`. `levers_sha256` re-pinned in `project/restructure/move-tripwire-baseline.json`; the tripwire's other hashes must not move.
