# Wiring the fund and replacement switches (brief 216c)

## What is wired
- `runner/fund_switches.py` (new, layer 3.55): reads the register rows I-D8d to I-D8t through `ctx.reg` and gives `revenue.revenue` its `design`, `waterfall` and `repl`; `Ctx.fund` is None when everything is off. Capped fund = rows I-D8d to I-D8j; waterfall adds I-D8l, I-D8m (running cost 20 bp, 219c) and I-D8n; replacement adds I-D8o to I-D8t. A row is read at central unless the setting names a point or a number; `s_b` (I-D8g) only when named.
- `run.py`: `--fund off|capped|waterfall`, `--grid-point` (required with the waterfall), `--replacement TAX,TAX,..`; `run.switches` and `run.arm.fund` are written only when a switch is on. A fund switch puts `paths: true` on the household arm (without per-path market returns the household run has no refund at any point).
- `revenue.py`: the waterfall call passes `led=None` (214c ruling). `writer.py`: `switches` is an optional run key. `out_revenue.py`: OP8 to OP13 filled. `core_run` cuts `P5` to the retired taxes (the rule also times the phase-two taxes; the incidence is of the six).
- Share lines (`never`, `closed`, `s_empty`, `met`) follow OR1's P7a: point = mean as a percent of paths, lo and hi = P10 and P90 of the 0/1 path values. Other lines: median, P10, P90 over paths. A year no path reaches is the marker `not_reached`. `unpaid` is the sum over years of the year's new unpaid refunds and costs as a percent of that year's GDP (a carried amount is not counted again).

## Measured
- Every switch off: rough run and quick run on this branch are byte for byte the main run's file (`cmp`), `inputs_sha256` included.
- Every switch off after merging `main` (222c): rough run byte for byte main's (`cmp`); the quick run was identical before the merge and the changes since touch only the switch-on path. CI on the pull request runs the suites once (AGENTS.md Tests).
- Switches on, household, rough size: see the schedule section. No V7 error: every id the manifest asks for is present (OP8 198 cells with replacement, OP9 18, OP10 12, OP11 9, OP12 6, OP13 6).
- Sample, `median_mid`, 20 paths, waterfall: S fills at year 3 (P10 3, P90 4), L at 6; every path closed. With replacement: six-tax group reaches q50 at year 7; all nine never (`not_reached`); political failure on every path (shortfall 313 percent of GDP summed, 88 years). These are 20-path smoke figures, not results.

## Schedule choice under the waterfall (Review 1)
With `--fund waterfall` the 75 percent closure test is no gate (specification section 11), so the run requires `--grid-point TAU_0,TAU_M,K_LN,RATIO` (a point of the lever grid) and `plan_unit` takes the schedule from it with no feasibility test; without it the run refuses and says so. The ruling called the flag `--point`, but `--point` already names the household scenario point (`median_mid` and the others), so the new flag is `--grid-point`. All three named schedules are that point. The capped fund on the legacy arm keeps the old rule. `drive.py` and its closure-0 trick are gone; the demonstration runs below use `--grid-point 0.04,0.7,1,0.5` (20 paths, rough).
- **F1** (a political measure, the share of paths whose both reserves fill within the short window; OF1 is still pending, so this is read from the feasibility map): 5 percent at that point (transition window 100 percent).
- **Fund failure share** (OP10 `closed`: the share of paths with no refund or cost left unpaid): 100 percent closed, 0 percent failed. The two are different things and neither gates the schedule.
- Run times, rough, switches on: waterfall 4 s and waterfall with replacement 4 s after the plan (no feasibility map is run); an off rough run is about 20 s. `validate_outputs --final`: V7 ok (every id present); the only errors are the three rough-run V8 ones and the twelve V10 `OP6` series errors that the main rough run has too.

## Notes for the reader
- `run['tax']` can today include refund-step charges (221c part A, section 5), so what the waterfall reads as gross receipts on the household arm is overstated by them; 223c fixes it. The wiring here is unchanged by it.
- The 209c wealth switch (`wealth_link`) is written in `run.switches`; the replacement rule and it are not run together here.

## Deviations
- `run.py` and `model-specs/architecture.md` (budget rows, new row for `fund_switches.py`, Total 7,650 / 5,363) are outside the brief's Touches; the run.py edit was approved by the author in this session. `tests/model/model_v3/conftest.py`: one LAYER entry.
- Phase-two tax names are the `--replacement` argument: the lever file has no key for them, and a tax name is never written in model code (R11). A `phase_two` lever key would move `levers_sha256` and break the switch-off byte comparison, so it needs its own brief.
- The capped fund (207c) on the household arm is still refused (`led` given); it runs on the legacy arm only.
