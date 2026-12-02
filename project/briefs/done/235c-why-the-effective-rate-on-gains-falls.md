# 235: Why do wealth tax receipts fall as a share of GDP? Trace the falling effective rate on gains (no model change)

- **Status:** done; retired 2026-12-02 (guru review: criteria met; answer (b) with (a) as mechanism, no fault; analysis only, nothing under `model/`)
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
- **Done:** all six design items; report `results/rate-trace/report.md`, driver `trace.py`, 10 CSVs, `summary.json`; `tests/project` 88 passed
- **Next:** the author reads the answer (b) and the "For the author" list; guru reviews
- **Decisions:** answer (b) with (a) as mechanism, no fault; x 1/5/10 give identical M1a (x acts on M1d, L, S only); pooled = ratio of sums
- **Gotchas:** household arm does not read c (I-D14c) and I-D1a only centres deviations; 14 lines x 10 phases is a thin distribution
- **Resume:** `NPY_DISABLE_CPU_FEATURES=X86_V4 python -I results/rate-trace/trace.py` (about 1 min)
- **Not run:** model tests (no model change, per the brief)
- **State:** finished; branch pushed, not merged (NEEDS THE AUTHOR: outcome b)
<!-- progress:end -->

```
Change report
- Task: brief 235c, why the effective rate on gains falls (rate trace, no model change)
- Files changed: results/rate-trace/report.md (findings), trace.py (driver), 10 CSVs and summary.json (tables); project/briefs/open/235c (notes); project/agents/friction-log.md (one entry)
- What is different now: a traced answer to the falling rate: (b) with (a) as the mechanism; no fault found. Top lines slide down the schedule because their wealth grows slower than GDP per head (rate effect -7.4 pp of the -11.4 pp fall in the weighted rate); entrants at low rates add -4.0 pp.
- New or changed interfaces: none (one analysis script, run from the repo root)
- Acceptance criteria: factor table by decade for x 1, 5, 10, product equals M1a/100 to 1.1e-16 per path-year and 3.6e-17 per path-decade (limit 1e-6): met. Rate function, argument, c and return values with register ids and file lines: met. Answer b and a not-traced list: met. Sensitivity of wealth over GDP to return and c as arithmetic, flagged for the author: met (report section 3). tests/project: 88 passed.
- Deviations from the brief: none. Findings that differ from the brief's premises: c (I-D14c) is not read by the household arm; x does not change M1a, so the three points are identical for items 1 to 4; the Goal's 3.6% to 1.3% is a cross-path median (mean 3.9% to 2.4%).
- Risks / follow-ups: for the author, whether the 0.94% real gain on financial wealth and pension (5.2% return less 4.26% yield consumed), the 1.0% saving ratio and the base not including yield are intended. I-D14c's register text (read by M1a and M2) is out of step with the household arm: a guru or writing item. Mean-over-paths M1c and L are dominated by a minority of paths (decade 10: L median 0, mean 474% of GDP). Not traced: a 0.16 pp growth gap, the Goal's 0.33% and 8% figures, the UK wealth over GDP path, Route D in non-death years.
- Instruction friction: one entry (the wdt-code skill stub points to docs/agents/code.md, which does not exist)
- Verification: tests/project 88 passed; identity and reconstruction asserted in trace.py; the fresh base point matches the saved household_series.npz M1a decade means. No model tests (no model change).
- Overview sections likely needing an update: none until the author decides on (b)
- Commit / branch: see git log, brief/235c-rate-trace; not merged: NEEDS THE AUTHOR (the brief's outcome b is a flag for the author)
```
