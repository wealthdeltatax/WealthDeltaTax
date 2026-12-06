# 290: Incremental market risk of swapping the six retired taxes for the WDT (281c's held part)

- **Status:** ready
- **Agent:** 4
- **Needs:** 281c
- **Length:** 1
- **Asks:** none to start; the report returns a range for the author's ruling on the paper 19 wording about the WDT's downturn exposure
- **Author/date:** K. Ogata with the guru, 2026-12-05
- **Depends on:** 281c, 289r (done)
- **Read:** `research/notes/OA-20261205-08-retired-tax-market-sensitivity.md` (289r: the judgement shares, the downturn table, the OBR CGT elasticity); `model-specs/inputs.md` rows I-D7b and I-T3h to I-T3n (the six's receipts as shares of GDP); 281c's `results/welfare-extension/report.md` (part B: each system's receipts beta and its interval); `results/welfare-risk/risk.py` (theta, the price of the risk); `project/inbox/from-openai/OA-20261205-06-wdt-versus-conventional-fiscal-risk.md`

## Goal
The WDT's receipts move with asset prices; so do some of the taxes it replaces. The welfare comparison needs the extra market risk of the swap, not the WDT's risk alone. This brief prices the difference as a range.

## Design
Analysis only: nothing under `model/`, `wfr.py` or `risk.py`. Driver `results/welfare-risk-swap/swap.py`, run on Actions by its own caller (dispatch), never by hand (`AGENTS.md` Tests).
1. **The basket's beta.** For each of the six (CGT, IHT, property stamp duty, stamp duty on shares, business rates, council tax) and corporation tax: its receipts weight (I-T3h to I-T3n, I-D7b) times its asset-price-linked share (289r: low, central, high). For CGT, a second reading uses the OBR elasticity (2.7 on the financial-asset part of liabilities; the financial share is a labelled judgement, low 50%, central 70%, high 90%). Combine into the basket's receipts beta against the same equity and housing index 281c uses, at the low, central and high ends. 289r's shares are judgement, confidence low: say so in every table.
2. **The difference.** WDT receipts beta (281c B, with its interval) minus the basket's, at the three ends, for both growth situations; then the risk charge at 271c's theta values (0, the supported range, 1), in 281c's units, so it reads beside 281c's per-system ranking.
3. **Downturn check.** Against 289r's downturn table (2008-10, 2020-21, 2022-24, nominal): the basket's implied fall at the three ends against what the six did, as a plausibility check only, not a fit.
4. **Verdict:** which of "the WDT adds market risk the current system does not carry", "it mostly moves the same risk", and "it reduces it" the range supports, per theta; quote the paper 19 sentence it bears on.
5. Not splittable: one small driver.

## Touches
`results/welfare-risk-swap/` (new: `swap.py`, `report.md`, `tables.md`, csv), `project/agents/friction-log.md`. The study caller under `.github/workflows/`.

## Stages and session budget
- S1: driver and caller; dispatch; push. Checkpoint: the run id.
- S2: read it (stop if the weights do not sum to 8.11%); tables, verdict, report, change report, pull request.
Each stage ends with a push. A stage that dispatches a run ends at the dispatch (id written as "started, not read"); reading it is the next stage, in a later session. Nobody waits for any run but `rough-run`, and nothing runs by hand.

## Inputs and early check
Inputs: the I-T3 and I-D7b rows (exist), 289r's ranges (in the note), 281c's betas (281c must be merged). Early check: the six's weights sum to 8.11% of GDP with corporation tax (287c's figure for the six), else stop and report.

## Acceptance criteria
- The basket's beta at the three ends, both CGT readings, with every judgement input labelled.
- The difference and its risk charge for both situations and the three thetas, with 281c's interval carried through.
- The verdict table, and the downturn check.
- Every figure names its run id, the brief and the commit.

## Out of scope
A regression panel of receipts on asset prices (289r's suggested next step: a research brief if the author wants measured slopes); choosing a theta; editing paper 19.

## Report back
Change report as in `AGENTS.md`. A target that is missed is reported with the numbers.
