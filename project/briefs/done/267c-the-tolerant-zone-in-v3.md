# 267: The tolerant zone in v3: how far a taxpayer can misdeclare before the consequence rises

- **Status:** done; retired 2026-12-04 (PR 53; median zone 0.93 to 1.07 at 20m; observed 0.78 outside; declaration_runs question open)
- **Agent:** 6
- **Needs:** none
- **Length:** 3
- **Author/date:** K. Ogata with the guru, 2026-12-04
- **Depends on:** 232c (M7 headline) and 255c (corrected inputs)
- **Read:** `model-specs/metrics.md` (M7 C.1, M7c the declaration curve, M7d lost refund protection), `model-specs/outputs.yml` (O7, OD1); `research/notes/080r-declared-alpha-evidence.md` (observed understatement reaches alpha 0.78, just under the old zone edge 0.8; section 4 on O7); `research/model-audit/v1-errors.md` and `stage-B-report.md` (B1: C.1 over TW(1); the old zone 0.10 to 1.85 or 1.80); `papers/legacy/5_Valuing_Wealth.md` section 7 (the declaration heatmaps and indifference contour); `research/notes/094r-kernel-map-and-household-accounts.md` (O7 and OD1 note: no consumption argument found in `declaration_runs`, not run to confirm)

## Goal
The author has not yet checked the **tolerant zone**: the range of declaration ratios alpha (declared over true wealth) over which a taxpayer who misdeclares bears little consequence, and beyond which the consequence rises: the extra net tax, and the refund protection lost when wealth is understated. v3 has never computed it (O7 and OD1 are specified, not produced on the household arm; the only zone is v1's, 0.10 to 1.85, from an old-paper run). Compute it in the current model and see whether the zone is where the evidence puts observed understatement.

## Design
1. **Check what exists:** whether `declaration_runs` or O7 and OD1 run today at all, on which arm, with which consumption and refund rules; list what is missing before computing anything (read-only; do not fix `model/` in this brief; if a fix is needed, write the exact change as a proposal).
2. **Compute M7, M7c and M7d** on a grid of alpha (0.5, 0.75, 0.8, 0.9, 1.0, 1.1, 1.25, 1.5, 2.0, 3.0, 5.0 and a finer grid around 0.7 to 1.3) for the headline cases (no extra growth, 1.1%, 2.1% on the corrected reading), at two wealth bands, with the 2 percentage point criterion |C.1| below 2. Give the zone (lower and upper edge) with p10, median, mean and p90 over paths, and the share of paths where it is empty.
3. **The consequence side:** for each alpha the net tax paid, the refunds forgone (M7d), and the share of payers whose declared value is bought out, challenged or reassessed under the rules of the model (state them), so the reader sees how consequence grows outside the zone. Say whether the consequence is steeper for understatement than overstatement, and where observed understatement (0.78) sits relative to the edge.
4. **Sensitivity:** to the corrected growth, to the schedule (217c and a weaker and a stronger one), to the third-party reporting share (080r, routes A and B at alpha 1 by rule), and to the denominator choice (TW(1) against TW(alpha); report both, the author's decision of 2026-11-16 is TW(1)).
5. A plain statement of the zone and what it says about incentives to misdeclare, and of what the model cannot show (enforcement probability, penalty design, behaviour).
**Running it:** a driver that takes more than about 10 minutes does not run in your session. Start it on GitHub Actions with a workflow modelled on `.github/workflows/council-corrected.yml` (and its `-read` workflow), write the run id as "started, not read", and end your chat (`AGENTS.md` Tests rule 2). The author restarts you when it is green.

## Touches
`results/tolerant-zone/` (driver, report, csv, workflows). No `model/` change; a needed change is a proposal.

## Acceptance criteria
- The inventory of what runs and what does not for O7 and OD1.
- M7c and M7d over the alpha grid for the three growth cases and two bands; the zone edges with p10, median, mean, p90.
- Consequence outside the zone; observed understatement against the edge; sensitivities.
- The v1 zone (0.10 to 1.85) compared with the v3 zone and the difference explained.

## Out of scope
Enforcement and penalty design; papers; the register.

## Report back
Change report as in `AGENTS.md`.

## Implementation notes

```
Change report
- Task: 267c, the tolerant zone in v3
- Files changed: results/tolerant-zone/zone.py (driver), tables.py, report.md, results.json, zones.csv, curve.csv, tables.md; this brief (status, notes). No model/ change; no workflow (the study takes 20 s, so it ran in the session).
- What is different now: the v3 tolerant zone is computed and read. Route C line of 20m, 217c, no extra growth, O7 settings: median zone 0.93 to 1.07 (mean edges 0.87 to 1.14); with the runner's consumption and verification 0.90 to 1.13; at 5m 0.85 to 1.11; at 1m 0.68 to 1.27. Observed understatement 0.78 is outside the zone at 20m (inside on 17% of paths), near the edge at 5m, inside at 1m, and inside when Route C is a quarter of the holding.
- New or changed interfaces: none (a proposal for declaration_runs and out_support.py line 106 is in report.md section 1).
- Acceptance criteria: inventory of O7 and OD1: met (report section 1: runs on the legacy kernel line, no household arm, c 0, lam_C 0, all-Route-C, one band; all four full runs hold O7 and OD1). M7c and M7d over the grid, three growth cases, two bands (plus 1m), zone edges with p10, median, mean, p90: met (zones.csv, curve.csv, tables.md); the growth cases are the 255c all-class extra gain d added to the line, because the corrected reinvestment never reaches declaration_runs; on the corrected reading the line is g0. Consequence outside the zone, 0.78 against the edge, sensitivities (schedule, third-party share, denominator): met, with the rules stated; payers "bought out or challenged" cannot be counted: the model has no such event, only an expected-value verification share (73 to 81% of units by the sale at 5% a year). v1 zone against v3: partly met: the difference is shown (v3 at v1's growth gives 0.98 to 1.02) but not explained; v1's rate function and terminal-wealth definition were not checked.
- Deviations from the brief: no Actions run (20 s); a third band (1m) added because both asked bands sit on the plateau (w_min 0.15m).
- Risks / follow-ups: for the author: (1) whether declaration_runs should take consumption, the verification hazard and the Route A share (proposal in report.md); the sign of C.1 for understatement flips with consumption, so O7 as run in the final runs measures a different thing from the model's wealth lines; (2) v1's zone not reproduced: a guru brief to run the v1 c1 path with the 217c rate function; (3) 080r section 4's reading holds only at 5m.
- Instruction friction: none
- Verification: driver run at 1,000 paths (20 s); runs() equals declaration_runs at the defaults (checked on 50 paths); stronger schedule's mean edges equal run 5's S_high to three digits; check_agent_docs.py and build_lane_plan.py --check: see the commit. Not run: any test, rough-run (no model change).
- Overview sections likely needing an update: the O7 and OD1 note (what they compute), the tolerant zone line.
- Commit / branch: brief/267-tolerant-zone
```
