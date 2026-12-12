# 378: The same instrument on the current income tax (does it erode too?)

- **Status:** review: S1 to S3 done, rerun on the real series read (PR 167)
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

## Author ruling 2026-12-12 (vintage)
The author rules the real 30.96% series is the headline basis for S2; the old-vintage 31.46% pair becomes the sensitivity. If S2 is already run the other way, rerun the pair on the real series (or, if the run is the costly part, report both and mark which is headline) and say so in the progress block.

## Implementation notes
<!-- progress:start -->
- **Superseded:** runs 48978219136 and 48979981730 (pack vintage 31.46%, real ranges) are superseded as the headline by the rerun on the real vintage (30.96%, instruction of 2026-12-12 19:22); they stay as the labelled sensitivity (`run-48979981730/`, `report-378.md` until regenerated). `report-378.md` and the dashboard Comparator view now read the rerun (run 49003525254).
- **Rerun (S2 headline):** `run.py --vintage real --ranges real`: the nine starting receipts from `inputs-real.csv` (30.958% of GDP), the WDT's relief re-sized at the same retirement pace (relief = M1 + sum PHI x B0; the pace x is not re-solved: a stated approximation, because re-solving it needs the pack and the register rebased, which the model files hold at the old vintage); identities checked against the pack values (B0P). Run id: see State.
- **Done:** S1 (PR 165) and S2. Run 48979981730 (`--ranges real`, pack vintage, now the sensitivity) read: decoded from the log, sha256 OK; files in `results/current-system-comparator/run-48979981730/`; report `report-378.md` (the wealth-reach measure, the paired comparison at the real ranges, the real vintage as a computed sensitivity, limits). The first run of this stage (48978219136) failed only in the drift section (fixed).
- **Done (S3):** the dashboard has a seventh view, Comparator, read from the committed run 49003525254 files (the real-vintage headline; repointed after the rerun) (`cells.csv` rows of the nine taxes with no shock, `reach.csv`): receipts and the reach index by year, where either system fails at zero drift, the ageing and erosion grid at R0 or R2; tests and the headless check now expect seven views. The dashboard check is run 49000319339 (the first `[run]` push did not trigger it; the workflow now takes code/378-*): green (rebuild, tests, headless desktop and phone, light and dark). The two `[run]` pushes also re-ran the comparator study (49000267583, 49000319342); their output is not used.
- **Done (rerun):** run 49003525254 read: decoded, sha256 OK on six files, identities 0.0 / 1.4e-14 / 0.0; `run-49003525254/` committed; `report-378.md` and tables regenerated from it as the headline (real 30.958%), with run 48979981730 as the labelled sensitivity; `FILES['cmpc']`/`['cmpr']` repointed, page rebuilt. The vintage moves no conclusion: across 216 nine-tax no-shock cells the median largest gap differs by at most 0.39 pp of GDP and the run share by at most 2.5 points. The dashboard check on the repointed view is started, not read (see State).
- **Next:** the author may rule on whether to rebase the pack at the next headline refresh.
- **Decisions:** vintage = the real 30.958% series as headline, the pack's 31.46% as the sensitivity (author instruction 2026-12-12 19:22, superseding the guru's option b); responses from the evidence ranges alone (not the 342c bracket); eta, eps to GDP and the window stay labelled judgement sensitivities; the OBR own-base elasticities are recorded, not wired.
- **Gotchas:** the R2 current-system receipts reach 43% to 75% of GDP by year 100 because eta 0.5 is applied to income tax and NICs; read R0 for the erosion. At R0 the reach index is 1 over the wealth multiple by construction for both systems.
- **Resume:** none.
- **Not run:** the elasticity and window sweeps were not re-read (they are the 308c rows, unchanged by the ranges); no UK realisation or wage response exists in the draws.
- **State:** rerun read; report and dashboard repointed to run 49003525254; dashboard check 49006219354 on the repointed view started, not read (the `[run]` push also restarted the comparator study 49006219344, same inputs, started, not read). Awaiting `standard-checks` and the dashboard check.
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

Change report (S2)
- Task: 378c S2, the paired run at the real ranges and the measured erosion of the base
- Files changed: `results/current-system-comparator/run.py` (`--ranges real`, `reach.jsonl`), `tables.py` (ranges, reach, vintage sections; drift reads the run's ranges), `report-378.md`, `run-48979981730/` (printed outputs), `.github/workflows/current-system-comparator.yml` (branch `code/378-*`, `--ranges real`, `reach.csv`), this brief
- What is different now: both systems run on the same draws, situations and ranges; the erosion of the base against wealth is a committed table (`reach.csv`) with its size; the real series is a computed sensitivity
- New or changed interfaces: `run.py --ranges {judgement,real}` (default unchanged); one new output file
- Acceptance criteria: every number in `report-378.md` is a cell of a committed csv or the committed `tables.md` (checked by hand against `tables.md` and `reach.csv`; not a test): met; both systems use the same horizon, situations and response ranges (one run, same draws): met; no effect given a central value the evidence does not support: eta, eps and the window are labelled judgement rows and the R2 artefact is named: met; no system chosen: met
- Deviations from the brief: responses from the evidence ranges alone, not the 342c bracket (said above); the realised-gains series is recorded in `inputs-real.csv` and not used in the run (no realisation response in the draws)
- Risks / follow-ups: the R2 receipts artefact; the pack vintage (real series computed only); S3 reads `reach.csv` and `cells.csv`
- Instruction friction: none
- Verification: the run read (sha256 OK); `check_agent_docs.py` and the lane plan check; report numbers read against `tables.md`; `standard-checks` on the PR
- Overview sections likely needing an update: none
- Commit / branch: `code/378-paired-run`

Change report (S3)
- Task: 378c S3, the dashboard view of the comparator
- Files changed: `results/dashboard/build.py`, `index.html`, `check_headless.py`, `tests/project/tools/test_dashboard_build.py`, this brief
- What is different now: a Comparator view (receipts and reach by year, failure cells, the drift grid); every number is a data-v cell of the 378c csv files; seven views
- New or changed interfaces: none
- Acceptance criteria: numbers equal their cells (test and headless compare: run 49000319339 green); no result number typed into the page code (checked locally against the map cells); no system chosen in the wording
- Deviations from the brief: the view does not follow the x and N controls (the comparator is one council cell, 268c base); the dashboard check was started, not read
- Risks / follow-ups: if the comparator is re-run, change `FILES['cmpc']` and `['cmpr']` to the new run folder
- Instruction friction: none
- Verification: `build.py` rebuilt, JS parsed by node, `check_agent_docs.py`; CI and the dashboard check run on Actions
- Overview sections likely needing an update: none
- Commit / branch: `code/378-paired-run`
