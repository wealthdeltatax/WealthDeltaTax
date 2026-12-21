# 472c: Run 11, the cumulative burden statistic (R1 extension)

- **Status:** done; PR 278 merged and retired 2026-12-21; two cumulative columns in export/r1.csv.gz (old columns reproduce to the digit, 18,720 pairs)
- **Agent:** 2
- **Needs:** none
- **Length:** 2
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-20
- **Depends on:** 442c (retired); 466c (retired)
- **Read:** `project/inbox/from-openai/OA-20261220-15-cumulative-r1-burden.md`; `results/442c-run11/measures.py` (`burden_stats`, `r1_rows`), `run.py` (the R1 wrapper), `design.md`, `report.md` prediction 5

## Goal
Add to run 11's R1 (the burden by household line) the cumulative statistic: per line and path, `100 * sum(net[t]) / mean(w0[t])` over years 1 to 30 and over 31 to 100, net including refunds (negative), zero-wealth years kept in the mean, a window with zero average wealth reported missing, weighted and pooled across the 14 lines as the existing R1. Names `net_cumulative_wealth_m1_30` and `net_cumulative_wealth_m31_100`. Label it a cumulative-period ratio, not an annual rate; keep every existing R1 statistic. Reporting only: nothing under `model/` changes.

## Design
The household arrays are not kept, so the base R1 jobs are re-extracted (arms and paces where R1 is extracted: 10, 30, 100, the base stage only), with the same seeds and settings. Early check: the existing R1 columns reproduce run 11's `r1.csv.gz` to the digit; stop on any difference. Then add the two columns to `export/r1.csv.gz` and the manifest and a short section to the run 11 report with the two figures at the usual percentiles next to the annual ones (prediction 5).

## Stages
S1: the code change and a dry run (read, stop for the guru). S2: the re-extraction, the export, the report section. Manual mode.

## Done when
Digit check passed on the old columns; the new columns in the export; the report section written; tests and `standard-checks` green.

## Out of scope
Any model change; other arms; the chart series.

## Order (author, 2026-12-20 23:55)
451c is on hold and now waits for this brief (451c Needs 472c), so the driver paths are unchanged while this runs.
