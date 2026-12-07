# 308: The current tax system under the same shocks: a comparator for the WDT's failure marks

- **Status:** ready
- **Agent:** 6
- **Needs:** none
- **Length:** 3
- **Asks:** none; the author reads the comparison
- **Author/date:** K. Ogata with the guru, 2026-12-07
- **Depends on:** 268c, 295c, 299c (done)
- **Read:** `results/council-scenario/report.md` and `run.py` (the draws and the A1 to A4 scenarios); `core/revenue.py` (the retired taxes' receipts, `taxes()`); `model-specs/inputs.md` (tax shares of GDP, I-M rows; the ageing and automation drift would be new rows, judgement); `project/decisions.md` (success is a map; failures are tiers, 2026-12-07)

## Goal
The author's point: a failure mark means little unless the system it replaces is held to the same test. Run the current tax system through the same return, GDP and shock draws, and report what it does, so each WDT mark can be read against it. This is a comparator, not a verdict.

## Design
1. **The comparison unit.** The revenue of the six (phase 1) and nine taxes that the WDT would replace, as a share of GDP, against the same revenue paid by the WDT path (the replaced share of each tax, the WDT take, the levy), on the same paths. Public spending is held at today's share of GDP plus a drift parameter (below); the quantity compared is the funding gap each year (spending less revenue), its size, its length and the share of paths with a gap.
2. **Revenue of the current system.** Each tax follows GDP with an elasticity `eps_k` (income tax above 1, VAT near 1, council tax below 1; judgement rows, named, with the evidence used or marked unsourced). Asset-price and wage shocks enter through the draws the council already has.
3. **Drift parameters (swept, never presented as forecasts, zero case first):** ageing spending drift (percent of GDP per decade, 0 to 3), income-tax erosion by automation (labour share fall, percent per decade, 0 to 5), and NI erosion with it. Zero drift is the stored reference.
4. **Shocks.** The council's A1 to A4, and a ten-year no-growth shock (GDP growth 0 for 10 years from year 5, 10 and 20), applied to both systems.
5. **Output.** By system and situation, 200 paths by three seeds at the 299c base cell and the fixed and £10m descending paths: the funding gap's size (P10, median, P90, % of GDP), its duration, the share of paths with a gap longer than 3 and 10 years, and revenue volatility (standard deviation of the revenue share of GDP). A table of the WDT's marks (301c, 299c) beside the current system's equivalents.
6. A statement of what the table does and does not say: the WDT's base is asset values, more volatile than income in a crash; the refund guarantee is the damper. Report where the WDT is worse and where better.

## Touches
`results/current-system-comparator/` (new: `run.py`, `tables.py`, `report.md`, `tables.md`), `model-specs/inputs.md` (the new rows, judgement), `model-specs/comparator.md` (new, written before the driver), its workflow. No model code unless the revenue series needs an accessor; if so, one line in `core/revenue.py` and a test.

## Stages
- S1: the spec note and the register rows; push.
- S2: the driver; dispatch with `[run]`; push.
- S3: read; report with the tables; change report; pull request.

## Acceptance criteria
- The spec states the unit, the elasticities with their source or "unsourced", the drift parameters.
- The zero-drift current system reproduces today's revenue shares exactly (0 differences).
- Both systems under the same draws, with run id, brief and commit; the report names where the WDT is worse.

## Out of scope
Behavioural response, forecasting, any change to the WDT rules, welfare and health spending response (a later effects brief).

## Implementation notes
<!-- progress:start -->
- **Done:** S1: `model-specs/comparator.md` (unit, identity, response cases R0 to R2, shocks, outputs, what the table does not say), nine judgement rows I-C1a to I-C1g and I-C2a, I-C2b (register 339 rows), display entries, `inputs.json` rebuilt, test counts, tripwire pin.
- **Next:** S3: read the run (`gh run view 47820205594 --log > run.log`, `python -I project/tools/decode_read.py run.log outdir`; tables.md, cells.csv, checks.jsonl, marks.jsonl, meta.json are printed), report with the tables (where the WDT is worse and where better), change report, pull request.
- **Decisions:** unit = the nine taxes (six as a sub-unit); WDT arm revenue = `sum (1 - PHI_k) b_k + relief`, checked against `M1` and `M1d` (0 differences in the smoke run); the council's GDP growth has zero variance (verified), so the current system moves only through the asset channel (D15 etas, case R2) and the explicit no-growth shock; A1 to A4 are asset shocks, not GDP shocks; the elasticity acts on GDP growth over a window `L` (row I-C1g, central 5) against the trend's, so zero drift reproduces today's shares exactly and a shock fades `L` years after it ends (the first draft used the level against trend and left a permanent gap; dropped); nine judgement rows I-C1a to I-C1g, I-C2a, I-C2b (register 339).
- **Gotchas:** 296c and 299c cells run with `n_draw = n` contexts (200 paths drawn, not the first 200 of 10,000); the driver keeps that route. The gate test suite is too slow to run in a session; CI runs it.
- **Not run:** the full run is not read yet.
- **State:** S2 pushed. **S2 run:** 47820205594 (current-system comparator study, branch `code/308-current-system-comparator`, commit 35bd050), started, not read.
<!-- progress:end -->
