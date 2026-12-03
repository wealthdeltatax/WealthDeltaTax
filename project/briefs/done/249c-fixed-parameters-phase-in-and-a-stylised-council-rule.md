# 249: Fixed parameters, a slow start for the wealth tax, and a stylised council rule (does L grow and then settle?)

- **Status:** done; retired 2026-12-03 (stylised rate and pace rules do not settle L; replacement slower than about x 3 keeps L from running dry; slow start changes the first decades only; merged PR 38; equality with 217c differs by one path since 241c, accepted; two workflow files outside Touches approved)
- **Agent:** 4
- **Needs:** none
- **Length:** 2
- **Author/date:** K. Ogata with the guru, 2026-12-02
- **Depends on:** 235c, 238c, 240c (retired)
- **Read:** `model-specs/swf-redesign.md` sections 3, 4, 6 and 7 (what the council can set: m_k, the phase rule, extra cuts; A and units not modelled); `results/commitment-brake/brake.py` (the pattern, including the wrapper that hands the hook A, receipts and the return); `results/rate-trace/report.md`; `results/screening/report.md`

## Goal
The author's hypothesis: L never runs dry in reality. It grows, and the governing council cuts the wealth tax rates (and adjusts parameters and thresholds) until the fund stabilises; the wealth tax also starts slowly and replacement follows in stages. The screen holds every parameter fixed for 100 years and starts the wealth tax at full rate in year 1. Find out what is fixed, and test the hypothesis with a **stylised** rule. The rule is a stand-in to see whether stabilisation is possible, not a model of a council (the author: the council's own calibration cannot be modelled).

## Design
Study driver pattern as 229c, 235c and 238c: a driver in `results/<folder>/` that wraps or subclasses the existing hooks and restores them; **nothing under `model/` changes**. Base point: household arm, `median_mid`, the 217c schedule (tau_0 0.04, tau_m 0.9, k_ln 1, ratio 0.5), seed 20261118, 200 paths, n 3, p 0.75, o 20 bp, E0, x of 1, 2, 3, 5, 10%; the no-change point must equal 217c (a count of differences, expected 0). Reuse 233c series and 240c measures (P14a to P14d) for the report. One seed and 200 paths are directional only; say so.
**A. Audit (a table in the report).** Every setting held fixed for the 100 years in the screen: the schedule (tau_0, tau_m, k_ln, ratio), the threshold and its index, x and the council vector m_k, the phase rule theta, p, n, l (the 3 in max(3A, n(D + Delta))), o, the fund return, the retired-tax rule (a fixed share of GDP). For each: where it is set, what the spec says the council may do with it, and whether the model lets it vary. Say what the wealth tax's start is (full rate from year 1) and what the fill delays (the first replacement cut waits until S and L have both filled once): report the fill year per x.
**B. A phased start.** The wealth tax rates (tau_0 and tau_m together) scaled by a ramp r(t) from r0 to 1 over N years: N of 5 and 10, r0 of 0.25 and 0.5. Report fill year, L, political success and the boundary x against the full-rate start. Say whether the slow start changes the long run or only the first decades.
**C. A stylised rate rule.** Each year, from the first year after the fill, scale the wealth tax rate multiplier mu_t (both taus, floor 0.25, cap 1.5) by a step d: down by d when L is above (1 + a) L* for k years running, up by d when L is below p L* for k years, otherwise unchanged. Cases: d of 2% and 5% a year; a of 0.5 and 1.0; k of 3. Variant C2: the rule moves the pace x of replacement instead of the rate (faster replacement when L is high, slower when low; floor 0). Report, per case and x of 1, 2, 5, 10: whether L settles (the median and p10 to p90 of L over L* by decade; the share of paths with L at zero by decade), the path of mu (median, p10, p90) and where it ends, receipts, political success, the 75% boundary, the P14 measures, T(six, 0.5), T(six, 0.9). Say whether a simple rule keeps L from running dry, how much rate it gives up to do so, and in how many paths mu hits its floor or cap (a rule that needs mu below the floor is not stabilising).
Say plainly whether the data support the author's hypothesis in the base point and where it fails. Do not recommend a council rule.

## Touches
`results/council-rule/` (driver, report, csv). Nothing under `model/`.

## Acceptance criteria
- The audit table; the fill year per x.
- Phased start and rule cases with the full table; the no-rule, full-rate point equals 217c (0 differences).
- The plain statement on the hypothesis, with the paths that fail it.
- Limits listed: a stylised rule, one seed, 200 paths, household arm approximate.

## Checks to run
`tests/project`; the equality check.

## Out of scope
Any model change; modelling a real council; units and A adjustment; reversal of replaced taxes (238c).

## Open questions
None.

## Implementation notes
<!-- progress:start -->
- **Done:** the driver `results/council-rule/council.py` (B open-loop ramp, C rate rule by year-by-year replay on truncated runs, C2 pace rule in the hook, checks), `tables.py`, the audit table, the method, **all results and the plain statement on the hypothesis in `results/council-rule/report.md`**; `results.json`, `tables.md`, `table_all.csv` committed; the Actions workflows `council-rule.yml` (the study) and `council-rule-read.yml` (prints the artifact in a log: the agent's network does not reach the artifact store).
- **Next:** the guru reviews the statement (base point: L grows at low x, runs dry from x of about 3%; no tested rule settles it) and merges after `standard-checks` is green; the author decides on a council rule family if one is wanted (not recommended here).
- **Decisions:** mu cap 1/tau_m = 1.111 instead of the brief's 1.5 (above it the top rate exceeds 100% of the gain, `rate_function` refuses it, I1 fails); the rule's counts are not restarted after a step; mu and xm decided from the year's closing L and target of the waterfall record; C2 has no cap on xm (max reported); the study ran in Actions at the author's request (2026-12-03).
- **Gotchas:** the no-rule point differs from the stored 217c points in four fields on one path of 200 (241c changed the model; `aa8458a^` gives 0 differences); aggregate measures equal but `D_over_3A_max_median` at x = 5. "L at zero in some year" is 100% everywhere because L is zero before the first fill: the report uses the decade shares. A background local run was stopped by a pause; the driver saves each run when it ends. A force-push of the rebased branch restarted the study once (run 47105604652, cancelled).
- **Resume:** `NPY_DISABLE_CPU_FEATURES=X86_V4 python -I results/council-rule/council.py --workers 2 --out results/council-rule` from the repo root (about 30 min on 2 cores), then `python -I results/council-rule/tables.py results/council-rule`.
- **Not run:** `standard-checks` on PR 38: started, not read. `rough` not needed (no model code touched). Study run 47097439863: read (65 of 65 jobs, green). Read workflow run 47105604675: read.
- **State:** review
<!-- progress:end -->

Change report
- Task: brief 249c, fixed parameters, a phased start and a stylised council rule
- Files changed: `results/council-rule/` (`council.py`, `tables.py`, `report.md`, `results.json`, `tables.md`, `table_all.csv`, new); `.github/workflows/council-rule.yml` and `council-rule-read.yml` (new, **outside `Touches`**: the author asked for the run in Actions); `project/lane-plan.html` (regenerated, **outside `Touches`**); `project/brief-suggestions.md`; this brief.
- What is different now: a study driver and its results; the audit of what the screen holds fixed; the plain statement on the hypothesis.
- Acceptance criteria: the audit table and the fill year per x (6, P10 to P90 5 to 8, at every x): met. Phased start and rule cases with the full table: met (`tables.md`, report). Equality with 217c: **not 0 as the brief asked**: four per-path fields on one path of 200 differ since 241c, every aggregate measure is equal except `D_over_3A_max_median` at x = 5; the commit before 241c gives 0 differences (stated in the report). The plain statement with the paths that fail it: met. Limits listed: met.
- Deviations from the brief: cap of mu 1.111 instead of 1.5 (see Decisions); the two workflow files outside `Touches`; equality not 0 (cause outside this brief).
- Risks / follow-ups: brief suggestion on the stale 217c points; one seed, 200 paths, a stylised rule: directional only.
- Instruction friction: none new.
- Verification: wrapper checks in `results.json` (constant mu 0.5 equals the halved schedule: 0 of 41; truncated rows equal the full run: 0; rate rule fixed point: 0 in all 20 runs); `check_agent_docs.py` and `build_lane_plan.py --check` run locally; no tests run locally (Tests rule 2). `standard-checks` on PR 38: started, not read.
- Commit / branch: brief/249-council-rule
- NEEDS THE AUTHOR for merge: the diff touches `.github/workflows/` and `project/lane-plan.html`, outside `Touches`. The criteria are otherwise met except the equality count, explained above.

Change report
- Task: brief 249c, fixed parameters, a phased start and a stylised council rule
- Files changed: `results/council-rule/council.py`, `tables.py`, `report.md` (new); `.github/workflows/council-rule.yml` (new, outside `Touches`: the author asked for the run in Actions); `project/brief-suggestions.md`; this brief.
- What is different now: a study driver and an Actions run for it; the audit of what the screen holds fixed. No result is read.
- Acceptance criteria: audit table: met (report.md). Fill year per x: not met yet (in the artifact, not read). Phased start and rule cases with the full table: started, not read. Equality with 217c: not 0 (one path, four fields, caused by 241c; checked against the commit before it: 0). Plain statement on the hypothesis: not written, no numbers yet. Limits listed: met.
- Deviations from the brief: cap of mu 1.111 instead of 1.5 (see Decisions); the Actions workflow outside `Touches`.
- Risks / follow-ups: brief suggestion on the stale 217c points; the report's result sections to be filled from the artifact.
- Instruction friction: none new.
- Verification: wrapper checks in `results.json` of the run; `tests/project` and the docs checks (see commit). Actions run 47097439863: started, not read.
- Commit / branch: brief/249-council-rule
- NEEDS THE AUTHOR (not merged): the diff includes `.github/workflows/` and `project/lane-plan.html`, outside `Touches`, and the criteria are not met until the results are read.
