# 240: Political failure by the size of the shortfall, beside the binary measure

- **Status:** ready
- **Agent:** 6
- **Needs:** none
- **Length:** 1
- **Author/date:** K. Ogata with the guru, 2026-12-02
- **Depends on:** 217c, 233c (series and per-path records)
- **Read:** `model-specs/swf-redesign.md` section 9 and 11; `model-specs/metrics.md` (P3, P10, P11, P13); `model/model_v3/core/waterfall.py` (`unmet`, `repl_due`, `repl_unmet`); `results/screening/sweep.py` (`per_path`, the `unmet` record); 221c part B `results/household-headline/part-b.md` (OP3 cumulative shortfall)

## Goal
The 75% test counts a path as a political failure if any committed replacement goes unmet in 100 years, a binary. At the base point 75% of paths fail, but a path that misses a year in year 98 counts like one that fails from year 30. The author approved adding a shortfall-size measure beside it.

## Design
Define and compute, per path, from the saved `unmet` and replacement-due series: (1) the number of years with an unmet replacement; (2) cumulative unmet over cumulative committed replacement (a share, 0 to 1); (3) cumulative unmet in percent of GDP-years; (4) the first unmet year and the share of the last 30 years with an unmet. Report p10, median, p90 and the never-share for each at every household 217c point, with the binary measure beside them, and say where the binary and the size measures disagree (points with high binary failure and small shortfall). Propose the register wording (P-number, definition, formula, units) in the report and as a suggestion in `project/brief-suggestions.md`; **do not edit `metrics.md`** (the author decides). Save the per-point scalars in a new file `household_series4.npz` beside the others; every earlier measure unchanged (count of differences, expected 0).

## Touches
`results/screening/` (new driver `sweep_series4.py`, `household_series4.npz`, `report_series4.md`; no existing file edited), `project/brief-suggestions.md` (append), `results/speedup/ledger.md`. Nothing under `model/`.

## Acceptance criteria
- The four measures at all 448 points, the binary beside them, a short table of the base point at x 1, 2, 5, 10.
- Equality with 217c, 231c and 233c (a count, expected 0).
- Register wording proposed, not applied.
- File size under 10 MB.

## Checks to run
`tests/project`; the equality check.

## Out of scope
Any model change; editing the register; the dashboard (a later brief shows it).

## Open questions
None.

## Implementation notes
<!-- progress:start -->
- **Done:**
- **Next:**
- **Decisions:**
- **Gotchas:**
- **Resume:**
- **Not run:**
- **State:** ready
<!-- progress:end -->
