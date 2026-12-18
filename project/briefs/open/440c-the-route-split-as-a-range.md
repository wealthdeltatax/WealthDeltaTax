# 440: The route split as a range: what the valuation route mix does to the headlines

- **Status:** review; S1 to S4 done (PR 255, `results/route-split/report.md`); the author ruled 2026-12-18: the five statements approved, the register split stays (ranges carry the statements); merge on a green check
- **Agent:** 3
- **Needs:** none
- **Length:** 2
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-18
- **Depends on:** 428c (the rough sweep, `results/declaration-thorough/sweep.md`, now on `main`)
- **Read:** `results/declaration-thorough/sweep.md` and `sweep.py`; `model-specs/inputs.md` rows I-D13a to I-D13e; `model-specs/judgement-decisions.md`; `model/model_v3/core/base.py`; `project/brief-suggestions.md` ("The register's route split is not anchored on UK composition")

## Goal
The register puts 58% of wealth on the fungible routes (A and C) and a framing split of A 50, B 25, C 8, D 17 (a judgement, not an estimate). UK composition gives 22% (ONS Wealth and Assets Survey 2020-22, non-pension) to 33% (Wealth Tax Commission paper 1, with business wealth) on those routes. 428c's rough sweep (200 paths, one seed) found the mix moves the tax in years 1 to 30 more than misdeclaration does. The author rules: **show it as a range, never a single value.** This brief turns the rough sweep into a stated range on every headline, and leaves the register's central value to the author.

## Decisions (author, 2026-12-18)
- A range: the register keeps its central split (the model default does not move) and the report states the range the headlines take across the UK-anchored mixes.
- Which mixes: the register's, the UK mixes 428c tabulated (with and without business wealth, little self-declaring, all self-declared) and the self-declaration shares as a sweep (no UK data say what people would choose).
- Model focus only; old papers are not updated.

## Guru's rulings on S1 (G1 to G5, 2026-12-18; S2 may start)
`results/route-split/s1-inventory.md` (branch `code/440c-route-split-range`) is approved as proposed, with these answers.
- **G1, council:** the base is the **proactive council at lag 1, lien on**, as 431c, 433c and 436c use and as run 10 will (a council that does not react breaches by construction, so it cannot carry the fund and breach headlines). The **tolerant zone** keeps 428c's unreactive council so it ties to that study; state both bases in the report. Take the setting from the base 427c verified; do not invent a third.
- **G2, x:** x 10 and x 34 are right (the 433c and 436c grid: x 10, 34, 70). Drop x 40. Add x 70 for the honest cells only if the plan stays under about 3 hours; say which you ran.
- **G3, the block:** yes, 434c's household-arm block (its driver `results/ldw-household/run.py` is on `main`; 434c is parked, not retired). Use it at one target only: the steady-state block at 8% of GDP, council shape, cap 1.0, wealth and income independent, with the peak receipts beside it. No correlation arms, no tau_0 x k, no caps.
- **G4, the tolerant zone:** run it on all five named mixes (not on the self-declaration sweep points), with the four alphas of the plan, three seeds. The zone is a headline.
- **G5, fund and breach:** report both beside the four headlines (the nine's completion year, the tax by period, the zone, the block), and the nine's completion year with its seed range. The 428c sweep is rough; do not carry its numbers into the report.
- **The sweep** (sC = sD at 0, 0.1, 0.25, 0.5, 0.75, 1.0 with f 0.33, one run at f 0.22, plus the register's take-up) is approved. Label the low-self-declaring and all-self-declared mixes as brackets, not estimates (no UK data say what people would choose); keep the ONS caution (accredited status suspended).
- **Cost:** `--plan` must give the measured figure; if the whole plan exceeds about 3 hours of wall time, tell me before S3 and name what you would thin.

## Author's rulings on the report (2026-12-18)
- The five paper statements (tax in years 1 to 30, the nine, the fund, breach and unpaid, the block) are approved as drafted in the report, as ranges. The register's central split (50/25/8/17) stays; no register row moves. The all-self-declared mix remains a bracket, not an estimate.
- The brief stays open until the PR merges; then retire.

## Design
1. **S1: the inventory (read only).** The route mix as the code uses it (`core/base.py`, the household arm routes non-pension wealth only); which outputs the mix touches (the tax in years 1 to 30 and later, the nine's completion year, the fund, the breach, the block); the mixes to run, with each source cited and the fungible share each gives; the cost. Stop for the guru's approval.
2. **S2: the driver.** Reuse 428c's `sweep.py` setting; cells on the current base (the household arm, lien on, council at its current setting), situations a and b, x 10 and 34, three seeds, 1,000 paths; honest declaration first, then the self-declaration shares.
3. **S3: the run** (Actions; `[dry]` then `[run]`; predictions first).
4. **S4: the report**: for each headline (the nine, fund size, the tolerant zone, the block) the range across the mixes, which mix pair gives the extremes, and a one-line statement the papers can carry ("the headline is X to Y across UK-anchored route mixes"). A recommendation to the author on a central split, with no default moved.

## Touches
`results/route-split/` (new: driver, report, tables, workflow `440c route split`); no model change; the register is not edited (the author rules on the central split from the report).

## Stages and session budget
S1 (stop for approval), S2, S3, S4; each ends with a push. Stages are the order of work, not session limits.

## Inputs and early check (build stages)
The headline cell on the register mix reproduces the current base to the digit before any other mix runs.

## Acceptance criteria
A range on each of the four headlines across at least the register mix and the four UK mixes, with sources; the register mix cell reproduces the base; no default moved.

## Checks to run
`check_agent_docs.py`; `build_lane_plan.py --check`; the tests for the new driver.

## Out of scope
Changing the register's split; modelling which route a taxpayer would choose; the receipts pack (run 11).
