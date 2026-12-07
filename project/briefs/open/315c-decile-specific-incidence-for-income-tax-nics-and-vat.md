# 315: Decile-specific incidence of income tax, NICs and VAT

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

## Touches
`model-specs/inputs.md`, `data/input-register/`, `inputs.json`, `core/pack.py` or the decile builder, `core/support.py`, `levers.json`, `lever_smoke.json`, `tests/model/`, `results/decile-incidence/` (new), its workflow. Name the layer, budget and tripwire rows (guru checklist).

## Stages
- S1: the register rows and the lever; the sum test; push. S2: the re-runs; dispatch with `[run]`; push. S3: read; report; change report; pull request.

## Acceptance criteria
- `proportional` unchanged (0 differences, tripwire); the sum test passes under `etb`.
- A table of each household's position under both incidences, and the changed verdicts; the bloc and burden under both.

## Out of scope
Behavioural response, the joint income-by-wealth work, rebates for the worse off.
