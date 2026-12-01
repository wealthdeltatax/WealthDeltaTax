# Wiring the fund and replacement switches (brief 216c)

## What is wired
- `runner/fund_switches.py` (new, layer 3.55): reads the register rows I-D8d to I-D8t through `ctx.reg` and gives `revenue.revenue` its `design`, `waterfall` and `repl`; `Ctx.fund` is None when everything is off. Capped fund = rows I-D8d to I-D8j; waterfall adds I-D8l, I-D8m (running cost 20 bp, 219c) and I-D8n; replacement adds I-D8o to I-D8t. A row is read at central unless the setting names a point or a number; `s_b` (I-D8g) only when named.
- `run.py`: `--fund off|capped|waterfall`, `--replacement TAX,TAX,..`; `run.switches` and `run.arm.fund` are written only when a switch is on. A fund switch puts `paths: true` on the household arm (without per-path market returns the household run has no refund at any point).
- `revenue.py`: the waterfall call passes `led=None` (214c ruling). `writer.py`: `switches` is an optional run key. `out_revenue.py`: OP8 to OP13 filled. `core_run` cuts `P5` to the retired taxes (the rule also times the phase-two taxes; the incidence is of the six).
- Share lines (`never`, `closed`, `s_empty`, `met`) follow OR1's P7a: point = mean as a percent of paths, lo and hi = P10 and P90 of the 0/1 path values. Other lines: median, P10, P90 over paths. A year no path reaches is the marker `not_reached`. `unpaid` is the sum over years of the year's new unpaid refunds and costs as a percent of that year's GDP (a carried amount is not counted again).

## Measured
- Every switch off: rough run and quick run on this branch are byte for byte the main run's file (`cmp`), `inputs_sha256` included.
- Model suite on the final commit, `-m "not slow and not converge and not split"`: 571 passed in 3:55.
- Switches on, household, rough size (`drive.py`, closure rule relaxed, see below): waterfall 33 s, waterfall + replacement 34 s (an off rough run: about 20 s). `validate_outputs --final` reports only the two rough-run V8 errors, no V7: every id the manifest asks for is present (OP8 198 cells with replacement, OP9 18, OP10 12, OP11 9, OP12 6, OP13 6).
- Sample, `median_mid`, 20 paths, waterfall: S fills at year 3 (P10 3, P90 4), L at 6; every path closed. With replacement: six-tax group reaches q50 at year 7; all nine never (`not_reached`); political failure on every path (shortfall 313 percent of GDP summed, 88 years). These are 20-path smoke figures, not results.

## Blocked: the schedule choice
With the waterfall on, `plan_unit` names no schedule: the manifest's rule needs 75 percent of paths closed (fund filled) within the short window, and the waterfall's both-reserves fill reaches at most 25 percent on the rough grid (0 to 25 percent over the 27 grid points; M2 and M4a are inside their limits). The capped fund on the legacy arm is not testable at smoke size: the legacy plan is infeasible at 20 paths even with every switch off. So the smoke runs above need `results/wiring/drive.py`, which sets the closure share to 0 for the choice; those files are demonstrations, not acceptance runs. The rule is the author's: it needs a ruling for the waterfall (a different closure definition or horizon). I did not change it.

## Deviations
- `run.py` and `model-specs/architecture.md` (budget rows, new row for `fund_switches.py`, Total 7,650 / 5,363) are outside the brief's Touches; the run.py edit was approved by the author in this session. `tests/model/model_v3/conftest.py`: one LAYER entry.
- Phase-two tax names are the `--replacement` argument: the lever file has no key for them, and a tax name is never written in model code (R11). A `phase_two` lever key would move `levers_sha256` and break the switch-off byte comparison, so it needs its own brief.
- The capped fund (207c) on the household arm is still refused (`led` given); it runs on the legacy arm only.
