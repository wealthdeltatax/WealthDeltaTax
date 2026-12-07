# 310: Severity on every failure mark, and the refund promise as a constraint

- **Status:** ready
- **Agent:** 3
- **Needs:** 304c
- **Length:** 3
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-07
- **Depends on:** 299c, 301c, 304c
- **Read:** `project/decisions.md` (the entry of 2026-12-07 on tiers); `results/phased-design/report.md` (seed search: 0.5% of year-1 GDP gives 100% refund cover); `core/waterfall.py` (events); `results/levy-baseline/report.md`

## Goal
Two rulings (author, 2026-12-07). (1) The refund promise is a constraint, not a probability: the design must hold it in every modelled path, including the crashes. (2) Every failure mark reports severity, not only a count of paths.

## Design
1. **Severity outputs** on every study that reports a fund failure (a `waterfall` result): for unpaid refunds, the total and largest unpaid amount (% of GDP), the share of refund recipients unpaid, the years unpaid in a row; for unpaid cost and a political failure, the same size and duration. Added to the manifest as outputs, default unchanged, and to the success-vector layout. `tables.py` reads them.
2. **The constraint.** For both situations, the 268c council, 1,000 paths by three seeds, A1 to A4 and the stored crash cases: the smallest opening reserve (grid 0, 0.25, 0.5, 1, 2% of year-1 GDP) at which no path has an unpaid refund in years 1 to 30, for fixed and the 299c descending paths and a net levy of N 1, 2 and 3 (301c) and the constant levy. If no grid point holds, name what holds (a backstop line, an early refund cap) as a separate cell, not as a recommendation.
3. **With the cost rule.** Under `fund_cost: government` (304c) with grant 1 and 0.5 and cooperation off, repeat 2. Report whether the seed that holds the promise also leaves the cost paid.
4. **Reading.** The report states, for each path and levy, whether the promise holds, how large the seed is as a share of GDP and of the first-year take, and the severity of every residual failure.

## Touches
`model/model_v3/core/waterfall.py` or `revenue.py` (the severity outputs), `model/model_v3/manifest`, `model-specs/metrics.md`, `tests/model/model_v3/`, `results/promise-constraint/` (new), its workflow. Names the layer, budget and tripwire rows it touches (guru checklist).

## Stages
- S1: the outputs, spec, tests (default unchanged, 0 differences); push. S2: the study; dispatch with `[run]`; push. S3: read; report; change report; pull request.

## Acceptance criteria
- The outputs default to today's results (0 differences, tripwire).
- The seed table for each path and levy, both situations, with run id, brief and commit; the severity of every residual failure.

## Out of scope
Choosing the backstop, the coupled retirement rule, changing `o`.
