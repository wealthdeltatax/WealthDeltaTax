# Results dashboard v2 (230c): household arm only, a glossary, fund and revenue views

`index.html` is one self-contained page (HTML, CSS, JS, inline SVG; no network, no library). `python -I results/dashboard/build.py FOLDER [--commit C]` writes its data between the `DATA` markers; same input gives the same bytes. Built here from `results/screening/`: 448 household points, commit `a9fc1a7`, seed 20261118, 200 paths. The legacy files stay in `results/screening/`, untouched, and are not read. Headless check: `python -I results/dashboard/check_headless.py [--shots DIR]` (Chromium through Playwright). Screenshots are in `screenshots/`: the boundary view, and the fund, revenue, refund-cover and tax-mix views in light and dark where listed, a hover note, and the open Glossary panel in light and dark. The seven screenshots of 228c (both arms) are removed.

## What changed
1. **Household arm only.** No legacy point, label, legend or datum is in the page (a test searches the whole page text for "legacy"). The header says "household arm (approximate: the state's class returns are replaced by the fund's asset return, 216c)". **Page size: 9,693,989 bytes before, 10,042,190 bytes after (+3.6%).** It did not halve: removing the legacy arm saved about half, and the new data (net fiscal parts, the short reserve on its own with targets, flags, L draws and first events from 233c, the tax mix by head, exact statistics for the five full-path points) added more than that back. Median-only series (refunds paid and unpaid, M1b, M1c, the heads, targets, draws) are stored without bands to keep it down. The criterion "about half" is not met; the reasons are above.
2. **Glossary.** `glossary.json` holds 51 terms, each with a plain name, a one-line definition and a reference. The page shows plain names for the extra-cut cases ("no extra cut" for E0, "extra cut: all surplus (limit case)" for E1; the code is in the option's title and the hover note), a dotted underline on every term with an entry (the text of the page is scanned and every abbreviation is wrapped, so a new one is covered), a hover and keyboard-focus note (name, definition, reference), and a Glossary button that opens a searchable side panel. The panel pushes the page aside instead of covering it, and Escape closes it. The builder fails if a term the page uses (or one of the 35 required terms) has no complete entry; a test covers both.
3. **Fund balance** (new; rebuilt on 233c): short reserve S alone with its target line, long reserve L with its target, both together, the share of paths below target or empty, L's draws by use, a unit toggle (default real pounds), the fill-year marker, readouts at years 10, 25, 50 and 100, the change from year 50 to 100, the share of paths above year 50 at year 100, a trough table, a first-event table (share of paths with the event, the after-fill versions) and a run-and-depth table. **Correction:** the 217c series `S_pct_gdp` is S + L, not S. The page now reads S from `S_short_pct_gdp` (series3) and shows the old series only as S + L; without series3 for a point it draws no S, says "needs 233c" and shows L and S + L.
4. **Revenue** (new): M1 with its parts M1a, M1b, M1c and minus M1d as lines (medians; only M1 carries the band), the equation in the tooltip, D against relief, refunds due, paid and unpaid, and a readout that adds the medians of the parts.
5. **Refund cover** and **Tax mix** (new, from `series2`): see the criteria below.
7. **Tightenings:** fund failure and political failure are separate everywhere (the Boundary view now has two charts, the 75% line only on the fund-closed chart, none on political success; the failure-shares view lists them separately); the units toggle is remembered per tab (fund: real pounds, revenue: percent of GDP); the five full-path points are labelled "illustrative paths, not a tail sample" and the page says the 200-path sweep is exploratory; the tooltips explain meaning ("L below target" says L backs S and protects committed replacement; "political failure" says it is not fund failure).

## Checks (the point is x 5, E0, n 3, p 0.75, o 20 of stage 1; a full-path point)
**Fund view equals the saved series** (`household_series.npz` and `household_series3.npz`, `q/<point>/<series>`; p10, median, p90; test `test_readouts_equal_the_saved_series`):

| % of GDP | year 10 | year 25 | year 50 | year 100 |
|---|---|---|---|---|
| S (series3) | 15.48, 20.48, 28.53 | 14.71, 18.43, 26.18 | 9.28, 12.34, 22.86 | 10.67, 14.62, 30.55 |
| L | 27.87, 48.10, 81.07 | 25.10, 101.23, 230.96 | 0.00, 64.47, 510.80 | 0.00, 0.00, 1648.18 |
| S + L, exact over the 200 paths | 44.00, 68.80, 109.30 | 39.58, 121.63, 255.62 | 10.64, 80.80, 531.62 | 10.91, 16.14, 1708.99 |

The page values equal the npz values (the tests allow 1e-5). The S medians match `report_series3.md` (20.5, 18.4, 12.3, 14.6); a test checks that S + L equals the old series per path (max difference below 0.01). **P6 cross-check:** not run: the sweep saved no P6 cell, and P6 is p10, mean, p90 where the page shows the median.

**Trough** (this point, from year 7, the lowest value of each path, p10 / median / p90): S 4.0%, 6.9%, 8.6% (years 38, 73, 95); L 0.0%, 0.0%, 33.6%; S + L 5.9%, 8.5%, 54.3%. Share of paths with the balance at year 100 above year 50: S 72%, L 26%, S + L 49%.

**First events** (this point; years over the paths that have the event; from the series3 scalars): short reserve empty after the fill year, median year 73, 5% of paths; long reserve below target after the fill year, median 46, 77%; first unpaid refund, median 87, 1%; first political failure, median 52, 75%. Fund failure (empty S, unpaid refund) and political failure are separate rows. Long reserve below target: 0, 8.5, 44 and 77% of paths at years 10, 25, 50 and 100.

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

**Refund cover and tax mix**: cover now uses `cover_S_fix` and `cover_SL_fix` from series3 (the series2 cover keys are wrong and not read). Median cover from S alone at years 10, 25, 50, 100: 18.30, 34.45, 21.15, 19.60 (matches the 18.3, 34.4, 21.2, 19.6 of `report_series3.md`); from S + L: 52.80, 224.15, 144.06, 52.47. Tax mix from series2: total tax over GDP and wealth tax (M1a, equal to `tax_wealth_pct_gdp`, checked equal in the npz). The cover axis is capped at 100 years, as the page states. `cover_n` is shown beside, labelled the share of paths with no refund due.

**233c switch-on** (test `test_233c_series_switch_on_and_off`, which opens two pages in Chromium): a copy of the data without series3 shows "Needs 233c", no S and no first-event table, and S + L is not offered as S; the real data shows none of that and lists the first events. The placeholders of the earlier build (target lines, backstop draws, four events) are now real series.

**Headless:** both colour schemes, all ten views, no console or page error; every term used has an entry; every dotted term shows its note on hover and on keyboard focus; no abbreviation (S, L, D, M1 to M1d, E0 to E3, p10, p90, x, n, p, o, T(q)) is left as plain text outside a term in any view; the Glossary panel lists all 51 entries, filters ("fund" narrows the list), does not overlap the page, and closes with Escape.

## Decisions and limits
- **Flag, not explained:** in the base point (x 5, E0, n 3, p 0.75, o 20) the wealth tax M1a is 0.70% of GDP at year 50 and 4.64% at year 100. The tax-mix view carries the note "year-100 wealth tax jumps; not yet traced" (from the 231c report).
- The series are thinned to years 2, 4, ..., 24, 25, 26, 28, ..., 100 (year 25 is kept so the readouts have it); the readouts at years 10, 25, 50 and 100 are stored at 6 significant digits, separately. M1a and fund income show a cycle of about five years in the saved medians; thinning to every second year can alias it, so read the wiggle with care.
- Real pounds are the percent-of-GDP series times the median GDP path (one seed, the same on every point), so a converted band is approximate. The y axis of the fund charts is capped at 300% of GDP (the p90 reaches 1709% at year 100 in this point) and the note says so.
- **Trough:** the lowest value over the 100 years is always year 1 (the fund starts near empty), so the trough is taken from the year after the median fill year. With per-path series the p10, median and p90 of each path's lowest value are exact and in % of GDP; for every other point only the lowest point of the p10, median and p90 curves is saved, and the page says that is not the p10 of each path's own lowest value. For this point, from year 7: see the trough line above.
- The median change from year 50 to 100 in real pounds: L -3108 £bn, S + L -2200 £bn, S +941 £bn (the page's readout).
- The size of the page: see above. The test file now takes about 25 s (two builds of the whole data set), so `tests/project` takes about 30 s, not 4 s.
- Not run: no model, no network; `tests/model` is not touched.


## 232c: the Headline run tab and the three-year mean of M1a
Source: `results/household-headline/quick/outputs.json`, the household arm at quick size (seed 20261118, 1000 level 1 paths, 5 grid points, 0 of 5 points met their calibration target), run at commit `fd5e289` (step 0; report in `results/household-headline/quick/report.md`). Page rebuilt with `python -I results/dashboard/build.py results/screening --commit a9fc1a7 --headline results/household-headline/quick/outputs.json --headline-commit fd5e289`. The sweep data of the page are unchanged (the data set equals the one of main apart from the new `headline` key and 15 glossary entries).

**What the tab shows, for each named schedule (low, central, high):** burden by wealth band (M2, M2b), revenue M1 and its parts, liquidity timing M15b by wealth band, the declaration curve M7c over the declaration ratio with its band, M7d beside it, the tolerant-zone cell M7, and a list of what the run does not hold. Every number is the file's cell as the file holds it (4 significant digits shown); nothing is computed, rounded in the page data, or filled in. Every card names the run size, seed, schedule and commit; the header names the grid points and the file. The old point readout is not shown on this tab.

**Three values per measure, central schedule, as in the file** (p10, mean, p90; for M7, M7c and M7d lo, point, hi; "no_central" is the file's status where the grid points differ):

| Measure | first | second | third |
|---|---|---|---|
| M1 (O1), % of GDP, short horizon | -1.704 | no_central | 1.535 |
| M2 (O2), overall, short horizon, % a year | 0.4096 | no_central | 1.48 |
| M2 (O2), top decile D10, short horizon, % a year | 0.4541 | no_central | 1.886 |
| M2b (O2b), overall, cutoff 10% of income, short horizon, % of payers | 5.971 | no_central | 24.74 |
| M15b (OW3), overall, transition, % of GDP | -1.56e-19 | no_central | 0.5603 |
| M7 (O7), tolerant zone, declaration ratio | 0.78 | 1 | 1.254 |
| M7c (OD1) at declaration ratio 1.25, pp | -3.962 | 2.074 | 7.773 |
| M7d (OD1) at declaration ratio 1.25, pp | -21.77 | -16.1 | -9.596 |

The test `test_headline_rows_are_the_cells_of_the_file` compares every row of the page data with the cells of the file, and the headless check compares the numbers on the screen with the file for each schedule (288 numbers each).

**Not in the run, stated on the tab and not computed:** a median for any measure (the file holds p10, mean and p90; the mean is a status wherever the grid points differ); M2b as a plain share of income (every cell is the share of payers above a cutoff of 5, 10 or 20 per cent of income); M15b by year (one value per wealth band for the transition horizon). The 12 cells with `n_left_out` are 2 in O2 (overall, low and central schedule, 1 of 1000 paths) and 10 in O5; the 2 O2 cells show "1 of 1000" in the burden table, the O5 cells (comparators) are not among the measures this tab shows.

**Revenue view:** M1a gets a second line, the centred three-year mean of the median M1a (empty in the first and last year), with the legend and the chart note saying the raw line is lumpy by settlement timing and the mean is the fair read of the trend. Screenshot: `screenshots/light_6_revenue.png`, `dark_6_revenue.png`.

**Checks:** `python -m pytest tests/project -q` and `python -I results/dashboard/check_headless.py` (both colour schemes, all eleven views, no console or page error, every term has an entry, no abbreviation outside a term, the numbers on the Headline run tab equal the file for each schedule). Screenshots: `screenshots/light_10_headline_run.png`, `dark_10_headline_run.png` (full page).


## 242c: the All outputs tab

A twelfth view, built from one outputs file named on the command line (`--all-outputs`, with `--all-commit`; a second file for the side-by-side toggle with `--all-compare`, `--all-compare-commit`, `--all-compare-gains`). Run 4 (market paths, `results/final-run/2026-12-02-run4/outputs.json`, commit 465687b) is the file; run 3 (fixed gains, `results/final-run/2026-11-29-run3/outputs.json`, commit 7338ea5e) is the comparison. No model run.

**What the tab shows.** A left list of all 47 output ids with the title from `model-specs/outputs.yml` and a one-line plain meaning (54 glossary entries added: one per id, plus mean, point and range, market paths, fixed gains, failed point, reform not defined, no sign change). The glossary check fails if an id has no entry (test `test_builder_fails_when_an_output_id_has_no_glossary_entry`). Selecting an id gives its cells as a table with the dimension columns (schedule, horizon, line, and whatever `by` carries) as filters, each cell as p10, mean, p90 or low, point, high as its summary form says, to the manifest's decimals and unit (the hover title holds the file's own digits). Statuses (`no_central`, `no_payer_at_launch`, `reform_not_defined`, `no_sign_change_0_15`) are shown in words. One chart style (a dot and a whisker per category, one colour per schedule) is drawn when exactly one dimension is left free; otherwise the table stands alone and the page says why. The nine ids with no cells in the file (OP8 to OP13, OW1, OF1, CK1) are listed and open, stating the reason in words.

**Run metadata at the top** for each file: size, paths, seed, run date, status, commit, grid points in the file against planned, output ids and cells, manifest version, file path, bytes and sha256. A banner lists the failed grid points and "met x of y" and shows for run 4 (2 failed points: max_mid and median_high; 0 of 3 points met their target) and not for run 3 (no failed point in the file).

**The 47 ids and their cells in run 4** (total 1914; the page shows the same count): CK1 0, DH1a 2, DH1b 16, DH1c 99, O1 45, O1a 9, O1b 9, O1c 9, O1d 54, O1e 3, O1f 9, O2 45, O2b 135, O2c 135, O2d 45, O3 3, O4a 99, O4b 99, O5 90, O6 135, O7 3, O8 12, OB1 108, OD1 48, OF1 0, OH1b 5, OH1b2 3, OH1c 10, OL1 36, OM1 27, OP1 3, OP10 0, OP11 0, OP12 0, OP13 0, OP3 3, OP4 3, OP5 18, OP6 12, OP8 0, OP9 0, OR1 6, OS1 9, OT1 480, OW1 0, OW2 27, OW3 60.

**Side by side.** Both files hold the same cell keys for the 38 ids that have cells (1,914 cells in each), so the toggle matches every cell; a cell present in one file only is not shown and the count says how many were left out. Hollow dot and dashed whisker are the second file.

**Checks.** Page size 10,103,898 bytes before, 10,432,868 bytes (10.4 MB) after: +329 kB, of which about 307 kB is the data of the two files. The page is still one file.
- Every id listed, opens, and shows the file's cell count: `test_all_outputs_every_id_opens_and_shows_the_file_count_and_the_banner_only_for_run4` (47 ids), `test_all_outputs_page_lists_every_id_with_the_files_cell_counts`.
- Three filter spot checks against the file: O2 by wealth band, O1 by horizon, O1 by schedule (row count and the p10 values equal those of the matching cells).
- Banner for run 4 and not run 3: same tests, and the headless check.
- Run 3 beside run 4 shows the same cell in both: O1, O2, O3 (every value of every field in both files equals the file).
- Screenshots: `results/dashboard/screenshots/all-outputs-O2-light-a.png`, `all-outputs-O2-dark-ab.png` (side by side), `all-outputs-O1-light-a.png`.
- `python -I results/dashboard/check_headless.py`: both colour schemes, all views, every id opens, no console error, no abbreviation outside a term.

**Found, not changed:** the manifest unit of O7 says percentage points but its cells hold declaration ratios; the glossary entry says so (brief suggestion appended).


## 258c: study tabs by realised growth, and the full-run slot

Nine more views (21 in all): **Boundary by growth, Success and failure, Council, Phase two, Index and receipts, Reserve drain, Growth map, Class gap, Full runs.** The code of the nine is `results/dashboard/studies.js` (inlined into the page between the `STUDIES` markers by `build.py`); their data is `data.studies`, built by `results/dashboard/studies.py` from the csv of each study. Nothing runs the model and nothing is computed: each table is a csv of `results/<study>/` copied as it stands (numbers as numbers, empty and nan as null, no rounding), 28 tables, 19,240 cells.

**Placed by realised growth.** Every series and table row carries the study's realised yearly growth of payer wealth over GDP, never "50% or 85% reinvested". The 253c runs (s 50 and 85 through the 247c override) are labelled about 0.4 to 0.5% and 1.5 to 1.6% a year, the 254c estimate once the overlap is removed; 255c and the corrected headline run are labelled 1.1% and 2.1%; 237c and 247c carry the growth they measured; 246c, 248c, 244c and 249c are at the 217c base, no extra gain (about 0%, -0.07% a year). The Growth map tab shows s against growth and the s that gives 1.1% (70.2 low reading, 72.3 high) and 2.1% (98.8, 99.7).

**What is on the nine tabs**
- *Boundary by growth:* the 75% boundary x against growth for the two readings (gain reaches all four classes; gain reaches net financial and pension only), with the 95% interval of the three-seed runs, years to replace a tax at the boundary, and the 252c pair at 1.07% (5.04 and 3.21). The 36 one-seed rows sit in a folded table.
- *Success and failure:* success and fund failure against x per growth (three seeds of 1,000 paths), the 247c override at its realised 1.08% and 2.14%, the 237c ladder, and P14a to P14d for the failing paths at one x.
- *Council:* 253c (P0, G1 to G5, adverse A1 and A2), 255c (1.1%, 2.1%, none; 200 and 1,000 paths marked) and 249c (rate rule). Every success figure stands beside delivered replacement (six taxes replaced by year 30 and 50, area against schedule, years to complete), reversals per path, fund failure and L empty at year 100.
- *Phase two* (246c), *Index and receipts* (248c: success, M1a by decade, wealth-weighted rate, L by decade), *Reserve drain* (244c), *Class gap* (252c).
- *Full runs:* every `results/final-run/*/outputs.json` found at build time (four now), pick one or two: record (README row, brief, run id, commit, size, paths, seed, date), baseline flag (the README status: baseline, reproduces, not a baseline, or not listed), validator verdict and the sha256 of the file against the record's, the five points with the target each met or missed, and the headline cells side by side with a same/differs mark.

**A new full run needs only a new folder.** `studies.py` lists the folders at build time; no code change. Tested with a dummy folder (a copy of run 5 named `9999-dummy-run`, removed afterwards): the page listed five runs and flagged the new one "not listed in the README: status unknown".

**Directional results are marked.** Each chart and table card names its paths and seed (200 paths, one seed, directional; or three seeds of 1,000), and the header says so.

**Checks.**
- `build.py` reads every table back from its csv and fails on any cell that differs (`studies.verify`: 19,240 cells) and on any run whose sha256 is not the file's.
- `python -I results/dashboard/check_headless.py`: all views in both colour schemes, no console error, every term has an entry, no abbreviation outside a term, and new: on each study tab every table number (`td[data-t]`) is a cell of its csv (Council in all three sources); on Full runs every number shown is a value of the run's own file for all four runs and six measures; no tab carries "50% or 85% reinvested"; no horizontal scroll at 390 px; the slot lists as many runs as there are outputs files. 0 failures.
- 21 glossary entries added (realised growth, reinvestment share s, political success, phase two, phi6 delivered replacement, reversals, P0, G1 to G5, A1 to A4, P14a to P14d).
- Page size: 10,432,868 bytes before, 10,747,989 after (+315 kB; gzipped 1.57 MB before, 1.64 MB after); still one file, under the 12 MB line, so no data is split out. Load: first view drawn in 1.6 s with the CPU slowed four times (headless, local file, desktop and phone width); the network transfer is not measured here, and on a typical phone line the gzipped 1.6 MB is the cost.
- Screenshots (`screenshots/258c-*`): every new view at desktop and phone, light; a few dark.
- Rebuild: `python -I results/dashboard/build.py results/screening --commit a9fc1a7 --headline results/household-headline/quick/outputs.json --headline-commit fd5e289 --all-outputs results/final-run/2026-12-02-run4/outputs.json --all-commit 465687b --all-compare results/final-run/2026-11-29-run3/outputs.json --all-compare-commit 7338ea5e --all-compare-gains "fixed gains"` reproduces the committed page byte for byte before the studies are added (`--no-studies` leaves them out).

**Not done, stated.** (1) The yearly share of the nine taxes replaced is not on the Phase two tab: 246c saved the end values and the years to 0.5 and 0.9 only, and no brief supplies the series. (2) A3 and A4 (256c) have glossary entries but no data yet; the Council tab will show them when 256c writes its csv. (3) The council tabs have no 1,000-path numbers for 253c (200 paths, one seed). (4) No new pytest was added: `tests/` is outside this brief's `Touches`; the build check and the headless check carry the csv-equals-page test.

## 268c: the council-scenario table on the Full runs tab

Below the model's full runs, the tab now has **Council-scenario runs**: one labelled run per `results/final-run/*/council.json` (two now, runs 6 and 7). It shows success and fund failure (with intervals) for the four cases in the five scenarios, and the p10, median, mean and p90 and never share of every measure for each case in the base scenario and for the council in the adverse ones. These records are not model `outputs.json` files, so they are not in the run selectors above. `studies.verify` rereads every cell against the record and `check_headless.py` checks the cells shown. The rebuild command above is unchanged. Checked on Actions by `.github/workflows/council-scenario-dashboard.yml`.


## 282c, stage A: inventory of the studies after 258c, and block 1

Every folder of `results/` that a brief after 258c wrote, with what the dashboard does with it.

| Study (brief) | Folder | Files with a table | Dashboard |
|---|---|---|---|
| 256c | council-stall | boundary.csv, table_all.csv | tab Stall rules (done) |
| 257c | robustness | none (tables.md and json) | row in Retired, no table (done) |
| 259c | welfare-check | headline.csv, sweep.csv | tab Welfare check (done) |
| 260c | nine-taxes | t_217c, analytic, burden_217c, sweep, sweep_caps | tab Nine taxes (done) |
| 261c | efficiency | per_tax, scenario_grid, wealth_tax_evidence | tab Efficiency table (done) |
| 262c | settlement | boundary, designs, stress (lien_decade.csv not shown: 1,040 rows by decade, the stress table carries the same shares) | tab Settle in cash (done) |
| 263c | funding-ratio | boundary.csv, table_all.csv | tab Funding-ratio pace (done) |
| 265c to 278c, 281c | rate-trim, tolerant-zone, council-scenario, reentry-valve, corporate-levy, welfare-risk, stall-detector, non-payers, retirement-order, phase-two-pace, batch-dependence, welfare-extension | | stage B |

Notes. Each new tab opens with a strip naming the study's brief, run id and commit (run ids from the reports; commits are the run's head commit read from GitHub Actions, or the commit that added the files for 259c and 261c, which ran no workflow). Columns of wide csvs are a subset (the full file stays in `results/<study>/`); `build.py` fails if a stored cell differs from its csv (98,726 cells compared) or a tab's study record lacks run, brief, commit, paths, a caveat or its folder. Page 11,361 KB (line 12 MB). The existing tabs 'Boundary by growth', 'Success and failure' and 'Council' carry a superseded strip (247c override by 255c, 237c by 252c). Glossary: 14 entries added (council, stall hold, WFR, success, S1 to S5, FR1 to FR5). The page was built locally with the documented command (it makes a tracked file; no study or test was run here); verify and the headless check run on Actions.

## 282c, stage B: the studies of 265c to 281c, and the run slot

| Study (brief) | Folder | Files with a table | Dashboard |
|---|---|---|---|
| 265c | rate-trim | compare.csv, table_all.csv (column subset) | tab Rate trim |
| 266c, 276c | retirement-order | boundary, breakeven, success_curves (table_all.csv, 131 KB, and six-only not shown) | tab Retirement order |
| 267c | tolerant-zone | zones.csv (curve.csv, 1.4 MB, not shown) | tab Tolerant zone |
| 268c | council-scenario | the council tables are on the Full runs tab; stats_side.csv not shown | tab Full runs (run 6 and 7 labelled as council runs, situations a and b) |
| 269c | reentry-valve | table_all.csv (subset), false_alarm.csv (replacement_time.csv not shown) | tab Re-entry valve |
| 270c | corporate-levy | cases.csv (subset) | tab Corporate levy |
| 271c | welfare-risk | flips.csv, sweep.csv (subset) | tab Welfare risk |
| 272c | stall-detector | detectors (subset), stage2 (subset), tradeoff | tab Stall detector |
| 273c | non-payers | crossing.csv (subset) | tab Non-payers |
| 274c | tolerant-zone | none (274c-comparison.md and json) | row in Retired, no table |
| 277c | phase-two-pace | success.csv | tab Phase-two pace, with the superseded strip for 268c |
| 278c | batch-dependence | none (json and report) | row in Retired, no table |
| 281c | welfare-extension | betas, flips, sweep (subset; results.json not shown) | tab Welfare extension |

Run slot: Full runs now labels run 5 "provisional: 0 of 5 targets met" next to its not-a-baseline flag, and runs 6 and 7 as council runs (268c, situations a and b), not baselines. Page 11,737 KB (limit 12 MB). `verify` in the build compared 149,645 cells. Screenshots: `screenshots/282c-desktop-light-*.png` (ten tabs). Five glossary entries added (valve, levy, trim, theta, D5_n10_m8). Header line now reads "studies of 246c to 281c".
