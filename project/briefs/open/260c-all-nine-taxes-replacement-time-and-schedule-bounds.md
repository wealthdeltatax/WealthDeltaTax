# 260: How long until all nine taxes are replaced, and how high must the taxes be to go faster

- **Status:** ready
- **Agent:** 2
- **Needs:** none
- **Length:** 3
- **Author/date:** K. Ogata with the guru, 2026-12-04
- **Depends on:** 246c (phase two), 255c, 252c, 237c
- **Read:** `results/phase-two/report.md` (the nine taxes at year 100: 39% replaced at x 5%, phase two 19%); `model-specs/swf-redesign.md` sections 6 and 8 (replacement, m, the nine base receipts b_k: the six 8.1% of GDP, income tax, NI and VAT about 21% in 2018-21); `model/model_v3/levers.json` and `model-specs/architecture.md` (the schedule family and the feasibility rule); `results/headline-corrected/report.md`

## Goal
Two author questions. (1) How long does it take, on average, to replace all nine taxes, the six phase-one taxes and income tax, NICs and VAT? (2) Are the schedule's bounds, the wealth-tax equivalent (the M2 cap of 2% of wealth a year) and the income-tax equivalent, set too low? Relax them and sweep, to show from the other end how high the taxes must be to meet a quicker replacement. 246c found only 39% of the nine replaced at year 100 (x 5%, m 0.1): phase two moves at m times x, 0.5% of each tax a year, and the nine are about 29% of GDP against total receipts of about 9%.

## Design
1. **Analytic bound first (a short table, no run):** the nine base receipts as % of GDP by year; the receipts needed to replace the six, the three, the nine; the years for phase two at m of 0.1, 0.2, 0.5, 1.0 and x of 2, 3, 5, 10 if fully funded (100 / (m x) after it opens); what wealth-tax equivalent (tax as a share of wealth, and of payers' wealth) and income-tax equivalent those receipts imply at the model's wealth over GDP (use the 1.1% and 2.1% growth cases and the corrected s of 255c). The author's own illustrative design (six in 10 years, income tax halved over 50 years, m 0.1) is a row.
2. **Model runs (200 paths, then 1,000 at the interesting points):** replacement time of the nine, **T(nine, 0.5), T(nine, 0.9), T(nine, 1.0)** and of the six, median, P10, P90 and the share of paths that never reach each within 100 years (P8, the stated marker `not_reached`), at x of 2, 3, 5, 10 by m of 0.1, 0.2, 0.5, 1.0, at no extra growth, 1.1% and 2.1% (both readings of 252c), with phase two opening as in the base. The mean the author asked for is the mean over the paths that reach; always report it beside the share that do not. If the model's horizon of 100 years cuts the answer, say so and give the analytic time beyond it; do not change the horizon.
3. **Find and relax the bounds (author, 2026-12-04: the bounds are the wealth-tax equivalent and the income-tax equivalent).** The wealth-tax equivalent bound is the feasibility constant `m2_cap_pct_per_year: 2.0` in `model-specs/outputs.yml` (A5, set 2026-11-18): the cap on M2, the revenue-weighted mean burden of a payer, net WDT as a share of the payer's wealth per year. Find its income-tax-equivalent counterpart (the burden against income, M3 or the M5 comparators; say exactly which quantity and where it is bounded, or that there is none), and every other bound on schedule strength: `m4a_floor_pct: 0` (non-payers lose nothing), `closure_share_pct: 75`, the schedule axes in `levers.json` (`tau_m` {0.5, 0.7, 0.9}, `tau_0` 0.04, `k_ln`, `threshold_ratio`), the cap of mu 1.111. For each: where it came from, whether it is a judgement or follows from arithmetic, and whether it binds on the schedules the screening uses (report the realised M2 and the income-tax equivalent of the 217c schedule by decade, so we see how close to the cap it runs). **Relax the equivalents and sweep:** the M2 cap at 2, 3, 4, 5, 6 and 8% a year (and the income-tax-equivalent bound at matching multiples), with `tau_0` of 0.04, 0.06, 0.08, 0.10 and `threshold_ratio` of 0.1, 0.25, 0.5, 1.0 at `tau_m` 0.9; for each point report the mean wealth-tax equivalent and mean income-tax equivalent that result, which schedules become feasible (the feasibility map OF1 and the named schedules S_low, S_central, S_high under each relaxed cap), the replacement time of the six and the nine, political success and fund failure, and the burden on the median payer. Say which bounds are binding for a faster replacement and which are not.
4. **The inverse problem:** for the targets (six in 20 years; nine in 50, 75 and 100 years), find the lowest schedule on the sweep that meets each at 75% success (or say none does), with its mean equivalents, at no extra growth, 1.1% and 2.1%. State plainly which targets need taxes the model cannot raise within its stated limits and what they would have to be.
5. Caveat the stylised parts: the model is not built for taxes much above its calibration; show where the results rest on that.
**Running it:** a driver that takes more than about 10 minutes does not run in your session. Start it on GitHub Actions with a workflow modelled on `.github/workflows/council-corrected.yml` (and its `-read` workflow to print the artifact in a log), write the run id as "started, not read", and end your chat (`AGENTS.md` Tests rule 2). The author restarts you when it is green. Nothing under `model/` changes unless the brief says so.

## Touches
`results/nine-taxes/` (script, tables, report, csv) and workflows under `.github/workflows/`. Nothing under `model/`; a bound that needs a model change is listed, not changed.

## Acceptance criteria
- The analytic table (step 1) and the T(six) and T(nine) results with the never-share, by x, m and growth.
- The bounds list with provenance (the M2 cap and the income-tax-equivalent counterpart first), the realised M2 of the 217c schedule against its cap, and the relaxed-cap sweep with both equivalents reported and the feasible schedules under each cap.
- The inverse table for the five targets at three growths.
- A plain answer to "how long for all nine, on average" with its conditions.

## Out of scope
Efficiency and growth effects of the replacement (261c); papers; the register; changing the horizon or the model.

## Report back
Change report as in `AGENTS.md`, with the Actions run ids.

## Progress (wdt-code, 2026-12-04)
- Branch `brief/260-nine-taxes`. Driver `results/nine-taxes/run.py`, tables `results/nine-taxes/tables.py`, workflows `nine-taxes.yml` and `nine-taxes-read.yml` (committed, pushed). Nothing under `model/`.
- Study run 47292378877: read; stage A finished (80 points x 3 seeds) but stage B stopped with `BaseError: a line at or above W_min has no income or liquid assets` at threshold ratio 0.1 (W_min 0.03 m is below decile D3, 0.038 m, which has no income or liquid-asset source), so only `run.log` was uploaded. Ratios 0.15, 0.25, 0.5 and 1.0 build. A ratio under about 0.13 is a bound of the model's base (a model change, listed here, not made). The sweep now uses 0.15 in place of 0.1, and the driver checks every ratio before stage A.
- **Study run 47327547359 (`nine-taxes study (260c)`, rerun of all stages, commit after the ratio change): started, not read.** Stages: A (217c schedule, x by m by growth, 1,000 paths, 3 seeds), B (schedule sweep, 200 paths), C (winners at 1,000 paths), D (feasibility under caps 2, 3, 4, 5, 6, 8).
- Bounds found so far (provenance for the report): M2 cap `m2_cap_pct_per_year` 2.0 (A5, manifest 2026-11-18, `architecture.md` section 8.1; a post-hoc filter in the choice rule, not a model input); income-tax-equivalent counterpart is M2b (net WDT over payer income, `metrics.md`), reported as shares above 5, 10 and 20%, with no bound; `m4a_floor_pct` 0 and `closure_share_pct` 75 (same A5 row); `levers.json` axes (`architecture.md` 3.3, section 9 item 5, proposed, centred on v2 `logistic_ln_ref`); cap of mu 1.111 (`decisions.md` line 740, unchanged, not found as a code constant).
- Next (author restarts when the run is green): set `RUN_ID` in `nine-taxes-read.yml`, push, decode and check sha256, write `results/nine-taxes/report.md`, change report, doc checks, PR via `gh api`, `standard-checks` id.
