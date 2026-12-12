# 378: The same instrument on the current income tax (does it erode too?)

- **Status:** underway (S1 merged, PR 165; S2 run started on the old vintage with the real series as a sensitivity)
- **Agent:** 4
- **Needs:** none
- **Length:** 3
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-11 (the discussion of a full equilibrium model, self-limiting taxes and real data; held to refine over time)
- **Depends on:** 288c; 377r; 376r; 342c; `results/current-system-comparator/`
- **Read:** `results/current-system-comparator/report.md` and `run.py`; `results/headline/`; `model-specs/effects.md`; 377r when it exists

## Goal
Run the real current system through the same accounting instrument, the same situations and the same swept response ranges as the WDT, so the result is a relative claim: at the same behavioural response, which system's receipts and base erode faster and which stays fundable. No result is labelled in advance.

## Design
After 288c's map and 342c's effects levers exist. Replace the comparator's assumed inputs with the real series 377r names (the parameter table, 375c, records each source). Report, for both systems on the same axes: receipts as a share of GDP by year, the base the system can reach, the effect of each response lever across its evidence range, and the cells where either system fails, as magnitudes. Include the slow erosion of the income-tax base when wealth grows faster than income and gains go unrealised, with its size measured, not stated. Stages to be refined when released.

## Stages
- S1: inputs replaced with real series
- S2: the paired run and the tables
- S3: the dashboard view and the report (373c)

## Touches
`results/current-system-comparator/`, the dashboard (373c), `project/decisions.md`.

## Acceptance criteria
To be written when released: every number is a committed csv cell; both systems use the same horizon, situations and response ranges.

## Checks to run
To be written when released.

## Out of scope
Any effect given a central value the evidence does not support; choosing which system "wins".

## Open questions
The yardstick: the real current system (settled by the author, 2026-12-11).

## Guru ruling and instructions (2026-12-12, after PR 165 merged)
S1 is merged (PR 165). **Ruling on the vintage (option b, provisional; the author may overturn):** run the pair on the pack's old vintage (31.46% for the nine, as run 8, 364c, 385c and 342c do) and show the real series of `inputs-real.csv` as a labelled sensitivity (the 0.5 pp of GDP shift), so the pair stays comparable with run 8; no pack change now. Rebasing the pack (option a) or adding a second basis (option c) is a separate decision at the next headline refresh, with a bridge saying how the numbers move. Do not mix the cash-basis pack with OBR national-accounts series in one line. S2: the paired run and tables, the income-tax base erosion measured, using the ranges of OA-20261212-02 for the responses; start after the 342c bracket is read if the responses are taken from it, otherwise on the evidence ranges alone and say which.

## Implementation notes
<!-- progress:start -->
- **Done:** S1 merged (PR 165). S2 coded on `code/378-paired-run`: `run.py --ranges real` (ageing 0 / 1.62 / 3 pp a decade, erosion 0 / 1.48 / 3.65 % a decade from `inputs-real.csv`; the pack's old vintage stays, option b); a new measured output `reach.jsonl`: receipts per unit of household wealth, (receipts over year 1) over (wealth over GDP over year 1), at years 10, 25, 50 and 100, both systems, R0 and R2, P10 / median / P90, per situation and path (this is the measured erosion of the income-tax base when wealth outgrows income; gains unrealised are not separated, no realisation response is in the draws); `tables.py` sections `ranges`, `reach`, `vintage` (the real series as a computed sensitivity, nothing run on it); the workflow takes `code/378-*` and passes `--ranges real`. The paired tables themselves are the existing 308c ones (same draws, same shocks, both systems) re-run at the real ranges.
- **Next:** read the run: `tables.md`, `cells.csv`, `reach.csv`; write `report.md` (the paired comparison at the real ranges, the reach table, the vintage sensitivity), the change report with the acceptance criteria met or not; then S3 (dashboard view, 373c).
- **Decisions:** responses are taken from the evidence ranges alone (OA-20261212-02, 377r), not from the 342c bracket, so the elasticities to GDP, the window and eta stay the old judgement rows as labelled sensitivities. The old report (308c, run 47897900858) is the judgement-range run and stays in `results/current-system-comparator/report.md` until this run is read.
- **Gotchas:** the reach index uses only ratios (units of W and GDP cancel). With eta = 0.5 (R2) the index is partly built by that judgement; R0 is the no-response measure.
- **Read so far (run 48978219136, decoded, sha256 OK):** identities hold (0.0, 1.1e-14, 0.0). Reach index, situation a fixed, median at year 100: wealth multiple 2.63, current R0 0.38, R2 0.52, WDT R0 0.40, R2 0.43; situation b fixed: multiple 7.30, current R0 0.14, R2 0.28, WDT R2 0.15. At R2 the current system's receipts reach 43 to 75% of GDP at year 100 (the 0.5 asset response applied to income tax and NICs is unbounded): a labelled artefact of the judgement eta, not a result. Vintage sensitivity: nine 31.460 to 30.958, erodable share 54.5% to 56.2%, erosion loss at year 100 at d 3.65: 5.32 to 5.40 pp of GDP. The drift tables at the real ranges did not print (fixed); a rerun is started.
- **Resume:** read the rerun, then the report; earlier: read the run started by the `[run]` commit; run 48978219136 (study, workflow current-system-comparator): started, not read.
- **Not run:** nothing locally (only the docs check and a syntax compile of `run.py` and `tables.py`).
- **State:** S2 run 48978219136 read: the drift section failed (tables.py hard-coded the old ranges), fixed; rerun 48979981730 started, not read
<!-- progress:end -->

Change report (S1)
- Task: 378c S1, comparator inputs replaced with real series (as a table)
- Files changed: `results/current-system-comparator/inputs-real.csv`, `tests/project/tools/test_comparator_inputs.py`, this brief
- What is different now: every comparator input has a real-series counterpart or a stated reason it has none; `run.py` and the results are unchanged
- New or changed interfaces: none
- Acceptance criteria: S1 table committed with source for every row (test); S2 criteria not yet written
- Deviations from the brief: `run.py` not switched to the real inputs (see Decisions)
- Risks / follow-ups: the pack rebase ruling; the cash against National Accounts basis; the weak wealth-elasticity evidence
- Instruction friction: none
- Verification: `check_agent_docs.py`; the new test is run by `standard-checks`
- Overview sections likely needing an update: none
- Commit / branch: `code/378-comparator-real-inputs`
