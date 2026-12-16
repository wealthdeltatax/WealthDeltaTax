# 425: The pension-gain tax of a unit-free line, collected as a lien

- **Status:** done; PR 241 merged and retired 2026-12-16 (switch off by default; the author rules on the default)
- **Agent:** 3
- **Needs:** none
- **Length:** 2
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-15
- **Depends on:** 421c; 419c
- **Read:** `results/receipts-trace/report.md` (the allocation table and the traced line); `model/model_v3/core/kernel.py` (`assess`, `_route_tax`, `_cap`, the fallback `fb`, the lien path `cap_cb`); `model-specs/household-arm-paths.md` (N18, the lien); `model-specs/household-arm-i1-floor.md`; `project/decisions.md` (421c entry and the author's ruling, 2026-12-15)

## Goal
421c found that the WDT assessed on the gain of a pension held by a line with no units on any route is charged to nothing: it is not paid, not carried as a lien, not written off. It is 42% of the assessed gain tax in the 419c cell (63% with the threshold held), on 1.9 to 5.6 million adults. The author's ruling: **this tax is a lien, collected at death** (so that pension-rich, liquid-poor holders do not have to cut their lifestyle; the tax is collected from the pension at death as for any lien). The model's design is the lien (N18); the gap is a fault against it. Fix it, measure what it does to receipts, the fund and the failure axes, and keep it off by default until the author rules.

## Decisions (author, 2026-12-15)
The tax is a lien, settled at death, up to the pension (limited recourse as in 138c). Who the claim passes to (a spouse, a scheme's dependant pension) is out of scope: the model collects the lien. Defined benefit holders (no pot, so nothing to lien) are out of scope; if there is no money there is no tax.

## Design
1. **S1: find the exact gap.** In `kernel.assess` find where a line with zero units on every route (`w[r] = tot = 0`, the fallback `fb` also 0) gets its tax assessed and dropped. Reproduce the 421c line (a D10 line, pension 8.51, delta +0.0874, rate 0.4195, 0.0367 assessed and charged to nothing) in a unit test.
2. **S2: route it to the lien.** A switch `pension_gain_lien` (off by default: off equals today byte for byte; the neutral test). On, the assessed tax that no route can carry is added to the line's lien (`PL`), ledgered as a receivable as the lien is now (132c, 133c), settled at death up to the pension, the remainder written off (138c). The lien accrues interest or not exactly as the existing lien does (no new rule). It enters the I1 and the ledger ties; check them.
3. **S3: the effect.** Rerun the 419c cells (a, levy coupled to retirement, x 10, 1,000 paths, seed 20261118; none and p10; `gdp_pc`, `asset`, `none` indexes) with the switch off and on: receipts, the fund at year 100, breach, severity, payers, and the lien stock (as % of GDP) and what is settled at deaths against what is written off. Report whether the unit-free lines' tax is large against the fund (the lien paid at death is a receipt late in the line's life), and whether 419c's fund fall with a productivity gain (-11%) and the threshold index's spread (breach 22.7, 18.3, 12.2%) survive.

## Touches
`core/kernel.py` (the assess path), `core/household.py` if the lien receivable is there, the lever entry in `levers.json` and `lever-register.md`, a lever smoke file, a test file, the provenance row (unranked, not evidenced), the budgets in `architecture.md`, `results/pension-lien/` (driver, report), a caller workflow `425c pension lien`. The 407c Touches checklist applies; `core/kernel.py` is over its budget in places: check its row first.

## Stages and session budget
- S1: the unit test and the gap found. Checkpoint: pushed; check: the test.
- S2: the switch and the neutral test. Checkpoint: pushed; check: the lever smoke entry, the neutral test, I1 and ledger tie tests.
- S3: the run and report. Checkpoint: pushed.
Stages are the order of work, not session limits; each stage ends with a push.

## Inputs and early check (build stages)
421c's cells in `results/receipts-trace/`. Early check: reproduce 421c's uncharged share (294.0 of 699.1 bn a year in none) before the change; stop and report if not.

## Acceptance criteria
Off is byte for byte today's output on every lever smoke entry; on, no assessed gain tax is charged to no route (the uncharged share is 0 within 1e-8 of assessed), the I1 and ledger tie hold; the report shows the effect on the fund and the axes with the off cells beside.

## Checks to run
The new switch's smoke entry and test file, `test_budget.py`, I1 and ledger tests; the local pre-push check from `AGENTS.md`.

## Out of scope
Spouse transfers, defined benefit schemes' dependant pensions, scheme administration (policy and practical implementation); making the switch the default (the author rules after S3, and a default change re-pins the 20-path numbers only on the author's word).

## Open questions
None.

## Implementation notes
Progress and change reports: `project/progress/425c.md`.
