# 227: Does population change the boundary? A sensitivity test, no model change

- **Status:** hold; waits for 226r
- **Agent:** 4
- **Needs:** 226r
- **Length:** 1
- **Author/date:** K. Ogata with the guru, 2026-12-02
- **Depends on:** 226r, 217c (stage 1 report and driver)
- **Read:** `research/notes/226r-uk-adult-population-evidence.md`; `results/screening/report.md` and `sweep.py`; `model/model_v3/core/base.py` (`adults_k`); `model/model_v3/runner/runner.py` (`context`, the GDP index); `model-specs/kernel-wiring-design.md`

## Goal
Find out, with numbers, whether the model's fixed adult population changes the 217c boundary, so the author can decide whether a population setting is worth building.

## Design
No model file changes. A driver script in `results/population/` calls the model as `results/screening/sweep.py` does and varies the population through the model's own inputs where possible; if a case needs a model change, stop that case, say why in the report, and carry on with the others.
One 217c point (x 2%, n 3, E0, p 0.75, o 20 bp, `median_mid`, 200 paths, seed 20261118; both arms if the case allows) and three cases:
1. **Uniform growth** of adults and everything with them. Expectation to test, not assume: it washes out, because every flow, the fund and the cuts are shares of GDP and wealth. Report the largest change in any 217c measure; a change above rounding is a finding.
2. **Ageing:** the death-age structure and the old share of adults shifted to the evidence's 25- and 50-year shares (226r). Report the change in T(0.5), T(0.9), the failure shares and the fill year.
3. **Migrant dilution:** a yearly inflow of adults with the wealth the evidence supports (and a zero-wealth bound), at the principal and the low and high variants (226r). Report the same measures.
For each case say whether the model can express it with its present inputs; if not, what would have to change and in which file (a pointer, not a change).

## Touches
`results/population/` (driver, results, report), `results/speedup/ledger.md`, `project/brief-suggestions.md` (append only), generated lane-plan files if the header changes. No file under `model/`.

## Acceptance criteria
- Case 1 reported with a stated tolerance; cases 2 and 3 reported or marked "needs a model change" with the pointer.
- A table of 217c measures at the base and in each case, old and new side by side, exploratory-labelled.
- The report says whether the population is likely to matter for the boundary, and to what size, without recommending a setting.

## Checks to run
`tests/project`; no model tests (no model change).

## Out of scope
Any model change; choosing a population setting; GDP growth paths.

## Open questions
None.

## Implementation notes
<!-- progress:start -->
- **Done:**
- **Next:**
- **Decisions:**
- **Gotchas:**
- **Resume:**
- **Not run:**
- **State:** hold
<!-- progress:end -->
