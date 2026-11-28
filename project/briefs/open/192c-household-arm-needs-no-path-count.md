# 192: The household arm with market paths off needs one path, not 1,000

- **Status:** ready
- **Agent:** 3
- **Needs:** none
- **Length:** 1
- **Asks:** confirm the intent: with the market-path switch off the household arm is deterministic given the scenario, so level 1 may run at a small path count with identical values; and what the `final` size should do (default: the same rule)
- **Author/date:** K. Ogata with the guru, 2026-11-28
- **Depends on:** none (190c merged: its study found the named values identical at 20, 200 and 1,000 paths)
- **Read:** `results/speedup/190c-rough/rough-study.md`; `model/model_v3/runner/arm.py` lines 326 to 329 (`mu`, `market_paths`: "property, physical, saving, income and GDP growth are scenario constants", market-return risk only when `a.get('paths')`); `model-specs/architecture.md` section on paths and chunks; `model/model_v3/run.py` (`SIZES`, `--paths`); `results/speedup/profile-after-154c.md`

## Goal
By design (`arm.py` 327-328) the household arm draws market-return risk only when the `paths` switch is on; otherwise every path is the same scenario constant, so P10, P90 and the mean coincide and a path count of 1,000 repeats one calculation 1,000 times. Level 1 is 75% of a `quick` run and about half of a final one. If the identity holds for every output (not only the nine named in 190c), run level 1 at the smallest count that keeps the file identical and say so in the file.

## Method
1. **Prove it, all outputs.** For the default household configuration at the central point and at the 5 grid points of `quick`, run level 1 at 1, 20 and 1,000 paths and compare every output id and every check (I1 per-path alarms, the `unfilled_paths` record, shortfall records, `cap` records, the O8 and O3 values, the per-path arrays' summaries). List every difference by id, with the reason. **F1 and the feasibility map first:** `metrics.md` defines F1 (closure share) as the share of level-1 return paths in which P3 equals zero, and the map's rule needs F1 at or above 75% (`outputs.yml` `closure_share_pct`); with every path equal, F1 can only be 0% or 100%. Say what the map does at the household arm (which paths it uses, 20-path tornado draws or the level 1 paths) and whether the 75% rule still means anything there; this is a finding for the author, do not change the rule. Name the outputs whose definition uses the path count as such (counts of paths, `unfilled_paths`, per-path alarm counts): they scale with n and need a rule (report a share, or state n in the file).
2. **Where the switch is on** (market paths, `a.get('paths')` true), the path count matters: the rule must not shrink it. State exactly which configs these are and keep n there.
3. **The rule (proposal):** if the arm's `paths` switch is off (and no other draw-dependent switch is on), level 1 runs at `PATHS_DETERMINISTIC` paths (1 if the arrays allow it, else 20), recorded as `run.paths_effective` and `run.paths` as asked; the tornado and map likewise where they take paths. Apply to `quick`, `final` and `rough` alike; the legacy arm keeps its counts.
4. Measure `quick` before and after on 2 cores and on the hosted runner, and the projected `final` (the split run, 183c, does not change: units are by point).

## Touches
`model/model_v3/run.py` (stay within its budget; if over, say so), `model/model_v3/runner/` where the path count is read (not the kernel), tests, `model-specs/architecture.md` (the paragraph on paths), `results/speedup/` (ledger, report). No change to the legacy arm; no pin moves expected (the point of the proof).

## Acceptance criteria
- The all-output comparison table with every difference explained; byte-equal outputs where the definition does not use the path count.
- `quick` time before and after; `final` projected.
- If any output differs for a reason that is not the path count as such (a bug: draws used where they should not be), stop and report before changing anything.
- `fast` green on Actions; split-run comparison still IDENTICAL.

## Out of scope
The market-path scenarios; the legacy arm; the O1e draws (they are theta draws, a separate dimension); float32.

## Implementation notes
<!-- progress:start -->
- **Done:**
- **Next:**
- **Resume:**
- **State:** draft
<!-- progress:end -->
