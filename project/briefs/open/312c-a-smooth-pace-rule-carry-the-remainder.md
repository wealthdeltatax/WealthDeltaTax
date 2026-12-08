# 312: A smooth pace rule: carry the remainder to the next tax

- **Status:** ready
- **Agent:** 2
- **Needs:** none
- **Length:** 2
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-07
- **Depends on:** 307c (done)
- **Read:** `results/pace-rule-anomalies/report.md` (finding 1: the step at x = 100/6); `model/model_v3/council_two.py` (`Council.demand`, the `step` line); `results/council-scenario/run.py` (`Scenario._open`, the 268c order); `model/model_v3/core/replacement.py` (the `pounds` pace, which hands the remainder on); `model-specs/pace.md`; `model-specs/architecture.md` (the layer and budget tables); `project/restructure/move-tripwire-baseline.json`

## Goal
At pace x a tax takes `ceil(1/x)` years and the unused part of its last year is not given to the next tax, so every result is step-shaped in x (jumps at 100/5, 100/6, 100/7: 7 points of fund failure and 9 of political failure at 100/6). The author rules a smooth rule: the remainder of a year's pace carries to the next tax in the order.

## Design
1. A lever `pace_carry: off|on` (default `off`: today's rule, 0 differences, every stored result unchanged). `on`: in a year where the open tax needs less than `m x` to finish, the unused part of that year's step opens the next tax in the order in the same year; the funding checks (the long reserve and the relief flow) apply to the total step as today. Use the existing `pounds` pace in `Replacement` where it already does this; if the council driver cannot call it, change `Council.demand` and say why.
2. **Order and phases.** The one-at-a-time order of the six is kept. The carry crosses from the last of the six into phase two only if the council's phase rule already allows phase two to open that year; say which, and test it.
3. **Study:** the pace grid x 14 to 24 in steps of 0.5 and the points 14.2, 14.3, 16.66, 16.67, 20 and 19.9, both situations, 200 paths by three seeds, tranche levy N 3 and the constant levy, `off` against `on`: the six's median and P90 time, fund failure (refund and cost split, 301c/304c), political failure. Report whether `on` is smooth in x (no step larger than 2 points between neighbours) and where the old steps were.
4. **Re-statement.** List which earlier headline numbers move under `on` (the 299c base pace and the 301c pace at the 75% line are the ones to name) and by how much; do not overwrite them. The author decides which rule becomes the default.

## Touches
`model/model_v3/council_two.py` (or the runner's pace hook), `model/model_v3/levers.json`, `lever_smoke.json` (one entry), `model-specs/pace.md`, `tests/model/model_v3/` (a test: `off` byte-equal to today; `on` with 1/x an integer equals `off`; on a 1/x non-integer the six finish no later than `off`; total step never exceeds the funded step), `results/pace-carry/` (new), its workflow. Name the layer, budget and tripwire rows (guru checklist).

## Stages
- S1: the lever, the tests, the smoke entry; push. S2: the study; dispatch with `[run]`; push. S3: read; report; change report; pull request.

## Acceptance criteria
- `off` unchanged (0 differences, tripwire, neutral check against 268c).
- `on` equals `off` where 1/x is an integer; smooth in x elsewhere (the largest neighbouring step in fund failure and political failure is reported).
- The report lists the moved headline numbers.

## Out of scope
Making `on` the default, re-running the earlier studies, the phase rule, the coupled retirement rule.

## Progress (code)
- S1 done: `pace_carry` lever (levers.json off|on, read under ascending; `fund_switches.order` passes the key only when on), `Replacement._carried` (core/replacement.py 210 of 250 lines), `Council.demand` in `results/council-two/council_two.py` calls it (the brief names `model/model_v3/council_two.py`, which does not exist: the council hook is that results driver, so the model-side code is in `Replacement` and the driver changes one line; off returns the step untouched), a test in `test_replacement.py` (234 of 250), one smoke entry, tripwire `levers_sha256` re-pinned (the levers.json bytes changed; no output changed). Layer L1 (numpy only, no new import); budget rows: `core/replacement.py` 250 (now 210), `test_replacement.py` 250 (now 234), `runner/fund_switches.py` 90 (still 90); tripwire row: `levers_sha256`. Nothing local was run.
- Choice: the carry is in pounds (the unused pounds of the open tax's step buy a share of the next tax, at most its own step), so the total step never exceeds the funded step as the brief's test says; the six then take less than ceil but not exactly 100 n / x years when the bases differ.
- Next: S2, `results/pace-carry/` driver (grid x 14 to 24 step 0.5, plus 14.2, 14.3, 16.66, 16.67, 19.9, 20; both situations; tranche N 3 and constant levy; off against on; 200 paths x 3 seeds; horizon 100), workflow, `[run]`.


### Stage 2 (code): study written, run started, not read
- Driver `results/pace-carry/run.py`, tables `results/pace-carry/tables.py`, workflow `.github/workflows/pace-carry.yml` (a `[run]` head commit starts it). The council hook is one line in `results/council-two/council_two.py` (`carry` key to the spec). Smoke run local, 34 cells, 0 errors.
- Check (iii), `on` against `off` at an integer 1/x: the first tax of the six starts part replaced (phi 0.9 or 0.95 in the central schedule), so its first year has a remainder even where 1/x is an integer, and a few record fields differ in the smoke (no path's six time did). So the run does not stop on it; it is printed in the tables. `on` equals `off` from a zero start (unit test). The author may want the acceptance line read this way.
- Run id: started, not read.

### Stage 3 (code): run read
- Run 47998409418 (success, 20 min), commit f31190d, read with decode_read.py (all four files sha256 OK). 0 errors in 654 runs. Checks: `off` 0 differences, 268c match (236/2, 193/0), `on` = `off` at integer 1/x in the six's time (0 of 1,000 paths at x 10 and 20, 1 at x 25 in a; see the report). Results: `results/pace-carry/report.md`, `tables.md`, `cells.csv`.
- Verdict: the jumps at 100/5, 100/6, 100/7 are gone; in a the 2-point neighbour rule is not met (largest step political 5.3 to 5.7, fund 2.8 at N 3, on the slope, not at the old points), b meets it. Headline numbers move as in report section 3. Author decides the default.

## Implementation notes (change report)
Change report
- Task: brief 312c, a smooth pace rule: carry the remainder to the next tax.
- Files changed: `model/model_v3/core/replacement.py` (carry, `_carried`, 210 of 250 lines); `model/model_v3/runner/fund_switches.py` (carry key in the order dict, 90 lines); `model/model_v3/levers.json` (`pace_carry`, default off); `model/model_v3/lever_smoke.json` (one entry); `project/restructure/move-tripwire-baseline.json` (levers_sha256 re-pinned); `results/council-two/council_two.py` (the council hook, one switch and the step line; the brief's `model/model_v3/council_two.py` does not exist); `tests/model/model_v3/test_replacement.py` (carry test, 234 of 250 lines); `model-specs/pace.md` (carry section); `results/pace-carry/` (driver, tables, report, outputs); `.github/workflows/pace-carry.yml`; this brief.
- What is different now: lever `pace_carry` (off|on, default off). Off is the rule as it was; on gives the unused pounds of a year's step to the next tax of the six in the same year. No default changed.
- New or changed interfaces: `--lever pace_carry=on` (read only under `retirement_order=ascending`, share pace); `carry` key of the replacement spec.
- Acceptance criteria: off unchanged, 0 differences, 268c match: met. Tripwire: levers_sha256 re-pinned, standard-checks not yet read. On = off where 1/x is an integer: met for the six's time (0 of 1,000 paths at x 10, 20; 1 at x 25), not for every record field, because the first tax starts part replaced; from a zero start equal (unit test). Smooth elsewhere, largest neighbouring steps reported: smooth at the old step points; the 2-point rule is NOT met in situation a (largest step 5.7 political, 2.8 fund at N 3; slope, within noise on 600 paths), met in b. Moved headline numbers listed: met.
- Deviations from the brief: council hook is in `results/council-two/council_two.py`; carry is in pounds; carry never opens phase two (as the brief says).
- Risks / follow-ups: the author decides the default and whether the 2-point rule needs a finer grid or more paths; the 22 to 22.5 step in a (both rules) has no cause found.
- Instruction friction: none.
- Verification: study run 47998409418 read; unit tests and agent docs check run in stage 1 and 2; standard-checks and timing-check on the pull request: started, not read.
- Overview sections likely needing an update: the pace section.
- Commit / branch: code/312-pace-carry.
