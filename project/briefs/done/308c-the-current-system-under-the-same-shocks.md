# 308: The current tax system under the same shocks: a comparator for the WDT's failure marks

- **Status:** done (retired, in `done/`); the Status line was left at `ready` and corrected 2026-12-21 by the guru on the audit findings (418c parts A and B)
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
- **Done:** S1 spec and nine register rows; S2 driver, tables, caller; S3 read run 47897900858, `report.md`, `tables.md`, run outputs in `run-47897900858/`, change report below.
- **Next:** pull request merged after standard checks; then the guru retires the brief.
- **Decisions:** unit = the nine taxes (six as a sub-unit, relief at constant shares); WDT arm revenue = `sum (1 - PHI_k) b_k + relief`; the council's GDP growth has zero variance (verified), so the current system moves only through the asset channel (R2) and the explicit no-growth shocks; elasticity and window sweeps run under ng10 because scenario none has no GDP deviation.
- **Gotchas:** 296c and 299c cells run with `n_draw = n` contexts; gate suite too slow to run in a session, CI runs it.
- **Not run:** gate suite locally.
- **State:** S3 done. Study run 47897900858 (commit 731c6704) read.
<!-- progress:end -->

```
Change report
- Task: brief 308c, the current tax system under the same shocks (comparator for the WDT's failure marks)
- Files changed: model-specs/comparator.md (spec); model-specs/inputs.md (rows I-C1a to I-C1g, I-C2a, I-C2b, judgement, unsourced); data/input-register/inputs-display.yml and inputs.json (339 rows); tests/model/data/test_build_inputs.py (count); project/restructure/move-tripwire-baseline.json (inputs.json pin); results/current-system-comparator/ (run.py, tables.py, report.md, tables.md, run-47897900858/); .github/workflows/current-system-comparator.yml (caller); this brief
- What is different now: a comparator exists: the nine taxes' revenue under the same draws and shocks as the WDT council run, with gap size, duration, share of paths with a run over 3 and 10 years, and volatility, for both systems; the report names where the WDT is worse (situation b fixed under every asset shock: any gap 59 to 88% against 16 to 27%, run over 10 years 20 to 47% against 0 to 4%; situation a 10m start under every shock; tails; the transition gap) and where not (situation a fixed about equal, better under A3; erosion; ageing dominates both)
- New or changed interfaces: new study workflow current-system-comparator.yml (push to code/308-* with [run], or dispatch); no model code, no settings
- Acceptance criteria: spec states unit, elasticities (source or "unsourced"), drift parameters: met; zero-drift current system reproduces today's shares exactly: met (0 differences over 12 runs; also M1 identity 1.1e-14, M1d 0); both systems under the same draws with run id, brief and commit: met (47897900858, 308c, 731c6704); report names where the WDT is worse: met
- Deviations from the brief: response to GDP is the growth deviation over a window (row I-C1g), not the level against trend (level left a permanent gap after a stall); elasticity sweeps run under ng10, since scenario none has no GDP deviation; six-tax relief at constant shares (first run's version was an artefact)
- Risks / follow-ups: the draws have no GDP or wage shock beyond the explicit stalls, so the current system's risk is understated (stated in the report); all nine rows are judgement; results depend on the D15 asset elasticities and the drift rows, not on the eps rows (sweeps move shares by 0 to 2 points)
- Instruction friction: none
- Verification: run 47897900858 read (artifact sha256:11c9227175d8e8e73dad08ef65c9774daec2fbcca6e890c344bd568def067c8f); first run 47820205594 superseded; tests/model/data run locally; gate suite not run locally (too slow); standard checks dispatched on the branch, result in the PR
- Overview sections likely needing an update: results index; the tier-2 input count (339)
- Commit / branch: code/308-current-system-comparator, PR below
```
