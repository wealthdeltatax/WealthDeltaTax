---
id: OA-20261130-09
type: web-research
question: What evidence supports a defensible low, central and high operating-cost setting for the proposed fund?
in-reply-to: 218r
supersedes: none
repo-commit: d461bbba
sources: `project/briefs/open/218r-fund-operating-cost-evidence.md`; `model-specs/swf-redesign.md` section 3; `papers/legacy/` GOV, GOV.A, GOV.B and RATES (pending); comparator-fund sources (pending)
verified: read-only
confidence: low
status: new

## Answer

Pending. This is the required research-note skeleton. The comparator evidence and proposed operating-cost setting have not yet been researched.

## Evidence

### What the papers say

- **GOV §5.2 (SWF definition; read, main `d461bbba`):** “Its sole capitalisation purpose is pre-funding the refund liability.” It defines the fund as two reserves, SRR and LRR, under a Custodian and a hard solvency floor. This is a constitutional-purpose statement, not an operating-cost estimate. It is also narrower than the redesigned fund's new L role, which now backstops refunds and tax replacement; the redesign specification itself acknowledges the departure.
- **GOV §6.2 (Allocator; read):** the Allocator acts after “refund obligations, closure bond facility commitments, and operating costs are met”. It specifies a single-person recommendation role, but gives no staffing, remuneration or annual cost estimate.
- **GOV §6.3 (Custodian; read):** “The operating budget is drawn from surplus above the floor”. This describes the funding source and an automatic contraction in resources as the fund weakens, not the budget's size. It also says the UK Bank of England is a possible host institution, while a dedicated body ties its survival more tightly to the fund.
- **GOV §6.4 (Administrator; read):** the Administrator publishes system outputs on a fixed cycle and performs arithmetic consistency-confirmation rather than truth-discovery. No headcount, IT budget, unit cost or aggregate administration estimate is supplied in the passages inspected.
- **GOV.A:** not yet located/read. No claim about its contents.
- **GOV.B §E.1 (solvency floor; read):** the floor's denominator includes “refund obligations, active closure bond facility commitments ... and operating costs”. The ratio is a Phase One calibration parameter; this treats operating costs as a liability to be covered but does not quantify them.
- **GOV.B §G.7 (auction administration; read):** fees charged to the taxpayer should recover the actual administrative cost of the auction; the fee must not exceed cost, be a percentage penalty, or be unpublished. This is process-level cost recovery, not a fund-wide budget.
- **RATES §6 (read only in targeted search; full section not yet inspected):** the paper says the Labour Relief Reserve (LRR) has a recommended floor of “three years of government expenditure at the prevailing rate”. This is a reserve sizing rule, not evidence that the fund's own operating costs equal government expenditure. It conflicts with the redesigned L's role and size, which is now linked to the tax revenue it protects.

### Comparable fund and institution costs

- Norway Government Pension Fund Global: pending.
- New Zealand Superannuation Fund: pending.
- Alaska Permanent Fund: pending.
- UK pension scheme: pending.
- US FDIC operating budget: pending.

### Proposed form and range for `o`

Pending. Compare a share of fund assets, GDP, and gross refunds paid; give low, central and high values with sourced/estimated/guess labels.

## What I could not check

No comparator sources have yet been opened. The inbox branch is 26 commits ahead of and 102 commits behind current main (main read at `d461bbba`); this note is being added to the existing branch without rebasing or merging it.

## Suggested next step

Complete the source groups, distinguish observed figures from estimates and guesses, then revise this note with a bounded range for the annual operating-cost input.
