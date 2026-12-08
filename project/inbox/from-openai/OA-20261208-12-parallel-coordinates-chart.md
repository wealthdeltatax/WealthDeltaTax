---
id: OA-20261208-12
type: discussion
question: What single graph best communicates the 288c headline data across several levers and outcomes?
in-reply-to: none
supersedes: none
repo-commit: 1fc8085
sources: project/decisions.md, headings "2026-12-08: the lever register and the presentation data contract" and "2026-12-08: Effects are swept on both signs"; project/STATUS.md, "Recently done" (main, 1fc8085)
verified: read-only
confidence: medium
status: new
---

## Answer

Use an **interactive parallel-coordinates chart**, not a conventional 3D scatter plot. Give each selected lever and headline outcome its own labelled vertical axis; each modelled setting/path is a line across those axes. Highlight the evidence-backed reference point as one strong line, and show each lever's P10-P90 interval as a translucent band on its own axis. Use colour for one chosen headline outcome (or a small discrete status), with hover revealing the exact values. This is the most practical single view when there are more than three meaningful dimensions and the user needs to see how combinations of assumptions relate to outcomes.

## Evidence

- `project/decisions.md`, heading "2026-12-08: the lever register and the presentation data contract": the author wants "one explorable chart in three or four dimensions"; a hand-picked set of levers marks a single point whose assumptions are evidenced, with P10 and P90 limits for every lever. The data contract names `point.json`, `fan.csv`, `ribbons.csv`, `cube.csv` and `levers.csv`; ribbons are "range across the grid, not a probability".
- `project/decisions.md`, heading "2026-12-08: Effects are swept on both signs": effect levers run both negative and positive, with defaults at zero.
- `project/STATUS.md`, "Recently done": 321c adds `effect_spend_elast`; 315c adds the ETB incidence option; 312c adds the pace-carry option. The presentation therefore needs to distinguish levers with different units and types rather than pretend they share one natural 3D geometry.

**Design inference:** parallel coordinates can show multiple mixed-unit dimensions in one plot without projecting them into an arbitrary 3D space. A normal 3D scatter/surface is clearer only if the story is deliberately restricted to two input levers plus one outcome; it cannot faithfully show the full selected lever set and all its P10-P90 ranges at once.

## What I could not check

I could not inspect the current 288c brief or the generated CSV schemas from this read-only session, so the exact axis set and row semantics remain to be confirmed. I also could not inspect the dashboard renderer's available charting library.

## Suggested next step

Have the 288c presentation stage prototype the parallel-coordinates view from the five contracted files, with a small curated axis set (roughly 5-8 axes), an explicit legend that P10-P90 is a grid range rather than a probability interval, and a toggle to isolate one outcome at a time. If the plot is too dense, keep the same chart but let the reader hide/reorder axes and filter the displayed grid; do not encode more variables as colour, size and line style simultaneously.
