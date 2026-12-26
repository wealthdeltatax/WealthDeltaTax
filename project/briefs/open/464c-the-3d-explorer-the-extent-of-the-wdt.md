# 464: The 3D explorer: the extent of the WDT

- **Status:** hold (author, 2026-12-24): the author will get to it later. S1 and S2 merged (PR 291); S3 (the walk-through) and the boundary surface remain; Manual mode
- **Agent:** none
- **Needs:** none
- **Length:** 3
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-20
- **Depends on:** 442c (the grid and export); 463c (the data layer and house style); `results/230c-dashboard/explorer-design.md` (parallel coordinates: the existing way to read many levers at once)
- **Read:** `results/230c-dashboard/explorer.py`; `project/briefs/open/442c-*.md` R2 R5; `archive/project/2026-12-26/negative-impact-register.md`

## Goal
An interactive 3D chart of the space the WDT works in: where the promise holds, where it fails, how far the design reaches. **The axes are interchangeable** (the author, 2026-12-20: still to explore): any three of the lever and outcome columns can be put on x, y, z and colour, and the viewer can swap them. The chart is for exploring and presenting; papers use 2D slices of the same data (463c).

## Rules
1. **Only computed cells are drawn as points.** Nothing between cells is estimated unless labelled. A boundary surface (where breach crosses a stated level) may be drawn between computed neighbours only, shaded differently and labelled "between computed cells"; it is off by default.
2. **No tier or level is privileged** (the author's rule): the breach level, the year and the failure band are selectors, never defaults chosen by the model; the page opens with the band the 442c report calls its primary and says so.
3. **Light and dark**, readable at phone width; a table of the selected cells under the chart (the explorer's pattern); keyboard controls for rotate and swap; a flat 2D slice view (the same data, two axes, a third as a selector) beside the 3D, because 3D is hard to read exactly.
4. The lever and outcome columns come from the 442c export (typed axes in the manifest), so run 12 loads without change.

## Steps
S1 (design with the author; stop): candidate axis sets from the export's columns (pace x, fund return, levy, council lag, death calendar, situation, assessment window; outcomes: breach at year 100 and 300, six and nine completion, fund as a multiple of F*, shortfall, block share), a static mock on real run 10 or 11 data, and what each choice shows. S2: the page, axis swapping, slice view, boundary option, tests (every point equals a table row; swapping axes changes only the projection; same input gives the same bytes). S3: the author's walk through.

## Out of scope
Estimating outcomes between cells; the papers' figures (463c).

## Before you build (guru, 2026-12-21; from 463c's report)
- **Check the scenario job against the export first.** 463c's scenario job imports run 11's cell function, but its x 30 result was never compared with the export's x 30 cell. Run the job for the x 30 reference cell and confirm every series quantity equals the export's (percentile sketches approximate with several seeds: compare within the stated tolerance, report any difference). If they differ, stop and report: the 3D explorer reads both.
- **Read the charts README and specs** (`project/charts/`): the grammar, the house style, the `y.mode` axis switch (`symlog`, `clip`), the scenario file. The explorer reuses them, not a second system.
- **Standing rule: the pair.** A burden or revenue axis is offered per unit of wealth or of income (income = change in net worth), as a switch.
- **The data:** the series (`results/442c-run11/export/series.csv.gz`, 38.6 MB, committed), the cells and R1 exports, the scenario job output; the council-design runs' export (480c, 485c to 488c) replaces them later with explicit `R` and `nph` in cell ids and the funding, stability, payability and equity tables (461c R6 to R11): keep the axis list data-driven so new columns appear with no code change.

## Guru rulings on the S1 design note (2026-12-21 14:10; the guru's recommendations where the author has not ruled; the author may overrule any)
- **Pre-build check: passed.** The scenario job reproduces the export's x 30 cell: 25,200 numbers compared (p10, p50, p90 and n_paths of every quantity and year, both situations), 0 different within 1e-9; the job also carries `six_complete_cum` and `nine_complete_cum`, which the export lacks (run 12 adds them).
- **Q1:** one point per cell, mean of the seeds, each seed in the readout and the table (the mock's choice).
- **Q2:** open on axis set A (pace, fund return, breach any year; "where does it fail"). It is a starting view, not a ranking; any set is one click.
- **Q3 (finding 1):** 480c carries every lever as a typed column (it took the retired 461c's R12a). Until then the explorer draws arm C and the windows arm and states which arms it cannot draw; it does not read the series `cell_id`.
- **Q4:** the boundary surface stays off by default, between computed neighbours only, the level a selector with no default; build it after S2 passes.
- **Q5:** the page opens with no band named primary; the panel title names the outcome.
- **Q6:** R1 stays out of the explorer for now (the 463c `burden-by-line` figure serves the burden); revisit when 473c's pair lands.
- **Q7:** the arm is a selector and one arm is drawn at a time; the windows arm is a selector value; P1 and P2 follow once R12a is in.
- Continue to S2.
