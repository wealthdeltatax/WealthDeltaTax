# 404: The pack lines still at the old forecast: PAYE, self assessment, fuel duties and the two totals

- **Status:** ready
- **Agent:** 5
- **Needs:** ~389c
- **Length:** 1
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-12 (after the 364c, 370c, 378c retirements)
- **Depends on:** 389c (S1 merged; S2 the check run); OA-20261213-01 (the reconciliation with the merged pack); OA-20261212-18
- **Read:** `project/inbox/from-openai/OA-20261213-01-merged-pack-receipts-reconciliation.md` and `OA-20261212-18-*.md`; `data/country-packs/GBR/receipts.csv`; `results/pack-rebase/` (the 389c report); `results/current-system-comparator/inputs-real.csv`; the pack builder `build_gbr.py`

## Goal
389c rebased six lines to the October 2026 outturn (National Accounts basis). PAYE, self assessment, fuel duties, total HMRC receipts and total current receipts still carry the old-vintage cash forecast, and the pack's parts-of-parent rule mixes the bases in 2025-26. This brief puts those lines on one basis so no 2025-26 line is a forecast.

## Design
(1) From EFO Table A.5 (October 2026; the OpenAI note OA-20261213-01 lists the amounts over the 3,070bn GDP of Table A.3) take PAYE 280.5, self assessment 54.1, fuel duties 24.6 and the totals, with each line's basis (cash or National Accounts; gross or net of tax credits). (2) The -5.2bn gap: income tax is not PAYE plus self assessment (334.6 against 329.3); read the table's definition, and either carry the adjustment as an explicit line or set the parent-of-parts rule to a stated tolerance, with the reason. (3) The two totals are not like-for-like with the EFO's aggregates (OA-20261213-01): define them in the pack's own terms (the sum of the lines the model uses) and name that in `country-pack.md`; no number is read as a forecast error. (4) Rebuild the pack, re-pin the tripwire, run the S2 unreactive check as 389c does and report how each failure axis moves against 389c S2's pack (expect negligible). The November 2026 databank, if the author attaches it, replaces the rounded EFO figures.

## Touches
`data/country-packs/GBR/receipts.csv`, `build_gbr.py`, the register rows I-T3b, c, g, o, p, `model-specs/country-pack.md`, the tripwire baseline, tests that pin the old numbers, a caller workflow for the check run.

## Stages
- S1: the pack, register and docs change with provenance; tripwire re-pin. Checkpoint: pushed; check: `standard-checks` green
- S2: the check run (one part first), a short report beside `results/pack-rebase/`

## Acceptance criteria
No 2025-26 line has `basis forecast`; every changed number has a source, a table and a basis; earlier run records are untouched.

## Checks to run
`standard-checks`; the Actions check run.

## Out of scope
Any lever or default change; the Round 8 wealth inputs (402r).

## Open questions
None.

## Implementation notes
<!-- progress:start -->
- **Done:** S1 pushed (PR below): `paye` 9.137, `self_assessment` 1.762, `fuel_duty` 0.801 (EFO Table A.5 280.5, 54.1, 24.6 GBP bn over GDP 3,070; PAYE and SA from `inputs-real.csv`, fuel duties from OA-20261213-01 since the inputs file holds no fuel line), all `outturn`; `total_hmrc` 29.023 (income tax, NICs, VAT, corporation tax, fuel duties, CGT, IHT, stamp duties) and `total_current` 31.759 (that plus business rates and council tax) as the pack's own sums, named so in `country-pack.md`; no 2025-26 line is a forecast. Register rows I-T3b, c, g, o, p (inputs.md, inputs.json, display decimals, provenance regenerated), parts rule: the -5.2 bn other adjustment is not a pack line, `paye + self_assessment` exceeds `income_tax` by it and `levers.json` `parts_tol` carries 0.175 for income tax only (`check_parts` takes the tolerance by parent). Test `test_p11`; pack sha, `KNOWN_UNORDERED` now empty (I-T3g and I-T3p were the two unordered rows); test_pack budget 280 to 300; outputs fixture regenerated; legacy digest recaptured (the I-T3 rows are sampled inputs: their intervals are points now); tripwire re-pinned (inputs, legacy, pack; evaluation held). 389c S2 report (PR 195) read before setting the final values: it names these five lines as the remaining forecast lines and keeps the nine taxes (30.958) and the six (7.701) as they are; none of the five feeds them, so no change to its reading is expected.
- **Next:** S2: the unreactive check run on this pack against 389c S2's, one part first (workflow and run plan to be agreed; nothing dispatched). Wait for the guru's merge of PR 195 and S1.
- **Decisions:** the -5.2 gap is a stated tolerance for income tax only (not a line: an extra pack line leaks into the DH1b output keys and the manifest); the totals are the pack's own sums.
- **Gotchas:** the legacy digest moved (recaptured on this branch, not on a clean main: the author's word is needed for that rule, flagged here); `I-T3a` still says "gross of tax credits" while the EFO table does not say (OA-20261213-01): not changed here; the November 2026 databank is not read.
- **Resume:** Mode: Manual. Pushed; standard-checks to read on the PR.
- **Not run:** the S2 check run; the full model_v3 suite once after the last edit (the changed areas were re-run: data, project, pack, budget, rules, legacy digest, runner, groups, smoke, effects, overrides).
- **State:** review (S1 pushed, S2 not started)
<!-- progress:end -->
