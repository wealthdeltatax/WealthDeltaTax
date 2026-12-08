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
- **Done:** S1: pack rows `tax_share_decile` (income tax, NICs, VAT; ten deciles each; ETB Tables 2b central, 2c and 13 for low/high) in `build_gbr.py` and the pack; register rows I-H9a to I-H11j (369 rows); lever `incidence: proportional|etb` (`burden.incidence(method=)`, `runner.incidence_method`, `Ctx.inc`); `lever_smoke.json` entry; tests (sum test, default byte-equal, progressive income tax, bad method); fixture, display, tripwire pins (inputs.json, pack tree, levers).
- **Done (S2 code):** M16b `maj50` in `metrics.md`, `support.bloc` (keys `maj50`, `half_gross`; `half` unchanged), test; driver `results/decile-incidence/run.py`, `tables.py`, `.github/workflows/decile-incidence.yml` (a `[smoke]` in the head commit message runs two cells at 20 paths).
- **Next:** S3: read (`gh run view ID --log > run.log`, `python -I project/tools/decode_read.py run.log outdir`), report, change report, PR.
- **Decisions:** all three taxes are in the ETB, so no fallback is kept; employer NICs are allocated by wages and salaries (borne by the employee as lower pay), combined with the employee line into one NICs share; a suppressed cell counts as zero; shares printed to two decimals and divided by their sum, so each tax's total is unchanged.
- **Gotchas:** the shallow clone makes `build_gbr.py` rewrite every `retrieved` date in `manifest.json`; I restored them and kept only the household_incidence entry's new sha and row count. Tests not run locally (AGENTS: Actions only).
- **Not run:** all tests (Actions).
- **State:** S2 pushed. Smoke run 47998453009 (commit 518678bf, 2 cells, 20 paths): green, read (checks all hold; `maj50` equals `half`; sum test 1.5e-11). **Study run 47998589103** (commit a037bd3c, branch `code/315-decile-incidence`), started, not read.
<!-- progress:end -->
