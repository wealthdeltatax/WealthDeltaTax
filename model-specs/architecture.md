# Model v3: architecture (stage C2, brief 039g)

Status: approved by the author, 2026-11-18 (sections 8.1 and 9 as written). Written 2026-11-18 by the guru from `stage-c-decisions.md` (035g, approved), `port-inventory.md` (037c), `country-pack.md` (038c), `returns-method.md` (036r), `synthesis.md` section 4 (R1 to R11) and `hooks.md` section 3 with the 030c rulings. No model code, acceptance criteria or build briefs are written here: those are 040g. Section 9 lists the defaults I chose where C1 left a number or a choice open; the author confirms or changes them before 040g starts.

## 0. What this says
1. v3 lives in `model/model_v3/` (moved there by the file reorganisation of 2026-11; the sections below keep the design-time names, so read `model_v3/` as `model/model_v3/` and `pack/GBR/` as `data/country-packs/GBR/`). It has three layers (R4): **core** (`model/model_v3/core/`, eight files in dependence order), **range runner** (`model/model_v3/runner/`) and **output layer** (`model/model_v3/out/`). Data enter through one country pack (`data/country-packs/GBR/`) and the register (`data/input-register/inputs.json`); the one output file is `outputs.json`, written to the run script's `--out` directory (required; the final file is not committed yet; run evidence is under `results/`).
2. Code budget: core plus runner 3,900 lines, output layer 700, interface and run script 170; **4,770 in all**, against 17,730 lines scanned in `model_v2/` (R9; the output layer is 18% of core plus runner, v2's was 5,150 lines, the largest part of its bulk). Tests are budgeted apart at 3,020 lines.
3. Port by exception: the kernel (564 lines, all of it) with five changes, the rate function `tau`, the window rule, the real-basis function and `jst_r6.json`. Everything else in v2 is rewritten from `metrics.md` or dropped (section 4).
4. Thirteen build stages (section 7). Each is one session and one lane; each has its own files. Three can start at once (V3-0, V3-1, V3-4). The model path is one chain; the output writer and the manifest amendments run beside it.
5. Settled here and left open by C1: seed 20261118, 10,000 level 1 paths, 200 level 2 draws, horizons as year windows (section 3.4), the identity tolerance (section 6.3), kernel routes kept whole, a lever file, seven manifest amendments (section 8).

## 1. Layout and data flow

```
model/model_v3/
  __init__.py            empty
  interface.py           the Samples type and the Results contract (section 2.9)
  run.py                 run script: python -m model_v3.run (section 6.5); imports numerics.py first
  numerics.py            sets NPY_DISABLE_CPU_FEATURES (one numerics path; brief 169c)
  levers.json            schedule family grid, thresholds, retirement order (section 2.9, 3.3)
  pack/
    build_gbr.py         one-off builder of the UK pack from the held spreadsheets (data tooling, not core)
  core/
    pack.py  returns.py  base.py  schedule.py  kernel.py  revenue.py  burden.py  support.py
    cells.py  household.py  pension_lien.py            (household arm, added after this design)
  runner/
    runner.py  sweeps.py  pool.py  groups.py  context.py  prereqs.py  arm.py  booking.py  switches.py  flow_switches.py  out_*.py
  out/
    assemble.py  writer.py
model/tools/             build_inputs, build_metrics, validate_outputs, run_suites, check_gate
model/studies/<study>/   one folder of scripts per diagnostic; its outputs are in results/<study>/
data/country-packs/GBR/  country data pack of 038c (manifest.json, CSV files, NOTICE.md, source/jst_r6.json)
data/input-register/     inputs.json (the register), inputs-display.yml, metrics.json
model-specs/outputs.yml  the output manifest
tests/model/model_v3/    one test file per module, plus rules and budget tests
```

**Where each thing is read from.** The model reads `model-specs/outputs.yml` (the manifest, hashed into the run), `data/input-register/inputs.json` (the register: low, central and high, with the `(J)` flag; hashed into the run), `model/model_v3/levers.json` and `data/country-packs/<ISO>/`. `jst_r6.json` is read only through the pack: `build_gbr.py` copies the file unchanged to `pack/GBR/source/` and derives `returns.csv` from it (pack file 3.1 of 038c), and the loader reads `returns.csv`. Nothing under `model_v2/` or `model_v1/` is read by v3 code or by v3 tests.

**Output.** `model_v3/OUTPUTS/outputs.json`, schema `wdt-outputs/1` as `model/tools/validate_outputs.py` (030c) checks it. The run script writes to `--out`, default `model_v3/OUTPUTS/`; the smoke test and trial runs write to a temporary directory or `OUTPUTS/scratch/` (R5, output location). The file is tracked; a run with `status: final` is committed only on the author's word (G2 of `order.md`).

**Run record.** Written by the writer into `run` (hooks.md section 9) plus, from 038c section 5 and this document: `pack_sha256`, `pack_country`, `levers_sha256`, `seed`, `paths`, `level2_draws`, `level2_paths`, `unfilled_paths`, `model_version` (git commit), `base_year`. G2 should also read `pack_sha256` and `levers_sha256` (section 8, amendment A6).

**Flow.** `pack` and the register give inputs; `returns` gives paths; `base` gives payer lines; `schedule` and `kernel` settle each line each year; `revenue`, `burden` and `support` turn line flows into per-path metric values; the runner calls them for each schedule and each level 2 draw and hands per-path arrays to the writer; the writer summarises and writes the file. Dependence is one way, from the top of that list to the bottom (section 5.1).

## 2. The modules, in dependence order

Each entry: purpose, inputs, outputs (and the manifest ids it produces), the C1 decision it implements, budget. Budgets are `wc -l` of the file, blank lines and comments included (the convention of `port-inventory.md`).

### 2.1 `core/pack.py`: country pack and register loader (355 lines)
- **Does.** Reads and validates a pack as 038c sections 2, 3 and 5 say: manifest first, folder name equals `country`, per-file sha256, header equals the schema, first violation raises with file, row and column, no fill, no interpolation, no clipping. Computes `pack_sha256`. Reads `data/input-register/inputs.json` into low, central and high per row id, with `(J)` flags and unit. Runs the interim consistency checks X1 (register value of a pack row equals the pack-derived value within 1e-9) and X2 (the M1d lines sum to 8.11% of GDP within 0.01). Provides the accessors the other modules use and the two data-fact outputs.
- **Inputs.** `data/country-packs/<ISO>/`, `data/input-register/inputs.json`.
- **Outputs.** Typed dicts of pack tables and register values; `DH1a` and `DH1b` (data facts read from the pack, point forms).
- **Implements.** R3 (register with low, central, high), R11 (the only module that handles `country`, `currency` and labels), R5 (hash). C1 item 8 housekeeping (stamp-duty sub-rows never summed with their parent).
- **Imports.** numpy, standard library only.
- **Brief 109c (2026-11-21):** two datasets added to the loader, `cell_weights` (persons by band and stage; unique on band and stage) and `band_composition` (shares of band net wealth by class; unique, and the classes of a band sum to 100 within 0.5), so a pack built with them loads. Budget raised from 340 to 355 code lines and 240 to 265 test lines for this reason only (the two schema rows, one cross-check, and the tests of the fixture and of the UK pack). The pack version is 2.

### 2.2 `core/returns.py`: return generator (260 lines)
- **Does.** The level 1 generator: AR(1) with normal innovations, parameterised by the **arithmetic** mean, the marginal SD and lag-1 autocorrelation (4.742%, 8.219%, 0.30 at the sample), starting from the stationary distribution; returns real annual arithmetic returns as a `(T, paths)` array from a seed stream. The stationary block bootstrap (mean block 3, wrapping inside each contiguous segment) as the robustness check. The level 2 draw: mean, SD and lag-1 drawn from their register ranges (3.41 to 6.07; 7.47 to 8.96; 0.19 to 0.42). Sample statistics from the pack series (arithmetic and geometric mean, SD, lag-1, effective sample 63). Window rule `loop_windows` for the identity check and the 30-year spread display.
- **Inputs.** `returns` table of the pack; register rows I-D1a, I-D1b, I-D1b2.
- **Outputs.** Path arrays; parameter draws; sample statistics. No manifest id: every return-risk output depends on it.
- **Implements.** C1 items 1 and 4 (generator, arithmetic basis, 100-year sampled paths, pool all 117 years, replay is not the generator, war years a reported sensitivity not a draw); item 6 (seed streams, section 3.1).
- **Imports.** numpy; `core/pack.py` types only.

### 2.3 `core/base.py`: wealth and payer base (380 lines)
- **Does.** Turns the pack's wealth distribution, tail and household tables into the payer lines the kernel runs: line initial values by route, weights, cohort and death age structure (G = 30), income and liquid assets by band (for M2b and M2c), income deciles of non-payers (for M4a), and the threshold W_min as a multiple of median house price per adult. Calibrates the weights to the pack totals; fails if a band does not partition. Replaces v2's `build_dist`, `calibrate`, `cohort_spec` and `build_scenario` (`rates_core.py` 408 to 599, which `port-inventory.md` did not scope: they are read as the specification, not ported).
- **Inputs.** `wealth_distribution`, `wealth_tail`, `household_incidence` tables; register rows for the route mix, consumption, income ratios; `levers.json` threshold.
- **Outputs.** `Base`: arrays `V0` by route (n lines), weights, band and decile labels, W_min, income and liquid assets per line.
- **Implements.** C1 item 5 (payer-level lines, so each line carries its own cumulative paid and refunded); item 7 (D5 behaviour enters as a base-shrink factor drawn at level 2).
- **Imports.** `core/pack.py`.

### 2.4 `core/schedule.py` and `core/kernel.py`: rate schedule and refund mechanics (170 + 620 lines)
- **`schedule.py`.** The marginal-rate function `tau(W)`: logistic in W and logistic in ln W (the ladder branch is dropped). Uses the formula of VAL section 5 with `(tau_m - tau_0) / tau_0`, the form v2 uses; RATES section 4's printed form is a writing item. **Rejects** a non-progressive draw: monotone marginal rate checked on a grid before any run (R10). Builds the schedule family grid and the named schedules from `levers.json`. The rate function arrives at the kernel as a callable, as in v2.
- **`kernel.py`.** The ported `wdt_kernel.py`, vectorised over a line axis. Changes (section 4): refund is **tau x loss** (C1 item 9); the envelope **resets at death** as v2 does (item 10; the paper text changes, a writing item); each line carries **cumulative tax paid and cumulative refunds** so the cap is exact (item 5); the `fresh_entrant` heir rule is dropped; a route change smaller than `DUST_REL` (relative 1e-12) times `W_new + W_prev` counts as zero in the allocation `w` in `assess`, so last-bit rounding cannot decide a refund (280c; it is a cut, not a smoothing: a path can still sit on it, so the bar is a share of paths and lines, `results/278c-batch-dependence/note-280c.md`); the growth input is a `(T, n)` matrix, so many paths run in one call (section 3.2). All routes (A, B, C, D, Cv) and the three Route B modes are kept (section 9, item 1).
- **Inputs.** `Base`, a growth matrix, the schedule callable, register scalars (consumption, verification hazards, deferral rate).
- **Outputs.** Per-year flows per line (`Flows`: tax, refund, rate, delta, units by route), the final `Book`, the cumulative payer state.
- **Implements.** C1 items 3 (the model computes each payer's tax from the schedule; epsilon is an output), 5, 9, 10; R10.
- **Imports.** `schedule.py` imports numpy only; `kernel.py` imports numpy only (as in v2).

### 2.5 `core/revenue.py`: revenue lines and fund (520 lines)
- **Does.** Per path and year: M1a (tax minus refunds), M1b (corporate levy), M1c (fund income net of retention), M1d and M1e (retired receipts, one line per tax, retired in the lever's order, ascending by receipts, by the trigger of `metrics.md`), M1 = M1a + M1b + M1c - M1d **with no floor and no clip**, one sign convention (positive is a receipt to the state). The fund: short and long reserve, fill rule, retention (`rates_core.run_fund` 1109 to 1193 is the specification, written again, not ported). B1a to B1d (payers, entries, exits, fall-through refunds as a split of M1a). The fill year and the horizon windows (section 3.4). P1, P3, P4, P5, P6, P7a, P7b. The revenue identity M1a ~ epsilon x g x omega - refunds as a computed check, never as an input.
- **Inputs.** Kernel flows, `Base`, pack `receipts` and `public_expenditure`, register rows, `levers.json` retirement order.
- **Outputs and ids.** `O1, O1a, O1b, O1c, O1d, OP1, OP3, OP4, OP5, OP6, OR1, OB1` (as per-path arrays by schedule, horizon, by and line).
- **Implements.** C1 items 2 and 3, R10 (through `schedule`), the staged retirement rule (P3 must be zero).
- **Imports.** `pack`, `base`, `schedule`, `kernel`, `fund_design` (the capped fund, 207c, behind `design=`; off by default), `waterfall` (the waterfall fund, 213c, behind `waterfall=`; off by default).

### 2.6 `core/burden.py`: burden and savings (430 lines)
- **Does.** M2 (burden as a share of wealth, revenue-weighted, start-of-year wealth denominator), M2b and M2c (cash-flow burden against income and liquid assets, at the cutoffs of the manifest), M3 (gain-weighted lifetime rate, G = 30), M4a and M4b (non-payer savings by income decile, including the retired taxes they pay), M4c (pounds per month for a reference worker), M5 and M6 (comparators from the pack: suggested wealth taxes, income tax, CGT and IHT), M8 (reform in place at the same revenue and the same people), M11, M12 (today's lifetime rate and the share of gains that escape tax). The decile table of the pack is the denominator of DH1c.
- **Ids.** `O2, O2d, O3, O2b, O2c, O4a, O4b, O5, O6, O8, OL1, OH1b, OH1b2, OH1c, DH1c`.
- **Imports.** `pack`, `base`, `schedule`, `kernel`, `revenue`.

### 2.7 `core/support.py`: supporting metrics (520 lines)
- **Does.** M7 and the declaration curve M7c and M7d (C.1 over TW(1), refund protection lost), M13 (certainty-equivalent welfare of the four tax systems at equal revenue; risk aversion drawn at level 2), M14 (CGT lock-in, a post-processing pass over the same payer paths), M15a and M15b (the contribution envelope, from the cumulative payer state), M9 (net fiscal effect after migration), S1 (capitalisation of retired property taxes). S1 is a **switch**: off in every headline cell; one extra variant run with it on (C1 item 7b). It is not averaged into any range.
- **Ids.** `OW1, OW2, OW3, OM1, OS1`.
- **Imports.** `pack`, `base`, `schedule`, `kernel`, `revenue`. It does not import `burden` (R4: no import across cores at the same layer).

### 2.8 `runner/`: range runner (runner.py 382, sweeps.py 300 lines; pool.py 70 only if section 6.5 triggers)
- **`runner.py`.** The two-level run. Level 1: for fixed parameters, `N1` paths (section 3.1), each of the three named schedules, summarised by the writer as P10, mean and P90. Level 2: `N2` parameter draws, each with `N2P` paths, giving the P10 to P90 of the level 1 mean; the D5 behaviour strength, the risk aversion and every tier 1 input of `drivers.md` are drawn here (C1 item 7a), independently, as in section 9 item 4. Seed streams. Folds paths into the kernel's line axis in chunks (section 3.2). Produces `Samples` (section 2.9).
- **`sweeps.py`.** The schedule sweep: the feasibility map over the schedule grid (`OF1`), then the named schedules chosen by the confirmed rule (S_central is the feasible-map point with the highest closure share under the burden cap, and among the points tied on that share the median by M2: the lower of the two middle points for an even count, so it is a real grid point, M2 ties in grid order, 194c; S_low and S_high are the edges of the feasible region, the lowest and the highest M2), then everything at those three. The tornado (`OT1`): one input at a time at low and high, every other input central, for M1, M2, M4a and M3, at each named schedule. The break-even return and the share of paths with negative M1 (`O1e`, `O1f`, C1 item 2d). The synthetic cyclical stress test (`CK1`). The bootstrap robustness run and the 30-year spread display (C1 item 4a).
- **Ids.** `O1e, O1f, OF1, OT1, CK1`.
- **Implements.** C1 items 2, 4, 6, 7; R5.
- **Imports.** all core modules; no import of `out`.

### 2.9 `out/` (assemble.py 480, writer.py 220 lines) and the contract (interface.py 50 lines)
- **The contract.** `interface.Samples` is a mapping `output id -> {key: ndarray}` where `key = (schedule, horizon, by, line)` and `schedule` is `None` for once-not-per-schedule outputs, `by` a sorted tuple of `(name, value)`, `line` `None` or a metric id; each array has one entry per level 1 path (or, for level 2 results, per draw). `interface.Level2` carries the tornado rows and the level 2 P10 and P90. The writer depends on this file and the manifest only, so it can be built and tested against synthetic `Samples` before any model module exists.
- **`assemble.py`.** Reads the manifest and builds one entry per output: cells over the full product of schedules, horizons and `by` vocabularies; summary forms A (`p10_mean_p90`), B (`point_and_range`), the value-only `point`, and C (level 2); P10 and P90 by `numpy.percentile` with linear interpolation, mean arithmetic; values in the manifest's unit, never rescaled. Data-driven: no per-output code except a table from output id to the metric key.
- **`writer.py`.** The only writer of the file. Deterministic bytes (sorted keys, fixed float format). The nan and inf rule: a non-finite value is an error in a `final` run and `null` in a `provisional` one (V5), never converted silently (the 30-line spec of `json_safe`, rewritten with a test). Writes the `run` block and the hashes. The run script calls `model/tools/validate_outputs.py` after writing and exits non-zero on any error.
- **Implements.** R1 (every entry is a manifest id; an unknown id raises), R4 (third layer), R9.
- **Imports.** `interface`, the manifest, numpy, `json`, `hashlib`. Not `core` and not `runner` (R4).

### 2.10 Output ids by module (every manifest id appears once)
| Module | Ids |
|---|---|
| `core/pack.py` | DH1a, DH1b |
| `core/revenue.py` | O1, O1a, O1b, O1c, O1d, OP1, OP3, OP4, OP5, OP6, OR1, OB1, OP8, OP9, OP10, OP11, OP12, OP13 |
| `core/burden.py` | O2, O2d, O3, O2b, O2c, O4a, O4b, O5, O6, O8, OL1, OH1b, OH1b2, OH1c, DH1c |
| `core/support.py` | OW1, OW2, OW3, OM1, OS1 |
| `runner/sweeps.py` | O1e, O1f, OF1, OT1, CK1 |

46 outputs and one check; a test in stage V3-11 asserts that this table covers `outputs.yml` exactly.

### 2.11 `core/household.py`: the household step (120 lines; brief 108c)
A pure function `household_step(cell, pos, flows, rets, defl, convention, ...)` that advances one cell's positions (property, net financial, physical, pension, debt) by one year under convention A (credit the holding gain; saving carries the retained yield once), B (total return, an equivalence check) or `legacy` (the kernel's `W(1+g)(1-c)`, bit-equal). It returns the new positions and the account `dNW = S + CG + TR + O - T_WDT` (identity checked to 1e-9, the deflator wedge as its own entry of `CG`, `O` an input residual, `TR` fixed at 0). Pension is illiquid: the WDT payment falls pro rata on the non-pension classes (or by `source_weights`), never on pension, and the liquidity diagnostic is returned. Layer 1 (it imports nothing from `model_v3`, so the kernel may import it later). Not called by the kernel, runner or revenue code in 108c. Design: `research/notes/104r-parameter-map-design.md` sections 3 and 5.1.

### 2.12 `core/cells.py`: the untaxed cell baseline (80 lines; brief 110c)
`cell_table(pack, reg, retired)` builds the ten cells (five pack bands by retired or not: households, income, positions per household by class, in thousands of pounds) and `run_cell(...)` advances one cell with `household_step` under convention A, B or legacy. Standalone and untaxed: no tax, no pension withdrawal, no transition between cells, no death. Layer 2 (it imports `household` and `pack`; nothing in the kernel or runner imports it). The run script and findings are `results/cell-baseline/` and `cell-baseline.md`.

## 3. Numbers C1 left to the architecture

### 3.1 Seed and sample size
- **Seed.** One master seed, **20261118**, recorded in `run.seed`. Streams are `numpy.random.SeedSequence(20261118).spawn(5)` in this fixed order: `level1_paths`, `level2_draws`, `bootstrap_check`, `welfare_risk`, `tornado_crn`. A new stream is appended, never inserted, so earlier results do not change. No module calls a global random function.
- **Sample size (starting values).** `N1 = 10,000` level 1 paths per schedule (036r: first size within 0.1 point across five seeds on toy statistics). Level 2: `N2 = 200` parameter draws (Latin hypercube) each with `N2P = 1,000` paths on common random numbers; the tornado uses `N2P` paths per input value, on the same common numbers. These are starting values. The convergence test of 040g may raise them, never lower them, with one exception (193c, author 2026-11-28): while no switch reads the return paths (the household arm with `paths`, `fund_return` market and `gdp_paths` all off), level 1 runs every group except `support` (O7, OD1, OW2 and the rest of that group) on one path, because their per-path values are scenario constants (192c); `support` keeps `N1`, and with any switch on every group keeps `N1`. `run.paths` is the support group's count and the arm label states `level1_paths`.

### 3.2 Paths in one call
The kernel's lines are independent: state is per line and routes sum within a line. The runner therefore folds paths into the line axis (`n = lines x paths`, growth matrix `(T, n)`), in chunks of at most 1,000 paths, instead of calling the kernel path by path. A kernel test (section 6.2) shows a line gives the same result alone and inside a batch, to 1e-12. If that test fails, stage V3-10 falls back to a per-path loop and section 6.5's pool rule applies.

### 3.3 Levers
`model/model_v3/levers.json` holds what is a lever and not an input (`metrics.md`, range design; `drivers.md` item 3). Proposed contents (author to confirm, section 9 item 5): axes of the schedule family, centred on v2's `logistic_ln_ref` point (`tau_0` 4%, `tau_m` 90%, `k_ln` 1, threshold at half the median house price per adult): `tau_m` in {0.5, 0.7, 0.9}, `k_ln` in {0.5, 1, 2}, `tau_0` fixed at 0.04, threshold ratio in {0.25, 0.5, 1.0}; the retirement order and its pace (`retirement_order` parallel or ascending, `retirement_pace` pounds or share: the replacement rule's order, brief 276c; the M1e trigger is ascending by receipts whatever is set); the feasibility rule's cap on M2, floor on M4a and the closure share, set by the author in the manifest's amendment A5. The named schedules S_low, S_central and S_high are **computed** from the grid by the confirmed rule (section 2.8), not typed.

### 3.4 Horizons
- **Base year** 2025-26, money in 2025-26 prices (the pack's `base_year`). Introduction is at the start of year 1; **reporting starts at the first year after introduction** (C1 item 6). Every path runs **T = 100 years**; the lever `horizon_years` (295c, 100 to 300, default 100) lengthens a run: `core_run` runs the rows of the paths it is given, the windows above stay as written, and the household arm settles liens at the last year, so the last year of a longer run differs from that year of a 100-year run.
- **Transition:** years 1 to the fill year of that path (the year the long reserve first reaches the fill rule). **Short term:** the 10 years after the fill year. **Long term:** the mean of years 51 to 100 and the year 100 value (confirmed 2026-11-16). The long window is read as a steady-state property.
- **A path that does not fill by year 90** is `unfilled`: P1 records T = 100 for it, it is left out of the short-window statistics, and the number of such paths is written to `run.unfilled_paths` and shown beside the cell. (Section 9 item 3 flags this.)

## 4. Port by exception

Source: `port-inventory.md` (27 rows; the table is the evidence). "Element" is the output id that needs the mechanism; the manifest ties each output to its whitepaper elements (R1).

| v2 item (lines) | Verdict | v3 home | Change | Needed by |
|---|---|---|---|---|
| `wdt_kernel.Flows` (80-114) | port | `kernel.py` | none | O1a, OB1, O2b |
| `wdt_kernel.Book` (121-194) | port with change | `kernel.py` | add cumulative paid and refunded per line; keep envelopes and `lost_refund` | O1a, OB1, OW3 |
| `wdt_kernel._route_tax` (222-269) | port with change | `kernel.py` | refund caps follow the new refund rule; all routes kept | O1a, O2b, O2c |
| `wdt_kernel.assess` (276-311) | port with change | `kernel.py` | refund tau x loss (item 9) | O1a, O2, O3, OD1 |
| `wdt_kernel.step_death` (479-516) | port with change | `kernel.py` | keep `delta` heir rule only; envelope reset kept (item 10) | O3, O1a |
| `wdt_kernel.run_lines` (528-564) | port | `kernel.py` | none; takes a `(T, n)` matrix | O1a, O2, O3, OP1 |
| 13 kernel functions under 30 lines (168 lines: `_arr`, `_div`, `_move`, `_refund_cash`, `rebase`, `grow_and_consume`, `declare`, `verify_C`, `verified_share`, `settle_D`, `settle_B`, `step_year`, `settle_terminal`) and the kernel header (128 lines outside functions) | port | `kernel.py` | `_refund_cash` caps follow `Book` change | as the row above |
| `wdt_core.tau` (147-177) | port with change | `schedule.py` | keep two logistic branches; drop the ladder; add R10 rejection | every output, through the schedule |
| `wdt_jst.loop_windows` (58-88) | port | `returns.py` | none | the identity check I1 (O1); the 30-year spread display |
| `wdt_jst.real_basis_inputs` (130-172) | port with change | `returns.py` | add arithmetic mean, SD and lag-1; 117-year span | O1a through the generator; register I-D1a |
| `model_v2/jst_r6.json` | port unchanged | `pack/GBR/source/` | none; `returns.csv` derived from it | the returns module |

Rewritten, from `metrics.md` and not from v2 text: `threshold_outcomes`, `threshold_beneficiaries`, `band_net_position` (revenue and burden), `json_safe` (writer), `_parse_rates`, `_parse_phase2`, `load_params` (replaced by register and pack), `decompose_tw_advantage` (now a test on the kernel, section 6.2). Dropped (323 lines of `wdt_core.py`, 64 of `wdt_par.py`): the single-taxpayer functions, `rate_spec_from_scenario`, `breakeven_rho`, `npv_tax_advantage`, the scenario machinery, `WorkerPool` (unless section 6.5 triggers). **Not in the inventory and not ported:** `rates_core.py`, `valgen_core.py`, `eval_core.py`, the table and chart scripts; v2's functions at the line ranges of `port-inventory.md` section 4 are the specification for `revenue.py`. The v2 tests that exist (`wdt_jst` and `wdt_par` self-tests) travel with their code; nothing else exists to port.

## 5. Rules

### 5.1 R4: import rules and layers
Layers, lowest first: **L0** `core/pack.py`; **L1** `core/returns.py`, `core/threshold.py` (298c; numpy only), `core/base.py`, `core/schedule.py`, `core/check.py` (543c; numpy only: the chance that a look calls the auction, the runner builds it, the kernel calls it), `core/kernel.py`, `core/fund_design.py`, `core/window.py` (446c; numpy only: the assessment window's cash settlement of a line's yearly payment, `revenue.py` builds and calls it), `core/fund_levers.py` (531c, layer 1.3: the waterfall's lever settings, above `fund_gap` and `fund_size`), `core/year_hooks.py` (531c, layer 1.4: the list of the waterfall's lever hooks), `core/flow_rule.py` (396c, layer 0.5; numpy only: the flow ceiling, `waterfall.py` imports it) and `core/council.py` (364c, layer 0.5; numpy only: the proactive council's control, `replacement.py` builds it) and `core/scenarios.py` (480c; numpy only: resampled history, the named stresses and the fund-return shift, the runner calls it), `core/record.py` (480c, layer 1.25; numpy and `threshold`: a pure reader of a finished run's failures and action paths, for study drivers) and `core/council_policy.py` (481c, layer 0.5; numpy only: the funding level, the target forms, the priority rule and the release, `replacement.py` builds it, `runner/fund_switches.py` reads its setting) and `core/stepping.py` (491c, layer 1.25; numpy and `threshold`: the walk-side levels set year by year, the runner builds it, `revenue.py` and `waterfall.py` only take its callables) and `core/units.py` (507c, layer 0.5; numpy only: the fund's ledger of outside units, `revenue.py` builds it, `waterfall.py` calls it, the runner reads its setting) and `core/replacement.py` (208c; numpy only: 208c's hook for the waterfall, `revenue.py` builds it and `waterfall.py` calls it, so neither imports the other's module), `core/waterfall.py` as layer 1.5 (213c; numpy and `fund_design`, which it must sit above; `revenue.py` calls it) (numpy only: the capped fund of 207c, `revenue.py` calls it; layer set by the agent, the guru confirms); **L2** `core/revenue.py`; **L3** `core/burden.py`, `core/support.py`; **L3.5** `runner/out_revenue.py`, `out_burden.py`, `out_support.py`, `out_sweeps.py` (the output groups: each reads `core` and takes the runner's `Raw` as an argument, and imports no other group); **L3.55** `runner/switches.py` (numpy only: the labelled scenario switches `arm.build` calls, 138c), `runner/line_growth.py` (numpy only: the `line_growth` lever's cap on a line's year, 338c), `runner/line_anchor.py` (numpy only: the `line_anchor` lever's factors on a line's year, 341c), `runner/transfers.py` (503c; numpy only: the `top_spending` and `top_gift` levers' recipient lines and yearly transfers, the runner calls it); **L3.6** `runner/arm.py` (numpy only: the hooks the runner builds and passes down, 114c); **L3.7** `runner/groups.py`; **L3.8** `runner/pool.py` (stdlib only: the ordered process map, 150c); **L3.85** `runner/context.py` (531c: `Ctx`, `context` and the lever readers moved from `runner.py`; a lever is one `Ctx` line); **L3.9** `runner/prereqs.py` (531c: each lever's prerequisite checks); **L4** `runner/`; **L5** `out/`, with `interface.py` importable from L4 and L5 only. A module imports only from strictly lower layers (and the standard library and numpy); no two modules of one layer import each other; `kernel.py` and `schedule.py` import no project module; `out/` imports no `core` and no `runner`; nothing imports `out`. The test (stage V3-1) builds the import graph with `ast` from this table and fails on any other edge, and fails on an import inside a function (no lazy imports to hide layering).

### 5.2 R8: no side effects, no orphans
No module-level statement except definitions, constants and the `if __name__` guard. No module reads a file, sets an environment variable, changes the working directory or writes at import. The test imports every module in a subprocess with `python -B -I`, compares `os.environ`, the working directory and a listing of the tree before and after, and fails on a difference. No code is kept that nothing calls: the test lists every top-level function and fails on one no module and no test references.

### 5.3 R11: no country in the code
The 038c scan (classes N, T and A over `model_v3/**/*.py`, comments excluded, `pack/build_gbr.py` and `tests/` excepted) must return **zero** hits outside `core/pack.py`'s own handling of `country` and the manifest labels. The test ships in stage V3-1; stage V3-2 adds a second, tiny pack (`ZZZ`) in the test fixtures that loads with no code change. A second country is a pack, not a v3 feature.

### 5.4 R9: size
The budgets of section 6.1 are machine-readable in the fenced block there. A test file named `test_<stem>.py` is counted in the test column of the code row of `<stem>` (302c): give the test file no row of its own, add its lines to that column. `tests/model/model_v3/test_budget.py` counts lines of every file, fails when a file is over its budget, or when the output layer (`out/`) is not smaller than core plus runner. A build brief may raise a budget only by editing this document, with a reason in its change report.

### 5.5 R5, R6, R7
- **R5.** One seed (3.1), recorded; the same inputs give the same file, byte for byte, under `python -I`. The run script and the smoke test (section 6.5) fail loudly when a file is renamed or an import breaks. The output location is a command argument, never a path inside a module.
- **R6.** Any change of convention is written next to the code (module docstring) and in `project/decisions.md` the day it changes. The three C1 conventions that v3 starts with (arithmetic basis; tau x loss; envelope reset) are entered by the guru when this document is approved.
- **R7.** Each stage ends with its tests passing, and a stage does not start until the stages it needs have passed (section 7). Nothing is retired before its tests are ported or rewritten (section 8).

## 6. Budgets and tests

### 6.1 Line budgets

```budgets
file                          code  tests
core/architecture.py           110     100
core/asset_base.py              55     60
core/base.py                   380    220
core/burden.py                 470    250
core/cells.py                  80     60
core/check.py                     70     80
core/council.py                145    230
core/council_policy.py         185     150
core/declare.py                 60     80
core/effects.py                195    150
core/flow_rule.py              45    110
core/fund_design.py            250    200
core/fund_levers.py            110      0
core/fund_size.py               90     90
core/household.py             120    150
core/kernel.py                 1118   450
core/levy.py                    190    160
core/pack.py                   360    300
core/pension_lien.py            80     110
core/record.py                 150     110
core/replacement.py            420    250
core/returns.py                260    220
core/revenue.py                705    350
core/scenarios.py              180     130
core/schedule.py               170    120
core/stepping.py               100    120
core/support.py                520    300
core/threshold.py               250   120
core/units.py                    149     140
core/waterfall.py              430    235
core/window.py                  106    110
core/year_hooks.py              40      0
interface.py                    50      0
out/assemble.py                480    180
out/final_run.py               260    160
out/split.py                   160    170
out/writer.py                  220    120
overrides.py                    25     45
rules and budget tests           0    210
run.py                         240     80
runner/arm.py                  423    330
runner/booking.py               90     90
runner/context.py              190      0
runner/flow_switches.py        200    150
runner/fund_switches.py         140     85
runner/groups.py                40     60
runner/line_anchor.py          105    160
runner/line_growth.py           70     80
runner/out_burden.py           150     80
runner/out_revenue.py          150     80
runner/out_support.py          150     80
runner/out_sweeps.py           150     80
runner/pool.py                  50    135
runner/prereqs.py               70      0
runner/runner.py               675    160
runner/sweeps.py               280    100
runner/switches.py             285     60
runner/transfers.py            160    129
tests/model/model_v3/accept.sh         0     30
tests/model/model_v3/test_converge.py 0     60
tests/model/model_v3/test_council_phases.py 0 60
tests/model/model_v3/test_debt_paydown.py 0 70
tests/model/model_v3/test_fund_cap.py 0 100
tests/model/model_v3/test_fund_cap_gdp.py 0 60
tests/model/model_v3/test_fund_checks.py 0 80
tests/model/model_v3/test_horizon.py  0     60
tests/model/model_v3/test_l_bound.py 0 50
tests/model/model_v3/test_pack_base.py 0     58
tests/model/model_v3/test_pension_gain_lien.py 0 90
tests/model/model_v3/test_promise_floor.py 0 110
tests/model/model_v3/test_reserve_unit.py 0 60
tests/model/model_v3/test_return_size.py 0 70
```

The block holds one row a file, sorted by file, and states no totals (407c): a sum is computed where it is needed. A build brief raises a budget by editing that file's row and gives the reason in its change report.

**History of the raises up to 407c (frozen: add nothing here; the figures are as they stood then).**

- Core (`effects.py` added by 311c for the effect levers, 130 lines and 150 of tests (321c raised the tests by 30 for the spending elasticity); `levy.py` added by 284c, its tests raised to 120 by 293c for the tranche rule and to 160 by 301c for the phase-in; eleven files, `threshold.py` added by 298c for the descending threshold; `household.py` added by 108c, `cells.py` by 110c; `kernel.py` raised to 660 by 114c; `pack.py` to 360 and its tests to 280 by 115c; `pension_lien.py` added by 132c, its tests raised to 95 by the ledger test of block 2)
- 482c: `core/threshold.py` 250 (was 225) for the calendar under the controlled path; `test_threshold_calendar.py` is outside the budget.
- Runner (399c: `runner.py` 530 for the joint fixed point, `core/revenue.py` unchanged in budget (the rate multiplier is `_scaled`), `core/threshold.py` 210 and `core/council.py` 125; 401c: `waterfall.py` +20 and `test_return_size.py` 70 for the return size effect; 396c: `flow_rule.py` 45 and its tests 110, `waterfall.py` +15 and `runner.py` +4 for the flow ceiling; 391c: `waterfall.py` +20 and its tests +60 for the GDP-form fund cap under the council, counted with 386c's rows; 386c: `runner.py` 511 for the controlled threshold's passes, `fund_switches.py` 96 for the watching control; 362c: `arm.py` 339, +8 for the household hook's rescale counters `rs` (ledger row N12; counted only, no number changes), `test_ledger_meta.py` outside the budget; 354c: `runner.py` +21 for the lever `incidence_scope` (`incidence_scope()`, the context field `scope`, the nine's names and the one rescale factor in `core_run`, `Raw.order` and `Raw.scale`), `test_incidence_nine.py` outside the budget; `fund_switches.py` 90 and its tests 78 by 304c for `fund_cost`; `runner.py` raised to 420 by 311c for `effects.apply` in `core_run`, to 410 by 295c for `horizon`, `test_horizon.py` 60 added; `runner.py`, `sweeps.py`, `groups.py`, four `out_*.py` groups; 084c; `arm.py` by 114c, its tests raised to 330 by 118c, itself to 160 by 119c, 180 by 120c, 215 by 121c, 245 by 126c, 310 by 128c and 255 by 127c and 280 by 132c and 330 by 133c)
- Output layer (`out/`; `final_run.py` 260 and its tests 160 by 334c: the writer of the final run's files, arrays in and files out; `split.py` by 183c: the partial files of a split run and the checks before a merge)
- `interface.py`, `run.py` and `overrides.py` (`run.py` by 183c: the unsplit run is plan, units and merge, one code path with the split run; `overrides.py` 25 and `test_overrides.py` 45 added by 302c for `--lever`)

563c (the `peak` value of `assessment_rule`): `core/kernel.py` 1118 and `core/revenue.py` 705; raised by the agent, the guru confirms.
563c (lien interest is no fall, the pension lien too): `core/kernel.py` 1112 and `runner/arm.py` 423; raised by the agent, the guru confirms.
561c (the lever `death_gift_share`): `core/kernel.py` 1108 and `runner/switches.py` 285; raised by the agent, the guru confirms.

557c (a B to D move starts the grace period): `core/kernel.py` 1074; confirmed by the guru, and 1077 so that 554c fits beside it.

549c (the lever `inflation_tax`): `core/kernel.py` 1045 (`deflate`) and `runner/switches.py` 280 (the reader); raised by the agent, the guru confirms.

496c and 497c merged (guru, 2026-12-24): `core/revenue.py` 640; each change fitted 625 alone, together they are 627.
505c (the lever `assessment_rule`): `core/revenue.py` 660 and `runner/runner.py` 660; `core/schedule.py` stays within 170 with the area functions.

499c (the lever `refund_form`): `core/kernel.py` 840.

510c (end-point floor, the lever `refund_cap_shares` and its share tranches): `core/kernel.py` 880.

507c (fund units' price, lien, redemption and a share's own asset price), merged with 510c: `core/kernel.py` 900.

536c merged with main (508c): `core/kernel.py` 1006, the two changes together. 514c merged with them: `core/kernel.py` 1026, `core/units.py` 149.

480c: `core/scenarios.py` 180 and its tests 130 and `core/record.py` 120 and its tests 70, two new modules; `waterfall.py` 360 (the return shift), `runner.py` 625 (the two context fields, the history reader and the two calls), `fund_switches.py` 115 (the shift handed to the waterfall). Core plus runner 5,648 (341c: `line_anchor.py` 95 and its tests 135, and one line in `arm.py` for the factors' place inside the year, a new module for the `external` anchor of the `line_anchor` lever, layer 3.55, because `arm.py` and `flow_switches.py` are full, and one line in `runner.py` for the context field; 338c: `line_growth.py` 70 and its tests 80, a new module for the `cohort` cap of the `line_growth` lever, layer 3.55, because `arm.py` and `flow_switches.py` are full, and one line in `runner.py` for the context field; 317c: `threshold.py` 95 and `runner.py` 440 for the triggered threshold's ladder, levels and fixed-point passes; 195c: `runner.py` 396 for `short_m1`, the O1e roots' walk cut to the short window, `test_short_m1.py` outside the budget; 193c: `runner.py` 382 for the one-path split of level 1 and its two helpers, `test_support_paths.py` outside the budget; 154c: `runner.py` 368 for level 1 through `pmap`, the cap records of a unit carried back to the caller, and `test_pool.py` 103 for its two tests, raised to 135 by 191c for the test of the spec computed once; 148c: `flow_switches.py` 200 and its tests 150, a new file for the withdrawal, heir-floor and GDP-path switches because `switches.py` is full; 150c: `pool.py` 50 and its tests 75, the ordered process map the sweeps call, layer 3.8; and the totals now include the `switches.py` 200 row the housekeeping commit 472e88e added to the block without the totals, which had left `test_budget` failing on main; 133c: `arm.py` 330 for the cap callback `carry` and the kernel-pension netting; 128c: `arm.py` 310 for per-path market returns; 132c: `pension_lien.py` 80 and `arm.py` 280 for the lien calls and `settle`; 127c: `arm.py` 255 for the class floor; earlier raise: 5,025, raised from 4,995 by 121c: `arm.py` 225 for the withheld table; 126c: `arm.py` 245 for the household untaxed path `free` and the comparators' account `system`) is a ceiling, not a target; `runner/pool.py` was counted only if triggered; 150c triggered it (section 6.5: a full run is days serial). The data tooling `pack/build_gbr.py` has its own budget of 200 lines (067c) and no test beyond a hash check of its output. Output layer 860 (183c: `split.py` 160, tests 170; the split-equals-unsplit proof is `test_split_proof.py`, marker `split`, outside the budget like the smoke test) is 15% of core plus runner; R9 asks for smaller. 183c raised `run.py` from 120 to 215 for `setup`, the four units and `merge`, which replace the body of the former `main` and `run_point`.

**The household hook (114c, kernel-wiring-design 3.2).** `kernel.step_year(hook=None)` is the legacy kernel; a hook object (`pre(book, t, g) -> (g_N, x)`, `post(book, fl)`, plus `grown`, `gain`, `free` for the sites that read `c`) is built by the runner and passed through `revenue.run_lines`, `burden.line_flows` and `support.wdt_run`; `runner/arm.py` holds `LegacyHook(c)`, which equals the `c` rule bit for bit. Brief 117c (W5a) adds `line_state`, `returns` and `HouseholdHook` (the untaxed household year, convention A, on class balances per line; imports `core/household.py`, so L3.6 is numpy and `household`): `arm.py` is 112 of 140 lines and its tests (`test_arm.py` 60, `test_household_hook.py` 125) within 210; brief 118c (W5b) lets `post` pay the value the kernel moves to the state from the non-pension classes (pro rata to the positive balances, pension never sold) and adds `reconcile` for value moved outside `post` (deaths, heir tax, horizon): `arm.py` is 139 of 140 (brief 119c raises it to 160: the tail pension cap, 158) and the taxed tests (`test_household_tax.py` 80) take the arm's test budget to 330; `revenue.run_lines` reads the assessed base as units plus `book.pen` and records `wgain` under a hook (sites 2 and 3). `kernel.py` goes from 620 to 660 lines for the signed flow share and the hook calls (the kernel stays at L1 and imports no hook). **One walk (152c).** Under the household arm `core_run` walks the years once: `revenue.run_lines` takes a `burden.Tap` and feeds it each flow and each year, and `tap.flows()` is the dict `burden.line_flows` would have returned (byte-equal, `tests/model/model_v3/test_shared_walk.py`); the legacy arm still calls `line_flows`.

**Refund routing, a settlement rule (128c, accepted 135c).** `HouseholdHook._pay` takes a payment T on a line from its positive non-pension classes pro rata, and never sells the pension. A refund (T < 0) on a line with no positive non-pension balance (a fall in the pension's value can refund a line the class floor holds at 0) goes to net financial; every other payment and refund keeps the pro rata rule. It is a bookkeeping rule: no register input, no kernel change, byte-equal where it does not fire.

### 6.2 Tests each module needs before the next is built (R7)
Names are the test ids a build brief and `acceptance.md` cite.

| Module | Tests (all must pass before the next module is built) |
|---|---|
| `pack` | P1 loads the ZZZ fixture pack; P2 a changed byte fails on the sha256 and names the file, and the row and column too when the file also breaks its schema (author, 2026-11-18: a per-file hash cannot give more); P3 header order wrong fails; P4 an empty cell where not allowed fails; P5 a percent outside [0, 100] fails; P6 partition sums to 100 within 0.5; P7 the pack hash of the fixture is pinned; P8 X1 (register equals pack) and X2 (8.11 within 0.01) on the UK pack, P9 the register row count equals the count read from `inputs.md` at test time (no pinned number), low <= central <= high, `(J)` flags match `inputs.md`; P10 stamp-duty sub-rows are never summed with their parent |
| `returns` | R1 the sample statistics pin: n = 117, arithmetic 4.742, geometric 4.420, SD 8.219, lag-1 0.303 (to 0.001); R2 the generator's mean, SD and lag-1 at 100,000 paths are within 0.05, 0.05 and 0.02 of the inputs; R3 the same seed gives the same array, a different seed a different one; R4 the bootstrap (mean block 3) mean and SD within 0.1 of the sample; R5 the level 2 80% band reproduces 3.41 and 6.07 within 0.02; R6 `loop_windows` self-test (10 windows, 7 contiguous, 3 wrapping) ported; R7 no draw is clipped (a generated return below -100% is an error, not a clip) |
| `base` | B1 band shares partition and sum to the pack totals; B2 W_min equals the lever ratio times the pack's median house price per adult; B3 `V0` by route sums to line value; B4 income deciles and liquid assets are non-negative and ordered; B5 the base is the same under two runs |
| `schedule` | S1 tau at W_min equals tau_0 and rises to tau_m; S2 marginal rate is monotone on a grid; S3 a non-progressive draw raises (R10); S4 the logistic-in-ln-W formula equals VAL section 5 at five points; S5 no ladder branch exists |
| `kernel` | K1 a hand-computed one-line case for each route A, B, C, D; K2 a loss is refunded at tau x loss (hand case); K3 the cap: refund equals cumulative tax paid exactly, and one pound over is held back; K4 the envelope resets at death; K5 lien recursion; K6 a line gives the same result alone and in a batch of 1,000 (1e-12); K7 cumulative paid and refunded per line equal the sum of the flows; K8 the decomposition identity tw_adv = W_sell_delta - refund_delta - settle_delta on the 70-point grid of `port-inventory.md` section 3.4 to 1e-12, **and** one case with settle_delta not zero; K9 the `(T, n)` growth matrix equals n separate runs; K10 tax and refund on hand cases written in this stage from the kernel docstring (v2 has no kernel test) |
| `revenue` | M1 sign convention: every line positive is a receipt; M1 equals M1a + M1b + M1c - M1d to 1e-12 on random paths; M2 M1 is never clipped: a path with negative M1 passes through unchanged; M3 the share of paths with negative M1 is counted; M4 fund fill and retention on a hand case against `run_fund`'s rule; M5 retirement order ascending by receipts; M6 P3 is zero under staged retirement on 1,000 paths; M7 B1d is a split of M1a and never exceeds it; **I1 and I2, section 6.3** |
| `burden` | D1 M2 revenue-weighted hand case; D2 M3 gain-weighted hand case; D3 M4a by income decile hand case; D4 DH1c equals the pack decile table; D5 M8 equals O1's revenue at the same people; D6 the comparators read only pack and register values |
| `support` | U1 C.1 uses TW(1) as denominator; U2 M13 CRRA certainty equivalent on a hand case; U3 M15a envelope binding agrees with the kernel's `lost_refund`; U4 M9 equals M1 minus X; U5 S1 off equals S1 absent; U6 M14 reduces to zero when CGT is neutral |
| `runner` | N1 the same seed gives byte-identical `Samples`; N2 level 1 and level 2 are separate objects; N3 tornado rows are in descending absolute effect; N4 the break-even root on a toy case; N5 the named schedules follow the choice rule on a toy feasibility map; N6 CK1 sinusoid gives P3 zero up to a stated amplitude; N7 the run time of one 10,000-path schedule is measured and written to `run` |
| `out` | W1 the fixture of 030c round-trips; W2 each of V1 to V12 has a failing input; W3 P10, mean and P90 equal `numpy.percentile` on a known array; W4 non-finite values are errors in `final` and `null` in `provisional`; W5 bytes are identical for the same input; W6 an id not in the manifest raises; W7 module-to-id table of section 2.10 covers `outputs.yml` exactly |

### 6.3 The identity check against v2 (C1 item 3)
The check is two tests in stage V3-7, run at v2-like inputs: the `logistic_ln_ref` scenario (`tau_0` 0.04, `logistic_ln`, `tau_m` 0.90, `k_ln` 1, threshold ratio 0.5, `body_split` 5), UK windows with T = 100 and stride 1 over the 117 usable windows (`loop_windows`), post-fill 10-year mean WDT take as a share of GDP. The reference number is the recorded **7.34**; v2 is not run and not imported.
- **Statistic (guru correction, 2026-11-19, from the 078c recording).** v2's 7.34 is the **mean over the 117 windows** of the per-window post-fill take (net individual WDT: tax + death tax + heirs - refunds, no levy; years fill to fill+9; ratio of sums over GDP). The median over windows is 6.59. Wherever this section or `acceptance.md` says "post-fill 10-year WDT take" it means that mean. The I1 and I2 tests compare the v3 mean, and may also compare window by window against `tests/model/model_v3/fixtures/v2_logistic_ln_ref.json`. Earlier v3 numbers (3.5, 5.02, 6.66) were medians and are not comparable with 7.34.
- **Restatement (author, 2026-11-19, after 052c).** v3 learns from v2 and does not replicate it. With v2's inputs and v2's fill year, v3's per-window take equals v2's to 1e-5 points in all 117 windows (mean 7.3416): that is the port check. The full chain with v3's own fund differs (mean 7.51 against 7.34), only through the fund's fill year in 39 windows, because v3 charges the register's constant levy (I-D7a) and v2 charges a per-year path; that difference is **reported, not a failure**. I1 and I2 below are read as follows: **I1** = the take matches v2's in every window at v2's fill year (1e-5); **I2** = at v2's fill year, the mean with the model's refund lies in 6.34 to 7.36 (not above 7.36), the difference from I1 written into the change report; the fill-year difference is recorded as a finding for the papers. The wording below is superseded where it says "7.34 within 0.02".
- **I1, the port.** With the ratio-mirror refund written into the test as a patch on the ported `assess` (the test owns that patch; it is not in the model), v3 gives **7.34 within 0.02 points of GDP** (7.34 is rounded to two places, and v2's exact value is not recorded). This shows the kernel, schedule, base and fund agree with v2 on everything except the refund rule.
- **I2, the rule change.** With the model's own refund (tau x loss), v3 gives a post-fill WDT take **not above 7.34 + 0.02 and not below 6.34**. The measured difference is written into the change report. The 1.0 point lower bound is my judgement of how large the refund rule can matter; the author may set another (section 9 item 6). A result outside the bound is not tuned away: it stops the build and goes to the author.
- **I3, the epsilon check.** The computed M1a, the computed epsilon and omega satisfy M1a ~ epsilon x g x omega - refunds within 5% of M1a on the same windows (a check of accounting, not of the policy; the tolerance is 5% because the refund term is not closed-form).

### 6.4 Smoke and acceptance
- **Smoke test** (`tests/model/model_v3/test_smoke.py`, R5): `python -I -c "import sys; sys.path.insert(0, 'model'); from model_v3 import run; run.main(['--smoke', '--out', DIR])"` (`-I` ignores the current directory, so the command puts it on the path) with `N1 = 50`, `N2 = 3`, `N2P = 20`; it exits 0, writes `outputs.json` with `run.status` `provisional` and `run.paths` 50, and `model/tools/validate_outputs.py` passes it in provisional mode. Renaming any module file or breaking one import makes it fail.
- **Acceptance run** (named in `acceptance.md`, 040g): one command that runs every test, the smoke test, the convergence test and the full run, and exits 0 only if all pass. The architecture fixes only that it is one command.

### 6.5 Run script and run time
`python -m model_v3.run [--paths N] [--seed S] [--out DIR] [--smoke] [--final]`. It reads the manifest, the register, `levers.json` and the pack; runs the sweep, then every named schedule, level 2 and the tornado; writes the file; validates it; prints the run record. `--final` is passed only on the author's word and is refused unless `N1`, `N2` and `N2P` are at least their starting values and every test has passed. It sets no environment variable and spawns no process unless `pool.py` exists.

Run time is not measured yet. An estimate for the folded kernel: one numpy call over `1,000 x lines` elements per operation, about 100 operations per year, 100 years, 200 draws and three schedules is of the order of minutes (unmeasured). Stage V3-10 measures it (test N7). **If the full run exceeds 60 minutes on the reference machine, or test K6 fails, `WorkerPool` is ported into `runner/pool.py` (64 lines of v2 plus its self-test), with the BLAS thread variables passed as an argument to `open()` and not set in `os.environ` (R8).** Otherwise it stays dropped.

## 7. Build stages (input to 040g D2)

Thirteen stages. "Files" are the only files a stage may change; no file appears in two stages. Stage names are `V3-n`; they are not the site build items B1 to B18 of `order.md`.

| Stage | Task | Lane | Files (only these) | Needs | May run with |
|---|---|---|---|---|---|
| V3-0 | Manifest and levers amendments A1 to A7 (section 8) and `levers.json` | guru | `model-specs/outputs.yml`, `model-specs/metrics.md`, `model/model_v3/levers.json`, regenerated `data/input-register/metrics.json`, the fixture | author approval of section 8 | V3-1, V3-4 |
| V3-1 | Scaffold, `interface.py`, rules, budget and import tests | c | `model/model_v3/__init__.py`, `model/model_v3/interface.py`, `tests/model/model_v3/conftest.py`, `test_rules.py`, `test_budget.py` | this document approved | V3-0, V3-4 |
| V3-2 | Pack and register loader | c | `core/pack.py`, `tests/model/model_v3/test_pack.py`, `tests/model/model_v3/fixtures/pack_ZZZ/` | V3-1 | V3-4 |
| V3-3 | UK pack from the held files | c | `data/country-packs/GBR/` (all), `model/model_v3/pack/build_gbr.py` | V3-2 | V3-4, V3-11 |
| V3-4 | Schedule and kernel (port) | c | `core/schedule.py`, `core/kernel.py`, `tests/model/model_v3/test_schedule.py`, `test_kernel.py` | none | V3-1 to V3-3, V3-11 |
| V3-5 | Return generator | c | `core/returns.py`, `tests/model/model_v3/test_returns.py` | V3-3 | V3-6 once V3-4 is done |
| V3-6 | Wealth and payer base | c | `core/base.py`, `tests/model/model_v3/test_base.py` | V3-3, V3-4 | V3-5 |
| V3-7 | Revenue, fund and the identity check | c | `core/revenue.py`, `tests/model/model_v3/test_revenue.py` | V3-4, V3-5, V3-6 | V3-11 |
| V3-8 | Burden and savings | c | `core/burden.py`, `tests/model/model_v3/test_burden.py` | V3-7 | V3-9, V3-11 |
| V3-9 | Supporting metrics | c | `core/support.py`, `tests/model/model_v3/test_support.py` | V3-7 | V3-8, V3-11 |
| V3-10 | Range runner | c | `runner/runner.py`, `runner/sweeps.py`, `runner/pool.py` (conditional), `tests/model/model_v3/test_runner.py` | V3-8, V3-9 | V3-11 |
| V3-11 | Output layer | c | `out/assemble.py`, `out/writer.py`, `tests/model/model_v3/test_out.py` | V3-0, V3-1 | V3-2 to V3-10 |
| V3-12 | Run script, smoke test, acceptance wiring | c | `model_v3/run.py`, `tests/model/model_v3/test_smoke.py`, `tests/model/model_v3/accept.sh`, `tests/model/model_v3/test_converge.py` | V3-10, V3-11 | none |

**Sequential chain:** V3-1, V3-2, V3-3, V3-5 and V3-6, V3-7, then V3-8 with V3-9, then V3-10, then V3-12. V3-4 and V3-11 sit outside the chain and meet it at V3-5 and V3-12. First wave: V3-0, V3-1, V3-4. A stage that needs another does not start until the earlier stage's tests pass and its branch is merged (R7).

**After V3-12.** The first provisional run, then the author's decision on the final run (G2), then the retirement of the old models (section 8). These are not build stages.

## 8. Manifest amendments, `model_v1/` and `model_v2/`

### 8.1 Amendments to the manifest for the author (stage V3-0)
The manifest is out of scope here. These are what stage V3-0 edits once approved; the vocabularies are proposals.

| # | Amendment | Why |
|---|---|---|
| A1 | Vocabularies for the six `by` lists: `embedded_gain_band` {25pct, 50pct, 75pct of asset value}; `holding_period` {5, 10, 20} years; `w_min` {0.25, 0.5, 1.0} of median house price per adult; `alpha_grid` {0.5, 0.75, 1.0, 1.25, 1.5, 2.0, 3.0, 5.0}; `reference_worker` {p25, p50, p75, p90} of the income distribution; `schedule_grid` the nine cells `tm{50,70,90}_k{05,1,2}` | `hooks.md` rulings, 2026-11-18, item 4: `by` is a bare list in OW2, OB1, OD1, OL1, OF1, OT1 and CK1 |
| A2 | `input` vocabulary of OT1 and CK1's `amplitude` {1, 3, 5, 8, 12}: `input` is the ids of the tier 1 register families D1, D4, D5, D6, D9, D10 and I-D1b/b2, resolved from `data/input-register/inputs.json` by family prefix; `headline` {M1, M2, M4a, M3}; `schedule` as the manifest's | same; amplitude grid runs to about 12 (`metrics.md` CK1) |
| A3 | Line-level horizons: M15a all three, M15b transition only | ruling 4, second point |
| A4 | Cells for O1's own net (line M1) and OM1's own net (line M9) | ruling 4, third point |
| A5 | Feasibility rule constants (cap on M2, floor on M4a, closure share) as manifest fields | choice rule of the named schedules needs them |
| A6 | G2 reads `run.pack_sha256` and `run.levers_sha256` as well as `inputs_sha256` | `country-pack.md` section 5 |
| A7 | The hooks.md id regex matches DH1a to c, OH1b2 and CK1 | ruling 3 (next resolver brief) |
| A9 | CK1 declares lines P1, P3, P7b | 065g |
| A10 | O2d with-death burden (M2d) | 079g |
| A11 | M7e dropped | 081g |
| A12 | Output groups (2026-11-20, `stage-A12-group-outputs-2026-11-20`): O1d and OP5 carry six taxes named as the core (`cgt`, `iht`, `stamp_duties`); OP4 is the ratio only; OR1 and its lines are single-horizon; DH1a (`series`) and DH1b (`line`) are once-not-per-schedule single cells, DH1a without wealth to GDP and DH1b without groups; OT1 is cells by input and headline per named schedule, point 0 with the low and high swings, single horizon | the four stopped group briefs 085c to 088c (091g) |

### 8.2 `model_v1/` and `model_v2/` (brief 009c stays parked)
v3 never imports, runs or reads either folder, and no v3 test does. They are not touched by any build stage.
- **`model_v2/`** can leave the tree when all of these hold: V3-3 has copied `jst_r6.json` and the WID rows `wealth_tail.csv` needs into the pack (the 52.9 MB `wid_out/wid_long.csv` is not copied; only its six rows); V3-7's tests I1 and I2 have passed (they carry v2's number as a constant, so v2 is not needed to rerun them); the first run has been accepted final (G2); and no `source/`, `pipeline/` or `registry/` file reads `model_v2/`. Then brief 009c is unparked and its own check decides the move.
- **`model_v1/`** can go when no `source/`, `pipeline/` or `site/` file reads `model_v1/OUTPUTS/` (009c's grep), which I have not run. Until then it stays; its `OUTPUTS/` is generated and not edited.
- Neither folder is deleted by a build brief.

## 9. Where I chose, for the author to confirm
1. **Routes.** The kernel is ported whole: routes A, B, C, D and Cv, and the three Route B modes. `port-inventory.md` found no kernel line to drop and left the route set to this document; trimming a route is a later brief with its own tests. The route mix and modes are register values.
2. **Seed and sample size.** 20261118; `N1` 10,000; `N2` 200 draws of 1,000 paths. Starting values; 040g's convergence test can raise them. (193c: the one-path rule of section 3 for the groups that do not read the return paths.)
3. **Horizons.** T = 100; the windows of 3.4; the unfilled-path rule (P1 = 100, left out of short-window statistics, count shown). The alternative is to report short-window values for unfilled paths over years 91 to 100, which overlaps the long window.
4. **Level 2 draws.** Independent draws, Latin hypercube, a normal matched to each input's 10th and 90th percentiles, truncated at any bound the register states; the three return parameters are drawn independently, not jointly. Correlation between inputs is not modelled, a limit stated in UNCER.
5. **Levers.** The grid values in 3.3 and the new file `levers.json`.
6. **Identity bounds.** I1 within 0.02; I2 not below 6.34 (a 1.0 point allowance for the refund rule). The architecture could not measure either.
7. **Run time rule.** `WorkerPool` is ported only if the full run exceeds 60 minutes or K6 fails.
8. **The budgets** of 6.1. The kernel figure comes from the port inventory (564 lines ported, 620 budgeted); the others are my estimates from the metric definitions, not measurements. The first build brief that lands more than 15% over its budget reports it before the next stage starts.
9. **`outputs.json` tracked.** Scratch runs never write to it.

## Checks run
See the change report in `project/briefs/done/039g-model-v3-architecture.md`.
