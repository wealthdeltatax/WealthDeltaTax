# 374c S1: the interactive explorer, a design note

> **S2 update (2026-12-13):** the author accepted this design and ruled on its six questions (see the brief). The mock became the page `explorer.html`, built by `explorer.py`; the mock files named below no longer exist. S3 added the 397c schedule study behind the study switch (182 computed cells and one that did not converge, listed and not drawn; its own lever columns: scored as built or matched to M2, curve, anchor, ceiling, steepness, end threshold). The text below is the S1 note as it was ruled on.

Nothing is chosen for the author. The mock (`explorer-mock.html`, built by `explorer_mock.py`) is the design on real data; this note says what it shows, where the data comes from, and what is left to rule. S1 stops here for the author.

## The answer

**Parallel coordinates, with the sliders as stepped selectors on the same axes.** One line is one computed cell. The five lever axes (situation, pace x, levy, end threshold, descent) are selectors that offer only values some remaining cell carries, so the "slider" cannot reach a cell the run did not compute. The three outcome axes are the three failure axes of 382c (severity, persistence, lowest runway from year 50). One of them, chosen by the viewer, colours the lines, with a legend of the stated bands.

Why this and not the heatmap or contour of OA-20261208-13: the 385c grid is not a full factorial. It has 228 cells in five blocks (A core 160, B shapes 16, C starts 16, D levy 32, E points 4), and the descent has 15 values that mix start, years and shape. A heatmap or contour surface over two sliders would fill the gaps by interpolation, which the author has ruled out. Parallel coordinates draw only what was computed, show eight dimensions at once, and keep the reference cell as one strong line (OA-20261208-12). Sliders are kept as the input device, but over the computed values only.

## The data contract, by source

All numbers below are counts and column names read from the committed files; no outcome was recomputed.

| source | cells | levers carried | outcomes carried | three axes? | use in the explorer |
|---|---|---|---|---|---|
| `results/385c-threshold-grid/cells.csv` (385c) | 228 (224 at 3 seeds, 3,000 paths; 4 points at 1 seed, 10,000 paths) | situation, x, levy (N1, N2, N3), end threshold (£75k, £150k, £300k, £600k), descent (`fixed` and 14 descents), start, years, shape | 72 columns: six and nine completion, `breach_pct`, severity, persistence and runway shares, L over GDP, `max_gap_p90_all` and more | **yes**, as shares of all paths (severity bands sum to `breach_pct`, runway bands to 100) | **the main source of the mock and of S2** |
| `results/385c-threshold-grid/decades.csv` (385c) | 6,840 rows by decade | the same levers | payers, bloc and `maj50` share of households by decade | no | a possible second panel (who pays and gains over time); not in the mock |
| `results/181c-final-run/2026-12-11-run8/cube.csv` (288c) | 120 | situation, x, end threshold, gap, levy | six median time, nine never-share, `promise_severity`, `fund_failure` | **no**, old outcomes only | not used. Run 9 (392c, grid in PR 189) is to write the axes into the cube |
| `results/181c-final-run/2026-12-12-selected-bracket/` (342c) | one cell per situation and effects setting (up, adverse) at x 10, N1 | none swept | `fan.csv` (P10, P50, P90 by year and metric), `completion.csv`, `shortfall_fan.csv`, `point.json` | no | an overlay or side panel against the reference cell, not lines on the map |
| `results/397c-schedule-authority/cells.csv` (397c) | 184 | schedule parameters (`family`, `tau_0`, `tau_m`, `k_ln`, `end_gbp`, `x`, `shape`) | the same 72-column layout, including the three axes | **yes** | a different lever set; a second explorer page or tab, not mixed into the grid's lines |
| `results/364c-proactive-council/cells_grid.csv` (364c, 386c) | 96 | situation, x, levy, council setting, lag, levels | `fail_pct`, `fail100_pct`, `maxgap_p50`, `es5`, council-rule columns | no | needs a rerun that writes the axes before it can join |
| `results/391c-fund-cap-council/data/cells_*.csv` (391c) | 12 per file, four files | situation, x, levy, control, cap in × GDP | `L_max`, bind shares, `ever_breach_pct`, `per_100_or_more_pct` | partly (one persistence band) | as the proactive council: needs the axes |
| `results/401c-return-size/tables.md` (401c) | 68 | return-size lever (M, floor, q), council | the three axes as printed text only | printed, no csv | needs a csv writer (a small change to its `tables.py`) before use |
| `results/382c-failure-archetypes/data/` (382c) | per path, not per cell | x, levy | per-path features (gap, spell, runway) | the source of the axes | not for the map; the archetypes are a different view |

What the table says: only the 385c grid and the 397c schedule study are ready as maps with the three axes. Everything else either lacks the axes or is not a grid.

## The view

- **Lever axes.** Situation, pace x, levy and end threshold are categorical with 2 to 4 values each. The descent is one categorical axis of 15 values (the mock sorts them by name; S2 should order them by start, then years, then shape). The mock draws a pinned or hovered cell in the strong line style but does not yet mark the reference cell (the `fixed` £150,000 threshold at x 10, N1); S2 should draw it always, as OA-20261208-12 asks.
- **Outcome axes.** Each outcome axis shows the share of paths (0 to 100%) in one tier of its failure axis, because that is what the grid stores. The tier shown on each axis is a selector, so the viewer chooses it. The bands are the 382c bands: severity under 5, 5 to 10, 10 to 20, 20% of GDP and over; persistence 1 to 9, 10 to 49, 50 to 99, 100 years and over; lowest runway 30 and over, 20 to 30, 10 to 20, 5 to 10, under 5 years.
- **Colour.** "No colour", severity, persistence or runway, chosen by the viewer. No axis is the default; the page opens with no colour. The legend names the axis, the tier whose share colours the lines, and six stated share bins (under 1%, 1 to under 10%, 10 to under 25%, 25 to under 50%, 50 to under 75%, 75% and over) on one single-hue ramp, which has steps in lightness so that it reads without colour vision. Dark mode inverts the ramp.
- **Readout.** Hovering a line shows the cell: every lever, all the bands of the three axes, and the six and nine completion, fund size and `maj50` columns as stored. When the selectors leave exactly one cell, it is pinned.
- **Table.** The matching cells, up to 60, in a table under the chart, so a line can always be read off as numbers.

## Which cells can be reached

A selector value is enabled only if at least one cell that matches the other selectors carries it. The count "n of 228 computed cells match" is always shown; the cells that no longer match stay faint, so the viewer sees the whole grid. Nothing between cells is estimated and nothing outside the grid is offered.

## No number computed in the page

The page reads columns from the embedded file, filters rows by lever value, and draws them. The only arithmetic is placing a stored share on an axis and assigning it to one of the six legend bins to choose a colour. The bins are display, stated in the legend; no outcome is derived. The embedded data is `cells.csv` columns copied as strings (about 180 KB for the page).

## The mock

`python3 -I results/230c-dashboard/explorer_mock.py` writes `results/230c-dashboard/explorer-mock.html`, a single file (vanilla JS and SVG, light and dark by the dashboard's own tokens) from `results/385c-threshold-grid/cells.csv`. The same input gives the same bytes. I opened it in headless Chromium in both colour schemes at 1,180 px: 228 cells drawn, no console errors, and the severity colour switch and legend worked. I did not run it on a phone width, and the existing `check_headless.py` does not know the page yet (S2).

## Open questions for the author

1. **Which tier opens on each outcome axis?** The mock opens on the worst tier of each axis (20% of GDP and over; 100 years and over; under 5 years), because a share of paths there is the quantity the failure axes are for. That is a choice, and the author's rule is that no tier is privileged in wording. Options: the worst tier, or no tier until one is chosen (the axis shows the breach share, `breach_pct`).
2. **The six share bins.** The edges are a display choice. Fewer bins (four) read faster; more bins hide less.
3. **The descent axis.** One axis of 15 values, or split into start, years and shape, with the unused ones greyed for `fixed`? Splitting shows the structure but adds three axes.
4. **Where P10 to P90 per lever (OA-20261208-12) goes.** The 385c grid is a set of cells, not a distribution over a lever, so there is no P10 to P90 band on a lever axis. Per-year bands exist only in the 288c and 342c fans. Drop the bands from this view, or add the 342c fan as a separate panel?
5. **One page or two.** The 397c schedule study carries the same axes with different levers. One page with a study switch, or the grid first and the schedule as a later view?
6. **The old `dashboard` Map view** still colours by the political failure flag, labelled as a diagnostic. Replace it with this explorer once S2 lands, or keep both until S3?

## S2, once the author rules

The view goes into `results/230c-dashboard/` (the page reads the committed `cells.csv` through `slim.py`, as the other views do), with a test that the page embeds exactly the committed rows and the stated bands, and that no lever value outside the computed set is selectable; `check_headless.py` gets the new view. S2 uses no new run. If run 9 or the 401c csv lands first, the same page takes them by adding a column set, not a new view.

## Not done

- No outcome was recomputed; the stored shares are shown as stored.
- No phone-width check and no check in Firefox or Safari.
- The 342c panel, the decade panel and the 397c page are listed, not built.
- Whether the `decades.csv` or the 342c data should change the lever list is for the author.
