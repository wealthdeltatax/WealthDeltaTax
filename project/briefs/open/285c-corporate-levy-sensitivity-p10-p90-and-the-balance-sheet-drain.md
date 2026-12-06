# 285: Corporate levy sensitivity: the levy rate, the listed base and the credited share at their ranges, and what the levy costs companies

- **Status:** ready
- **Agent:** 2
- **Needs:** none
- **Length:** 2
- **Asks:** whether the default `corporate_levy` becomes `credited`, once this reads
- **Author/date:** K. Ogata with the guru, 2026-12-05
- **Depends on:** 268c (done), 270c (done), 284c
- **Read:** `results/council-scenario/report.md` and `run.py` (the council cases and the two situations); `results/corporate-levy/report.md` and `levy.py`; 284c's change report and `model-specs/corporate-levy.md`; `research/notes/OA-20261205-07-corporate-levy-evidence.md` (283r); 284c's section "What 283r found"; `project/agents/agent-code.md` (study rules in `AGENTS.md`: one study run per brief, dispatch only)

## Goal
Show how much of the 268c headline (success, completion time of the six and the nine, fund failure) rests on the levy once it is built as paper 6 describes, across the range of the levy rate, and say what the levy costs the companies that pay it. The reference is 268c's constant 2.82% of GDP.

## Design
Analysis only: nothing under `model/`. Driver `results/corporate-levy-credited/run.py` on 268c's council (G1 plus the stall hold, ascending order, phase two as in 268c (no pace has been chosen: a council decision, 277c)), both situations (a, b), scenario none and A1 to A4, seed 20261118.
1. **Cases (same paths):** constant 2.82% (reference, today's default); credited at central; tau at 4% (central, the schedule's tau_0) and 15% (legacy RATES Balanced, labelled); MC_0 / GDP_0 at 63.6% and 175.3%; s_in at 41.2% and 11.6%; the low corner (tau 4%, MC 63.6%, s_in 41.2%: smallest net levy) and the high corner (tau 15%, MC 175.3%, s_in 11.6%); no levy. 283r has no distribution, so these are low and high values, not P10 and P90: say so. 284c's magnitude check puts the central net levy near 0.24% of GDP against 2.82%: extend the x grid downward until a cell reaches 75% or x reaches 1, and say which. Five seeds of 200 paths first to find the boundary x of each case (75% line), then 1,000 paths by three seeds at the three x nearest each boundary (270c's method).
2. **Report per case:** success (Wilson interval), fund failure, years to replace the six and the nine with the never-share, the boundary x, and the levy's share of receipts by decade (net, gross).
3. **The drain on companies.** For the gross levy: percent of GDP; as a share of the corporate profit base (gross operating surplus, 20.4% of GDP, range 20.4 to 23.2%); as a multiple of the corporation tax it replaces (3.37% of GDP, I-D7b) and of what companies pay today (£87.9bn in 2024-25, 19.3% of trading profits: a liabilities-to-trading-profits proxy, labelled so); by decade, P10, median, mean, P90; and in stall and crash paths (A1 to A4) against calm paths. State net of the credit what falls on shareholders inside the household base (nothing, by the credit) and outside it.
4. **Verdict table:** for each of the two situations, the 268c headline rows under the credited levy at the low corner, central and the high corner beside 268c's constant-levy rows.
5. Not splittable: one driver, one table.

## Touches
`results/corporate-levy-credited/` (new: `run.py`, `tables.py`, `report.md`, `tables.md`, csv), `.github/workflows/` (the study and read callers for this driver, from the 268c caller), `project/agents/friction-log.md`. Not `model/`.

## Stages and session budget
- S1: driver, tables and caller; dispatch the 200-path boundary search (five seeds, all cases); push. Checkpoint: the run id.
- S2: read it; fix the three x nearest each boundary; dispatch the 1,000-path by three seeds run; push. Checkpoint: the chosen x and the run id.
- S3: read it; tables, the drain, the verdict table, report, change report, pull request.
Stages are the order of work, not session limits (`AGENTS.md`, Sessions and stages): carry on through them, push after each, and end the session only where the next stage needs the output of a run just started. Nobody waits for any run but `rough-run`, and nothing runs by hand.

## Acceptance criteria
- The neutral check: the `constant` case reproduces 268c's success and fund-failure figures for the same paths (0 differences), else stop and report.
- Every case in Design 1 reported for both situations; the ranges are those of 284c's section "What 283r found", quoted with the note id OA-20261205-07.
- The drain table exists for all four adverse scenarios and the calm base.
- Every figure names its run id, brief and commit; the study starts by dispatch; nobody waits.

## Out of scope
Changing the default; incidence on shareholders beyond the credit (270c did the pass-through case); the phase-in timing study (270c); the higher-rate frontier (286c).

## Report back
Change report as in `AGENTS.md`.

## Implementation notes

### Progress block (code, 2026-12-06)
- **Done (S1):** `results/corporate-levy-credited/` `run.py`, `tables.py`, `stage.json` (`boundary`); caller `.github/workflows/corporate-levy-credited.yml` (push to `code/285-*` with `[run]`, or dispatch from `main`); pushed `a94f7c8`. Stage 1 starts with the neutral check (the `constant` case against 268c's stored first-1,000-path council counts at 268c's x_used, both situations; any difference stops the run) and a wiring check (M1b = 0.7 x gross), then the boundary search: 10 cases x 2 situations, five seeds (20261118, 20261125, 20261201, 20261202, 20261203) x 200 paths pooled, scenario none, grid 1 to 100 (268c's 5 to 100 extended down to 1), bracket search plus up to two one-decimal refinements; a time budget of 300 min.
- **Run:** study 47646139086 on `a94f7c8`, **started, not read**. Artifact `corporate-levy-credited-results`; the log prints `boundary.json`, `checks.json` and `tables.md`.
- **Next (S2):** read it (`gh run view 47646139086 --log > run.log`, `python -I project/tools/decode_read.py run.log outdir`). If `checks.json` shows a difference, stop and report (acceptance 1). Else take `nearest_x` per case from `boundary.json`, write `stage: final` into `stage.json` with the 1,000-path by three-seed jobs (seeds 20261118, 20261125, 20261201), the scenarios none and A1 to A4 where the drain and verdict tables need them, add the drain measures, and push with `[run]`. Size the S2 job from the per-cell seconds in the log (a 1,000-path council run costs about five times a 200-path one); several matrix jobs of the caller are allowed if one job is too small.
- **Then (S3):** read S2, `tables.py` (per-case report, drain table, verdict table), `report.md`, change report, pull request.
- **Decisions:** the ranges are low and high values of 283r (OA-20261205-07), not P10 and P90, as the brief says. `tau` 4% is the `central` case; 15% is `tau15`. No read workflow is written: `read.yml` (291c) reads any run, so the brief's "read caller" is not needed. Nothing under `model/`: the credited levy is switched on in the driver by `replace(ctx, levy={'tau': tau})` and the theta rows I-D7e and I-D7f.
- **Gotchas:** nothing is run locally; only `check_agent_docs.py` and `build_lane_plan.py --check` ran (both exit 0), plus a no-model dry run of the search logic on fake success curves. A commit message with `[run]` starts the study again: use it only on purpose.
- **Not run:** everything that needs the model.
- **State:** branch `code/285-corporate-levy-credited`, `a94f7c8` pushed.
