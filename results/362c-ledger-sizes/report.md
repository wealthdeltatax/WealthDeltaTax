# Sizes of ledger rows N10, N12, N15, N17, N19, N22, N31 (362c, rerun by 366c)

Measured differences only; whether a row is conservative or generous is the author's judgement. The figures below replace those of 362c, which were wrong (section "The 362c mismatch"). Setting: the headline's grounded case (359c reference pace x 10, N1 tranche levy, household arm, six and nine taxes), situations (a) 1.1% and (b) 2.1% growth, 1,000 paths, seed 20261118, 300 years. Each row is the default run against the run with the row switched off or neutral, on the same paths. Run 48777409346, brief 366c, commit e217bd6a. Full tables: `tables.md`; raw: `sizes.json`. Completion years in the table are calendar years from launch (the headline's reading); 359c counts years from the start of replacement (median start year 8).

## The default reproduces 359c

Run 48777409346's default cells against `pace_map_tranche.csv` x 10, N1 (the mean of seeds 20261118 and 20261125; this run is one seed), years counted from the start of replacement as 359c does:

| measure | (a) this run | (a) 359c | (b) this run | (b) 359c |
|---|---|---|---|---|
| six median, years | 88.0 | 87.5 | 70.0 | 70.0 |
| nine median, years | 214.0 | 213.0 | 186.5 | 186.0 |
| six never finish, % | 0.9 | 0.9 | 0.0 | 0.0 |
| nine never finish, % | 15.3 | 17.1 | 0.0 | 0.1 |
| political failure, % | 16.5 | 18.1 | 0.7 | 0.8 |
| government-draw paths, % | 1.4 | 6.7 | 0.3 | 2.8 |

Everything reproduces within the stated bounds (medians 5 years, shares 3 points in (a) and 1.5 in (b)) except the government-draw share, which is reported and did not gate the run. It is lower in this run in both situations. The likely cause, not tested: the headline point sets the government's running-cost rule (`gov=GOV_POINT`, author 2026-12-08) and 359c's map did not. A guru question: does the draw share need the same setting to be compared.

## Measured differences (switched off minus default)

| Row | Switch | Political failure (a / b) | Six median year (a / b) | Nine median year (a / b) | Nine never finish (a / b) | Paths with borrowing (a / b) | Payer share year 30 (a / b) |
|---|---|---|---|---|---|---|---|
| N10 wealth scale | I-D4a draw = centre | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 |
| N10 payer loss | I-D5a = 0 (factor 0.88 to 1) | -6.1 pt / -0.5 pt | +1 / +2 | +3 / +2 | -6.2 pt / 0.0 | -0.4 pt / +0.1 pt | +0.9 pt / 0.0 |
| N22 tail pension ceiling | ceiling off | +3.3 pt / +2.3 pt | -1 / +1 | -2 / +1 | +3.0 pt / +0.1 pt | -0.1 pt / -0.2 pt | -1.8 pt / -0.4 pt |

Default levels: political failure 16.5% (a), 0.7% (b); six median 96 (a), 78 (b) and nine median 222 (a), 194 (b) calendar years; nine never finish 15.3% (a), 0.0% (b); borrowing paths 1.4% (a), 0.3% (b); payer share year 30 54.0% (a), 62.4% (b). The six never finish in 0.9% of paths in (a) and in none in (b); N10 payer loss moves it by -0.4 pt and N22 by +0.4 pt in (a).

Direction of each as a measured effect on the headline, not a judgement: removing the N10 payer loss lowers political failure and the nine's never-finish share, and moves the completion years 1 to 3 years later; the assumption therefore raises failure and shortens the time to completion in this setting. Removing the N22 ceiling raises political failure and the nine's never-finish share in both situations, and moves completion years by 1 to 2 years in either direction; the assumption therefore lowers failure. The N10 wealth scale is neutral at this point: the headline does not sample I-D4a, so the factor is 1 on every path.

## Rows with no switch

- **N12** (route-unit rescale): on the default run, after a settlement or draw 0.157% of line-years are rescaled in (a) and 0.227% in (b), with a mean absolute rescale of 1.55 and 1.00; at a phase opening 0.333% of line-years with a mean absolute rescale of 0.26 in both. No off position without a model change; the counters are the measure.
- **N15** (D1 liquid floor): static. W_min at the headline threshold is 0.15 bn; D1 to D3 hold 0.0027, 0.0151 and 0.0376 bn, all below it, so the floor does not bind there; liquid assets are not available at that point.
- **N17** (refund to net financial): not measured. No switch and no counter; a counter in the arm is a model change, out of scope.
- **N19** (return sample filter): static. 150 rows (1870 to 2019), 149 consecutive pairs, 117 kept, 32 dropped for a missing value, 0 for non-consecutive. Kept sample: arithmetic mean 4.74%, geometric 4.42%, sd 8.22%, lag-1 0.303, n_eff 62.6. The filter has no off position; the dropped share (21% of pairs) is the closest bound.
- **N31** (green levy base clip): not measured. No off position; the two-tier green schedule is used only in the static M5 comparison, outside the headline measures.

## Meta fields (default run, `meta.ledger`)

N10 wealth scale 1 / 1 / 1 (mean, min, max); payer factor 0.88 on every path; N12 as above; N13 `income_scale` 1.3732686993201337. The passthrough into the headline's `point.json` still waits for 288c PR 141 (`results/292c-headline/run.py`); this study builds the fields through `final_run.ledger_meta`.

## The 362c mismatch (kept for the record)

362c's study imported the headline driver in its dry mode, which sets the council's horizon (`cs.ARGS.horizon`) to 30, and reset only the driver's own `H` to 300. The council's context draws its paths at `ARGS.horizon` and `core` runs that many years, so every cell ran 300-year logic on 30-year paths. Its default read 1.0% political failure in (a) (this run: 16.5%) and "never complete" for the six and the nine (this run: medians 96 and 222 years). Its seven sizes were therefore wrong: for example N22's political failure +0.3 pt (a) and +1.1 pt (b) are now +3.3 and +2.3, N10 payer loss's -0.1 pt (a) is now -6.1, and N12's phase-opening share 3.333% is now 0.333% (it was ten times higher over 30 years than over 300). Fixed in 366c by resetting `HM.cs.ARGS.horizon` and clearing the context cache after the import. Two earlier 366c runs also stopped, both at the reproduction check or before it: 48774722885 compared calendar years with 359c's years from the start of replacement (the medians were 8 to 9 years later, the shares matched); 48776012631 failed at start on a repeated keyword argument in `run.py` (my edit).
