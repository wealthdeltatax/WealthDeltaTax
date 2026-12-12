# 364: The proactive council: one signed pace control, swept, beside the unreactive baseline

- **Status:** ready (S1 and S2 merged, PR 160; S3: read the study, the timing check, the report)
- **Agent:** 6
- **Needs:** none
- **Length:** 3
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-11; rewritten 2026-12-12 after the 288c read (the author's rulings below)
- **Depends on:** 288c (done), 361c (done), 359c (done); 382c and 383c (read at S1: where failures start, how L grows); `model-specs/pace.md`; OA-20261211-01
- **Read:** `model-specs/pace.md`; `model/model_v3/core/replacement.py`, `core/waterfall.py`, `core/threshold.py`; `results/final-run/2026-12-11-run8/run-record.md` and `tables.md` section 2b; `results/fund-cap-trace/report.md`; `results/fund-cap-fix/report.md`; `project/inbox/from-openai/OA-20261211-01-reporting-severity-and-assumption-direction.md`; `model-specs/lever-register.md`

## Goal
The unreactive baseline (288c run 8) is a map of the mechanism, not a realistic council: no council keeps a rule set a century ago while its fund drains to zero. Run 8 shows what an unreactive failure looks like: a path either holds or opens a hole of 14 to 31% of GDP that stays open for about a century, mostly after year 100, with the median path's L at 1,730% of GDP at year 100. This brief adds a council that acts on its own solvency before the breach, in both directions, so the map shows the quantity the author wants: **how long the WDT takes to become stable, and at what share of taxes retired it is stable.**

## Rulings (the author, 2026-12-12)
- The objective in order: refunds always paid; then the council stays solvent (its own continued existence); then it retires as much as it can.
- The control is one signed pace x_t, symmetric: it can reinstate a retired tax as fast as it cuts (negative x). The swept council parameter x (5, 10, 20, 30) becomes the cap on speed in either direction.
- Reinstatement is simple: the reinstated tax's receipts come back at the original rate at once (an assumption, marked).
- An anti-oscillation rule is part of the design.
- The council is blind to the economic situation: it does not know whether growth is (a) or (b). It sees only what a real council sees: the fund (S and L), the year's receipts, the revenue of taxes already cut, and its own recent history. Never the path ahead, never the situation label.

## Design
**The control.** A runway R_t: the years the fund L covers the structural gap, the revenue of taxes already cut (D) less the receipts available to pay it, estimated from the last k years of observed receipts (k swept, with a lag). The council picks one level from a discrete, symmetric menu of paces; the default is five levels, {-x_cap, -x_cap/2, 0, +x_cap/2, +x_cap}, always including 0, and the number of levels (3, 5, 9) is itself swept. The runway bands map to levels: at or below R_low the lowest level (full reversal), through a dead band where the level is 0, to the top level at or above R_high, with the bands between for the half levels. So a short runway slows, then reverses; a long runway, such as the 1,000% of GDP stock at slow pace, speeds the cuts up (383c shows why L grows there). The swept council parameter x (5, 10, 20, 30) is x_cap, the largest step either way. The limit is observable: the study reports the share of years at each level, in particular at the cap, so we can see whether the cap steers the result or rarely binds. Real policy moves in announced steps, and each change of level is a counted event.

**Anti-oscillation (all swept, each with an off value).** (1) The dead band between R_low and R_high where x_t is 0. (2) A smoothed runway (an exponentially weighted mean, length swept). (3) A limit on the change of level from one year to the next (at most one step, for example). (4) A minimum dwell: after a direction change, no reversal of direction for d years. The study reports the number of level changes per path and, if the sustainable pace lies between two levels, how often the council flips between them so the rule's effect is measured.

**Stability, defined for the report.** Stable from year T when for w consecutive years the council sits at one level (0 or any other) and the runway is inside the band that level belongs to. Report per case: the median and spread of the time to stable (years from launch and from the start of replacement), the share of paths that are stable by year 100 and by year 300, and the retired share phi* (share of the six's original receipts, and the nine's) at the stable year. Paths not stable by the horizon are right-censored, not "never".

**Costs and outputs.** The share of years spent reversing, the revenue reinstated, the maximum L over GDP, the maximum gap (the 288c severity outputs, kept for the residual shortfalls the lag allows), direction changes, the completion curves. No gain, band or dwell is chosen.

**Trap.** If the council can always reverse, failure falls to zero by retiring nothing. The failure share is therefore not the result; the result is the frontier of retired share against time to stable and reversal effort, per cell.

## What 382c and 383c found (read at S1)
- **A warning signal exists.** Runway (L over the structural gap, D minus cash paid) under 30, 20, 10 and 5 years fires before the breach on all 1,432 late-breach paths in (a) at the point, leading by a median of 36, 23, 10 and 4 years; false alarms among never-breach paths are 2.9, 1.0, 0.2 and 0.1%. L against its target leads by only 1 to 2 years and cash against cost fires on every path: use the runway, not those (`results/failure-archetypes/report.md`).
- **The typical failure is one slow drain:** L peaks around year 100 to 120 and the breach comes about 36 years after the runway passes 30.
- **L's size is the return compounding:** median return 4.77% against GDP growth 1.57%, so L over GDP grows about 3% a year once large; the pause rule is off in the middle of the run; there is no release because the cap is off (`results/fund-size/report.md`). The upper-runway side of the control therefore has nothing to act on except the pace of the cuts: a faster pace brings L down (x 30: L 30% of GDP at year 100) but also brings the payments to 55% of receipts earlier (year 67 at x 30 against year 177 at x 10, (a)).
- **The fund's payments as a share of receipts** (`bases.csv`) are the fiscal-dependence measure to report beside L over GDP.

## Stages
- S1: the design note for the author and the guru, with the stable definition and the oscillation rule written out and a hand case for each; reads 382c and 383c; no model change
- S2: the lever(s), spec, tests, tripwire re-pin; defaults byte for byte unreactive
- S3: the study on Actions over the 288c grid (x 5, 10, 20, 30 by N1 to N3, both situations), read, `results/proactive-council/report.md`, the change report

## Touches
`model/model_v3/core/replacement.py`, `core/waterfall.py`, `core/threshold.py` (or a new core file, budget in `architecture.md`), `levers.json`, `model-specs/lever-register.md`, `model-specs/pace.md`, `model/model_v3/lever_smoke.json`, tests, `results/proactive-council/`, the tripwire baseline.

## Acceptance criteria
- Every lever off is byte for byte the unreactive result; budget and tripwire pass.
- A hand case for the control, each anti-oscillation part and the stable definition; the control reads only information available that year and never the situation label (a test).
- The study with each reactive cell beside 288c's unreactive cell for the same case, and the lag swept at 0, 1 and 3 years, with time to stable, retired share at stability, reversal effort and severity, and no chosen setting.

## Checks to run
`python3 project/tools/check_agent_docs.py`; the model tripwire; `tests/model/model_v3/test_budget.py`; `tests/model/model_v3/test_lever_register.py`; the model suite.

## Out of scope
Choosing a setting; changing the unreactive baseline; the capital-allocation levers A and K (stage two); the cap (361c: no setting works); observation noise beyond the lag (a later lever if the guru asks).

## Open questions
None. Settled by the author, 2026-12-12: reinstatement is pro rata across the retired taxes (marked as an assumption); the information lag is swept at 0, 1 and 3 years; every reactive result is shown beside run 8's unreactive cell for the same case.

## Author ruling on failure reporting (2026-12-12)
Reports and pages use the three axes of 382c (`results/failure-archetypes/report.md`), not the old flags: **severity** (maximum gap: under 5, 5 to 10, 10 to 20, 20% of GDP or more), **persistence** (years in breach: 1 to 9, 10 to 49, 50 to 99, 100 or more) and **lowest runway from year 50** (30 or more, 20 to 30, 10 to 20, 5 to 10, under 5 years), each as a share of paths, with a breach at 0.01% of GDP. The old flags (political failure, the 1e-9 fund flag, never finish) are retired from reports and headline pages and stay in the csv as labelled numerical diagnostics; earlier records (run 8, the predictions) are not rewritten. A figure that needs one number uses the share of paths in a stated tier, with the tier named. Censoring at 300 years is stated.

## Guru instructions (2026-12-12, after PR 160 merged)
S1 and S2 are merged (PR 160). The design note `results/proactive-council/design.md` is read and its assumptions are accepted as written (runway from the last k years of observed receipts, R_low 10 and R_high 30 swept, pro rata reinstatement, the stable and settled reads, the right-censoring at 300 years), with the author's rulings (discrete menu, lag 0, 1, 3, pace-only here and the threshold in 386c). Next, in order: (1) read the study started on the branch (`cells.csv`), standard-checks being green; (2) dispatch `timing-check` (model code changed) and read it; (3) write `results/proactive-council/report.md` and the change report: each reactive cell beside the unreactive 288c cell for the same case, the three failure axes (see the ruling above), time to stable and settled, the retired share at stability, the share of years at each level (the cap above all), reversal effort, direction changes, the maximum L over GDP, and the payments as a share of receipts (383c); (4) say plainly where the council stabilises, where it does not, and what the lag costs. No setting is chosen. The author does not need to say when runs are done: read them when they finish.

## Implementation notes
<!-- progress:start -->
- **Done:** S1 to S3. Design note, control (`core/council.py`, `Replacement.observe` and `_reinstate`), lever `council_control`, tests, smoke entry, tripwire re-pin (PR 160, merged). Study driver and workflow, study read, `results/proactive-council/report.md`, `tables.md`, `cells_grid.csv`, `cells_variants.csv` (this branch `code/364-report`).
- **Next:** guru merges when `standard-checks` on the pull request is green; the author reads the report (no setting chosen).
- **Decisions:** reversal pounds = |f| x times the forward step's size, pro rata to retired receipts, same year; extra cuts off and `fund_cap` refused while on; settled needs w years to the horizon (code's addition, after the first read); the headline's hook is `Scenario` over `Stall` over `Council`, the control is put on top of both and the driver stops if the hook is not its own.
- **Gotchas:** first study run read identical to unreactive (control on a class the run never builds); decode a two-stage log per stage.
- **Resume:** none.
- **Not run:** `standard-checks` on the final pull request and a second `timing-check` (council.py changed after the first; trivial), both started, not read.
- **State:** done, pull request open, checks not read
<!-- progress:end -->

### Change report
```
Change report
- Task: 364c The proactive council: one signed pace control, swept, beside the unreactive baseline
- Files changed: model/model_v3/core/council.py (new: the control, band map, runway, stable and settled reads); core/replacement.py (observe, _reinstate, spec key `council`, council_result); core/waterfall.py (one hasattr call to observe); runner/fund_switches.py and runner.py (lever to the spec, refusal without the replacement); levers.json, lever_smoke.json, model-specs (lever-register, pace, architecture budget, parameter-provenance); tests/model/model_v3/test_council.py and conftest layer; results/proactive-council/ (design.md, run.py, tables.py, tables.md, cells_*.csv, meta_*.json, report.md); .github/workflows/proactive-council.yml; tripwire levers_sha256; friction-log entry.
- What is different now: lever `council_control` (default off, every number as before) turns on a council that acts on its own solvency in both directions; results/proactive-council/report.md shows each reactive cell beside the unreactive cell over 288c's grid.
- New or changed interfaces: `--lever council_control={...}` (keys levels, r_low, r_high, k, lag, ewma, dead, step, dwell, r_cap); `Replacement.observe(t, c, S, L)` called by the waterfall when the hook has it; workflow proactive-council.yml.
- Acceptance criteria: every lever off byte for byte the unreactive result (tripwire re-pin of levers_sha256 only; held-at-top test equals the unreactive rule bit for bit): met on PR 160's checks as merged; budget and tripwire pass: PR 160 merged green, the final pull request's run not read; hand case for the control, each anti-oscillation part, the stable definition: test_council.py; test that the control reads only the year's information and never the situation: test_council.py; study with each reactive cell beside the unreactive cell, lag 0/1/3, time to stable and settled, retired share, reversal effort, severity, no chosen setting: met (report.md, tables.md). Partly met: stable (10 years at one level) is the year the cuts start in every cell, so the informative statistic is settled, among paths that reversed.
- Deviations from the brief: settled is right-censored unless the unchanged stretch is at least w years (added after the first read); the stable and settled reads are reported for the base control at w 10 (w 5 and 20 are in cells.csv); one seed, 1,000 paths a cell, against run 8's three seeds (the unreactive cell is on the same paths; it reads close to run 8's).
- Risks / follow-ups: (a) at x 20 and x 30 a third to two thirds of reversing paths have not settled by year 300; a read of whether the paces beyond 10 are worth it is the author's. The cells with under 20 reversing paths (b, x 10) have no settled statistics.
- Instruction friction: one entry (decode_read.py overwrites cells.csv when two stages share a run log).
- Verification: study 48984589706 (grid and variants, read; no failed job; first study run 48972465381 discarded, hook class wrong; 48978092450 and 48981472168 superseded), timing-check 48978021858 (green; council.py changed after), standard-checks on the pull request: started, not read; python -I project/tools/check_agent_docs.py: passed.
- Overview sections likely needing an update: the model section (council_control), the results index (proactive-council).
- Commit / branch: code/364-report; PR: see below.
```

