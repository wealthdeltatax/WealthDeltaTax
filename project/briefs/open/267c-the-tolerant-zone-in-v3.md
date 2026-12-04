# 267: The tolerant zone in v3: how far a taxpayer can misdeclare before the consequence rises

- **Status:** ready
- **Agent:** none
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
