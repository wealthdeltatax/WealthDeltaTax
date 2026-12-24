---
id: OA-20261208-13
agent: openai
status: new
type: design-recommendation
confidence: high
created: 2026-12-08
scope: 288c presentation chart
---

# 288c interactive chart: scenario explorer

## Recommendation

Build one interactive chart explorer with three coordinated views over the five 288c output files. The default view should be a 2D response heatmap/contour map, with an optional 3D surface mode. Do not use parallel coordinates as the main presentation: they are hard to read and do not naturally communicate the model's response surface.

This recommendation is based on the actual 288c brief and `model-specs/lever-register.md`, not a generic chart preference.

## View 1: scenario landscape (default)

Use `cube.csv` as a response map:
- horizontal axis: one selected cube input;
- vertical axis: a second selected cube input;
- third cube input: a slice selector/slider, so the user can move through its values without pretending it is a fourth continuous screen axis;
- cell colour: one selected outcome;
- hover: exact coordinates, selected outcome, and all four outcome values;
- click: pin a scenario and show its coordinates and outcome values in a compact readout.

The cube's intended inputs are pace x, end threshold and wealth-growth gap, or the alternative situation (a)/(b) and effects B1/e that close the gap. The exact axes should follow the final cube schema and the values actually present; do not assume all dimensions are continuous. Where the cube has three input dimensions, show two and slice the third.

Provide an outcome selector for the four specified cube outputs:
1. six-tax median replacement time;
2. nine-tax never-share;
3. refund-promise severity;
4. fund failure.

Use meaningful, metric-specific scales and labels. Do not use one shared colour scale across unlike units. A diverging scale is appropriate for signed effects only; use sequential scales for non-negative shares, years or severity. Add a visible legend with units.

Show the hand-picked point as a distinct marker only when its coordinates are represented in the cube. If it is outside the grid or not an exact cell, state that rather than silently snapping it. Keep the point's evidence status accessible from `point.json`.

Optional 3D mode should render the same selected two inputs and outcome as a surface, with the third input still controlled as a slice. Keep the heatmap as the default because it is easier to compare cells, read exact values and use accessibly. 3D is an alternative perspective, not the only way to read the data.

## View 2: 300-year path fan

Use `fan.csv` for the hand-picked point, selected situation and selected metric:
- x axis: year 1 to 300;
- central line: P50;
- shaded band: P10 to P90;
- selector for metric and situation;
- hover readout: year, P10, P50, P90.

This is a distribution across model paths at the selected point. Label it as such. It is not the same thing as the one-at-a-time lever range in View 3.

Metrics available from the brief: share of six replaced, share of nine replaced, S+L as % GDP, payer share, net WDT as % GDP, bloc, half, maj50, unpaid-refund severity (peak and total), and political failure.

## View 3: lever sensitivity

Use `ribbons.csv` to show one lever at a time around the hand-picked point:
- lever selector, grouped or filtered by environment, policy, effect and judgement;
- horizontal axis: lever value across its registered range;
- vertical axis: selected outcome;
- show P10-P90 as a band and P50 as a line/points;
- selectable reporting year (25, 50, 100, 300) and the six/nine median-time and never-share summaries;
- show the selected lever's kind, default, range, originating brief and evidence note from `levers.csv`.

The ribbon label must say exactly in substance: **range across the grid, not a probability**. These are designed sweeps, not sampled likelihoods. Keep each lever's range visible, including negative and positive sides for effects.

## Shared controls and evidence

- Situation (a)/(b) remains explicit. Do not average them into a synthetic central case.
- A reset-to-hand-picked-point control returns all selections to the author's evidence-backed point.
- Show a compact coordinate/evidence panel sourced from `point.json`: environment evidence, policy choice, effect at zero/evidence missing, or judgement. Do not present policy choices as empirically estimated.
- Use `levers.csv` for labels, units/ranges, kind, brief and evidence. Do not hard-code a second lever register in the page.
- Keep run id, brief, commit, seed/path information and the caveat that ranges are not probabilities available in a details panel.
- Preserve the 288c distinction between grounded effects at zero and non-zero sensitivity cases.

## Layout

One main plotting canvas with a small view switcher: **Landscape | Over time | Lever sensitivity**. Controls sit above the canvas; the selected scenario and evidence readout sit beside or below it. The selected point/scenario should persist when switching views where the dimensions overlap.

This is one coherent interactive explorer, not an attempt to draw cube, fan and ribbons on the same axes. The three data products have different mathematical structures and need different visual encodings to remain honest and legible.

## Implementation fit

The current dashboard is a self-contained HTML/CSS/JS page with inline SVG and no external network or chart library (`results/230c-dashboard/report.md`, `results/230c-dashboard/build.py`). Extend that pattern unless the author explicitly approves adding a dependency. A custom SVG heatmap/contour view, fan band and ribbon band are feasible without introducing a remote library. The existing dashboard build is a data-page builder; the 288c presentation can be a separate page or a new dedicated view, reading the committed CSV/JSON outputs only. It must not rerun the model.

## Guardrails

- Do not interpolate or smooth sparse cube cells in a way that implies uncomputed values. Missing cells remain visibly missing.
- Do not call P10-P90 a confidence interval or probability interval unless the model's sampling design supports that interpretation.
- Keep units and metric definitions attached to every axis and tooltip.
- Do not silently combine P10/P50/P90 from different situations or levers.
- Do not let the 3D mode replace the 2D exact-value view.
- Do not change 288c's model runs or data contract to suit the chart. If the final cube schema cannot support a requested axis arrangement, adapt the controls to the schema rather than inventing data.
