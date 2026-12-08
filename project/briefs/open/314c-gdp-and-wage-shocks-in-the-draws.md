# 314: GDP and wage shocks in the draws, drawn jointly with the asset returns

- **Status:** ready
- **Agent:** 5
- **Needs:** none
- **Length:** 3
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-07
- **Depends on:** 308c, 268c (done)
- **Read:** `results/current-system-comparator/report.md` (308c: "GDP growth is identical on every path, no wage draw: the current system's risk is understated"); `model/model_v3/core/returns.py` (the draws, `block_bootstrap`, the streams; the pairing of years); `core/pack.py`; `model-specs/inputs.md` (JST rows: which series the pack holds, GDP, wages, real returns); `model-specs/comparator.md`

## Goal
The council's GDP grows 1.57% a year on every path. So the comparator (308c) understates the current system's exposure, and every WDT result runs on an economy that never has a recession except an explicit stall. Add GDP and wage draws taken from history in the same years as the asset returns, so a bad year for assets is the bad year for output that it was in the data.

## Design
1. **The draw.** A GDP growth and a real wage growth path per draw from the pack's history (JST UK, and whatever wage series the pack holds; if it has none, GDP only, and say so), by the same block bootstrap and the same year pairing as the real return paths (a block carries returns, GDP and wages of the same years). Mean GDP growth is re-anchored to today's 1.57% so the grounded case's mean is unchanged and only the variance and the correlation are new (state the anchoring and the sample mean it removes).
2. **The lever** `gdp_draw: constant|history` (default `constant`: today's 1.57% on every path, byte-equal, every stored result unchanged), and `wage_draw` likewise. Under `history` the replaced taxes' receipts follow the drawn GDP (and wages for income tax, NI and VAT, if the wage series exists), the levy follows GDP as today, the fund and the households are unchanged.
3. **Checks.** `constant` byte-equal; under `history` the mean of GDP growth over the paths equals 1.57% within sampling error; the correlation between a draw's GDP growth and its real return equals the sample's within sampling error; the neutral check against 268c (`constant`).
4. **Studies.** (i) The council base cell, both situations, 200 paths by three seeds: the six's and the nine's median time and never-share, fund and political failure, the refund promise (310c's severity), `constant` against `history`. (ii) Re-run the 308c comparator under `history` (both systems): where the WDT is worse and where better now, and whether the current system's understated risk changes the 308c verdict.

## Touches
`model/model_v3/core/returns.py` (the draw), `runner/` (the lever), `levers.json`, `lever_smoke.json`, `model-specs/inputs.md` (only if a row is added; judgement rows named), `model-specs/comparator.md`, `tests/model/model_v3/`, `results/gdp-draws/` (new), its workflow. Name the layer, budget and tripwire rows (guru checklist). Streams are appended to, never reordered.

## Stages
- S1: the draw, the lever, tests; push. S2: studies (i) and (ii); dispatch with `[run]`; push. S3: read; report; change report; pull request.

## Acceptance criteria
- `constant` unchanged (0 differences, tripwire, neutral check).
- The checks in 3 pass; the study tables for (i) and (ii) with run id, brief and commit; a statement of how the 308c verdict changes.

## Out of scope
Fitted models of GDP or wages, forecasts, behavioural response, a demographic or automation drift (308c's swept rows), the effects levers (311c).

<!-- progress:start -->
- S1 done (d2e0190): `results/gdp-draws/` driver and tables, `.github/workflows/gdp-draws.yml`. The lever `gdp_draw: constant|history` is a driver switch reusing the existing `gdp_paths=hist` draw (author ruling); no `model/` change; no wage lever (the pack has no wage series).
- S2: study run 47998385202 (stages check, base, cmp_constant, cmp_history; commit 24124b5) started, not read.
<!-- progress:end -->
