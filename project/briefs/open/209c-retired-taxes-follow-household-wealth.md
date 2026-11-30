# 209: Retired-tax switch: taxes that follow household wealth (per tax)

- **Status:** underway; specification ruled 2026-11-30; Agent 4; no branch pushed as of the evening of 2026-11-30; 207c is merged, so rebase on current main
- **Agent:** 4
- **Needs:** none
- **Length:** 1
- **Author/date:** K. Ogata with the guru, 2026-11-30
- **Depends on:** 206r (per-tax link to wealth), 175r (history)
- **Read:** `model-specs/swf-redesign.md` sections 8 and 10; `research/notes/206r-nine-taxes-and-wealth.md`; `research/notes/174r-retired-tax-trends.md`; `model/model_v3/core/revenue.py` M1e lines; `project/decisions.md` entry of 2026-11-26

## Goal
A per-tax switch: each retired tax stays at a fixed share of GDP (default) or follows household wealth with an elasticity `eta_k`. Default off: all outputs byte-identical.

## Design
Section 8: `b_k(t) = b_k(0) (GDP_t / GDP_0) (w_t / w_0)^eta_k`, `w` = household wealth over GDP on the same path; `eta_k = 0` is the default. Wealth-linked group (grid `eta` in 0, 0.5, 1): capital gains tax, inheritance tax, stamp duties, income tax, NI. Fixed GDP share only: corporation tax, business rates, council tax, VAT. M1e follows `b_k(t)`; the base year uses the M1e level (not the 174r level; 174r and 206r bands are changes).
- Realism check (section 10), report only: share of paths whose six-together or income-tax year-to-year movement leaves 0.3 to 0.4 points of GDP typical, and whose trough-to-peak exceeds about 2.7 points for the six.

## Touches
`model/model_v3/core/revenue.py` (M1e base only, switch hook), `data/input-register/inputs.md` with the register row checklist (five `eta` rows, one per wealth-linked tax, 0 / 0.5 / 1; the four others have no row), `tests/model/model_v3/` (tests, conftest and `test_groups.py` if a function moves layers), `results/retired-tax-switch/` (report).

## Inputs and early check
Reads `w_t`: confirm which wealth-over-GDP series each arm exposes. If the legacy arm has no household wealth path, the switch is household-arm only and refuses on the legacy arm with a stated marker (report, do not guess). Early check, stop and report the numbers if it misses: at `eta = 1` for all five, the six together stay inside the 2.7-point trough-to-peak band on the median path; if not, report by how much.

## Acceptance criteria
- Switch off: byte-identical (`cmp`).
- On: M1e changes only for the taxes set to follow wealth; one test per `eta` value and per group.
- Realism report written; register rows pass the checklist; time against the budgets.

## Checks to run
As 207c.

## Out of scope
The replacement rule (208c); the fund (207c).

## Open questions
None beyond the wealth series per arm (above). The `eta` grid is a judgement range: the evidence gives sign only (14 of 81 tests significant, about 4 by chance, n = 21).

## Implementation notes
<!-- progress:start -->
- **Done:**
- **Next:**
- **Decisions:**
- **Gotchas:**
- **Resume:**
- **Not run:**
- **State:** draft
<!-- progress:end -->
