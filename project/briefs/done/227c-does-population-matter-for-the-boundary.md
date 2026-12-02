# 227: Does population change the boundary? A sensitivity test, no model change

- **Status:** done; retired 2026-12-02 (guru review: criteria met as the brief allows; report read, merged by the guru on the author's word, PR #17 full run passed)
- **Agent:** 4
- **Needs:** none
- **Length:** 1
- **Author/date:** K. Ogata with the guru, 2026-12-02
- **Depends on:** 226r, 217c (stage 1 report and driver)
- **Read:** `research/notes/226r-uk-adult-population-evidence.md` (all of it, section 4 especially); `results/screening/report.md` and `sweep.py`; `model/model_v3/core/base.py` (`adults_k`); `model/model_v3/runner/runner.py` (`context`, the GDP index); `model-specs/kernel-wiring-design.md`

## Goal
Find out, with numbers, whether the model's fixed adult population changes the 217c boundary, so the author can decide whether a population setting is worth building.

## Design
**Block 1 (first, from the 226r review, guru 2026-12-02):** the note could not extract the ONS single-year-age data. Take it from the workbook and tables already held in the repository (`research/notes/098r-was-tables-and-population.md`, `research/tables/102r-parameter-map-stocks-and-cells/`): adults 16+ and 18+, and the 65+ and 80+ shares, at mid-2024, 2049, 2074 and 2124, principal and the migration variants (GB if the held file is GB; say which). Write them as a table in `results/population/report.md` with a read mark, and push. If the held file does not reach a date, say so.
**Model facts from 226r (read them before the cases):** a payer line carries no age (a generation clock, G = 30; 10 death phases in the household arm, 6 in the legacy arm), and the model has no migrant-entry flow. So case 2 (ageing) is likely "needs a model change" unless the death-phase inputs can stand for it; if they are used as a proxy, say plainly that a death-phase count is not an age structure. Case 3 starts with two bounds: no differential wealth (the null) and zero wealth (a stress bound, never a central assumption); an evidence-based positive-wealth case waits for evidence the note says is not found. Report aggregate and per-adult results separately.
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
- **Done:** Block 1 (GB principal adults 16+/18+, 65+/80+ shares at 2024, 2049, 2074, 2124, pushed first); driver; base and cases 1 to 3 on both arms; `results/population/report.md`, `tables.md`, `results.json`; ledger row; two suggestions.
- **Next:** guru reads `results/population/report.md`; the author decides whether ageing or an entry flow is worth a model brief.
- **Decisions:** uniform growth scales households, wealth totals, gain-bearing wealth, GDP in the pack and ctx.gdp0; the Rich List (I-D4f, I-D4j) is tested fixed and scaled; case 2 and the yearly flow of case 3 stopped (need a model change); a static zero-wealth bound is reported as a bound, never central.
- **Gotchas:** `ctx.cache` is shared by `replace`, so each case gets `cache={}`; the migration variants of the population table are not held (branch `brief/098r-was-tables-population` is not on origin); the inflow is a UK flow over a GB base.
- **Resume:** branch `brief/227-population` (`git fetch origin brief/227-population:refs/remotes/origin/brief/227-population`); all blocks pushed; nothing left.
- **Not run:** model tests (no model change); the 5 h accept job; migration-variant population table; cases 2 and 3 as briefed.
- **State:** done
<!-- progress:end -->

### Change report
Change report
- Task: brief 227c, does population change the boundary? (sensitivity test, no model change)
- Files changed: `results/population/block1.py`, `driver.py`, `tables.py`, `report.md`, `tables.md`, `results.json` (new); `results/speedup/ledger.md` (one row); `project/brief-suggestions.md` (two entries appended); this brief (progress, report)
- What is different now: the report puts numbers on population for one 217c point. Uniform growth is invariant to 1e-6 once the Rich List is scaled with it; held fixed, failure shares move 0.5 to 1.0 pp. A static zero-wealth dilution bound moves no timing or failure share in either arm.
- New or changed interfaces: none
- Acceptance criteria: case 1 with tolerance (1e-5 aggregate; met, 7.2e-7): met. Case 2 (ageing): "needs a model change", pointer in the report: met as the brief allows. Case 3: the yearly flow "needs a model change" with pointer; a static bound was run instead: partly met. Table of measures at base and each case, both arms, exploratory: met. Verdict without a setting: met. Block 1 table: partly met (principal only; migration variants not held).
- Deviations from the brief: Block 1 variants not held; case 3 reported as a static bound, not a flow.
- Risks / follow-ups: the Rich List is absolute in the register; the household arm is not exactly neutral to added decile-1 adults (both in `project/brief-suggestions.md`); ageing is untested and is the larger movement in Block 1.
- Instruction friction: none
- Verification: `tests/project` 78 passed; `check_agent_docs.py` clean; no model tests (no file under `model/` touched); driver smoke at 20 paths then 200 paths.
- Overview sections likely needing an update: none
- Commit / branch: branch `brief/227-population`
