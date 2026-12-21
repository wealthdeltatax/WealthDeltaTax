# 279: Make a household path independent of its batch (278c, Fix 1)

- **Status:** done (retired, in `done/`); the Status line was left at `ready` and corrected 2026-12-21 by the guru on the audit findings (418c parts A and B)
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

## Implementation notes

```
Change report
- Task: 279c, make a household path independent of its batch (278c, Fix 1). NEEDS THE AUTHOR.
- Files changed: model/model_v3/runner/arm.py (per-path gate in HouseholdHook.settle; 4 lines replaced in place, still 330); tests/model/model_v3/test_batch_independence.py (new); model-specs/household-arm-i1-floor.md (one paragraph); results/batch-dependence/ (note-279c.md, check_279c.py, check_*.json, counts_279c.json, pins_279c.json); this brief; project/agents/friction-log.md.
- What is different now: a household path with no lien of its own is no longer rescaled because another path of the batch has one. 200 paths equal 2 x 100 byte for byte. Multi-path runs with mixed liens give different per-path numbers than before; single-path runs give the same bytes as before.
- New or changed interfaces: none.
- Acceptance criteria:
  1. 200 = 2 x 100, council and no council: MET (all 244 arrays of the council run at float64 identical; pins and counts stages identical).
  1b. A path alone = the same path in the 200: PARTLY MET. Receipts and refunds identical; every collected field (M2, M2b among them) identical as the 268c driver stores them (float32). At full precision 46 of 244 arrays differ in the last bits (largest relative 4.5e-13), yearly L on 39 of 200 paths (1.6e-15), D and M1d on all 200. Cause of L, D, M1d: numpy sums (9 taxes, 1) along axis 0 pairwise and (9, P > 1) row by row: core/replacement.py lines 111 and 150, copied in results/council-two/council_two.py line 94. Outside arm.py, so named and not changed (design item 3). The other differing arrays were not traced one by one. A path run as two copies of itself equals the batch (200 paths on receipts, refunds, L, D, M1d, collected; 8 paths on all arrays).
  2. Calls with a lien on every path, and with none, give today's bytes: MET (check_calls.json).
  3. Tripwire's four household cases unchanged: MET by hand (check_tripwire.json). Legacy digest, test_groups, tripwire baseline: in standard-checks, started, not read.
  4. Report lists stored results that move, not rerun, by how much: MET with a limit (note-279c.md): mixed liens measured only for council x 15 and parallel x 5; the other studies are listed from their drivers. Council x 15, 1,000 paths: 44% of paths over 0.1% in year-100 receipts, largest 96%; no outcome moved; P10/P50/P90 move under 1%.
  5. Actions: rough-run PASSED (run 47552485327, commit 586f65f, job read). standard-checks, timing-check (the 2% step-cost limit) and the split proof: started, not read.
- The new test: PARTLY as the brief words it. It holds 40 = 2 x 20 and five paths alone byte for byte, except yearly L alone, held to a relative 1e-9 (and byte for byte as two copies); M2, M2b and collected fields are float32 as stored. It has not been run locally; its first run is in standard-checks. Its time against the 60 s limit is not measured.
- Deviations from the brief: the L allowance in the test, above.
- Risks / follow-ups: (a) to meet 1b, a brief to make the sums in core/replacement.py (lines 111, 150) and council_two.py line 94 independent of P (e.g. an explicit row-by-row sum), then trace M2 and the other full-precision arrays; those lines are also used by the legacy arm, so pins may move. (b) 280c (dust in assess) remains the amplifier. (c) Which stored results to rerun: recommendation in note-279c.md is none now; rerun both sides when a study next compares path by path.
- Instruction friction: one entry in project/agents/friction-log.md.
- Verification: check_agent_docs.py and build_lane_plan.py --check pass locally. By-hand stages of check_279c.py and run.py pins, counts as in the note (code commit 435e08f). rough-run 47552485327 passed. Started, not read: timing-check 47552600147; split-equivalence 47552612844; standard-checks on PR 69, run 47552628718 on 586f65f, superseded by the run the report commit starts (documents only; its id is in the PR description). Run 47552485327's own standard-checks job was cancelled by the next dispatch (expected).
- Overview sections likely needing an update: the household arm's batch dependence (278c finding): seed fixed, amplifier open (280c), last-bit differences for one-path runs open.
- Commit / branch: 435e08f (code), 586f65f (note); branch code/279-batch-independent; PR 69. Not merged, no auto-merge.
```
