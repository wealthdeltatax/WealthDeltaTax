---
id: OA-20261220-15
type: repo-question
question: Can cumulative net WDT over average wealth be added to Run 11 R1 without changing the economic model?
in-reply-to: none
supersedes: none
repo-commit: e92124c
sources: `results/442c-run11/run.py` and `results/442c-run11/measures.py` on branch `code/442c-run11` (PR 271), read 2026-12-20; `project/agents/agent-openai.md`, `project/agents/openai-session-start.md` on main
verified: read-only
confidence: high
status: new
---

## Answer

Yes, this is a reporting-only calculation; no change to the economic model is needed. The statistic can be calculated from arrays already available during Run 11's R1 extraction. However, the current output does not retain those underlying arrays, so it cannot reliably be reconstructed from the published R1 percentiles after the jobs finish. If Run 11 is already running with the current code, adding the statistic will require rerunning the affected R1 base-cell jobs (or another extraction pass that regenerates the same household arrays), not changing the model itself.

## Evidence

**What the code says**

In `results/442c-run11/run.py`, the R1 wrapper around `hl.extract` obtains:

> `fl = raw.fl`

and passes the following arrays to the reporting function:

> `st = M.burden_stats(fl['net'], fl['death'], fl['w0'], fl['income'], fl['idx'])`

The same wrapper then turns those statistics into weighted R1 rows with `M.r1_rows(...)`. The job writes the resulting R1 rows to `r1.csv`; it does not save the full `fl['net']` or `fl['w0']` arrays in its compressed job fragment.

In `results/442c-run11/measures.py`, `burden_stats` documents the inputs as:
- `net`: annual net WDT paid, with refunds negative;
- `w0`: start-of-year total wealth.

The existing multi-year R1 measures are means of annual percentages. They are not the same as cumulative net WDT divided by average wealth over the period.

**Proposed additional statistic**

For each household line and simulation path, calculate separately for years 1–30 and 31–100:

`100 × sum(net[t]) / mean(w0[t])`

where the sum and mean use the same assessment years in the window. Keep zero-wealth years in the period average; if average wealth is zero for the whole window, report the ratio as missing. Use net WDT including refunds (negative) and the existing R1 line/path aggregation and adult weights.

Suggested names: `net_cumulative_wealth_m1_30` and `net_cumulative_wealth_m31_100`.

Keep the existing annual net-as-a-share-of-wealth and mean annual percentage statistics. The new measure answers a different question: cumulative net WDT transferred over the period, relative to the average wealth held during that period.

## What I could not check

I read the Run 11 source on `code/442c-run11` (PR 271), not the live Actions workspaces. I cannot tell whether the current running jobs have already passed the R1 extraction point, nor whether the raw household arrays are retained in any uninspected external artifact. The visible driver writes R1 summary rows and the normal job fragments, not the underlying net and wealth arrays.

## Suggested next step

Guru: decide whether the additional statistic is worth a targeted rerun of the Run 11 base-stage R1 jobs. If yes, add the calculation inside `burden_stats` (or its R1 wrapper), retain the existing weighted percentile output, and label it explicitly as a cumulative-period ratio rather than an annual rate. No files under `model/` need to change.
