# 314: GDP and wage shocks in the draws, drawn jointly with the asset returns

- **Status:** done (retired, in `done/`); the Status line was left at `ready` and corrected 2026-12-21 by the guru on the audit findings (418c parts A and B)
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
- S1 done (d2e0190), S2 done (24124b5), S3 done: run 47998385202 read; `results/gdp-draws/report.md`, `tables.md`, `run-47998385202/`.
<!-- progress:end -->

## Implementation notes
```
Change report
- Task: 314c GDP (and wage) draws in the council cells
- Files changed: results/gdp-draws/run.py, tables.py (driver and tables); .github/workflows/gdp-draws.yml (study workflow); results/gdp-draws/report.md, tables.md, run-47998385202/ (the read); this brief
- What is different now: the council and comparator cells can be run with a GDP growth draw (mean 1.57%, SD 2.68 pts, lag-1 0.28, correlation 0.37 with the real return); the default is unchanged
- New or changed interfaces: none in the model. Driver switch of results/gdp-draws/run.py: stages check, base, cmp_constant, cmp_history
- Acceptance criteria: constant unchanged: met (cmp_constant matches stored 308c run 47897900858, 0 differing fields over 32 marks rows and 688 cells rows; identities 0.0; no model/ file changed, so the tripwire and 268c neutral check are untouched). Checks met: mean 1.561% (se 0.013, 1000 paths) against 1.57%; correlation 0.372 against the sample's 0.367; plus SD and lag-1. Tables for (i) and (ii) with run id, brief and commit: met (report.md). Statement on 308c: met (does not change; the WDT stays worse in b and in the tails)
- Deviations from the brief: (1) no returns.py draw, no runner lever, no levers.json or lever_smoke.json row, no model-specs change: by the author's ruling the existing gdp_paths=hist draw (146r) is reused as a driver-side switch; (2) no wage draw: the pack has no wage series; (3) pairing is by correlation 0.37, not by resampling the same year, the returns staying AR(1); (4) no tests/model/ test (the checks are the run's check stage); (5) study (i) severity is refund_total only, per-path lines not printed
- Risks / follow-ups: the severity median is 0.00 in all rows; a per-path severity print would be needed to say more. A model-level lever (levers.json) is open if the author wants it for later briefs
- Instruction friction: none
- Verification: local doc checks (check_agent_docs, build_lane_plan --check) passed; study run 47998385202 green, read; standard-checks on the PR not read
- Overview sections likely needing an update: comparator (308c verdict robust to GDP draws)
- Commit / branch: code/314-gdp-wage-draws, PR 98
```
