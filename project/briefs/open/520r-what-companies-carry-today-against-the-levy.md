# 520: What companies carry today, against the levy

- **Status:** ready; agent 5 (author, 2026-12-26); after 522r
- **Agent:** 5
- **Needs:** ~522r
- **Length:** 2
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-26
- **Depends on:** none
- **Read:** `project/WDT.md` 9.4; `results/517c-open-items/report.md` section 9; `model-specs/corporate-levy.md`

## Goal
The levy is tied to corporation tax on an assumed equal burden on companies. Find out whether that holds.

## Decisions (author, 2026-12-26)
The equal burden is assumed, not measured; it is worth measuring.

## Design
1. From published sources: what corporation tax and business rates collect from companies (and from listed ones where it can be separated), as a share of GDP and of market value, over at least ten years.
2. The levy on the same base: the hand figures of 517c section 9, over the same years' market returns, falls included.
3. Who bears each (incidence): what the literature says, with ranges.
4. State whether "equal burden" is supported, and what levy scale would make it so.

## Touches
`results/520r-company-burden/report.md`; `literature/` and reference files as the research guide says.

## Stages and session budget
S1: the sources and figures. S2: incidence and the reading. Push after each.

## Acceptance criteria
Every figure has a source; the comparison states its base and years.

## Checks to run
`standard-checks` on the pull request.

## Out of scope
Model changes; designing the levy.

## Open questions
None.
