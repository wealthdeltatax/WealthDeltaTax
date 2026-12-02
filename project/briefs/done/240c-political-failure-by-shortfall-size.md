# 240: Political failure by the size of the shortfall, beside the binary measure

- **Status:** done; retired 2026-12-02 (guru review: criteria met; 0 differences against 217c, 231c and 233c at 448 points; 3.0 MB; P14a to P14d proposed, not applied)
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
- **Done:** driver `results/screening/sweep_series4.py`; five `*_series4.npz` files (448 points, 3.0 MB); `report_series4.md`; P14a to P14d proposal appended to `project/brief-suggestions.md`; ledger row; friction entry.
- **Next:** guru reads `report_series4.md` and decides whether the author wants a size line beside P11.
- **Decisions:** 48 settings repeat across stage 1 and stage 2 files, so disagreement counts use the 400 distinct settings; "failing" is the model's own flag (unmet > 1e-9), no materiality threshold.
- **Gotchas:** `check_agent_docs.py` flags any `docs/...` path named in a log entry, even as prose.
- **Resume:** none.
- **Not run:** nothing the brief names; model suites not run (no model change).
- **State:** review
<!-- progress:end -->

```
Change report
- Task: 240c political failure by the size of the shortfall, beside the binary measure
- Files changed: results/screening/sweep_series4.py (driver); results/screening/household_series4.npz and household_2_{X,P,N,O}_series4.npz (new data); results/screening/report_series4.md (report, tables, register proposal); project/brief-suggestions.md (append, P14a to P14d); results/speedup/ledger.md (row); project/agents/friction-log.md (entry); this brief (notes)
- What is different now: six size measures per path (unmet years, unmet share of committed, cumulative shortfall in % GDP-years, first unmet year, last-30 share, committed % GDP-years) are saved for all 448 points beside the binary
- New or changed interfaces: `python -I results/screening/sweep_series4.py [--all | --stage --family] [--tables]`
- Acceptance criteria: all met. 448 points with binary beside; base-point table at x 1, 2, 5, 10 in the report; equality with 217c, 231c, 233c = 0 differences in 448 points (5 counts each 0), size P3 equals model P3 exactly; register wording proposed, not applied; files 3.0 MB (< 10 MB)
- Deviations from the brief: regenerated `project/STATUS.md` (agent table) and `project/lane-plan.html` with `build_lane_plan.py` because setting Status to review made its check fail; both are outside Touches, so NOT auto-merged: NEEDS THE AUTHOR (merge PR 26 if the two generated lines are fine)
- Risks / follow-ups: finding is that no setting with >25% failing has a small shortfall (lowest median unmet share 2.3%, at 1.0% failing); the binary saturates (331 of 400 settings at 90%+ failing, mean unmet share 35% to 60%). 200 paths, one seed: directional. P3 wording in metrics.md is stale (guru/author)
- Instruction friction: 1 entry (plugin copy of wdt-code stub names a nonexistent docs path)
- Verification: tests/project 88 passed; check_agent_docs clean; build_lane_plan --check clean; equality check 0 differences. Not run: model suites (no model change)
- Overview sections likely needing an update: screening results list (240c); register P3 wording
- Commit / branch: brief/240-political-failure-by-shortfall-size
```
