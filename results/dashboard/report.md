# Results dashboard v2 (230c): household arm only, a glossary, fund and revenue views

`index.html` is one self-contained page (HTML, CSS, JS, inline SVG; no network, no library). `python -I results/dashboard/build.py FOLDER [--commit C]` writes its data between the `DATA` markers; same input gives the same bytes. Built here from `results/screening/`: 448 household points, commit `a9fc1a7`, seed 20261118, 200 paths. The legacy files stay in `results/screening/`, untouched, and are not read. Headless check: `python -I results/dashboard/check_headless.py [--shots DIR]` (Chromium through Playwright). Screenshots are in `screenshots/`: the boundary view, and the fund, revenue, refund-cover and tax-mix views in light and dark where listed, a hover note, and the open Glossary panel in light and dark. The seven screenshots of 228c (both arms) are removed.

## What changed
1. **Household arm only.** No legacy point, label, legend or datum is in the page (a test searches the whole page text for "legacy"). The header says "household arm (approximate: the state's class returns are replaced by the fund's asset return, 216c)". **Page size: 9,693,989 bytes before, 8,445,210 bytes after (-13%).** It does not halve: removing the legacy arm saved about half, and the new series (net fiscal parts, refund cover, the tax mix by head, exact statistics for the five full-path points) added most of it back. Median-only series (refunds paid and unpaid, M1b, M1c, the nine heads) are stored without bands to keep it down.
2. **Glossary.** `glossary.json` holds 49 terms, each with a plain name, a one-line definition and a reference. The page shows plain names for the extra-cut cases ("no extra cut" for E0, "extra cut: all surplus (limit case)" for E1; the code is in the option's title and the hover note), a dotted underline on every term with an entry (the text of the page is scanned and every abbreviation is wrapped, so a new one is covered), a hover and keyboard-focus note (name, definition, reference), and a Glossary button that opens a searchable side panel. The panel pushes the page aside instead of covering it, and Escape closes it. The builder fails if a term the page uses (or one of the 35 required terms) has no complete entry; a test covers both.
3. **Fund balance** (new): short reserve, long reserve and both, median with p10 to p90, a unit toggle (default real pounds), the fill-year marker and where cuts begin, readouts at years 10, 25, 50 and 100, the change from year 50 to 100, the share of paths above year 50 at year 100 (the five full-path points; "five points only" otherwise), a trough table, and labelled "needs 233c" placeholders.
4. **Revenue** (new): M1 with its parts M1a, M1b, M1c and minus M1d as lines (medians; only M1 carries the band), the equation in the tooltip, D against relief, refunds due, paid and unpaid, and a readout that adds the medians of the parts.
5. **Refund cover** and **Tax mix** (new, from `series2`): see the criteria below.
7. **Tightenings:** fund failure and political failure are separate everywhere (the Boundary view now has two charts, the 75% line only on the fund-closed chart, none on political success; the failure-shares view lists them separately); the units toggle is remembered per tab (fund: real pounds, revenue: percent of GDP); the five full-path points are labelled "illustrative paths, not a tail sample" and the page says the 200-path sweep is exploratory; the tooltips explain meaning ("L below target" says L backs S and protects committed replacement; "political failure" says it is not fund failure).

## Checks (the point is x 5, E0, n 3, p 0.75, o 20 of stage 1; a full-path point)
**Fund view equals the saved series** (`household_series.npz`, `q/<point>/<series>`; p10, median, p90; test `test_readouts_equal_the_saved_series`):

| % of GDP | year 10 | year 25 | year 50 | year 100 |
|---|---|---|---|---|
| S | 44.00, 68.80, 109.30 | 39.58, 121.63, 255.62 | 10.64, 80.80, 531.62 | 10.91, 16.14, 1708.99 |
| L | 27.87, 48.10, 81.07 | 25.10, 101.23, 230.96 | 0.00, 64.47, 510.80 | 0.00, 0.00, 1648.18 |
| S + L, exact over the 200 paths | 71.16, 116.89, 190.29 | 64.59, 222.74, 486.76 | 10.64, 146.66, 1040.30 | 10.91, 16.14, 3357.17 |

The page values equal the npz values (the tests allow 1e-5). S plus L for a point without per-path series is the sum of the medians, labelled so; its p10 and p90 are not saved. **P6 cross-check:** the sweep did not save a P6 cell (`OP6` exists in the full model output, not in the screening files), and P6 is reported as p10, mean, p90 where the page shows the median. From the same saved full-path series, in the P6 form (p10, mean, p90) for S + L: year 10 71.2, 124.8, 190.3; year 25 64.6, 259.6, 486.8; year 50 10.6, 396.3, 1040.3; year 100 10.9, 1068.5, 3357.2. The p10 and p90 equal the page's; the mean differs from the median because the paths are heavy-tailed. Not run against a model output (no model rerun here).

**Revenue view** (median, % of GDP; page equals the npz):

| | year 10 | year 25 | year 50 | year 100 |
|---|---|---|---|---|
| M1 | 0.13 | 0.25 | 0.17 | -4.16 |
| M1a | 1.14 | 0.82 | 0.70 | 4.64 |
| M1b | 2.82 | 2.82 | 2.82 | 2.82 |
| M1c | -2.08 | 4.40 | 5.65 | -1.68 |
| M1d (D) | 2.03 | 8.11 | 10.91 | 11.61 |
| M1a + M1b + M1c - M1d, medians | -0.14 | -0.07 | -1.75 | -5.84 |

The parts reconcile to M1 **on each path**: on the five full-path points the largest absolute difference of M1a + M1b + M1c - M1d - M1 over all paths and years is 3.6e-6, 3.6e-6, 3.1e-6, 4.5e-6 and 3.7e-6 (float32 rounding), so the identity holds (test `test_m1_identity_on_each_path_of_the_full_path_points`). The last row of the table differs from M1 because a median of a sum is not a sum of medians; the page says so.

**Refund cover and tax mix** (from `household_series2.npz`; median; page equals the npz): cover from S at years 10, 50, 100: 52.80, 144.06, 52.47; cover from S + L: 87.78, 261.12, 52.47; total tax over GDP: 41.33, 41.37, 37.04 (% of GDP); wealth tax (M1a, equal to `tax_wealth_pct_gdp`, checked equal in the npz): 1.14, 0.70, 4.64. The cover axis is capped at 100 years, as the page states; the p90 of cover from S reaches 7730 years at its highest year (3149 at year 100), where refunds due are tiny. `cover_n` is shown beside, labelled the share of paths with no refund due.

**233c placeholders** show ("needs 233c": target lines, shading below target, backstop draws, the four first-event markers) and switch off in a test copy whose point holds `S_target_pct_gdp`, `L_target_pct_gdp`, `L_backstop` and the four `first_*` arrays; the same copy then draws the target lines and lists the events (test `test_233c_series_switch_on_in_a_test_copy`, which opens both pages in Chromium).

**Headless:** both colour schemes, all ten views, no console or page error; every term used has an entry; every dotted term shows its note on hover and on keyboard focus; no abbreviation (S, L, D, M1 to M1d, E0 to E3, p10, p90, x, n, p, o, T(q)) is left as plain text outside a term in any view; the Glossary panel lists all 49 entries, filters ("fund" shows 19), does not overlap the page, and closes with Escape.

## Decisions and limits
- **Flag, not explained:** in the base point (x 5, E0, n 3, p 0.75, o 20) the wealth tax M1a is 0.70% of GDP at year 50 and 4.64% at year 100. The tax-mix view carries the note "year-100 wealth tax jumps; not yet traced" (from the 231c report).
- The series are thinned to years 2, 4, ..., 24, 25, 26, 28, ..., 100 (year 25 is kept so the readouts have it); the readouts at years 10, 25, 50 and 100 are stored at 6 significant digits, separately. M1a and fund income show a cycle of about five years in the saved medians; thinning to every second year can alias it, so read the wiggle with care.
- Real pounds are the percent-of-GDP series times the median GDP path (one seed, the same on every point), so a converted band is approximate. The y axis of the fund charts is capped at 300% of GDP (the p90 reaches 1709% at year 100 in this point) and the note says so.
- **Trough:** the lowest value over the 100 years is always year 1 (the fund starts near empty), so the trough is taken from the year after the median fill year. With per-path series the p10, median and p90 of each path's lowest value are exact and in % of GDP; for every other point only the lowest point of the p10, median and p90 curves is saved, and the page says that is not the p10 of each path's own lowest value. For this point, from year 7: S 5.9%, 8.5%, 54.3% (years 7, 77, 98); L 0.0%, 0.0%, 33.6%.
- Share of paths with the balance at year 100 above year 50 (this point, 200 paths): S 49%, L 26%, S + L 48%; the median change from year 50 to 100 is -3108 £bn for L and -2200 £bn for S.
- The size of the page: see above. The test file now takes about 25 s (two builds of the whole data set), so `tests/project` takes about 30 s, not 4 s.
- Not run: no model, no network; `tests/model` is not touched.
