# 362c: sizes of ledger rows N10, N12, N15, N17, N19, N22, N31

Measured differences only; whether a row is conservative or generous is the author's judgement. Setting: the headline's grounded case (359c reference pace x 10, N1 tranche levy, household arm, six and nine taxes), situations (a) 1.1% and (b) 2.1% growth, 1,000 paths, seed 20261118, 300 years. Each row is the default run against the run with the row switched off or neutral. Full tables: `tables.md`; raw: `sizes.json`. Run 48735690006 on commit 8c94af85.

**Completion years.** At this setting the six and the nine never complete within 300 years on any path (never-share 100%) in the default and in every variant, so the effect on the six and nine completion years is nil by construction and not a measured shift. The effects below are on political failure, borrowing and payer share.

| Row | Switch | Political failure (a / b) | Paths with borrowing (a / b) | Payer share year 30 (a / b) | Direction of the measured shift |
|---|---|---|---|---|---|
| N10 wealth scale | I-D4a draw = centre | 0 / 0 | 0 / 0 | 0 / 0 | none: the factor is 1 on every path (the point does not sample I-D4a) |
| N10 payer loss | I-D5a = 0 (factor 0.88 to 1) | -0.1 pt / 0.0 | 0.0 / +0.1 pt | +0.9 pt / 0.0 | removing the loss lowers failure slightly and raises payer share in (a); so the loss makes the headline worse in (a), neutral in (b) |
| N22 tail pension ceiling | ceiling off | +0.3 pt / +1.1 pt | 0.0 / -0.2 pt | -1.8 pt / -0.4 pt | removing the ceiling raises failure and lowers payer share: the ceiling improves the headline in both |

Default levels: political failure 1.0% (a), 0.1% (b); borrowing 0.0% (a), 0.3% (b); payer share year 30 54.0% (a), 62.4% (b). Differences of 0.1 pt are inside the sampling noise of 1,000 paths (one path = 0.1 pt).

## Rows with no switch

- **N12** (route-unit rescale): counters on the default run, identical in both situations. After a settlement or draw: 0.000% of line-years rescaled. At a phase opening: 3.333% of line-years, mean absolute rescale 0.26. No off position without a model change, so no size on the headline measures; the counters are the measure.
- **N15** (D1 liquid floor): static. W_min at the headline threshold is 0.15 bn (£150k); the D1 to D3 lines hold 0.0027, 0.0151 and 0.0376 bn. All are below W_min, so the floor does not bind there and the row is neutral at the headline threshold (liquid assets are not available at that point).
- **N17** (refund to net financial): not measured. No switch and no counter; counting needs a counter in the arm, which is a model change and out of scope.
- **N19** (return sample filter): static. 150 rows (1870 to 2019), 149 consecutive pairs, 117 kept, 32 dropped for a missing value, 0 for non-consecutive. Kept sample: arithmetic mean 4.74%, geometric 4.42%, sd 8.22%, lag-1 0.303, n_eff 62.6. Without the filter the missing values cannot be used, so there is no off position; the dropped share (21% of pairs) is the closest bound.
- **N31** (green levy base clip): not measured. No off position; the two-tier green schedule is used only in the static M5 comparison, outside the headline measures.

## Meta fields (default run, `meta.ledger`)

N10 wealth scale 1 / 1 / 1 (mean, min, max); payer factor 0.88 on every path; N12 as above; N13 `income_scale` 1.3732686993201337. The passthrough into the headline's `point.json` waits for 288c PR 141 (`results/headline/run.py`); this study builds the fields through `final_run.ledger_meta` itself.
