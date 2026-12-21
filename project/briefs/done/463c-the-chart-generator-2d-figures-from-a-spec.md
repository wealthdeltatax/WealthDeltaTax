# 463: The chart generator: 2D figures from a spec

- **Status:** done; PR 285 merged and retired 2026-12-21; 12 specs, scenario job, Charts tab; the x 34 job against the export's x 30 not yet checked (moved to 464c)
- **Agent:** 3
- **Needs:** none
- **Length:** 3
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-20
- **Depends on:** 442c (R2, R5: the export format); 437w (the statement); `results/dashboard/` (the existing dashboard, which stays)
- **Read:** `project/briefs/open/442c-*.md` R2 R3 R5; `results/dashboard/README.md` and `explorer-design.md`; `model-specs/parameter-provenance.md`; the schedule code (`WDT_Params.toml`, `core/`); `project/agents/agent-code.md`

## Goal
Every figure the papers need is produced by a command from a short **chart spec** and a data table, never drawn by hand. Run 12 reuses the specs on the same export format. The author's curated scenario, chosen later, is a file; picking another is a new file, not new code.

## Design (the author's wishes, 2026-12-20)
1. **A spec** (YAML or JSON, one per figure) names: the source table (`series.csv.gz`, the cell table, or the schedule function), the filters (scenario or cell id, arm, situation), x, y, series, bands (P10 to P90), annotations (the break-even fund, thresholds), axis units and a caption template. The renderer reads the spec and the manifest; it computes nothing the table does not hold (a share or percentile is read, not derived), except the exact schedule function.
2. **Two outputs from one spec:** a vector SVG and PDF for papers (a fixed house style: font, sizes, a colour-blind-safe palette that survives greyscale, light only) and an interactive HTML for the dashboard. Captions fill from the scenario id, run id, seeds and commit; every figure carries "source status: provisional" until run 12 and the tag comes from the manifest.
3. **The scenario file** (TOML): situation, pace x, fund return, levy, council, death calendar, seeds, arms, and the cell ids it selects from the export. **Default scenario so the machinery can be seen working:** run 10 reference arm C at pace x 34, fund return 4.74, situations a and b both shown, 10 phases, with the 15-phase cell beside as a labelled sensitivity. The author picks the defended scenario later.
4. **A scenario job** for what the export cannot carry: one named scenario run with full annual series and a few sample paths, writing the same tidy format (`series.csv.gz` rows with `arm = scenario`) plus `paths.csv.gz`. Costs minutes, not hours.

## First catalogue (about ten figures, each one spec)
schedule rate against wealth for the chosen schedule and alternatives (exact function, no run); the fund F, S, L and F* as a share of GDP over time with a P10 to P90 band; receipts and refunds as a share of GDP; the share of the nine taxes replaced over time and the nine together as a share of their revenue and of GDP; completion curves for the six and the nine; the gap and cumulative breach share; the beneficiary block over time; burden by wealth line as a share of wealth and of income (R1; the label says lines, not individual payers); a sensitivity panel (15 phases against 10, windows against none); a small-multiples grid of two levers.

## Steps
S1 (stop for the guru): the spec grammar, the house style on one figure from existing data (the schedule figure and the fund fan from the 342c `fan.csv`), and the list of quantities each catalogue figure needs against what `series.csv.gz` will carry (flag gaps now, while 442c S2 can still add them). S2: the renderer, the ten specs on the 442c dry-run export, the scenario job. S3: the interactive page (embedded in a new dashboard tab, no rebuild of the dashboard) and tests: every spec renders, the same input gives the same bytes, no number drawn is absent from the table, captions carry the run id.

## Done when
`python3 -I charts/build.py <spec>` (or the path the agent proposes in S1) writes the SVG, PDF and HTML; the ten specs render on the run 11 export; changing the scenario file changes the figures with no code change; tests pass.

## Out of scope
The 3D chart (464c); new model outputs beyond R5 (ask the guru); choosing the defended scenario (the author).

## Guru rulings on the S1 report (2026-12-21)
- **G1 (pace x 34 absent):** the default scenario is arm C at pace x 30, read from the run 11 export, so the default works with no run. Any other pace (x 34 included) comes from the scenario job (S2), which writes the same tidy format. The author picks the scenario later.
- **G2 (base cells carry no fund-return key):** do not touch 442c (retired). Keep the `[[cases]]` encoding (base cell = 4.74, 10 phases; sensitivity `nph=15, R=4.74`). Run 12 (461c) adds an explicit `R` and `nph` to every cell id (added to 461c).
- **G3 (no completion curve):** figure 5 is drawn from the scenario job, which has per-path completion times; until then the spec exists but renders from the three cell points only if labelled "three points, not a curve". Run 12 adds `six_complete_cum` and `nine_complete_cum` (added to 461c).
- **G4 (block on three arms and paces):** fine for the default scenario; the renderer stops with a clear message for any other cell.
- **F\* noise:** draw it as the table has it (P10 to P90 and the median); never smooth. Put a one-line note in the figure: "F* jumps where r minus g is small (the 436c identity floors the divisor at 0.01); read the band, not single years." The identity is 436c's and is not changed here.
- **Axis:** both. A spec key `y.mode` is `symlog` (the default, marked in the axis label) or `clip` (linear, clipped at a stated value, the band drawn running off the top with an arrow and the clipped value in the label). Render the fund figures in both modes; the author chooses later. Same for any future axis (the axis choice is a spec key, not code).
- **matplotlib:** add `matplotlib==3.11.2` (the pin of `council-search.yml`) to the pip pins of `standard-checks` in the same pull request, so the S3 tests run; no import skip. Report the added run time.
- **Where things live:** the tool stays `project/tools/chart_build.py`. Specs and scenarios go to `project/charts/` (inputs, not results); outputs to `results/463c-charts/out/` (the results folder starts with the brief number). Move what S1 wrote there; no `results/charts/`. A README stays beside the specs.
- **Continue to S2** (the renderer for all ten specs, the scenario job, the `cells` source for figures 8 and 10).

## Standing rule: the pair (author, 2026-12-21)
A burden or revenue figure that can be read per unit of wealth or of income is drawn as a pair of panels or a switch (`y.basis`: `wealth` or `income`), income being the change in net worth, not earned income. Death is not a taxable event; label any lien settlement as such and heirs' tax apart.
