# Findings digest: what the model says so far

Brief 406w, stage 1, 2026-12-13. This page holds the present state of the findings; the papers are not being updated. It is not a forecast, and no policy setting is chosen. Every number is copied from the file named with it. All of run 8's numbers are provisional.

**Terms.** Source: `model-specs/limitations.md`, `results/proactive-council/report.md`, `results/failure-archetypes/report.md`, `results/fund-size/report.md`.
- Situations (a) and (b): wealth growth of 1.1 and 2.1 points over GDP. They are never pooled.
- x: the pace, the share of a retired tax's original receipts removed each year, in %. N1, N2, N3: corporate levy tranches of rising size.
- D: the replaced revenue. L: the fund's long reserve. Runway: years that L covers the gap between D and the cash paid.
- Unreactive council: retires at a fixed pace and never reverses. Proactive council: moves the pace with the runway and can reinstate retired taxes.
- Breach: replaced revenue not raised, above 0.01% of GDP, in some year.

## 1. What is replaced, and how long it takes

**The revenue.** Basis: OBR October 2026 outturn, National Accounts. The nine taxes are 30.958% of GDP, the six of phase 1 7.701%, income tax and NICs 17.384%. Run 8 used the older pack, at 31.46% for the nine; the later studies take run 8's settings and their reports do not state a vintage. On the current-system comparison the vintage moves the median largest gap by at most 0.39 pp of GDP across 216 cells. Source: `results/current-system-comparator/report-378.md`, `results/final-run/2026-12-11-run8/run-record.md`.

**Time to retire.** Basis: run 8, x 10, N1, unreactive, 10,000 paths, seed 20261118, 300 years, 31.46% pack; calendar years from launch, median (P10 to P90). Source: `results/final-run/2026-12-11-run8/run-record.md`.

| situation | the six | the nine |
|---|---|---|
| (a) | 95 (78 to 120) | 222 (196 to 255) |
| (b) | 78 (72 to 89) | 195 (180 to 217) |

**The wealth base.** The run starts at household wealth of 5.65 x GDP, not the register's 6.14. The base is taken after a 12% launch loss on the payer lines, with a 5% top-wealth add-on. Read every "L against household wealth" figure against this post-loss base (the author's ruling). Source: `results/wealth-reconcile/report.md`, `project/decisions.md`.

**Not yet read:** the pack's remaining old lines (block 8).

## 2. Where the money comes from over time

Basis: x 10, N1, unreactive, 1,000 paths, seed 20261118, 300 years, fixed 4.74% fund return. Source: `results/funding-decomposition/report.md`.

The wealth-tax take does not carry the replaced revenue for long; the fund's net income does.

| | (a) | (b) |
|---|---|---|
| Take, % of GDP, years 1-10 | 4.21 | 5.64 |
| Take, % of GDP, years 101-200 | 1.94 | 12.68 |
| Take, % of GDP, years 201-300 | 1.63 | 5.95 |
| Take as a share of D, years 91-100 | 32% | 89% |
| Take as a share of D, years 191-200 | 5% | 26% |
| L at year 100, % of GDP | 1,810 | 3,140 |

In (a) the take falls although payers' wealth over GDP rises from 5.05 to 16.98 x. In (b) it rises until about year 200 and then falls. The net settlement, the net take over the gross rate times gain, falls in both; its cause inside the model has not been traced. In (a) fund net income turns positive at about year 61-70 and carries 97% of D in years 91-100 and 213% in years 191-200 (the excess builds L). In (b) it turns positive at about year 81-90. So the result rests on the fund's return at a very large L (block 6).

**Not yet read:** other seeds, other levies and the proactive council.

## 3. Failure

**Definitions.** Failure is read on three axes: severity (the largest annual gap), persistence (years in breach) and the lowest runway from year 50. The political-failure share, the 1e-9 fund flag and "never finishes" are retired. Source: `results/failure-archetypes/report.md`, `project/decisions.md`.

**At the reference.** Basis: run 8's point, x 10, N1, unreactive, 10,000 paths, seed 20261118; shares of all paths, %. Source: `results/failure-archetypes/report.md`, `results/final-run/2026-12-12-selected-bracket/report.md`.

| | (a) | (b) |
|---|---|---|
| Ever breach | 15.86 | 0.90 |
| Largest gap 20% of GDP or more | 5.9 | 0.4 |
| 100 years or more in breach | 9.7 | 0.0 |
| Lowest runway under 5 years | 15.9 | 1.4 |

**The shape of a failure** (same basis, (a)). It is a slow drain. L peaks around year 100 to 120. Of 1,586 breaching paths, 1,432 first breach after year 100 and are still in breach at year 300. The runway falls under 30, 20, 10 and 5 years a median 36, 23, 10 and 4 years before the first breach, so it works as a warning. Source: `results/failure-archetypes/report.md`.

**Pace and levy decide most of it.** Basis: unreactive, fixed end threshold £150,000, three seeds, 3,000 paths a cell; share of paths that breach, %. Source: `results/threshold-grid/report.md`.

| x | 5 | 10 | 20 | 30 |
|---|---|---|---|---|
| (a), N1 | 0.4 | 15.4 | 63.6 | 83.9 |
| (b), N1 | 0.0 | 0.7 | 42.6 | 71.9 |

In (a), a larger levy lowers the breach share: at x 10, 8.1 at N2 and 5.0 at N3; at x 20, 51.3 and 41.3.

**Economic effects, as a bracket.** Illustrative scenarios of the author's judgement move the (a) breach share from 15.86% to 13.30% (upside) and 17.78% (adverse), with the same kind of failure. Basis: run 8's point. Source: `results/final-run/2026-12-12-selected-bracket/report.md`.

## 4. The councils

**Not yet read.** This block waits on the multi-instrument council study (399c). The proactive pace control and the threshold as a second control are reported in `results/proactive-council/report.md` and `results/proactive-council-threshold/report.md`; blocks 5 and 6 quote proactive results where they bear on fund size and return.

## 5. Fund size and caps

**Uncapped size.** Basis: x 10 unless stated, N1, unreactive, 1,000 paths, seed 20261118. Source: `results/fund-size/report.md`.

L grows because its return compounds: a median 4.77% a year against GDP growth of 1.57%. In (a) the median path's L reaches 100% of GDP at year 16 and 1,000% at year 76. Median L at year 100 in (a) is 2,159, 1,810, 616 and 30% of GDP at x 5, 10, 20 and 30. At x 10 in (a), L is 80% of household wealth at year 50 and 268% at year 100. No size threshold is set.

**Caps.** Basis: N1, 1,000 paths, seed 20261118, 300 years; the excess over the cap is released as faster replacement; proactive council at its base control, lag 1. Source: `results/fund-cap-council/report.md`.

Under the unreactive council every cap from 0.5 to 5 x GDP breaks: 99.7 to 100% of paths breach and the fund is spent. Under the proactive council, share of paths that ever breach, %:

| cap, x GDP | none | 0.5 | 1 | 2 | 3 | 5 |
|---|---|---|---|---|---|---|
| (a), x 10 | 0.5 | 99.5 | 97.5 | 95.1 | 89.6 | 69.5 |
| (a), x 20 | 0.2 | 96.7 | 87.6 | 42.9 | 13.8 | 2.7 |
| (b), x 10 | 0.0 | 100 | 100 | 98.4 | 91.5 | 72.5 |
| (b), x 20 | 0.5 | 100 | 98.7 | 62.8 | 25.2 | 6.1 |

A cap of 5 x GDP stays near the uncapped rate only at x 20, and at a price: in (a), x 20, the six are retired by year 100 in 53.6% on average against 82.3% uncapped, and median L at year 100 is 157% of GDP against 600%. No cap is chosen.

**Not yet read:** a flow-limited fund rule (396c), other levies and paces.

## 6. The return assumption

**The central value.** The mean real total return on wealth is 4.74% a year (arithmetic, UK 1896-2019), with a range of 3.41 to 6.07. Source: `model-specs/inputs.md`.

**A return that falls with fund size** is a stress, not a forecast. Basis: x 10, N1, 1,000 paths, seed 20261118, 300 years. The return falls toward a floor of 1.46% or 3.10% as the fund passes M x GDP; q sets how sharply (1 / 2 in each cell). Share of paths in breach. Source: `results/return-size/report.md`.

| situation, council | fixed | floor 1.46%, M 0.84 | floor 1.46%, M 11.3 | floor 3.10%, M 0.84 | floor 3.10%, M 5.65 |
|---|---|---|---|---|---|
| (a), unreactive | 15.8% | 100 / 100 | 70 / 74 | 64 / 85 | 19 / 21 |
| (a), proactive | 0.5% | 0.8 / 0.7 | 10 / 17 | 2.4 / 2.4 | 1.2 / 2.6 |
| (b), unreactive | 0.6% | 97 / 97 | 14 / 33 | 0 / 0 | 0.1 / 0.1 |
| (b), proactive | 0.0% | 25 / 20 | 3.7 / 11 | 0 / 0 | 0 / 0 |

Both the failure pattern and the size of L depend strongly on the fixed return. In (a) at the 3.10% floor and M of 5.65 or more, the unreactive breach share is close to the fixed return's. The proactive council keeps gaps small and short, but not rare at the lower floor. No M is chosen.

## 7. The schedule and threshold levers

**Starting high and lowering the threshold.** Basis: unreactive, N1, three seeds, 3,000 paths; descents start at £10m and reach the end threshold over 20 to 200 years. Source: `results/threshold-grid/report.md`.

Of 128 descent cells, 6 lower the breach share by more than 2 points against the fixed threshold; the rest are equal within sampling error or worse. In (a), x 10, end £150,000: fixed 15.4%; descents over 20, 50, 100 and 200 years 26.7, 41.5, 40.5 and 32.9%. The best case in (a) is the 200-year descent to £600,000 at x 10: 24.6% against 35.3% fixed.

**What the schedule can move.** Basis: unreactive, x 10, N1, three seeds, 3,000 paths a cell; the default breaches in 14.6% in (a) (this study's seeds). Source: `results/schedule-authority/report.md`.

| lever | (a) breach, % | (b) breach, % |
|---|---|---|
| entry rate tau_0, 0.04 to 0.12 | 5.3 to 14.6 | 0.5 to 1.3 |
| top rate tau_m, 0.5 to 1.5 | 13.0 to 17.8 | 0.3 to 0.6 |
| steepness k_ln, 0.5 to 4 | 3.9 to 26.8 | 0.5 to 1.6 |
| threshold, £75k to £300k | 6.9 to 25.3 | 0.5 to 1.1 |

In (a) the threshold and the size of the take decide failure; in (b) every as-built cell breaches in under 2%. Shape matters at an equal take: scaled to the same wealth-tax equivalent of 1.0% a year, the (a) breach share runs from 8.2% to 34.8%, and at 1.5% from 2.5% to 23.7%. Flatter curves and lower thresholds fail less. No threshold, rate or curve is chosen.

**Not yet read:** the council rule search (400c) and any combined-lever setting.

## 8. The pack and its vintage

**Not yet read.** This block waits on the rest of the pack rebase (389c), the remaining forecast lines (404c), the workbook cell map (405c) and the ONS Round 8 correction (402r).

## 9. What is not known

- **Where the inputs come from.** Of 442 provenance rows, 142 are data, 75 literature, 182 assumption and 43 not evidenced. The ranking of the not-evidenced rows by what they move is **not yet read** (394c, stage 2). Source: `model-specs/parameter-provenance.md`.
- **Seeds.** Run 8's point has one seed; so do the decomposition, cap and return studies. Source: `results/final-run/2026-12-11-run8/run-record.md`, `results/funding-decomposition/report.md`, `results/return-size/report.md`, `results/fund-cap-council/report.md`.
- **The long horizon.** Late breaches are censored at 300 years, and the year-300 wealth ratio in (b) is a mechanical extrapolation. Source: `results/failure-archetypes/report.md`, `results/final-run/2026-12-11-run8/headline.json`.
- **The fund's allocation.** The model has no equity allocation of L. Source: `results/fund-size/report.md`.
- **The ONS correction.** The held Round 8 workbook predates the 3 December 2026 correction; each 1% change in the wealth total would move the base by about 0.057 x GDP. Source: `results/wealth-reconcile/report.md`.
- **Run 9** (the next full run, 392c) has not run; it becomes its own section once read.
