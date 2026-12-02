# 217: Screening sweep of the new fund and replacement rule

- **Status:** done; retired 2026-12-02 (guru review: criteria met; report and merged full run read, no rerun)
- **Agent:** 6
- **Needs:** none
- **Length:** 2
- **Author/date:** K. Ogata with the guru, 2026-11-30
- **Depends on:** 216c
- **Read:** `model-specs/swf-redesign.md` sections 4, 6, 9, 11 and 12; `results/wiring/` and `results/replacement-time/` reports; `results/fund-cap/early_check.py` (the driver pattern); `results/feasibility-map/` (the old rule's failure)

## Goal
Draw the boundary the author wants to see: for each yearly cut x, what replacement time and what failures result, with failing runs shown. A 200-path directional screen, not tail probabilities and not the first official run.

## Decisions (author, 2026-11-30)
Sweep x from 1% to 10%, every whole percent if run time allows; include failing runs; the measures may change as results arrive, with the events recorded per path, the 75% figure reported beside any new measure with the reason, and the rules and the measures not changed in one comparison; no central x is needed.

Author, 2026-12-01: E1 is shown as a limit case and no extra-cut case is named central before this sweep. The running cost is held at 20 basis points of fund assets through stage 1; 5 and 55 are a stage 2 family, changed on their own.

## Design
One driver script, `results/screening/sweep.py`, that runs a grid and writes one JSON of per-point results and the per-path event records (so a new measure is computed offline without rerunning).
- Stage 1 (first session): x in {1, 2, 5, 10}; n in {0 (plain 3 A), 1, 3}; extra-cut case E0 to E3; p = 0.75; both arms; `median_mid`; 200 paths, seed 20261118. That is 48 points a arm. Report replacement time T(0.5), T(0.9), T(1.0) for the six and for all nine, the fill period, the fund failure share, the political failure share, paused years, the L backstop draws.
- Stage 2 (second session): fill around the stage 1 boundary: every whole x in 1 to 10, p in {0.5, 0.75, 0.9, 1.0}, n in {0, 1, 2, 3, 5}, as the run time allows (the ceiling is 640 points a arm; say which were run and why). Change one family of settings at a time.
- Tables: replacement time by x and case; both failure shares by x (with the 75% line); the effect of n and p; the fill period; the schedules in which the fund stops being able to pay refunds, if any. State plainly where the old rule's boundary moves.
- Label the whole as exploratory. Do not recommend a central x; say where each reading breaks.

Guru, 2026-12-01 (223c retired, so both arms may run; the household figures are those of the fixed code): the household arm runs with market paths, and 221c part A found two faults there (an I1 stop at 200 paths and a refund that can charge the family); 223c fixes them. Household points before 223c would carry both. 221c part B (the headline default) is not needed. The schedule under the waterfall is named with `--grid-point` (216c); the sweep chooses the points.

Author, 2026-12-01 (night): the household `pre` rounding case (223c report, section 4: a line alive just above the 1e-12 floor; 17 of 135 walks at 200 paths hold one, no stop today) is briefed only if a sweep walk stops. Report in the sweep whether any walk stopped on I1 or on the account identity; if one did, stop that point, record it, and tell the guru.

## Touches
`results/screening/` (driver, JSON, report), `results/speedup/ledger.md`, `project/agents/friction-log.md` (append only), `project/lane-plan.html` and the agent table in `project/STATUS.md` (generated; only if this header changes). No model code.

## Acceptance criteria
- Stage 1 table complete for both arms, with the per-path event records saved.
- The report states the run time and the size; stage 2 lists the points run.
- No rule or measure changed between two compared points; any new measure comes with its reason and the 75% figure beside it.

## Checks to run
`python -I project/tools/check_agent_docs.py`; the driver's own smoke at 20 paths before the full run. No model suite: no model code changes.

## Out of scope
Changing any rule or the model; the first official run; tail probabilities.

## Open questions
None.

## Review of stage 1 (guru, 2026-12-01 night; read on the branch `brief/217-screening-sweep`, no rerun)
Stage 1 is accepted as an exploratory screen: both arms, 48 points, per-path records saved, no rule or measure changed between compared points, E1 labelled a limit case, readings match the tables (spot-checked readings 1 to 4 against them). Before stage 2:
1. **Legacy numbers predate 224c.** The legacy arm still charges the family a negative refund until 224c merges. If 224c is merged before stage 2 runs, rerun the legacy stage 1 (36 s) and replace its tables; say in the report which commit each arm ran on. If not merged, say so in the report and keep stage 2 legacy points labelled "before 224c".
2. **State the identity result.** The brief asks whether any walk stopped on I1 or the account identity. The report does not say; add one line per arm (none stopped, or which).
3. **The political failure share is saturated** at 100% for every E1 to E3 point, so it cannot tell them apart. Keep it (it is the spec's measure, 75% beside it) and add, with this reason, the mean share of years paused beside it in the stage 2 tables (the data is already in the records; the paused-years column exists).
4. **n = 1 against n = 0:** the report says it is not traced. In stage 2 add one line saying whether D exceeds 3 A at n = 1 in the model's own numbers for the schedule used, or that it was not checked.
5. **Yearly series for the dashboard (author, 2026-12-02).** For every point, also save p10, median and p90 by year of: S and L balances (percent of GDP), the retired taxes' receipts and the relief, refunds paid and unpaid, total tax over GDP, the GDP index and the market return; and the full per-path series of these for five chosen points (the base, one E1, one E3 point, x 1% and x 10% at E0). The data is already in `core_run`; only saving is new. Do this in stage 2 if it is cheap; otherwise say so and the guru writes a follow-up. No dashboard is built in this brief.
Stage 2 may proceed with the one-family-at-a-time rule; o (5, 20, 55) changes on its own.

## Implementation notes
<!-- progress:start -->
- **Done:** stage 1 (48 points per arm) and stage 2 (400 points per arm: families X, P, N, O, one changed at a time); per-path records and the yearly series (p10, median, p90 for every point; full per-path series for five points) saved; report answers review notes 1 to 5. All runs are on `a9fc1a7`, after 224c; the legacy measures were identical before and after 224c.
- **Next:** guru review.
- **Decisions:** one schedule (the 207c point), family crossings left out to keep one change at a time; political failure over the whole 100 years; total tax over GDP not saved as a series (baseline plus M1).
- **Gotchas:** the stage 1 remark "3 A dominates" is withdrawn (the n term binds in 19 to 31% of years at n = 1, with no outcome change); p and n move no outcome measure; `results/screening/` is 45 MB (the npz files).
- **Resume:** (branch `brief/217-screening-sweep`)
- **Not run:** family crossings.
- **State:** done, merged
<!-- progress:end -->
