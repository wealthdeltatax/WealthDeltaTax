# 491c S1: stepping the council's levels year by year (design and measurement)

No model change. Code read at main `6981f94`; cells from 484c's engine on `code/484-council-runs`. Measured on a 2-core, 7 GB session machine with `NPY_DISABLE_CPU_FEATURES=X86_V4`, 300 years, 30 death phases, one seed, at 200 and 500 paths. **Nothing here was timed at 1,000 paths or on a runner**; figures marked *est.* are extrapolations.

## Answer

Build (a), year stepping, in the form "death phases in lockstep". *Est.* a combined cell then costs about 1.2 times a pace-only cell (today 466 to 831 s against 110 to 185 s). (b), cheaper passes, leaves a walk-side cell at about 2.5 to 6 times a pace-only one (*est.*) and misses the 1.5 criterion.

## 1. Profile of one walk-side cell (200 paths)

| part | pace only (1 pass) | 481-priority (5 passes) |
|---|---|---|
| cell wall | 35.1 s | 148.7 s |
| the walk (`revenue.run_lines`) | 29.6 s | 140.5 s |
| the fund loop (`waterfall_fund`) | 0.4 s | 2.7 s |
| rest of `revenue.revenue` | 0.03 s | 0.2 s |
| block-share extraction (the driver's, not the model's) | 4.7 s | 5.0 s |

The walk is 94% of a combined cell and the fund loop under 2%. Inside the walk the time is spread over `household_step`, `apply_payment`, `assess`, `_route_tax` and `builtins.sum`.

## 2. Where the two loops must meet

`runner.py:337` `_controlled` loops passes (`:346`); each calls `_core_pass` (`:348`, `:379`), which runs the whole walk (`:400`) and then the whole fund (`:423`, `revenue.py:540`). The next levels come from the finished fund (`runner.py:354`, `:360`).

One year t of a stepped run:
1. levels of year t (threshold factor and rate multiplier), from the fund's state through t-1;
2. the walk, year t, every death phase;
3. `rec[t]`, `ref[t]` (`revenue.py:510` sums the walk's columns; the levy and `gdp` are known ahead);
4. the fund, year t (`waterfall.py:209` loop: `look`/`observe` `:250`, `demand` `:257`, `after` `:291`).

**The obstacle the brief does not name.** At more than 150 paths the walk loops phases outside and years inside (`revenue.py:303`, `:313`), so a year never exists for all phases until the end. Only the batched walk (`revenue.py:144`, `:166`) has years outside.

**Computed from whole arrays before the fund loop** (`waterfall.py:163` to `:206`): `ref` clipped, `A`, `S*`, `l A`, the hooks. `A`, `S*` and `l A` are trailing windows, so recomputing them each year gives the same row.

**Foresight on walk outputs cannot be stepped:** `promise_k` above 1 (`revenue.py:527`, `replacement.ahead`), `fund_size_rule` (`fund_size.stress` reads future refunds) and `ringfence` (same function). Foresight on returns or GDP alone (the gate's whole-run growth) is fine, because those paths exist before the walk. The first three stay on passes.

**State carried from year to year**

| side | state | where |
|---|---|---|
| walk, per phase | the kernel `Book` (units, deferred balances, ledger, pension), `prev` payer flags, `paid`, `al`, the window, the asset index's `a1` | `revenue.py:303` to `:392` |
| walk, hook | balances `q`, lien `PL`/`PK`/`PG`, `gh`, counters `rs` | `arm.py` `HouseholdHook`; **one instance is shared by all phases today** |
| walk, shared | `burden.Tap` (accumulators reset at each phase-year, so phase-years may interleave) | `burden.py:135` |
| fund | `S`, `L`, `U`, `Uo`, `Dq`, `GD`, `Uc`, event counters, fill years | `waterfall.py:182` to `:206` |
| council | `phi`, `started`, `Control` (level, smoothed runway), `Policy` (`rate_k`, `thr_k`, `levy_k`, direction, turn and failure years) | `replacement.py`, `council.py`, `council_policy.py` |
| levels without the priority rule | recomputed from `runway[:t]` | `threshold.py` `control_levels` |

## 3. Options

### (a) Interleaved year stepping

| variant | walk at 500 paths, pace cell | peak memory | verdict |
|---|---|---|---|
| today's phase loop | 49.9 s | 3.08 GB | baseline |
| a1: the batched walk (`WDT_PHASE_BATCH=1`) | 95.4 s | 5.18 against 4.02 GB (other harness) | 1.9 times slower: fails time |
| **a2: the phase loop as 30 generators, one year each in turn** | **58.1 s (+16%)** | **3.75 GB (+0.67)** | recommend |

a2 was prototyped in a scratch copy (`measure/patch.py`, one hook per phase). At 200 and 500 paths every array `run_lines` returns, and the cell's rows and series, hash the same as today's (`measure/cmp.py`). This covers the pace cell only: levels were not stepped.

Design:
- `run_lines` takes an optional `drive` callable. It builds the phase generators and calls `drive(out, advance)`, which runs `revenue.revenue`; the fund loop calls `advance(t)` at the top of year t through a key in its settings. So the fund pulls the walk, both functions stay plain functions, and the study drivers that wrap `waterfall_fund` (run 10's return shift) still apply.
- One hook instance per phase (`make()` 30 times); the last one gives `class_paths`, as `_walk_batched` does.
- A new `core/stepping.py` holds the levels: with the priority rule, `Policy.rate_k` and `thr_k` after year t-1; without it, `control_levels` on the runway so far.
- A setting outside an allow-list (the three foresight levers, `triggered`, the legacy arm, declaration types, the asset index, path counts that take the batched walk unless tested) runs on passes and the record says so.

Expected speed-up (*est.*): the walk runs once instead of N times, plus the lockstep cost measured above (8% at 200 paths, 16% at 500; 1,000 unmeasured) and a few seconds of per-year recomputation (not measured). Combined cells (5 to 9 passes): about 4 to 7 times faster. Calendar `agent` (17 passes): about 13 times. Walk-side over pace-only: about 1.2.

Memory (*est.*): +1.3 GB over a pace cell at 1,000 paths for 30 live books. Today's passes hold the previous pass while the next runs (2.51 against 1.66 GB at 200 paths; 12 against 8 GB in 484c), and stepping does not, so walk-side peak should fall. To be measured in S3.

Files and budgets (lines today / budget): `core/revenue.py` 590/600, needs about +20; `core/waterfall.py` 355/360, about +10; `runner/runner.py` 619/625, at most +6; new `core/stepping.py` about 90; `levers.json`, `architecture.md`, `lever-register.md`, tests, smoke file. **`revenue.py` and `waterfall.py` need budget raises**, and the core-plus-runner total may too.

Risks to equality:
- Order of floating additions: kept (phase order inside each year); shown for the walk above.
- A hook wrapper with state shared across phases. `scenarios.hook` (X3) keeps its year per hook, so it is safe. Each study wrapper needs the equality test.
- Levels set one year early or late: the equality tests on `raw.thr` catch it.
- **One difference is certain:** `passes` is 1 instead of N (`raw.thr['passes']`, the engine's `passes` column). It describes the method, not the result.
- Paths that do not settle within `max_passes` differ by design; stepping gives the true fixed point.

### (b) Cheaper passes

Moved paths and first changed year between passes, 200 paths:

| cell | passes | moved paths, pass 2 onward | earliest changed year |
|---|---|---|---|
| 481-priority | 5 | 192, 81, 11, 1 | 21, 44, 104, 224 |
| rate | 6 | 155, 135, 75, 28, 4 | 41, 44, 102, 113, 223 |
| cal-agent | 12 | 200, 200, 192, 135, 65, 25, 15, 7, 3, 3, 1 | 7, 16, 23, 32, 42, 50, 59, 64, 79, 93, 106 |

*Est.* at 1,000 paths, with a walk of about 13 s fixed plus 0.072 s a path (fitted on the 200 and 500 path pace cells):

| variant | 481-priority | rate | cal-agent |
|---|---|---|---|
| today | 5.0 | 6.0 | 12.0 |
| walk only moved paths | 2.8 | 3.4 | 6.3 |
| and restart at the earliest changed year (needs book checkpoints) | about 2.5 | not computed | not computed |

(in pace-only walks). Walking only moved paths is safe for equality (a path alone equals the same path in a batch) and leaves the walk loops alone, but pass 2 moves almost every path from the early decades, so it cannot reach 1.5.

## 4. Questions for the guru

1. Is a2 approved for S2, with the budget raises above?
2. May the equality criterion leave out `passes` (and time and memory columns)?
3. Unsupported settings: fall back to passes and label it (proposed), or refuse?

## 5. First thing S2 should measure

a2 at 1,000 paths on a runner, pace cell, time and peak. If lockstep costs more than about 40%, stop before wiring the levels.

## Reproducing

The `measure/` scripts are session tools: they expect a worktree of `code/484-council-runs` at `/tmp/w484` and, for `cmp.py`, a copy of the repo at `/tmp/proto` patched by `patch.py`. `prof.py <cell> <paths> <out>`; `moved.py <cell> <paths>`; `cmp.py <root> <cell> <paths>`.
