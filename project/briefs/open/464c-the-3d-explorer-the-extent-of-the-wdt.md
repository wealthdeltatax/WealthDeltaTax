# 464: The 3D explorer: the extent of the WDT

- **Status:** hold; unassigned (the author, 2026-12-20: axes still to explore, so S1 is a design with the author)
- **Agent:** none
- **Needs:** 463c
- **Length:** 3
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-20
- **Depends on:** 442c (the grid and export); 463c (the data layer and house style); `results/dashboard/explorer-design.md` (parallel coordinates: the existing way to read many levers at once)
- **Read:** `results/dashboard/explorer.py`; `project/briefs/open/442c-*.md` R2 R5; `project/negative-impact-register.md`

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
