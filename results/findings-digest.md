# Findings digest: what the model says so far

Brief 406w, 2026-12-13; updated by brief 414w, 2026-12-16. This page holds the present state of the findings; the papers are not being updated. It is not a forecast, and no policy setting is chosen. Every number is copied from the file named with it. All of run 8's numbers are provisional. Studies sit on different pack vintages, seeds and levy settings, so compare numbers within a table, not across tables.

## Changes since 2026-12-13

1. **Run 9 is read.** On the rebased pack the proactive council (lag 1) breaches in under 1% of paths in all 14 cells; its open problem is the nine taxes, not failure (blocks 1, 3, 4).
2. **The multi-instrument council (399c) and rule search (400c) are read.** The pace does the work; a rate on top adds nothing measurable; fast rules replace the six in about 12 years but do not keep it (block 4).
3. **The fixed-return cell is 15.1% in (a), not 15.8%**, because the pack was rebased (389c). Run 8 and the studies from before 389c are on the old pack (blocks 3 and 6).
4. **A lower fund return or a small asset base breaks the results** (block 6).
5. **Part of the assessed gain tax was charged to nothing** (42% in the traced cell). A switch that collects it as a lien is built, off by default (block 2).
6. **New lever studies:** two-phase council, falling required taxes, coupled corporate levy, levy top-up, threshold indexation (blocks 4 and 7).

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

**Run 9, rebased pack.** Basis: x 5 to 70, N1, proactive council lag 1 beside unreactive, three seeds of 1,000 paths, 300 years; median years from launch. ">300" means not by year 300. Source: `results/headline-second-reading/report.md`.

| x | 10 | 20 | 30 | 70 |
|---|---|---|---|---|
| (a) six, council | 96 | 54 | 42 | 25 |
| (a) nine, council / unreactive | 226 / 226 | 178 / 148 | 270 / >300 | 182 / >300 |
| (b) six, council | 79 | 45 | 34 | 22 |
| (b) nine, council / unreactive | 194 / 194 | 106 / 103 | 104 / 82 | 93 / 147 |

The council does not speed or slow the six (within 0.5 years of unreactive). The six flatten near 22 to 25 years because the first step comes in year 8 and then a floor binds; the model gives at most 4 more years off at x 100 (a bound, not a run). In (a) from x 20 the council leaves 36 to 47% of paths short of the nine at year 300.

**The wealth base.** The run starts at household wealth of 5.65 x GDP, not the register's 6.14. The base is taken after a 12% launch loss on the payer lines, with a 5% top-wealth add-on. Read every "L against household wealth" figure against this post-loss base (the author's ruling). Source: `results/wealth-reconcile/report.md`, `project/decisions.md`.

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

**The return carries the fund, in the mean only.** In (a), run 9 unreactive, the fund's return exceeds the take in every decade from year 21 at x 5 to 50 and is 97% of gross additions in years 91 to 100 at x 5 and 10. This is carried by the paths that compound: at x 30 the median fund is 30% of GDP at year 100 against a mean of 959%. Source: `results/headline-second-reading/report.md`.

**Early years.** Under the proactive council nothing is replaced in years 1 to 10; the pace x, not the runway, limits the next four decades. Source: `results/limits-of-the-nine/report.md`.

**An allocation gap in the take.** Basis: situation (a), corporate levy coupled to retirement, x 10, 1,000 paths, one seed, years 91 to 100. Lines holding a pension and no units on any route were assessed for gain tax that was neither paid, carried as a lien nor written off: £294bn of £699bn a year (£810.5bn of £1,278.2bn, 63%, with the threshold held in pounds). With the switch `pension_gain_lien` on, receipts rise 1.42 times (2.86 to 4.05% of GDP), the fund at year 100 rises 1.1% and the breach share moves from 22.7 to 22.6%. The lien stock is 34.5% of GDP at year 100 and still rising. **Every other figure on this page is with the switch off**; whether it becomes the default is the author's call. Source: `results/receipts-trace/report.md`, `results/pension-lien/report.md`.

**Not yet read:** other seeds and levies.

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

**On the rebased pack.** Political failure falls in 27 of the 32 grid cases and rises in none (mean 0.9 points); the fixed-return cell moves from 15.8 to 15.1% in (a) and 0.6 to 0.5% in (b). Source: `results/pack-rebase/report.md`, `results/return-size-drift/report.md`.

**Run 9, unreactive and council.** Basis: N1, three seeds, rebased pack; share of paths that breach, %. Source: `results/headline-second-reading/report.md`.

| x | 5 | 10 | 20 | 30 | 70 |
|---|---|---|---|---|---|
| (a), unreactive | 0.4 | 14.8 | 62.3 | 82.9 | 98.1 |
| (a), council lag 1 | 0.03 | 0.73 | 0.17 | 0.03 | 0.03 |
| (b), unreactive | 0.0 | 0.6 | 40.7 | 70.4 | 96.1 |
| (b), council lag 1 | 0.00 | 0.03 | 0.53 | 0.13 | 0.00 |

**Economic effects, as a bracket.** Illustrative scenarios of the author's judgement move the (a) breach share from 15.86% to 13.30% (upside) and 17.78% (adverse), with the same kind of failure. Basis: run 8's point. Source: `results/final-run/2026-12-12-selected-bracket/report.md`.

## 4. The councils

**The pace is the instrument that matters.** Basis: one seed, 1,000 paths, N1, end threshold £150,000, pre-ruling rate range unless said; breach, %. Source: `results/multi-instrument-council/report.md`.

- With the pace control on, adding a rate multiplier or a threshold control does not move breach beyond noise (about a point).
- The rate alone does not protect: (a) x 10, 19.6 against 15.1 unreactive. Its lowering side gives revenue away, so the rate now only rises (ruled 2026-12-14).
- Wherever the threshold control is on, payers fall (58 to 27% of households at year 100 in (a) x 10) and fewer paths complete the nine.
- Under stall and market-fall stresses (500 paths, x 10, ruled rate), the pace council breaches 0.6 to 1.2% in (a) against 15.8 to 26.2% unreactive.

**Searching the rules.** Basis: 586 rules over 14 cells; 36 of them re-scored on two fresh seeds. Source: `results/council-search/report.md`.

- Three rules replace the six in 12.4 years (a) and 11 (b) with worst-cell breach 1.1 to 4.5%. All cap the fund near 1 x GDP at x 61 to 67.
- **They do not keep it.** Taxes return: at year 100 only 31 to 37% of the six's revenue is still replaced, and the runway falls under 5 years on 72 to 97% of paths. That the cap is too thin to hold the retirements is a reading, not tested.
- No rule that replaces the six within 20 years, with breach at or under 5%, keeps more than 48% at year 100. No rule is chosen.

**Two-phase council.** Basis: x as stated, two held-out seeds, 500 paths each; median year of the nine. Source: `results/limits-of-the-nine/report.md`.

- At x 34 a second phase (`p2_f` 0.5) shortens (a) from 296.5 to 158.5 years; in (b) it lengthens, 121.5 against 113.5. A path that never gets there counts as 301. Breach is 0.2% or less.
- It does not beat a plain x 70 council (190.8 in (a), 94.2 in (b)), so the faster pace is what helps. A deep cap slows the six to 83 to 105 years.

**Levy top-up after a shortfall.** Breach and severity do not move in any setting. Borrowing falls 20 to 43% in (a), from 0.01 to 0.03% of GDP summed over 300 years. Source: `results/levy-top-up/report.md`.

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

The cap table above is on the old pack. On run 9 (rebased pack, council lag 1, x 20 and 30) a 5 x GDP cap breaches on 2.8 and 0.07% of paths in (a) and 7.0 and 0.67% in (b), against under 1% uncapped. A 2 x cap breaks the council at x 10 and 20 (48 to 99% breach). Source: `results/headline/run9-report.md`.

**A ceiling on the fund's draw** does not turn a failing council into a sound one in any cell, and adds breach years to the proactive council in every ceiling tested (by construction: an unpaid part counts as a breach). No ceiling is chosen. Source: `results/flow-limited-fund/report.md`.

**Not yet read:** a fund size rule from actuarial practice (426c, open), other levies and paces.

## 6. The return assumption

**The central value.** The mean real total return on wealth is 4.74% a year (arithmetic, UK 1896-2019), with a range of 3.41 to 6.07. Source: `model-specs/inputs.md`.

**A lower mean return.** Basis: rebased pack, x 10, N1, one seed, 1,000 paths; unreactive / proactive, %. Only the fund's return moves. Source: `results/fund-return-asset-base/report.md`.

| mean return | 3% | 3.5% | 4% | 4.74% | 5.5% |
|---|---|---|---|---|---|
| (a) breach | 83.3 / 12.1 | 64.4 / 7.4 | 42.1 / 3.8 | 15.1 / 0.8 | 2.6 / 0.1 |
| (a) never the nine | 73.6 / 76.7 | 57.6 / 59.2 | 36.4 / 38.9 | 14.3 / 14.7 | 3.0 / 3.1 |
| (b) breach | 54.0 / 25.4 | 26.2 / 9.2 | 7.4 / 1.4 | 0.5 / 0.0 | 0.1 / 0.0 |

The proactive council holds breach down but not the share that never completes the nine.

**The fund against an external asset base.** The fund's return falls as its share of the base rises, at an elasticity z. The results stay within 2 points of the fixed-return case up to a year-100 share of about 20% (a) and 35% (b) at z 5, and 10% and 17% at z 1; at z 0.2 they move even below 3% and 5%. In the worst cell (a) breaches on 94% of paths unreactive, 16% proactive. The base sizes are web reads and z has no evidence at this horizon. Source: `results/fund-return-asset-base/report.md`, `map.md`.

**A return that falls with fund size** is a stress, not a forecast. The table below is on the pack before 389c (its fixed column would now read about 15.1 and 0.5 unreactive). Basis: x 10, N1, 1,000 paths, seed 20261118, 300 years. The return falls toward a floor of 1.46% or 3.10% as the fund passes M x GDP; q sets how sharply (1 / 2 in each cell). Share of paths in breach. Source: `results/return-size/report.md`.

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

**Why the schedule moves breach so much.** Breach turns on where the median fund sits against the level that carries the replaced revenue on its own return. Near that level a schedule change moves breach by tens of points (spread over nine shapes at x 20: 59.9 in (a), 55.9 in (b)); far above it, little (2.6 in (b) at x 10). A lever's authority therefore depends on the pace. This is a relation of medians, not of paths. Source: `results/headline-second-reading/report.md`.

**Threshold indexation.** Basis: (a), coupled levy, x 10, one seed, 1,000 paths. It is a council decision; each is a scenario. Source: `results/threshold-index/report.md`.

| payment threshold follows | GDP per head (default) | asset values | held in pounds |
|---|---|---|---|
| breach, % | 22.7 | 18.3 | 12.2 |
| breach with an assumed 10% productivity gain | 25.7 | 19.2 | 12.4 |
| payers at year 100, millions | 29.6 | 29.1 | 41.9 |

The same gain lowers the fund's share of GDP (11% under the default) because GDP grows more than the fund does in pounds. Source: `results/productivity-trace/report.md`.

**Required taxes that fall as a share of GDP** (assumed sizes, none estimated; constant levy, x 23.7 in (a) and 49.4 in (b), 600 paths a cell). The six do not move. In (a), unreactive, a 10% cut on each of three channels (together about 28% of required taxes) takes breach from 48.8 to 26.3% and never-nine from 17.7 to 6.5%; in (b) breach falls from 23.0 to 1.8%. The proactive council already has no breach there. Paying down debt helps or harms according to how it affects the fund, which the model does not decide. Source: `results/required-tax-sweep/report.md`.

**Corporate levy coupled to the retirement of corporation tax and business rates** (assumed effects, one seed). Native companies' bill falls 3.8% of profit in years 1 to 100 and 20.6% after, in (a). The fund pays: at year 100 it is 2,707% of GDP against 3,196% with a fixed levy, and breach in (a) is 22.7 against 17.9%. Source: `results/corporate-burden/report.md`.

## 8. The pack and its vintage

The pack is on the OBR October 2026 outturn (National Accounts): nine taxes 30.958% of GDP, six 7.701%. Source: `results/pack-rebase/report.md`. Five further lines moved to the same vintage later; the failure axes of the two reference cases are identical byte for byte, and some bloc and decile measures move by under half a point. Source: `results/pack-rebase/report-404c.md`.

The ONS Round 8 wealth workbook held is the version before the 3 December 2026 correction notice. The cells to re-read are mapped; the corrected workbook was not yet published when the map was written. Source: `results/round8-correction/map.md`.

## 9. What is not known

- **Where the inputs come from.** Of 457 provenance rows, 142 are data, 75 literature, 185 assumption and 55 not evidenced. Of the 55, 20 are ranked by what they move, 8 do not move the failure axes and 27 are unranked. Source: `model-specs/parameter-provenance.md`.
- **Seeds.** Run 8's point has one seed; so do the decomposition, cap and return studies. Source: `results/final-run/2026-12-11-run8/run-record.md`, `results/funding-decomposition/report.md`, `results/return-size/report.md`, `results/fund-cap-council/report.md`.
- **Per-path council results.** Run 9 does not store them, so which paths fail to complete the nine, and why, cannot be read. Source: `results/headline-second-reading/report.md`.
- **The long horizon.** Late breaches are censored at 300 years, and the year-300 wealth ratio in (b) is a mechanical extrapolation. Source: `results/failure-archetypes/report.md`, `results/final-run/2026-12-11-run8/headline.json`.
- **The fund's allocation.** The model has no equity allocation of L. Source: `results/fund-size/report.md`.
- **The ONS correction.** The held Round 8 workbook predates the 3 December 2026 correction; each 1% change in the wealth total would move the base by about 0.057 x GDP. Source: `results/wealth-reconcile/report.md`.
- **The majority block (430c) is a legacy-arm cross-section.** 85 to 100% of households pay less with the nine retired, the share set by the fund; it has no household hook, pension lien or death settlement and assumes wealth and income independent, so it is not comparable with household-arm results (428c, run 10). The WDT alone cannot raise the nine: at the 0.9 cap it raises 13.8 to 15.4% of GDP (90% of the gains base, about 17 to 20% of GDP). 434c rebuilds it on the household arm with the cap lifted (labelled); 432c reruns it after run 10. Source: `results/ldw-majority/report.md`.
