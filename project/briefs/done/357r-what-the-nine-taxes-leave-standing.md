# 357: What the nine taxes leave standing: the remaining receipts, sized and classified

- **Status:** done
- **Agent:** openai
- **Needs:** none
- **Length:** 1
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-10
- **Depends on:** `data/country-packs/GBR/receipts.csv`; `model-specs/swf-redesign.md` (Taxes, line 77); `model-specs/country-pack.md`
- **Read:** `project/agents/agent-research.md`; `model-specs/swf-redesign.md`; `data/country-packs/GBR/receipts.csv` (lines, years, basis); `research/notes/OA-20261208-06-uk-tax-efficiency-and-deadweight-loss.md`

## Goal
The model replaces nine taxes: corporation tax, CGT, IHT, stamp duties, business rates and council tax (phase one, the six that tax the same capital and property base as WDT), then income tax, NICs and VAT (phase two, the labour and consumption taxes that distort labour). Together they are 31.46% of GDP in 2025-26 (the pack). The pack's total current receipts are 41.2% and its total HMRC receipts 31.61%, so about 10 points of GDP are not replaced. The author's ruling (2026-12-10): the nine stand, the other taxes (behavioural and consumption excises, and the like) do different jobs and stay; the leftover is acceptable if it is stated clearly. This note supplies the statement: what the 10 points are, so the headline and the papers can say it exactly.

## Design
A web-research note in the `OA` form (read-only, sources with dates, confidence), OBR Economic and fiscal outlook and HMRC receipts tables for 2025-26 (forecast) and the latest outturn, so that the pack's basis is matched:
1. A table: every line of total current receipts (taxes, social contributions, interest and dividends, gross operating surplus, other), each as % of GDP, the source table and date; the nine marked; the sum of the nine and the remainder reconciled to the pack's 41.2% (say where the pack's total and the source differ, and why).
2. For each remaining tax line, a base class: consumption excise (fuel, alcohol, tobacco, other), behaviour or externality (air passenger duty, vehicle excise, insurance premium tax, climate and energy levies), other capital, property or wealth-like (annual tax on enveloped dwellings, bank levies and surcharges, energy profits levy, other), labour-linked (apprenticeship levy, other), and non-tax. Flag any line that taxes the same capital, property or wealth base as WDT (and so would double-count with it) and give its size; flag any that sits inside income tax or NICs already (dividend and savings tax, student loan repayments).
3. A one-paragraph, plain statement the papers can use: the nine are X% of GDP, the leftover is Y%, of which Z% is consumption and behaviour excises and W% is non-tax receipts, and a list of the lines that would double-count with WDT (with sizes), if any.

For every figure give the source, the date read and the basis, and flag breaks in series. "No evidence found" is a valid result and is to be said plainly.

## Touches
A note on `inbox/openai`. No repo file otherwise.

## Acceptance criteria
- A table that sums to the total, with the nine marked and a stated reconciliation to the pack.
- Each remaining line classified, with the double-counting lines separate and sized (or "none").
- The statement for the papers is written in two or three sentences with the numbers.

## Checks to run
Read-only research.

## Out of scope
Any model change; recommending that a tax be added to the nine (the author has ruled that the nine stand); incidence of the remaining taxes.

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
- **State:** done (OA-20261210-04 ingested 2026-12-10)
<!-- progress:end -->
