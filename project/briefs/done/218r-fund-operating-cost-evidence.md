# 218: What the fund costs to run: evidence for the operating-cost setting

- **Status:** done; retired 2026-12-01 (guru review: criteria met; GOV.A gap closed by the guru, comparator figures mostly unchecked)
- **Agent:** openai
- **Needs:** none
- **Length:** 1
- **Author/date:** K. Ogata with the guru, 2026-11-30
- **Depends on:** none
- **Read:** `model-specs/swf-redesign.md` section 3 (operating costs `o`, zero until this reports); `papers/legacy/7b_Constitutional_Governance_Operational_Appendix.md` (solvency floor, operating costs and liabilities); `research/notes/OA-20261127-01-fund-caps-and-excess-release.md` (the funds already surveyed)

## Goal
The waterfall pays operating costs first, because the fund cannot function without them (author, 2026-11-30). The model has no operating-cost input; 213c carries a setting `o` at zero. Say what to set it to, with a range, and what the papers already say.

## Design
A research note, not a model change. Deliverable `project/inbox/from-openai/OA-<date>-<nn>-operating-cost.md` on the `inbox/openai` branch (not main).
- What GOV, GOV.A, GOV.B and RATES say about the cost of running the fund and the refund process (quote the passage and say where; if they say nothing, say so).
- Management and administration cost of comparable funds as a share of assets or of GDP: Norway's GPFG, New Zealand Superannuation Fund, Alaska Permanent Fund, a UK pension scheme, and the FDIC's operating budget; each figure with source, year and whether it was read or recalled (unverified is labelled; do not state a figure from memory as read).
- A proposed form for `o` (a share of fund assets, or of GDP, or of refunds paid) and a low, central and high value, each marked as a guess or sourced.

## Session budget
One source group (the comparator funds) and one note. Block 0 pushes the note skeleton with every section marked pending before any source is opened; each later block fills one section and pushes. After three blocks write the note from what exists and stop, listing the rest under Next.

## Touches
`project/inbox/from-openai/` (one note) and `project/inbox/index.md`. Nothing else.

## Acceptance criteria
- Every figure has a source and a read or recalled mark; the form and range of `o` are stated.
- The note says what is not found.

## Checks to run
None beyond reading the note back; no model code.

## Out of scope
Any model, register or paper change.

## Open questions
None.

## Implementation notes
<!-- progress:start -->
- **Done:**
- **Next:**
- **Decisions:**
- **Gotchas:**
- **Resume:** (branch `inbox/openai`)
- **Not run:**
- **State:** draft
<!-- progress:end -->
