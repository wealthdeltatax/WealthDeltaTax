# Headline table: the layout (292c)

`tables.py` writes one page per situation (a: 1.1% growth, net financial and pension; b: 2.1% growth, all four classes) from a council run's merged output and `results/287c-replaced-revenue/lines.csv`. The layout is fixed here; the numbers come only from stored runs, and no lever is chosen.

## Rows (288c Design 2)
1. **Replaced:** share of the six and of the nine replaced at years 30, 50, 100 (the run's decade-end values); the share not complete by the horizon; share of paths complete by years 25, 50, 75, 100 (stub: needs the per-path arrays of the run).
2. **Net effective rate:** median-payer and revenue-weighted burden in % of wealth; cash-flow burden in % of income; WDT receipts and M1d as multiples of income tax; revenue as a wealth-tax equivalent. Stubs: the rate at the ruled point (286c, ruling 3), by wealth band (a per-band output), the credited levy (285c, ruling 4).
3. **Completion time:** years to complete the six and the nine from the start, and the calendar year of the nine: P10 / median / mean / P90 and the share not complete by the horizon.
4. **Derived:** the pound series of 287c (M1a, R, M1d) at years 30, 50, 100 (decade means), the non-payer saving (M4c, pounds a month, the six only), and stubs for the current-GDP base (ruling 6) and the average person's taxes once the nine are replaced.
5. **Scenarios:** the three failure axes (stub until a run writes them), the nine's completion time, and the political failure and fund failure flags as labelled numerical diagnostics (1e-9 of GDP), in none and A1 to A4. A flag is never a verdict (author ruling 2026-12-12; 388c).

## Columns
`key, sit, item, row, value, unit, run, brief, commit, status` in `rows_<sit>.csv`; the same in `page_<sit>.md`. A stub has the value `STUB: needs <dependency>`, no run, brief or commit, and status `open`. A number is `provisional` until a reading sets it: `--status FILE` is a CSV of `key,status` that overrides the label (`settled`, `provisional`, `open`); nothing is settled by the builder.

## Run
```
python -I results/292c-headline/tables.py DIR                      # DIR holds council_a.json and council_b.json (merge.py output); --run ID --lines-run ID
python -I results/292c-headline/tables.py results/181c-final-run/2026-12-05-run6/council.json results/181c-final-run/2026-12-05-run7/council.json     # the dry run on stored 268c output
```
The study workflow calls `tables.py out` after the driver. The builder reads only: for a run with per-path arrays it would be extended (the stubs in item 1 and the bands in item 2), not changed in layout.

## Early check (292c, S1)
The builder first ties the stored lines to 287c: years 91 to 100, mean % of GDP, net WDT, R and M1d: (a) 13.2, 30.0, 27.3; (b) 52.8, 39.1, 31.3, and the 268c council's M1a mean for the same decade equals the lines file's. It exits 1 and prints the numbers if either differs. Dry run on stored output (council runs 6 and 7 of study run 47515711843, brief 268c, commit e7954f31; lines of study run 47547597082, brief 287c, commit 512f3dc1): **both tie**; output in `dry-run/`. 76 rows per situation, 13 stubs.
