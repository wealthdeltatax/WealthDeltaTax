# 279: Make a household path independent of its batch (278c, Fix 1)

- **Status:** ready
- **Agent:** 6
- **Needs:** none
- **Length:** 1
- **Asks:** the stored household-arm results that move (named in the report) are not rerun here; say which, if any, to rerun
- **Author/date:** K. Ogata with the guru, 2026-12-05
- **Depends on:** 278c (done)
- **Read:** `results/batch-dependence/report.md` and `run.py` (`per_path`, `keep_where`, stages `counts`, `pins`, `pinned`); `HouseholdHook.settle` in `model/model_v3/runner/arm.py` (about line 230); `project/agents/reference/code/session-rules.md` (numerics path, pins, split run); `model-specs/household-arm-i1-floor.md` section on the 14-line budget

## Goal
A path's result no longer depends on which other paths share its batch. Today `settle` rescales every line of the call when any line has a lien, so a path with no lien of its own is moved by 2 to 4 ulp by another path's lien, and `assess` turns that dust into whole refunds (278c: 28 of 200 paths differ by more than 0.1% in year-100 receipts, largest 3.1%).

## Design
1. In `HouseholdHook.settle`, ask the gate once per path, not once per call: the path's own `n_lines` lines in the phase (path-major, as `book.n` is laid out). A path with no lien of its own keeps its prices (`V`, `dd`, `Wp`, `ppu`), `pen` and `penp` and its classes exactly as they are. `results/batch-dependence/run.py` `per_path` is the tested form (it puts the other paths' values back after today's `settle`); build the same effect inside `settle` without the restore, so a path without a lien takes no part in the rescale.
2. `arm.py` is at its 330-line budget (`model-specs/architecture.md`, row `runner/arm.py`). Fit the change in the existing lines (fold the gate and the rescale into the lines they replace). If it cannot fit, stop and report the lines needed; do not raise the budget and do not move code to `switches.py` (5 lines left) without the author.
3. Trace, and report only, the remaining last-bit differences in `L` of a path run alone against the same path in a batch (278c: 84 of 200 paths differ in some bit of `L` in 200 against 2 x 100 today). Fix it in this brief only if it is inside `arm.py` and inside the budget; otherwise name the line and stop.
4. New test `tests/model/model_v3/test_batch_independence.py` (small: the council a-situation draw at about 40 paths, x 15, scenario none): 40 paths equals 2 x 20 and equals each of five chosen paths run alone, byte for byte, for receipts, refunds, `L`, `M2`, `M2b` and every collected field; at least one chosen path has no lien of its own while another path of the batch has one. Runs on Actions in `standard-checks`; keep it under about 60 s.
5. Do not change `core/kernel.py` (`assess` is 280c), `core/household.py`, the legacy arm, any lever or any register row. Not splittable: one function, one test.

## Touches
`model/model_v3/runner/arm.py`, `tests/model/model_v3/test_batch_independence.py` (new), `model-specs/household-arm-i1-floor.md` (one paragraph on the per-path gate), `results/batch-dependence/` (a short reproduction note and the by-hand check output only).

## Acceptance criteria
- 200 paths equals 2 x 100 byte for byte in every collected field, with the 268c council and with no council (the `pins` stage, now with the fix in the model, not patched in memory). A path alone equals the same path in the batch of 200.
- A call with a lien on every path, and a call with no lien at all, give today's bytes (the second is the existing early return).
- The move tripwire's four household cases are unchanged, and the legacy digest, `test_groups` and the tripwire baseline do not move. If any pin moves, stop and report the numbers; recapture only on the author's word (`session-rules.md`).
- The report lists which stored results use a multi-path household batch with a lien on some path but not others (at least `results/council-scenario/`, 268c, 277c, 274c; check the rest), says that they were not rerun and by how much they would be expected to move (use 278c's measure: share of paths over 0.1% in year-100 receipts, largest difference).
- `standard-checks` and `rough-run` pass on Actions, then `timing-check` (model code changed; the step cost must not rise by more than 2%). The split proof (`test_split_proof.py`) is dispatched and its run id written as started, not read.

## Out of scope
The dust tolerance in `assess` (280c); rerunning any study; chunking rules for studies (a study that runs in chunks still sees today's numbers until a rerun).

## Report back
Change report as in `AGENTS.md`. Name every figure's run id and commit.
