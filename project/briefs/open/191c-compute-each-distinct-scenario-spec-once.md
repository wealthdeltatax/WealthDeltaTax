# 191: Compute each distinct scenario spec once

- **Status:** ready
- **Agent:** 2
- **Needs:** none
- **Length:** 1
- **Asks:** is S_low equal to S_central by design? If the scenario register meant them to differ, which parameter is missing
- **Author/date:** K. Ogata with the guru, 2026-11-28
- **Depends on:** none (152c touches the same evaluation path; if it merges first, build on it)
- **Read:** `results/speedup/root-methods.md` (the finding on S_low and S_central); `model-specs/` scenario register and `model/model_v3/inputs/` rows for the scenario points; `model/model_v3/runner/` (how level 1, the tornado and the O1e roots loop over scenario points); `project/agents/reference/code/speedup.md`

## Goal
In the `quick` run the S_low and S_central scenario specs are identical (466 of 466 level 1 cells byte-equal), yet level 1, the tornado and the roots compute both: 153c estimates about 600 s of 1,942 s. First settle whether that is right, then stop computing a repeated spec twice, with byte-identical output.

## Method
1. **Is it by design?** Read the scenario register and the spec that builds each scenario point. Say, for each of the 5 scenario points at `quick`, `final` and `smoke` size, which are equal as specs (compare the resolved spec, not the name). If S_low and S_central should differ and do not, that is a model finding: stop and report it to the author before changing anything (the `Asks` line); do not dedupe a register error.
2. **Dedupe:** key each evaluation by the resolved spec (a hash of the fields the run reads), compute once, and give every point that shares it the same result in its own place in the output. Level 1, the tornado, the roots and the map: wherever the loop runs over scenario points. The output must keep all five points, labelled as today.
3. Measure: the share of `quick` saved, at 1 and 2 workers, and the same at `final` size if the specs coincide there.
4. Housekeeping (small): `model/tools/bench.py` case `quick_headlines` still passes `--parts headlines`, which 178c replaced with `level1,map`; update it.

## Touches
`model/model_v3/runner/` (the loops over scenario points), `model/model_v3/run.py` if the plan needs it (the split run, 183c, makes the plan list units by point and scenario: dedupe must not change the unit list or the merged bytes), `model/tools/bench.py`, `tests/model/model_v3/`, `results/speedup/` (ledger row).

## Acceptance criteria
- `quick` and smoke outputs byte-identical to a same-setting before-file (`run_date` excluded), the split-run comparison still IDENTICAL, `fast` green on Actions.
- The decision on S_low and S_central written in the report with the evidence (the two resolved specs).
- Time saved at quick size measured on the hosted runner.

## Out of scope
Changing which scenarios exist; changing a scenario's values (author's call); the model.

## Implementation notes
<!-- progress:start -->
- **Done:** decision recorded (author: dedupe anyway); dedupe by resolved spec in level 1, the tornado and the roots; byte-identical at smoke and `quick`; 33% of `quick` saved on this machine at workers 1; `bench.py` `quick_headlines` fixed; model_v3 suite 463 passed.
- **Next:** author: the tie-break finding below (rule decision); the hosted-runner time (see the report); merge on request.
- **Resume:** nothing pending in the code.
- **State:** done, not merged
<!-- progress:end -->


## Is S_low = S_central by design? (decision)
**Author, 2026-11-28 (asked in the session): dedupe anyway; report the tie-break as a finding; `choose` unchanged.**

Evidence (`results/191c-evidence/named-{smoke,quick,final}.json`, from `model/studies/run-cost/named_specs.py`, which runs the plan's map as `run.py` does; the named schedules are chosen once, so they are the same at all five grid points; there is no per-point spec):
- smoke (20 paths), quick (50) and final (1,000 paths): 27 grid points, 16 feasible under the manifest rule (closure at least 75%, M2 at most 2.0, M4a at least 0), and **all 16 have F1 = 100.0%**.
- `choose` takes S_central as the maximum of (F1, -M2): a 16-way tie on F1 broken by the lowest M2. S_low is the lowest M2. So S_central = S_low in all three sizes: `tau_0 0.04, tau_m 0.5, k_ln 0.5, ratio 1.0` (the lowest-intensity corner). S_high is `tau_0 0.04, tau_m 0.9, k_ln 2, ratio 0.25`, different.
- `architecture.md` 2.8 says "S_central is the feasible-map point with the highest closure share"; it gives no tie-break. The code's tie-break (lowest M2) is an implementation choice that makes S_central equal the low edge whenever F1 saturates. Finding for the author: with a saturated F1 plateau the central schedule is not central. Not changed here.
- Output: all five points keep all three schedules, labelled as today. The dedupe is keyed on the resolved spec, so it stops duplicating by itself if the rule changes.

## Change
`pool.reps(specs)` maps each name to the first name with an equal spec. `runner.level1` makes one unit per (chunk, distinct spec); `sweeps.tornado` and `sweeps.breakeven_return` run one set of evaluations per distinct spec; every name reads its representative's result (same array objects, never written to). The unit list of the split run, the point list and the output are unchanged.

## Measurements (this machine: 2 cores, 8 GB, `NPY_DISABLE_CPU_FEATURES=X86_V4`; run date fixed with `--run-date 2026-11-28`; before = origin/main `e276491` in a worktree, same session)
| case | before | after | ratio | bytes |
|---|---|---|---|---|
| `quick`, workers 1 | 2,056 s | 1,380 s | 0.67 (33% saved) | `outputs.json` byte-identical (`cmp`) |
| smoke, workers 1 (the two runs side by side, not a clean timing) | 444 s | 403 s | | byte-identical |
- Workers 2: not measurable here. Two workers at 1,000 paths peak at 3.0 GB each and the before run was OOM-killed (`BrokenProcessPool`, as in 154c); not retried.
- Final size: the map picks the same S_low = S_central at 1,000 paths (above), so the same share is expected; a `final` run was not made.
- Hosted runner (Actions `speed` job, `model-checks.yml` dispatched with `run_speed`, `quick`, workers 4, 4 cores, 15 GB; `quick` wall time; the CPU is assigned by the runner pool, so each pair is by CPU model):

| CPU | before (base `e276491`) | after (this branch) | ratio |
|---|---|---|---|
| AMD EPYC 7763 | 1,058 s, 1,065 s | 751 s | 0.71 |
| AMD EPYC 9V74 | 1,017 s | 577 s | 0.57 |
| Xeon Platinum 8573C | not drawn | 815 s | |
| AMD EPYC 9V45 | 595 s | not drawn | |

Before-runs came from a throwaway branch at `e276491` (deleted). Runs of `main` itself are not a before: main had meanwhile merged 152c (one year loop for the household arm), which alone brings `quick` to about 500 s on the EPYC 9V74 (501 s, 507 s) and 726 s on the Xeon 8573C; this branch does not contain it, so the saving above and 152c's are separate and should stack (not measured together: rebase onto main first). One run per cell, so the ratios carry the pool's run-to-run noise.

## Not covered (follow-up)
The `o1e:SCHEDULE:A:B` draw units of the split run are per schedule and stay (the unit list must not change), so at 200 draws S_central's draws still repeat S_low's, in separate units. A merge-time reuse or a plan that lists the alias would remove it, with the unit list changed: the author's call (guru).

```
Change report
- Task: 191c compute each distinct scenario spec once
- Files changed: model/model_v3/runner/pool.py (`reps`); runner/runner.py (level 1 by distinct spec, still 368 lines); runner/sweeps.py (tornado and roots by distinct spec); model/studies/run-cost/bench.py (`quick_headlines` passes `--parts level1,map`); model/studies/run-cost/named_specs.py (the evidence script); tests/model/model_v3/test_pool.py (one test); model-specs/architecture.md (budget: test_pool.py 103 to 135 and the sums); results/speedup/ledger.md (row); results/191c-evidence/ (the three map results); this brief
- What is different now: a spec two named schedules share is computed once; `quick` is 33% faster here with byte-identical output.
- New or changed interfaces: `pool.reps(specs)`; none for the run script.
- Acceptance criteria: quick and smoke byte-identical to a same-setting before-file: met (`cmp`, run date fixed). Split-run comparison still IDENTICAL: the split-run tests in the suite pass (463); `accept.sh` end to end not run. `fast` green on Actions: met (run 46163389475). Decision on S_low and S_central written with the two resolved specs: met (above). Time saved at quick size on the hosted runner: met: 0.71 on EPYC 7763 and 0.57 on EPYC 9V74 (table above); `fast` job green; the `accept` job (accept.sh whole) was still running when this was written.
- Deviations from the brief: the brief says `model/tools/bench.py`; the file is `model/studies/run-cost/bench.py`. The brief's "five scenario points" are the grid points; the named specs are chosen once, not per point (noted above). `architecture.md` budget raised (outside Touches, needed by `test_budget`). Not merge-clean with 153c (both raise the `test_pool.py` budget row and the totals); the second to merge takes upstream and re-applies its numbers.
- Risks / follow-ups: (1) the tie-break finding: all feasible points have F1 = 100%, so S_central collapses onto S_low: the author's rule decision. (2) draw units of the split run still repeat (above). (3) workers 2 timing needs a bigger machine.
- Instruction friction: none
- Verification: tests/model/model_v3 not converge 463 passed; smoke and `quick` byte comparisons; the new test counts evaluations (one run per distinct spec) and checks bytes against a lone schedule. Not run: the `accept` job's result, `--final`. Tools and gate suites: 33 passed.
- Overview sections likely needing an update: the named-schedule rule (tie-break) if the author changes it
- Commit / branch: see below, brief/191c-distinct-specs-once (not merged)
```
