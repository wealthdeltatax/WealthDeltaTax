# 315: Decile-specific incidence of income tax, NICs and VAT; and the visible-majority benchmark

- **Status:** ready
- **Agent:** 6
- **Needs:** none
- **Length:** 2
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-07
- **Depends on:** 305c, 296c (done)
- **Read:** `results/stylised-households/report.md` (305c: the nine-tax saving of deciles 1 to 9 exceeds the household's whole ETB bill because the incidence is proportional to gross income); `model-specs/inputs.md` (the I-H1 rows, the ETB decile rows, the gaps note); `core/support.py` and `core/burden.py` (where the saving by decile is built); `model-specs/metrics.md` (M4a, M16)

## Goal
For income tax, employee and employer NICs and VAT the model has no published decile split and falls back to gross income, proportional. Real income tax and NICs are progressive and VAT is regressive in the ONS Effects of Taxes and Benefits, so the model overstates what the low deciles save and understates what the top saves. Replace the fallback with the ETB's decile incidence, and say what moves.

## Design
1. **Source.** ONS ETB, the latest year the pack holds, taxes by income decile: income tax, employee NICs, employer NICs (as a share of gross income and of total tax by decile, with the incidence assumption stated: employer NICs borne by the employee as lower pay), VAT. Rows added to the register (tier 2, sourced, with the ETB table named) and the `inputs.json` rebuilt. If a split is not in the ETB, say so and keep the fallback for that tax only, named.
2. **Where it enters.** The saving by decile (M4a, M16, M17, the household arm). Totals across deciles are unchanged by construction (a test: the sum of decile savings equals the tax's receipts); only the split moves.
3. **A lever** `incidence: proportional|etb` (default `proportional`: today's, byte-equal; `etb` is the new split), so no stored result moves.
4. **Re-run** 305c's five households under `etb` (the same grid, both situations, fixed and the descent) and 296c/300c at the base cell: which households change verdict (305c: the median earner in (b) at end thresholds of £300,000 and £600,000, and the cap), the bloc at years 30 and 100 under `etb` against `proportional`, and the transition burden.
5. **The visible-majority benchmark (author, 2026-12-07; political success).** A new M16 reading, `maj50`: the share of households whose net position (decile saving less WDT paid, net of refunds) is **at least half their old total tax bill**, per path and year, for the six retired and for the nine; the first year the share reaches 50% of households, and whether it holds to the horizon or falls back (as M16 does for the bloc). The author's reasoning: a majority that has visibly benefited (a 50% cut in its taxes after the WDT is counted) is both the majority and motivated. It is stricter than the bloc (net above zero) and than the earlier `half` row (saving, gross of WDT, at least half the bill). Households, as every M16 share; if the pack gives households' adults, add the adult-weighted share and say which. Report it under both incidences (`proportional`, `etb`), for `fixed` and for the 298c/299c descending paths, both situations; and the three readings (bloc, `half`, `maj50`) in one table by decade. Add it to `model-specs/metrics.md` as M16b, with the exact old-bill definition (the decile's old total tax, the I-H1 rows) and a test (position at least half the bill implies the bloc; with no WDT paid it equals the `half` reading).

## Touches
`model-specs/inputs.md`, `data/input-register/`, `inputs.json`, `core/pack.py` or the decile builder, `core/support.py`, `levers.json`, `lever_smoke.json`, `tests/model/`, `results/decile-incidence/` (new), its workflow. Name the layer, budget and tripwire rows (guru checklist).

## Stages
- S1: the register rows and the lever; the sum test; push. S2: the re-runs; dispatch with `[run]`; push. S3: read; report; change report; pull request.

## Acceptance criteria
- `proportional` unchanged (0 differences, tripwire); the sum test passes under `etb`.
- A table of each household's position under both incidences, and the changed verdicts; the bloc and burden under both.
- `maj50` defined in `metrics.md` (M16b) with its tests, and the three readings by decade for `fixed` and the descents, both situations, with run id, brief and commit.

## Out of scope
Behavioural response, the joint income-by-wealth work, rebates for the worse off.

## Implementation notes
<!-- progress:start -->
- **Done:** S1 pack rows, register rows I-H9a to I-H11j (369), lever `incidence`, tests, pins; S2 M16b `maj50`, driver, tables, workflow, smoke run 47998453009; S3 study run 47998589103 (commit a037bd3c) read, `report.md`, `tables.md`, `run-47998589103/meta.json`, change report below, main merged (311c, 314c levers kept).
- **Next:** pull request merged after the standard checks; then the guru retires the brief and rules on the `half` / `maj50` identity (below).
- **Decisions:** all three taxes are in the ETB (no fallback kept); employer NICs by wages and salaries, added to the employee line; suppressed cell = 0; shares to two decimals, divided by their sum; `half` kept byte-equal and `maj50` added beside a gross reading, because the stored `half` already nets the WDT.
- **Gotchas:** shallow clone makes `build_gbr.py` rewrite `retrieved` dates in `manifest.json` (restored by hand); the merge conflict in the tripwire baseline was resolved by taking main's and re-pinning inputs, pack tree and levers.
- **Not run:** tests locally (Actions only).
- **State:** S3 done; standard checks on the PR.
<!-- progress:end -->

```
Change report
- Task: brief 315c, decile-specific incidence of income tax, NICs and VAT; the visible-majority benchmark (M16b)
- Files changed: model/model_v3/pack/build_gbr.py, data/country-packs/GBR/household_incidence.csv and manifest.json (rows tax_share_decile); model-specs/inputs.md, data/input-register/inputs-display.yml and inputs.json (rows I-H9a to I-H11j, 369); model/model_v3/core/burden.py (incidence method), core/support.py (bloc: maj50, half_gross), runner/runner.py and out_burden.py (Ctx.inc, incidence_method), levers.json, lever_smoke.json; model-specs/metrics.md (M16b); tests (test_burden, test_support, test_runner, test_build_inputs, fixture); project/restructure/move-tripwire-baseline.json (pins); results/decile-incidence/ (run.py, tables.py, report.md, tables.md, run-47998589103/); .github/workflows/decile-incidence.yml; this brief
- What is different now: lever incidence = proportional (default, byte-equal) or etb (income tax, NICs, VAT by the ONS decile shares); M16b maj50 and a gross reading are reported; the report states whether the five households' verdicts and the bloc change
- New or changed interfaces: lever `incidence`; `burden.incidence(..., method=)`; `support.bloc` returns maj50 and half_gross; Ctx.inc; study workflow decile-incidence.yml (push to code/315-* with [run]; [smoke] runs two cells)
- Acceptance criteria: ETB shares in the register with the table named: met; every tax's total unchanged (sum test, 1.5e-11) and default unchanged (0.0): met; 305c households and 296c/300c re-run under etb with run id and commit: met (47998589103, a037bd3c); maj50 defined, tested, reported for fixed and descending paths: met, with the identity below; report says which verdicts change: met (13 of 1,600, all situation b, nine taxes)
- Deviations from the brief: maj50 is not stricter than the stored half: the code already nets the payers' WDT in half, so maj50 equals half; I kept half unchanged and added half_gross as the reading that ignores the WDT. The M16 text says "saving" and means the net position: needs the guru's ruling (reword M16, or redefine half as gross and re-state 296c)
- Risks / follow-ups: Table 2b is under ONS review; employer NICs by wages is an assumption; the six taxes do not move at all; the rebate-sized figures keep 300c's definition and are not read; lever not yet used by the other drivers
- Instruction friction: build_gbr.py rewrites every retrieved date in a shallow clone; the tripwire baseline conflicts on every parallel brief
- Verification: study run 47998589103 read (artifact sha256:b8c68e198118705204ebe14297caf6a92720724701cf4c4b3232607631ee18c9); smoke run 47998453009; tests on Actions (standard checks dispatched on the branch); no tests run locally
- Overview sections likely needing an update: results index; M16 wording; tier-2 input count (369)
- Commit / branch: code/315-decile-incidence, PR below
```
