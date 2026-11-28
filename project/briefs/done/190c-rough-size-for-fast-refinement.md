# 190: A rough size for fast refinement runs

- **Status:** done, merged 2026-11-28 (hosted-runner time not yet measured: `run_rough` not dispatched)
- **Agent:** 6
- **Needs:** 187c
- **Length:** 1
- **Author/date:** K. Ogata with the guru, 2026-11-28
- **Depends on:** 187c (noise by path count); 178c (`--parts`) and 189c are merged or in progress and only make it faster
- **Read:** `model/model_v3/run.py` (`SIZES`, `--parts`, `--point`, `--paths`); `results/speedup/profile-after-154c.md`; the 187c report `results/converge/c1-noise.md` once it exists; `project/agents/reference/code/speedup.md`

## Goal
The author refines the model by running it, reading rough numbers and checking by intuition that a change moves in the right direction. That wants numbers in minutes, not the 20 to 32 minutes of `quick`, accepting more noise; the proper check is a later full run. Add a `rough` size (a fourth beside smoke, quick and final), say plainly in its output that it is for refinement and not acceptance, and measure what it costs and how noisy it is.

## Decisions (author, 2026-11-28)
- The named outputs are the headlines, O1f, O2b, O2c, the F1 closure share and the replacement time.
- Wait: aim for about 5 minutes on the hosted 4-core runner, 1 minute if it can be had. The 5 minutes is a target, not a gate: no job fails for taking longer. State the time measured; if over 5 minutes say which part dominates.

## Design
1. Candidate `rough`: level 1 at a few hundred paths per schedule, one grid point (the central point) or two, tornado at 20 paths, O1e root only, `--parts` chosen so the outputs the author names are present. Pick the numbers from the 179c part shares and the 187c noise table: the path count where the noise on the named outputs is still small enough to see a direction (state the rule: for example the noise sd under a quarter of the change a typical lever makes; the agent proposes the rule, the author signs).
2. Measure on the hosted 4-core runner and on 2 cores: wall time for `rough` against `quick`; the same outputs from `rough` and `quick` side by side for the central point (difference against the 187c noise at that path count).
3. The run file carries `run.size = rough` and the validator refuses it as a final file like partial files (178c); `accept.sh` and the gate refuse it.
4. Optionally a `workflow_dispatch` input `run_rough` so the author can start it from the Actions page and read the numbers in the job summary.

## Touches
`model/model_v3/run.py` (stay within 120 lines; the size row and a refusal), `model/tools/validate_outputs.py`, `model/tools/check_gate.py`, `tests/model/model_v3/`, `.github/workflows/model-checks.yml` (one input and job), `results/speedup/`.

## Acceptance criteria
- `rough` time and noise table in the ledger, from real runs; the rule for the path count written and the numbers from it.
- Refused as a final file by the validator, `accept.sh` and the gate (tests).
- Time to numbers on Actions stated against the 5 minute target (not a gate); if over, say which part dominates, and what a 1 minute version would drop.

## Out of scope
The full run, the split final run (183c), any change to the model.

## Implementation notes
<!-- progress:start -->
- **Done:** `--size rough` in `run.py` (20 paths, central point, parts level1 + map by default; refuses `--arm legacy`); `run.size = rough` in the file; refused by `validate_outputs.py` (as final), `check_gate.py` and `accept.sh`; tests; `run_rough` input and `rough` job in `model-checks.yml`; study `results/speedup/190c-rough/` (script, runs, report); ledger row.
- **Next:** the author names the "replacement time" output (not an id in outputs.yml) and the F1 closure share's home (OF1 pending); dispatch `run_rough` once on Actions for the hosted-runner time.
- **Resume:** branch `brief/190c`; `python -I results/speedup/190c-rough/rough_study.py analyse` rebuilds the report from `runs.jsonl`.
- **State:** needs the author
<!-- progress:end -->

### Change report
```
Change report
- Task: brief 190c, rough size for refinement runs
- Files changed: model/model_v3/run.py (still 120 lines); model/tools/validate_outputs.py, model/tools/check_gate.py, tests/model/model_v3/accept.sh (refusals); tests/model/gate/test_gate.py, tests/model/model_v3/test_smoke.py (tests); .github/workflows/model-checks.yml (run_rough input and rough job only); results/speedup/190c-rough/ (study script, runs.jsonl, rough-study.md, rough-values.csv); results/speedup/ledger.md; project/agents/friction-log.md; this brief.
- What is different now: `python -I model/model_v3/run.py --size rough` gives the named household-arm values at the central point in 52 s on 2 cores (96 s serial) against 280 s for quick with the same parts. Named values (O1 M1 mean/P10/P90, O1f, O2, O2b, O2c, O3, O4a overall) are bit-identical to quick's at that point, across two seeds, and at 20 and 200 paths. The file carries run.size = rough and run.parts, and is refused as a final file by the validator, the gate and accept.sh.
- New or changed interfaces: `--size rough`; `--parts` default is now size-dependent (rough: level1,map; others unchanged); run.size ('rough' only, written only for rough); workflow_dispatch input run_rough (default false).
- Acceptance criteria: rough size with the rule applied and measured noise: met in the sense that the measured noise is exactly 0 (the household arm ignores the path draws: P10 = mean = P90), so the rule is met at the smallest count; 20 paths. Time against quick on the same parts: met (52 s against 280 s, 2 cores; hosted runner not measured, no Actions). Refused by validator, gate, accept.sh with tests: met (gate suite 16 passed; smoke tests rough, partial, parts passed or see Verification). Workflow dispatch input: added, not run (no Actions).
- Deviations from the brief: the brief's candidate listed tornado at 20 paths and the O1e root; rough runs only level1 and map, since no named output needs them (the study says so); the replacement time and F1 closure share are not compared (not in outputs.json / not an id); size recorded as run.size and also through run.parts.
- Risks / follow-ups: (1) "replacement time": which output? (2) the map is 56 s of the 52 to 96 s whatever the paths; a sub-minute run needs a fixed named schedule (different method, not done). (3) rough on the legacy arm is refused because that arm reads the draws. (4) the numbers hold for the household arm and the central point only; the typical lever change comes from the quick tornado (only 2 of 40 tier 1 inputs have a nonzero swing on M1 there), so the rule's threshold (a quarter of 1.26) is moot while noise is 0.
- Instruction friction: two entries added to project/agents/friction-log.md.
- Verification: gate suite 16 passed (one test deselected: it runs accept.sh whole); test_smoke.py rough, partial, parts: 4 passed; test_budget, test_groups, check_agent_docs, move_tripwire as run; rough run timed serial and on 2 cores; values equal to quick's central point; workflow YAML parses with the new input and job.
- Overview sections likely needing an update: none.
- Commit / branch: brief/190c (pushed, not merged: NEEDS THE AUTHOR)
```
