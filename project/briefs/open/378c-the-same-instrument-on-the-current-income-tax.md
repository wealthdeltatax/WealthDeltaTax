# 378: The same instrument on the current income tax (does it erode too?)

- **Status:** ready (S1 merged, PR 165; S2 on the old vintage with the real series as a sensitivity)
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
- **Done:** S1: `results/current-system-comparator/inputs-real.csv` (46 rows): the comparator's inputs beside the real series from 377r (OA-20261212-03), each with source, vintage, basis and status (data, data not wired, judgement, derived). Nine starting receipts from OBR EFO October 2026 Table A.5 over Table A.3 GDP (nine 30.958% of GDP against 31.46% in the pack; six 7.700 against 8.11; income tax 10.726 against 10.6). Ageing central anchored on OBR FRS July 2026 (1.62 pp a decade); labour-share erosion from ONS FZLN (1.48 and 3.65 a decade over two windows; central zero is the 323r note's); the OBR own-base and output-gap elasticities recorded as data not wired; the 0.5 wealth elasticity, the window and the elasticities to GDP kept as labelled judgements. Realised-gains series from HMRC recorded for S2. Test `tests/project/tools/test_comparator_inputs.py` (pack columns equal `run.py`'s constants; shares equal pounds over GDP; totals; the derived trend).
- **Next:** the author or guru rules whether the WDT side rebases to the same series before S2 (see Decisions). Then S2: the paired run and tables, with the erosion of the income-tax base measured.
- **Decisions:** `run.py` is NOT switched to the real inputs in S1. Its WDT side (the council run, the retired-receipts bookkeeping `phi*B0`, the identity checks of spec section 2) reads the country pack, which holds the old vintage; rebasing only the comparator would make the pair inconsistent and trip `max_abs_sumPhiB_minus_M1d`. Options for the ruling: (a) rebase the pack receipts (the pack is data and headline run 8 used the old vintage); (b) run the pair on the old vintage and show the real series as a sensitivity (shift of 0.50 pp of GDP); (c) add a second receipts basis in the pack. No choice made here.
- **Gotchas:** pack receipts are a cash-basis forecast, OBR Table A.5 is National Accounts: do not mix them in one series. OBR rounds the income-tax lines to 0.1 (PAYE plus SA plus other is 329.4 against 329.3).
- **Resume:** S2 after the ruling.
- **Not run:** no study; locally only the docs check (I ran the new stdlib test file once by mistake, which AGENTS.md says to leave to CI: its first run found two test bugs, now fixed and not re-run).
- **State:** review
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
