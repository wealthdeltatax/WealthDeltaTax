---
id: OA-20261220-12
type: discussion
question: What is promising, concerning, and most likely to be learned from the Run 11 confirmation design?
in-reply-to: 442c
supersedes: none
repo-commit: efbd0ec
sources: `project/briefs/open/442c-run-11-the-confirmation-run-provisional.md` (main, read 2026-12-20); `results/442c-run11/change-list.md` (code/442c-run11, read 2026-12-20); `project/progress/442c.md` (code/442c-run11, read 2026-12-20)
verified: read-only
confidence: medium
status: new
---

## Answer

Run 11 is a strong confirmation and reporting exercise, but it is not yet a new independent validation of the WDT's real-world viability. Its strongest feature is the separation of baseline results from labelled sensitivities, plus a much better per-path export and explicit fund-scale reporting. The most likely outcome is that the principal Run 10 headlines remain numerically stable, because the S1 read finds no material input refresh on main; the more interesting new information is likely to be the 15-phase death-calendar comparison, the assessment-window trade-off, and the distribution of fund size relative to GDP and the break-even fund. These are expectations, not results.

## Evidence

### What is promising

- The brief says Run 11 repeats the Run 10 design on defensible current inputs, with no significant model change. S1 finds that the receipts pack (16 lines, 2025-26 outturn), the stored counts and relevant range checks were already in place before Run 10. The change-list therefore expects the paired base comparison to be zero, with the digit-reproduction check as the key test. This is a useful control against unexplained model drift. [`results/442c-run11/change-list.md`, sections 0 and 2]
- The 15-phase arm directly addresses a known calendar sensitivity. The brief records that 446c's A0 cell at a 3.5% return showed breach rates falling from 2.33% to 0.17% in situation b, and from 1.73% to 0.07% in situation a, when moving from 10 to 15 phases. Those were one-seed stress results, not a general estimate. Run 11's wider arm can establish whether this sensitivity persists on the headline grid. [`442c`, R4; `change-list.md`, Q5]
- The fund-size reporting is a material improvement: values at years 30, 50, 100, 200, 300 and peak; GDP and break-even-fund multiples; threshold shares; no threshold selected by the model. This allows the author to distinguish a fund that meets the refund promise from one whose scale may be implausible. [`442c`, R3; `change-list.md`, section 4]
- The assessment-window arm is appropriately kept outside the baseline. Earlier work found a present-value cost linked to fund return and mean delay, alongside lower peak refund demand in tested crashes. Run 11 can make that trade-off more comparable without pretending that one-seed stress testing establishes universal crash protection. [`442c`, item 10; `change-list.md`, Q3]
- The proposed CSV and JSON manifest, including typed axes, exact separate success flags, paired Run 10 values and explicit unknown regions outside the grid, should make the evidence much easier to inspect and reuse. [`442c`, R2]

### What is concerning

- The confirmation remains provisional on source provenance. S1 reports 308 hashed-verified, 194 reader-verified, 264 mismatches, 10 unreachable, 11 not found and 203 not checked. A mismatch is not automatically an incorrect model input, and S1 says no externally sourced model input was shown wrong; nevertheless, Run 11 does not incorporate the later source rulings. Run 12 is intended to use conformed sources. [`change-list.md`, sections 2 and 3; `442c`, item 12 and Start rule]
- The beneficiary/block studies 434c, 443c, 444c, 445c and 448c are not in the principal arm C context. S1 proposes labelling them rather than rerunning them, because their council/receipts-scale context differs and the solved scales are not available. That is defensible, but the report must not imply these are directly comparable to the main fund-viability headline. [`change-list.md`, Q4 and section 3]
- R1 cannot produce true individual-payer percentiles. The model has 14 wealth lines and weighted household/income groupings; the proposed percentiles are across modelled lines and paths, not within-line individual taxpayers. This is a useful aggregate burden statistic, but its label must make the limitation unmistakable. The income-percentage series also needs the compatible line-by-decile joint. [`change-list.md`, section 4]
- The full design is estimated at about 2,520 cell-seeds and 40 runner-hours, potentially 43 hours with extra pace coverage. This is a meaningful compute cost; extra arms should be justified by a clear decision they inform. [`change-list.md`, section 5]

### Expected findings (hypotheses, not forecasts)

1. **Base replication:** I expect exact or near-exact digit reproduction when changes are switched off, followed by essentially unchanged Run 10 baseline headlines. If this fails, it is the most important result of Run 11: the paired comparison is no longer clean and the cause needs to be found before interpreting new arms.
2. **Death phases:** I expect the 15-phase arm to reduce or smooth some low-return breach results, particularly the 3.5% cases, while having much smaller effects at 4.74% and 5.5%. The earlier 446c one-seed result motivates this, but does not guarantee it.
3. **Fund size:** I expect the new table to be more revealing than a single headline fund/GDP ratio. It may show a wide distribution across paths and horizons, potentially with a manageable median but a substantial upper tail. This is exactly why the 5th/50th/95th percentiles and threshold shares matter.
4. **Assessment windows:** I expect lower peak refund demands in the tested crash shapes, at a present-value cost that rises with the fund return and mean delay. The one-seed crash evidence should remain explicitly labelled.
5. **Beneficiary block and incidence:** I expect the previously reported block pattern and modest incidence sensitivity to remain as reported, but I would not infer that the block is proven under the main fund/council context. The context mismatch remains a limitation.

## What I could not check

- S1 is awaiting the guru's approval and answers to Q1-Q8. The progress file says no simulation has started and no model change has been made.
- PR 271 contains the read-only S1 change list; its standard checks passed, but that is not evidence that the Run 11 simulation or its substantive outputs are correct.
- I did not independently reproduce the numerical results from the prior studies or inspect the underlying simulation arrays.

## Suggested next step

The guru should resolve Q1-Q8 explicitly, particularly the full-grid rerun choice, the 15-phase arm's scope, and the context treatment for the beneficiary studies. Then proceed through the digit-identity check before committing to the full simulation. Treat the fund-size distribution and the 15-phase comparison as the two most decision-relevant new outputs.
