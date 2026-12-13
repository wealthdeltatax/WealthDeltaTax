# 404: The pack lines still at the old forecast: PAYE, self assessment, fuel duties and the two totals

- **Status:** ready
- **Agent:** 5
- **Needs:** none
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
- **Done:** S1 merged (PR 200). S2 dispatched: part 0 only (the one part first, as 389c did), branch `code/404-s2` at `ac87510f`, workflow `headline.yml` with `parts 4`, `only_part 0`: run **49166583600, started, not read**. `results/pack-rebase/report-404c.md` holds the plan and what to compare (389c part 0, run 49089376567, and its grid); result not read.
- **Next:** read run 49166583600 (part.json: both reference cases) against 389c's part 0 and `results/pack-rebase/run/headline.json`; fill the result in `report-404c.md`. Expect the axes equal, since the five lines feed neither the nine taxes nor the six. The rest of the grid only on the author's word.
- **Decisions:** part 0 only (the brief says one part first and the five lines do not reach the failure axes); no full run dispatched.
- **Gotchas:** main moved since 389c S2's commit (391c, 401c, 396c, 399c, 392c; defaults unchanged), so an equal result is clean and a difference needs the commit list before it is put to the pack. Part 0 gives the two reference cases, not the 32.
- **Resume:** Mode: Automatic. Run in progress, not waited on.
- **Not run:** nothing read; the full grid.
- **State:** review (S1 merged; S2 run started, not read)
<!-- progress:end -->
