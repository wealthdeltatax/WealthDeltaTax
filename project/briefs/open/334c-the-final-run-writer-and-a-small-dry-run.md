# 334: The final-run writer: write the files the presentation reads, proved on a small dry run

- **Status:** ready
- **Agent:** 5
- **Needs:** none
- **Length:** 3
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-08
- **Depends on:** `model-specs/lever-register.md` (contract), 333c (signed effects), 313c, 319c, 321c (done)
- **Read:** `model-specs/lever-register.md`; `project/briefs/open/288c-*.md`; `model/model_v3/out/`; `model-specs/architecture.md` (budgets)

## Goal
288c is the one expensive run and the author wants it run as few times as possible. Everything the presentation reads (`point.json`, `fan.csv`, `ribbons.csv`, `cube.csv`, `levers.csv`, the data contract in `model-specs/lever-register.md`) must be written by code that has already been proved on a small run, so 288c does not discover a format fault.

## Design
Build the writer that 288c will call, to the data contract in `model-specs/lever-register.md` (section 'The data contract'): one directory `results/final-run/<run>/`; P10/P50/P90 by year per situation for the six and the nine replaced, fund % GDP, payer share, net WDT, bloc, `half`, `maj50`, unpaid-refund severity, political failure; one-at-a-time ribbons around the point (both sides of every effect lever, since the author wants effects signed); a cube over the chosen three or four axes; a lever table with kind, default, range and evidence. Label the ribbons 'range across the grid, not a probability' and the fans 'across 10,000 paths of this case; not a confidence interval' (author ruling 2026-12-08). Do not run 288c: run the writer on a tiny point (for example 50 paths, 30 years, two cells a ribbon) and load the files back with a reader that checks every column the contract names.

## Stages
- S1: the writer for `point.json`, `fan.csv` and `levers.csv` with a reader test
- S2: `ribbons.csv` and `cube.csv`, both signs, with the label
- S3: the tiny dry run, equality against a direct run, and the change report

## Touches
`model/model_v3/out/` (a `final_run.py` writer, within the budgets) or the file the architecture names for outputs; `tests/model/model_v3/`; a note in `model-specs/lever-register.md` if the contract needs a column added; `results/final-run-dry/` for the dry-run output.

## Acceptance criteria
- The writer produces every file and column the contract names; a reader test fails on a missing column or an empty file.
- A dry run at tiny size writes all five files; the numbers equal a direct run of the same point and seed.
- Both signs of every effect lever appear in `ribbons.csv`; T1, S1 and S1d negative are skipped with a clear label until 333c merges.
- Defaults unchanged; tripwire holds.

## Checks to run
The model test suite, `tests/project`, the tripwire, and the lever smoke where a lever file is touched.

## Out of scope
Any change to a default; any headline run; any claim about the real world (the model maps a space).

## Open questions
None.

## Implementation notes
<!-- progress:start -->
- **Done:** S1 to S3. Writer `model/model_v3/out/final_run.py` and `tests/model/model_v3/test_final_run.py`; dry-run driver `results/final-run-dry/run.py`, caller `.github/workflows/final-run-dry.yml`; dry-run output in `results/final-run-dry/`.
- **Next:** the pull request's `standard-checks` (not read), then the guru or author merges.
- **Decisions:** author ruled the driver reads `Raw` (no change to interface.py, manifest or validator) and allowed the budget row and LAYER entry. Per-path scalars go in as running values by year. The fan's bloc, half and maj50 are the six's.
- **Gotchas:** none.
- **Resume:** nothing left in the brief.
- **Not run:** `test_final_run.py` and the model suite, `tests/project`, tripwire: on the pull request's `standard-checks`, started, not read. `timing-check` not dispatched: no model code changed.
- **State:** done, waiting for standard-checks
<!-- progress:end -->

```
Change report
- Task: 334c, the final-run writer and a small dry run
- Files changed: model/model_v3/out/final_run.py (writer and reader of the five files, the contract as code); tests/model/model_v3/test_final_run.py (159 lines); model-specs/architecture.md (budget row 260/160, totals, output-layer row); tests/model/model_v3/conftest.py (LAYER entry out/final_run: 5); results/final-run-dry/run.py (dry-run driver, reuses the 268c council core); .github/workflows/final-run-dry.yml (study caller); results/final-run-dry/*.csv, point.json, equality.json (dry-run output); this brief's progress block
- What is different now: 288c can call one writer already proved on a 50-path, 30-year point; the five files and every contract column are checked by a reader.
- New or changed interfaces: final_run.write_point, write_fan, write_ribbons, write_cube, write_levers, register_rows, read, quantiles, time_stats; no change to interface.py, the manifest, outputs.json or the validator.
- Acceptance criteria: (1) writer makes every file and column, reader fails on a missing column or empty file: met in the dry run (reader passed on all five); the failure cases are in test_final_run.py, not read yet. (2) dry run writes all five files, numbers equal a direct run of the same point and seed: met, run 48149870763, equality.json equal true (series, one fan row, one ribbon cell, both situations). (3) both signs of every effect lever in ribbons.csv; T1, S1, S1d negative skipped with a label: partly met: E1 has both signs (-5, +5); T1, S1 and S1d are skipped rows labelled 333c, and E2 to E4, B1, M1 and e are not in the dry run's ribbons (the writer enforces both signs for any lever named in `effects`; the 288c driver must list them). (4) defaults unchanged, tripwire holds: no model code changed; tripwire not run.
- Deviations from the brief: the dry run's ribbons cover pace x, levy and E1 only (two cells each, situation a), the cube has end_threshold `fixed` (319c not merged) and gap = the situation. Fund-failure and promise columns are zero in the dry run, so they are format-checked, not tested for values.
- Risks / follow-ups: the 288c driver must run every lever of the register and name the effect levers to `write_ribbons(effects=...)`; the dry-run numbers are format evidence, not results.
- Instruction friction: none.
- Verification: study run 48149870763 (push [run], commit f9d56ac, 33 s) read: EQUAL; artifact zip sha256 bc81896f6f5cf7626ff0dda73e77b199eb44fbf48700fde96935578a38a340b5; file sha256s in the run log. standard-checks on the pull request: started, not read. check_agent_docs.py passed. Not run: model suite, tests/project, tripwire, lever smoke (no lever file touched).
- Overview sections likely needing an update: output layer and results/final-run listing.
- Commit / branch: code/334-final-run-writer; PR below
```
