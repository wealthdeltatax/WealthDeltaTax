# 229: Why do p and n move no outcome in the 217c screen? A trace, no model change

- **Status:** done; retired 2026-12-02 (guru review: criteria met; report read, no rerun)
- **Agent:** 6
- **Needs:** none
- **Length:** 1
- **Author/date:** K. Ogata with the guru, 2026-12-02
- **Depends on:** 217c (retired; data in `results/screening/`)
- **Read:** `results/screening/report.md` (stage 2 readings 2, 3 and 5); `model-specs/swf-redesign.md` (the pause rule p, the L target with n, the political failure measure, section 9); `model/model_v3/core/waterfall.py` (where `unmet`, the pause and L* are set); `results/screening/sweep.py` and the per-path `.npz` files

## Goal
The screen found that the pause threshold p (0.5 to 1.0) and the L-target term n (0 to 5) change no outcome measure at E0: political success is the same to within half a point, though the paused-year share and the share of years the n term sets L* both move a lot. Either the outcome measures cannot see p and n by construction, or p and n do nothing in this model. The author needs to know which before the next screen is designed.

## Design
A read-and-compute trace on the saved per-path records and, where needed, short fresh runs through `core_run` (no model change). One schedule, x = 2% and 5%, E0 and E1, household arm and legacy arm, p = 0.5 and 1.0, n = 0 and 3 (the stage 2 points).
1. State from the code and spec exactly how political failure is defined (which year, which quantity is "unmet") and whether a pause can make a year's replacement shortfall disappear, fall, or move to a later year.
2. For paired points (same seed and paths, p 0.5 against 1.0), compare per path: the number of paused years, the first pause year, the year of the first unmet replacement, and whether the same paths fail. Show the share of paths in which p changes the paused years but not failure, and the share in which it changes failure.
3. The same for n: per path, the years L* is set by the n term and whether the L target, the fill year or the paused years change.
4. Answer in the report: (a) by construction these outcome measures cannot see p and n, or (b) p and n are inert in this model for this schedule, or (c) neither, with the cause found. If (a), name a measure that would see them (for instance the time the fund spends below its target, the refund shortfall per path, the cut deferred), computed from the saved records with its values at p 0.5 and 1.0, flagged as a candidate, not added to the register.
No file under `model/` changes; do not change a measure in the register; say what you could not trace.

## Touches
`results/p-trace/` (driver, results, report), `results/speedup/ledger.md` if something timed, `project/brief-suggestions.md` (append only). Nothing under `model/` or `results/screening/`.

## Acceptance criteria
- The report states the political failure definition from the code, with file and line.
- The paired per-path table for p and for n is present, with the shares above.
- The answer (a), (b) or (c) is stated with its evidence; any candidate measure has numbers at both p values.

## Checks to run
`tests/project`; no model tests (no model change).

## Out of scope
Any model change, new register measure, new sweep, interaction of p, n, o and x.

## Open questions
None.

## Implementation notes
<!-- progress:start -->
- **Done:** trace (`results/p-trace/trace.py`, `trace.json`), report with the political failure definition (waterfall.py lines 102 to 110 and 144), the paired per-path tables for p and n, answer (c) and candidate measures at p 0.5 and 1.0.
- **Next:** guru review.
- **Decisions:** answer (c): the binary failure measure cannot see p or n, and the pause is a weak brake here (it starts 3 to 4 years before the first unmet year and after the six taxes are complete).
- **Gotchas:** untraced: other schedules, x = 1% and 10%, single-path year-by-year behaviour.
- **Resume:** (branch `brief/229-p-trace`)
- **Not run:** none required (no model change; no model tests).
- **State:** done, merged
<!-- progress:end -->
