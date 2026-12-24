# Run 8: the headline baseline run, 288c (full size, chunk 1000)

- Run: [48854526971](https://github.com/wealthdeltatax/WealthDeltaTax/actions/runs/48854526971) "code 288c headline study (chunk 1000, 4 parts)", branch `code/288-run`, commit `26d53309`, 2026-12-11 19:06 to 21:13 UTC. Dispatched by workflow dispatch on the author's word (no `[run]` token). Four parts of 109 to 126 minutes on 3 workers, merge, publish.
- Full files (fan 24 MB, flows 9 MB, ribbons, m17, m2_reading, completion, shortfall_fan): branch `results/288c-48854526971-chunk-1000`, folder `results-out/headline-results-1000/` (one orphan commit, files only). Kept here: `tables.md`, `headline.json`, `run-info.json`, `point.json`, `point_record.json`, `levers.csv`, `cube.csv`.
- Setting: both situations; x 5, 10, 20, 30 by levy N1, N2, N3 (grid cells 1,000 paths, 3 seeds); the point (x 10, N1) 10,000 paths, seed 20261118; `line_anchor` external, `line_growth` cohort, backstop unlimited, `pace_carry` on (one ribbon row off), `incidence_scope` nine, fund A2 s 6 cap flag off (a labelled choice), effects zero, horizon 300. Completion times are **calendar years from launch**; years from the start of replacement (first replacement year 8 at the point) are in `headline.json` `from_start`.
- Acceptance (tables.md section 0b): 614 jobs, 32 of 32 cases, flow identities failed in none (stock identity exact, residual at float rounding), second point read back, contract files read back, `failed` empty, no lost effect signs.
- **The byte-identity pair (obtained on the third attempt, 2026-12-12):** chunk 2000 on one worker over 12 parts, run [48881889432](https://github.com/wealthdeltatax/WealthDeltaTax/actions/runs/48881889432) (commit `4b600f38`, all 12 parts, merge and publish green; branch `results/288c-48881889432-chunk-2000`), against this run (chunk 1000, 4 parts). Compared by the run's read-only `identity` job, the commit column and the chunk key masked: **`fan.csv`, `ribbons.csv`, `cube.csv`, `levers.csv`, `m17.csv`, `m2_reading.csv`, `completion.csv`, `shortfall_fan.csv` and `headline.json` are byte for byte identical** (the point's own `point.json`, `point_record.json` and `tables.md` differ only in the commit, chunk size and part count text). **`flows.csv` is not byte-identical:** 6 of 153,600 rows differ in the last printed digit (largest 1.0e-9 of a flow near 184% of GDP, relative 5e-12): a mean of chunk means summed in a different order, float rounding, not a different result. So the pair holds to rounding in one file, and exactly in nine. The earlier attempts (chunk 5000 twice, chunk 2000 with 2 workers) lost every runner (memory); the cause of the one-worker success is the memory per job.
- Levers in and open: in: the settings above, `pace_carry`, `fund_cost` (the fund A2 s 6, cost rule own), `levy` tranche N1 to N3. Open: the cap (`fund_cap` replace rows say "cap fails at every setting tested (361c)"), the reactive council (364c), the 359c base fund against the headline fund (the draw share differs by the fund).

## Status of the headline numbers
All **provisional** (the guru decides which become settled; the chunking reproduces, the seeds do not yet: one seed for the point (10,000 paths), three seeds for the ribbons and cube cells, a labelled fund choice (A2 s 6) and an assumed running cost row (I-D8m).

## Statements for the first paper (each with its row; intervals are binomial 95% at the path count unless said)
1. At the reference (x 10, N1), situation (a), the council retires the six in a median 95 calendar years (P10 78, P90 120; 87 from the start of replacement, P10 70, P90 112) and the nine in a median 222 (196 to 255); 0.7% of paths never finish the six and 15.1% never finish the nine within 300 years. Row: `point.json`, `headline.json` point a.
2. Same, situation (b): six 78 (72 to 89), nine 195 (180 to 217); the nine never finishes in 0.04% of paths.
3. Political failure (a pause: the replaced revenue not raised in some year) at the reference: 16.5% of paths in (a) (95% 15.8 to 17.2), 1.2% in (b) (1.0 to 1.4). Failure by year 100 is 0.8% (a) and 0.3% (b); almost all of it comes after year 100.
4. The pace decides most of it: failure in (a), N1, at x 5, 10, 20, 30 is 1.5%, 16.5%, 64.1%, 84.0%; with N3 5.9% at x 10 and 42.2% at x 20. In (b), N1: 0.3, 1.2, 43.1, 71.1. Grid cells have 3,000 paths: about 1.5 points of sampling error.
5. When a failure happens it is not shallow: in (a) the worst annual gap, over all paths, has P90 14.4% of GDP and P95 21.4% (so among the 16.5% failing paths the median worst gap is roughly 14 to 21% of GDP); the mean over the worst 5% of paths is 26.5% of GDP; the first breach comes late (P10 of all paths 186, i.e. most failing paths breach after year 100). In (b) the expected shortfall is 3.5% of GDP.
6. The fund stock is unbounded where replacement is slow: median 180% of GDP at year 25, 1,730% at year 100 and 186,520% at year 300 in (a) (P10 to P90 at year 100: 380 to 7,659%); in (b) 243%, 2,999%, 469,977%. A stress of the rule, not a forecast.
7. No unpaid refunds at the reference (0 of 10,000 paths in both situations); a government draw in 1.0% of paths (a) and 0.07% (b) under this fund (A2 s 6), which is not the 359c base fund (6.7% and 2.8%).
8. The net effective rate of the first 30 years, overall band, median path: 1.48% of wealth a year in life against 21.5% with death (14.5 times); the cash-flow reading is in `m2_reading.csv`. Never shown unlabelled.
9. Payers: 53.5% (a) and 61.0% (b) of households at year 30.
A statement that fails is not in this list; the failures are below.

## The predictions (`results/292c-headline/predictions.md`, written before the run was read): held or failed
| # | Verdict | Number |
|---|---|---|
| P1 | held | (a) 16.51% (band 14.5 to 18.5); (b) 1.22% (inside 0.3 to 1.3, **outside the stated interval 0.5 to 0.9**: a near miss) |
| P2 | held | six 95 / 78, nine 222 / 195 (predicted 96 / 78, 222 / 194); nine never 15.1% / 0.04%; six never 0.7% / 0 |
| P3 | held | draw 0.98% (a), 0.07% (b) (predicted 1.4, 0.3; falsifier above 3%); payer share at year 30 53.5, 61.0 (predicted 54.0, 62.4) |
| P4 | held | (a) N1 1.5, 16.5, 64.1, 84.0 (x 5 above the predicted "below 1%" but below the 3% falsifier); N3 0.9, 5.9, 42.2, 67.7 |
| P5 | held | (b) N1 0.3, 1.2, 43.1, 71.1; N3 0.3, 0.6, 25.0, 53.8; (b) never above (a) |
| P6 | held | monotone in x and N in every row and both situations (ties at x 5 in (b), no reversal) |
| P7 | **failed on level**, held on structure | x 5, N1, (a): the shortfall flag is 1.46% at 1e-9 against 0.63% at 0.1% of GDP (a factor 2.3, not several; predicted a 1e-9 share near 25%); unpaid refund 0% at every tier |
| P8 | held | nine never, (a) N1: 100%, 15.1%, 48.3%, 62.4% at x 5, 10, 20, 30 |
| P9 | held | fund stock 1,730% at year 100 (above 1,000%); 180% at year 25 (above 100%); at x 30 N1 (a) year 100: 29% (near zero by comparison, not zero) |
| P10 | held on failure, not exactly on L | the `replace` and `replace_safe` rows: political failure P10 above 0 at year 300 (over 90% of paths) in both situations; fund stock median 23% (a) and 50% (b) of GDP, not 0 |
| P11 | **failed** (the largest surprise, item 5 of the list) | the median worst gap among failing paths is roughly 14 to 21% of GDP, not below 0.5%; expected shortfall 26.5% of GDP. The failure share does **not** overstate the severity here. See the caveat below |
| P12 | held | first-breach: at x 10, N1 (a) most failing paths breach after year 100 (P10 of all paths 186); x 30, N1 (a) median 81 (above year 20) |
| P13 | held | year-100 failure 0.8% against 16.5% at year 300 (5% of it) |
| P14 | held | 14.5 times (21.47 against 1.48, window 1 to 30, overall) |
| P15 | **not assessed** | the ribbons carry quantiles across paths, not failure shares, so the ledger-size ranking cannot be read from the contract files; needs a failure-share column per ribbon row |
| P16 | held (coarse grid) | carry off: the six share at the median path is 0.033 against 0.035 at year 25 and 0.181 against 0.183 at year 50 (a); 0.058 against 0.059 and 0.289 against 0.291 (b); failure quantiles unchanged. The ribbon year grid is 25, 50, 100, 300, so "median year" cannot be read to a year |
| P17 | partly | flow identities exact (held); borrowing never counted as revenue (held by construction, no test on this run); the 1,000 and 5,000 byte comparison **not done** (see above); `incidence_scope six` default unchanged: not tested on this run |

Surprises from the list: item 5 happened (a median failing gap far above 1% of GDP). Items 1 to 4 and 6 did not. **Caveat on P11, for the guru:** the severity measure is the model's unmet replaced revenue; at x 30 its P90 and P95 sit on one value (31.46% of GDP), which looks like a ceiling (the whole retired revenue) and not a graded gap. Whether a failing year raises nothing at all (so the gap is the whole retired tax) is for the guru to read in the model before the statement 5 is used.

## Reproduction against 359c (full-mode check, run 48774666899)
Counted from the start of replacement the point matches 359c: (a) six 87 (70 to 112) against 87.5 (70 to 110); nine 214 against 213; (b) six 71 against 70; nine 187 against 186. The 8-year gap in the earlier check was the counting convention only.

## Guru read of P11 and the byte-identity pair (2026-12-12)
- **P11:** the prediction mistook the measure. `unmet` is the revenue of taxes already cut (`D`, the revenue already replaced, `replacement.py` `demand`) less what cash and the fund L can pay in the year (`waterfall.py` `replace`), so it scales with how much was retired when the fund ran dry; its ceiling is all the retired revenue (31.46% of GDP at x 30 with the six retired). The cuts are funded from released surplus, so by the code they should stop after a breach, but this was not traced in a run. The model has no reinstatement of the cut taxes, so the gap persists each year: the worst gap over 300 years is the unreactive baseline's consequence, not a graded shortfall. Statement 5 must carry that caveat, and 364c (the reactive council) is where the response is tested.
- **Identity pair:** the author accepted `flows.csv` to rounding (6 of 153,600 rows, at most 1e-9) for run 8; 380c makes the flow means order-independent for the next run. Labels settled: the chunking invariance and the reproduction of 359c (counted from the start of replacement). Everything else stays provisional.
- **Runner losses:** `runner-losses.md`.
