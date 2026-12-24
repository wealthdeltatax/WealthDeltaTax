# 269c: is a re-entry valve worth its credibility cost?

Study run 47414218001 (read by workflow run 47423604744; artifact `reentry-valve-results`; the sha256 of the artifact was not compared with the log's `sha256sum` line). Every number is in `tables.md` and the csv files beside it (`table_all.csv`, `false_alarm.csv`, `replacement_time.csv`, `verdict.json`). Corrected inputs (255c), household arm, net financial and pension, 1.1% (s 68.64) and 2.1% (s 98.17). Scenarios none and A1 to A4 (256c). Stage 1: 200 paths (x 3, 4 at 1.1%; x 5, 6 at 2.1%). Stage 2: 1,000 paths (x 4 at 1.1%, x 6 at 2.1%). Cases: no valve; V1, V2 at r 0.25 and 0.5; V3 at r 0.25 and 0.5; G1 council with and without V1 r 0.5. Trigger: L over L* below 0.5 for 2 years after the fill; 5-year term.

## Verdict: no, not as specified

Both falsifiers in the brief are met.

1. **The valve does not remove fund failure in the stall scenarios.** It cuts it by about half and leaves it above zero in every valve and scenario cell at 1,000 paths (`verdict.json`, list of cells with zero fund failure: empty). V1 r 0.5, fund failure, no valve to valve: 1.1%, A1 1.6 to 0.6%, A2 0.8 to 0.4, A3 2.5 to 1.0, A4 1.2 to 0.5; 2.1%, A1 2.6 to 1.2, A2 1.2 to 0.7, A3 2.1 to 1.1, A4 3.2 to 1.7. The best cell is G1 with V1 r 0.5 (0.2, 0.2, 0.7, 0.2 at 1.1%; 0.7, 0.2, 0.7, 0.8 at 2.1%), and G1 alone is already 0.8, 0.3, 2.0, 0.4 and 1.2, 0.5, 1.9, 1.1.
2. **The valve fires in 28 to 32% of paths in the none scenario** (1,000 paths, all V1, V2, V3 cases, both growths; 19 to 40% at 200 paths; G1 with V1: 23% and 19%). The limit in the brief is 10%. In A3 it fires in 91 to 98% of paths and in A1 in 72 to 76%. The trigger does not tell a stall from an ordinary path.

**The success gain is a matter of convention.** Success A is the model's (a valve use is a restoration, not a reversal of the commitment); success B counts a valve use as a failure.

| 1,000 paths, V1 r 0.5 | none | A1 | A2 | A3 | A4 |
|---|---|---|---|---|---|
| 1.1%, x 4: no valve | 67.7 | 27.1 | 49.5 | 4.2 | 45.8 |
| A (valve) | 70.2 | 29.4 | 51.8 | 5.3 | 47.0 |
| B (valve) | 67.5 | 25.7 | 48.4 | 3.9 | 44.9 |
| 2.1%, x 6: no valve | 71.4 | 26.4 | 55.1 | 2.7 | 49.7 |
| A (valve) | 74.6 | 28.1 | 58.3 | 3.3 | 53.0 |
| B (valve) | 69.8 | 24.0 | 52.8 | 2.5 | 47.1 |

Under A the valve adds 0.6 to 3.3 points of success; under B it is below no valve in all ten cells (by 0.2 to 2.6 points). V1, V2 and V3 at both shares give the same pattern (`tables.md`). The A figure is not a gain in delivered replacement that a reader can hold the author to: it is the same paths with fewer unmet years, bought with restored tax.

**What it costs in time.** V1 and V2 touch the six retired taxes, so the six no longer finish: at 1.1% x 4 the share of paths where the six never complete rises from 1.0% to 28.6 to 29.9%, with the mean final completion year 30.7 to 32.3 to 33.3 (median unchanged at 30, p90 32 unchanged); at 2.1% x 6 from 0.6% to 15.0 to 16.1%, mean 23 to 32.4 to 33 (p90 24 to about 80). The six's phi at year 100 falls from 0.999 to 0.90 to 0.92 (1.1%) and to 0.95 to 0.97 (2.1%). V3 restores phase two only and leaves the six untouched (never-final 1.0% and 0.6%, as without the valve), but it fires as often as the others. V3 at r 0.25 and 0.5 are near identical because a use can restore at most what phase two has replaced.

**The passive rule does better.** The G1 council with no valve beats every valve case on the passive council in success A and B (1.1%, x 4, none 76.2 against at best 70.2; A1 35.1 against 29.4) and has lower fund failure than most. G1 with V1 adds 1.1 to 4.0 points under A and loses 0.8 to 2.4 under B.

**Plain reading.** A valve with this trigger acts on a third of ordinary paths, halves but does not remove fund failure, and shows a success gain only if its uses are not counted as reversals. As a credibility device it is the worst case: it fires often, and each firing is the visible return of a retired tax. I would not put it in the design on this evidence. A different trigger (a longer run below a lower ratio) was not tested; a stricter one would fire less in none but also in the stalls, so the stall gain would shrink.

## Reading of the brief
- A use restores min(r, phi_k) of the original base of one tax at year end, holds it out of the schedule for 5 years, then the schedule may cut it again. Each use is counted as a reversal, with and without it in success (A and B).
- V1 picks the last retired tax; the six retire in the same year, so ties go to corporation tax. V2 orders by `results/261c-efficiency/per_tax.csv`; CGT and IHT have no sourced number and sit after the sourced taxes by assumption. V3 restores VAT, then NICs, then income tax.
- The restored share of D per use and in % of GDP, the first-use year, the share where the valve cannot fire and the unmet years among failing paths are in `verdict.json` and `table_all.csv`.

## Checks
A valve that never fires equals the no-valve run at x 5: 0 differences (P0 and G1, both growths; `tables.md` checks line). Nothing under `model/` changed; the valve is a driver-level subclass of the 256c hook.

## Caveats
- One trigger and one term were run, as the brief gave them.
- The model never lets a retired tax return, so the valve is a driver patch; its restoration is not re-sequenced by the schedule beyond the held term.
- Success is the 255c measure; the 75% line was not re-solved for the valve, so there is no boundary here, only shares at fixed x.
- Intervals: Wilson 95% on the per-path arrays are in `tables.md`; the A and B differences between cases are mostly within about 2 points at 1,000 paths for V2 and V3.

## Files
`valve.py`, `tables.py`, `tables.md`, `table_all.csv`, `false_alarm.csv`, `replacement_time.csv`, `verdict.json`. `results.json` and `series.npz` stay in the artifact.
