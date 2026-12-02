# 235: Why do wealth tax receipts fall as a share of GDP? Trace the falling effective rate on gains (no model change)

- **Status:** ready
- **Agent:** 2
- **Needs:** none
- **Length:** 1
- **Author/date:** K. Ogata with the guru, 2026-12-02
- **Depends on:** 217c data; the guru base-point read (below)
- **Read:** `results/screening/sweep.py` (`one`, `setup`; how to re-run one point with `core_run(..., full=True)`); `model/model_v3/core/revenue.py` (`rate1 = rate_fn(W1 / il)`, `W1 = W0 (1+gr)(1-c)`, the `wbase`, `wtau`, `wgain`, `payers` outputs); `model/model_v3/core/schedule.py` (the rate function); `model/model_v3/core/burden.py` (`line_flows`, `index='gdp_pc'`); `model-specs/swf-redesign.md` section 1 and 9; `model-specs/metrics.md` (M1a)

## Goal
Guru read of the base point (x 5%, n 3, E0, o 20, 200 paths, 2026-12-02): net wealth tax receipts M1a average 3.6% of GDP in decade 1 and 1.3% in decades 9 and 10, while the demand for replaced taxes rises to about 12%, which is why L drains (peak about 115% of GDP at year 30, median zero from about year 70). Payer wealth over GDP is flat (5.06 at year 1; median 4.7 and mean 5.7 at year 100; median wealth grows 0.97% a year in years 1 to 20 against GDP 1.57%, then 1.6%). The weighted rate on the base (`wtau / wbase`) falls from 22% to 8%; tax over wealth falls from 0.33% to about 0.12 to 0.15%. M1a is lumpy: it spikes every third year (7 to 9% of GDP early, about 2% late). The author hypothesises that a numerator or denominator moves unrealistically. This brief finds out which. Do not change the model.

Decide whether the fall is **(a)** intended by the schedule and the index, **(b)** a consequence of a calibration choice (the consumption share c, return mean, saving) that should be put to the author, or **(c)** a fault.

## Design
Re-run the base point (and x 1% and 10%, E0, n 3) through `core_run` with `full=True`; one seed, 200 paths. Report, by decade, on the median and the mean over paths:
1. The identity: tax over GDP = (payer wealth over GDP) x (average rate on gains) x (gain over wealth, net of losses and refunds). Show each factor by decade so the fall is attributed.
2. The rate: from `schedule.py` state the rate function and what its argument is (wealth over the threshold index, which is GDP per head). Show the distribution of W/il over payers' lines at years 1, 10, 30, 60, 100 and the rate each gets; say why the weighted rate falls 22% to 8% (lines moving down the schedule relative to the index, entrants at low rates, payers rising from 26m to 36m, composition).
3. The growth law: state the value of c (the consumption or drain share) and the return mean and where each comes from in the register. Show total payer wealth growth against GDP growth and what return and c would be needed for wealth to rise over GDP the way UK wealth over GDP did (do not choose; state the arithmetic).
4. The lumpiness: which timing (death phases, generation clock G, settlement) makes M1a spike every third year; say whether a smoothed (three-year) series is the fair read; give decade averages of M1a on that basis.
5. The other two receipts: M1b is constant at 2.82% of GDP (what is it, from what row?); M1c (fund income) by decade with the fund's assets, and the share of total receipts that is fund income once L has emptied.
6. Answer (a), (b) or (c) for the falling rate, with the evidence. If (c), name the code and a minimal reproduction; do not fix it.

## Touches
`results/rate-trace/` (report `report.md`, driver script, small csv). Nothing under `model/`.

## Acceptance criteria
- The factor table by decade for the three points; the product reproduces tax over GDP to 1e-6.
- The rate function, its argument and the c and return values are stated with their register ids or file lines.
- A clear answer a, b or c, and a list of what could not be traced.
- If b: the sensitivity to c and return needed for wealth over GDP to rise, as arithmetic, flagged for the author.
- `tests/project` passes.

## Checks to run
`tests/project`. No model tests (no model change).

## Out of scope
Any fix or model change; new measures in the register; a sweep.

## Open questions
None.

## Implementation notes
<!-- progress:start -->
- **Done:** block 0; block 1: `results/rate-trace/trace.py` re-runs x 1/5/10 (n 3, E0) via `core_run(full=True)`, writes `factors_by_decade.csv`; identity F1 x F2 x F3 x F4 = M1a/100 holds to 1e-16 (per path-year and path-decade)
- **Next:** block 2: rate function and W/il distribution (years 1, 10, 30, 60, 100), growth law (c = 0.035 from `ctx`, return I-D1a 4.74, sd I-D1b 8.22, phi I-D1b2 0.3; find register ids/lines for c), then block 3 (lumpiness, M1b, M1c, answer)
- **Decisions:** F1 = wbase/gdp, F2 = wgain/gain, F3 = gain/wbase, F4 = wdt_bn/wgain (pooled = ratio of sums; median/mean over paths of decade sums); median of products is not product of medians, so the 1e-6 check is on pooled and per path
- **Gotchas:** 20% of path-years have no gain (F2, F4 undefined), identity read on decade sums there; W0+delta = W1 reproduces wgain to 6e-16; Raw field is `.base`, not `.b`
- **Resume:** `git log origin/main..HEAD`; `NPY_DISABLE_CPU_FEATURES=X86_V4 python -I results/rate-trace/trace.py`
- **Not run:** tests/project, items 2 to 6
- **State:** block 1
<!-- progress:end -->
