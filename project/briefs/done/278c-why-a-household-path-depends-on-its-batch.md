# 278: Why a household-arm path depends on the other paths in its batch (diagnosis)

- **Status:** done
- **Agent:** none
- **Needs:** none
- **Length:** 2
- **Author/date:** K. Ogata with the guru, 2026-12-05
- **Depends on:** 268c (done)
- **Read:** the "from 268c" entry in `project/brief-suggestions.md`; `results/council-scenario/checks.json` and `run.py` (`checks`); `model/model_v3/core/household.py`, `core/kernel.py`, `runner/arm.py` at their `np.any` branches; the numerics-path rule in `project/agents/reference/code/session-rules.md`

## Goal
Find why the same path gives different receipts and L when run in a different batch (one path: year-100 receipts 687 against 709% of GDP; success, replacement and years were identical in a 200-path check), and say whether it is a defect or amplified rounding.

## Design
Reproduce with one path run alone, in 100 and in 200. Find the first year, array and operation where its values differ, and the size of that first difference. Classify it: (i) a result that depends on other paths' values (a logic defect), or (ii) a rounding-level difference that later grows. Test the `np.any` branch hypothesis; it is not confirmed. Measure how many paths differ by more than 0.1% in receipts and L by year 100, and whether the split run and the unsplit run share batches (they are proven byte-identical; say why this does not conflict). Propose the smallest fix with its expected effect on pinned outputs.

## Touches
`results/batch-dependence/`, this brief file. No change under `model/`.

## Acceptance criteria
- A reproduction command, and the first differing year, array and operation with the magnitude.
- The classification (i) or (ii) with the evidence, or "not found" with what was excluded.
- A proposed fix and which pins it would move.

## Checks to run
Your own driver by hand (set the numerics variable); no test suite locally.

## Out of scope
Fixing the model: a kernel change is stop-and-report, and the guru briefs it.

## Open questions
None.

## Implementation notes

**Done:** diagnosis, `results/batch-dependence/report.md` and `run.py`. **Next:** merge; the guru briefs the fixes. **State:** PR 67.

Change report
- Task: brief 278c, why a household-arm path depends on the other paths in its batch (diagnosis).
- Files changed: `results/batch-dependence/run.py` (driver), `report.md` (findings), eight stage JSON files; this brief file.
- What is different now: the cause is known. Seed: `HouseholdHook.settle` (`runner/arm.py` 230) gates on any lien in the whole call and then rescales every line, 2 to 4 ulp on lines without one. Amplifier: `kernel.assess` gives a whole tax or refund to route changes of about 1e-19 because it tests the weight total against exact zero.
- New or changed interfaces: none.
- Acceptance criteria: (1) met: `NPY_DISABLE_CPU_FEATURES=X86_V4 python -I results/batch-dependence/run.py all`; first difference year 45, `settle`, `x[k] * f` on route `V`, `dd`, `Wp`, `ppu`, relative 4 to 5e-16 (largest 2.2e-11 on `A.V`, line RL1). (2) met: (ii), a rounding-level difference that later grows, started by a batch-wide branch; no value of one path enters another. Paths over 0.1% (200 against 2 x 100): receipts 28 in year 100 and 36 in any year, L 0 with the council, 2 and 3 under the parallel rule; outcome fields identical. (3) met: per-path gate in `settle`; the four move-tripwire household cases do not move (measured in memory); the legacy digest and `test_groups` pins do not reach `settle` (by code); multi-path household path values move to the values of each path run alone.
- Deviations from the brief: none. Beyond it: the amplifier was traced and tested with an in-memory experiment.
- Risks / follow-ups: for the guru: brief Fix 1 (`arm.py`, at its 330-line budget) and, separately, Fix 2 (dust in `kernel.assess`; tolerance is a design choice; effect on legacy pins not measured). Until then, chunked studies do not reproduce unchunked path values. With Fix 1 a path run alone still differs from the 200 in the last bits of L on 39 paths (at most 1.4e-15), source not traced.
- Instruction friction: none.
- Verification: own driver, all stages, run twice by hand with identical JSON; `check_agent_docs.py` and `build_lane_plan.py --check` pass. No suite run locally; the tripwire was not run as a check (its evaluation function was called by the driver, nothing captured). `standard-checks` on the pull request: run 47523564555 on `db4398a` started, not read; the commit adding this report starts another, not read. No model code changed, so no `rough-run`.
- Overview sections likely needing an update: 6 (open findings).
- Commit / branch: `db4398a` plus this report commit, `code/278-batch-dependence`, PR 67.

READY TO MERGE (guru or author, once `standard-checks` is green).

