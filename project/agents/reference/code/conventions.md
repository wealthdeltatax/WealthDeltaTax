# WDT model conventions (model v3)

What the code or a test enforces in `model/model_v3/`; each rule names the file that holds it. Design and
reasons: `model-specs/architecture.md`. Where this guide and a test differ, the test is what runs: report it.

Contents: 1 Layers · 2 Import rules · 3 Other tree rules · 4 Output contract · 5 Paths and naming ·
6 Adding a switch · 7 Tests

## 1. Layers
The table is `LAYER` in `tests/model/model_v3/conftest.py`, taken from architecture 5.1. Lowest first.

| Layer | Modules |
|---|---|
| 0 | `core/pack` |
| 1 | `core/returns`, `core/base`, `core/schedule`, `core/kernel`, `core/household`, `core/pension_lien` |
| 2 | `core/cells`, `core/revenue` |
| 3 | `core/burden`, `core/support` |
| 3.5 | `runner/out_revenue`, `runner/out_burden`, `runner/out_support`, `runner/out_sweeps` |
| 3.55 | `runner/switches`, `runner/flow_switches` |
| 3.6, 3.7, 3.8 | `runner/arm`; `runner/groups`; `runner/pool` |
| 4 | `runner/runner`, `runner/sweeps` |
| 5 | `out/assemble`, `out/writer`, `out/split` |

A new module needs a row in `LAYER`: an import to or from a module without one fails.

## 2. Import rules (R4: `graph_errors` and `lazy_errors` in the conftest, run by `test_rules.py`)
- A project import goes to a strictly lower layer. Two modules of one layer never import each other.
- `core/kernel` and `core/schedule` import no project module.
- `interface.py` may be imported from layer 4 and above only.
- `out/` imports no project module but `interface`, so no `core`, no `runner` and no other `out` module.
- `run.py` is exempt from the layer check: it wires the layers.
- No import inside a function or lambda, anywhere in `model/model_v3/`.
- A signature that would need an upward import: report it. A lower layer gets what it needs as an argument
  (as `flow_switches.hook` is passed `arm.returns`).

## 3. Other tree rules (checkers in the conftest)
- **No side effects on import (R8, `side_effect_errors`).** Importing every module leaves the environment,
  working directory and files as they were. `numerics.py` only sets a default the conftest has already set.
- **No orphans (R8, `orphan_errors`).** Every top-level function is referenced by a module or a model test.
- **No country in code (R11, `country_errors`).** The patterns of `model-specs/country-pack.md` find nothing
  outside comments; `pack/build_gbr.py` is excepted. A country is a pack under `data/country-packs/`.
- **Line budgets (R9, `budget_errors`, `test_budget.py`).** The `budgets` block of architecture 6.1 caps each
  listed file and its `test_<name>.py`; `out/` stays smaller than core plus runner; no total is stated,
  the rows are sorted by file. Raise a budget only by editing its row, and say why in the change report. A brief that adds or changes a lever may raise the row of the module it edits by the lines it needs, without asking; any other raise needs the brief to allow it.
  When two lever pull requests raise the same row, the merge keeps the larger number and the guru checks the sum on `main`'s run (each fits alone; the file may not fit together). A new row of `parameter-provenance-ranking.csv` goes at its sorted place in its tier's block, and a new waterfall setting in `fund_switches.py` is one line at its sorted place (tests in `test_one_item_a_line.py`).
- **One numerics path (`numerics.py`).** Import it before numpy; it raises if numpy came first without
  `NPY_DISABLE_CPU_FEATURES` set (value `X86_V4`; see `agent-code.md`).

## 4. Output contract
- The manifest is `model-specs/outputs.yml`: ids, summary form, dimensions, lines, unit, decimals. An output
  starts with a manifest entry; `out/assemble.py` raises on an id the manifest lacks (`test_out.py` W6).
- Every id sits once in the module table of architecture 2.10 (`test_out.py` W7).
- The model hands `interface.Samples` to the output layer: `output id -> {(schedule, horizon, by, line): array}`.
- `out/assemble.py` takes percentiles with `numpy.percentile` and rounds to `SIGNIFICANT` digits. Values stay
  in the manifest's unit.
- Non-finite values: an error in a `final` run, `null` in a `provisional` one; never silently converted.
- A withheld id is written with its label and no value; samples for it raise.
- `out/writer.py` writes `outputs.json`: sorted keys, UTF-8, no NaN, so the same input gives the same bytes
  (W5). It then runs `model/tools/validate_outputs.py` (rules V1 to V12) and raises on failure.
- The `run` block carries the manifest, inputs and levers hashes. A key that `writer.REQUIRED` and
  `writer.OPTIONAL` do not name raises; a required key that is missing raises.
- A split run (`out/split.py`) merges only partials whose `COMMON` header fields agree.
- Seed and streams: `returns.streams` (architecture 3.1). Append a new stream; never insert one.

## 5. Paths and naming
- The output folder is an argument (`run.py --out`, required). No module chooses an output path or date
  (`out/writer.py`).
- Repo files are found from the module's own location (`ROOT`, `REPO`), never from the working directory.
- A pack file is read through `core/pack.py`, which raises on a wrong hash, header or folder name.
- A value that changes a number, grid or label is in `data/input-register/inputs.json` (generated; see
  `agent-code.md`) or in `levers.json`. A labelled scenario value of a switch is a named constant in its
  switch module until a brief gives it a register row.
- Under `python -I`, put `model` on `sys.path` before `from model_v3 import run` (the `RUN` line of
  `tests/model/model_v3/accept.sh`).
- A budgeted module `x.py` is tested in `tests/model/model_v3/test_x.py`.

## 6. Adding a switch
A switch is a scenario axis: named in the arm dict, **off by default**, never a central case.
1. Put it in `runner/switches.py` or `runner/flow_switches.py` (whichever has budget) and wire it through
   their `scenario` and `hook`, which `runner/arm.py` calls. An unknown setting raises `ValueError`.
2. Off, it changes nothing: `hook` returns the class it was given, `scenario` leaves state and label as they
   were, and the output is byte for byte the same. State it in the run label only when on.
3. If it reads the market or growth paths, add it to `runner.one_path_ok` and `flow_switches.reads_paths`,
   and check what `arm.withheld` must hold back.
4. Prove off is identical: a test in the form of `test_flow_switches.py`, and `outputs.json` compared with
   `cmp` before and after at `--size smoke` and `quick`, on Actions.
5. A faster path is a switch of the same kind. Prove it equals the full path: bit for bit as in
   `test_short_m1.py` (195c), or as in `test_support_paths.py` (193c: byte-equal for the group that keeps all
   paths, 1e-9 absolute for the rest). Include the cases that must fall back. Then follow `speedup.md`.
6. The legacy arm must not move: `test_legacy_digest.py`. Recapture a pin only on the author's word.

## 7. Tests
- One folder, one pytest process: conftests clash. `python model/tools/run_suites.py [suite ...]`.
- `tests/model/model_v3/` model; `tests/model/data/` register and validator; `tests/model/gate/` gate checker;
  `tests/model/tools/` model tools; `tests/project/` agent and project tools; `tests/website/` site.
- Rule checkers take a tree root. `test_rules.py` runs each on the real tree and on a seeded violation; a new
  rule gets both.
- Shared model fixtures are imported from `test_runner.py` (`ctx`, `lv`, `out`, `tier1`).
- Pinned results live in `tests/model/model_v3/fixtures/` and in the tests (`test_groups.py`). A pin changes
  only when the brief or the author says the result changed.
- Markers `converge` and `split` are slow and left out of step 1 of `accept.sh`:
  `-m "not converge and not split"`. `--final` is never passed by a test or a job.
- The `standard-checks` job (called `fast` before 245c) of `.github/workflows/model-checks.yml` runs on pushes to `main`, on pull requests and by hand:
  most suites, the model suite without the slow tests and smoke, `check_agent_docs.py`, lane plan, tripwire.
