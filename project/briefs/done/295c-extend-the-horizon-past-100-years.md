# 295: Extend the horizon past 100 years

- **Status:** done (retired, in `done/`); the Status line was left at `review (PR open)` and corrected 2026-12-21 by the guru on the audit findings (418c parts A and B)
- **Agent:** 3
- **Needs:** none
- **Length:** 1
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-06
- **Depends on:** 268c (done), 279c (done)
- **Read:** `model-specs/architecture.md` (the level 1 generator, horizons as year windows, section 3.4); `model/model_v3/core/returns.py`; `results/council-scenario/run.py` and `report.md`; `results/headline/chunking.py`; `model/model_v3/runner/` (where the horizon is fixed)

## Goal
Be able to run the council scenario for 200 and 300 years, so a replacement time past 100 years gets a number instead of "never".

## Decisions (author, 2026-12-06)
Extend past 100 years just to put a number on it. A multigenerational timeline does not make an idea bad: people have embarked on bigger, longer projects before. The boundaries need quantifying, not hiding.

## Design
1. **Audit** where 100 years is fixed: the level 1 generator is AR(1) and so has no length limit in principle; check the schedule, the household arm, the fund, the council rule and the output windows (`horizon` keys) for any that stops at 100.
2. **Option** `horizon_years` (default 100, behaviour unchanged) accepted by the council driver and the model lever path, up to 300. A path that has not finished the six or the nine by the horizon is "never within H". Report the share finished by 100, 150, 200, 250, 300.
3. **Cost and memory** per path at 300 years: measure on the 200-path rough size and write memory per worker and the run time in the report (friction 292c: a 5,000-path chunk needed 9.5 GB per worker); give the chunk and worker numbers a 10,000-path run needs at 300 years.
4. **Meaning of far years.** Say in the report what the model holds fixed after year 100 that is not credible over 300 years (demography, return series stationarity, the schedule, the fund rule) and which outputs past 100 are therefore not to be read as forecasts.
5. Not splittable: one option, one check.

## Touches
`model/model_v3/` (horizon handling only), `results/council-scenario/run.py` (the option), `results/horizon/` (new: `run.py`, `report.md`, `tables.md`), `.github/workflows/horizon.yml` (study caller), `tests/model/model_v3/` (the option test), `model-specs/architecture.md` (one line), `project/agents/friction-log.md`.

## Stages and session budget
- S1: the audit and the option; a test that `horizon_years = 100` equals today's output (0 differences) and that 200 reproduces the first 100 years of a 200-year run on the same paths; push. Checkpoint: pushed; check: `python -I project/tools/check_agent_docs.py`.
- S2: the study driver and caller: 268c council, both situations, 200 paths, horizons 100 and 300; dispatch with `[run]`; push. Checkpoint: the run id as "started, not read".
- S3: read it; the finished-by shares, cost and memory, the far-year statement; report, change report, pull request.
Stages are the order of work, not session limits (`AGENTS.md`, Sessions and stages): carry on through them, push after each, and end the session only where the next stage needs the output of a run just started. Nobody waits for any run but `rough-run`, and nothing runs by hand.

## Inputs and early check
268c's stored numbers at 100 years. Early check: horizon 100 through the new option equals the stored 268c output on the same paths. Stop and report if not.

## Acceptance criteria
- `horizon_years` 100 reproduces today's outputs (0 differences); the first 100 years of a longer run equal the 100-year run on the same paths.
- For both situations: the share of paths with the six and the nine done by 100, 150, 200, 250, 300 years and the never-within-300 share.
- Memory per worker and run time at 300 years, and the settings a 10,000-path run needs.
- The report states what is held fixed past year 100.

## Checks to run
The option test and equality through `standard-checks` on the pull request; the study on Actions. Nothing by hand.

## Out of scope
Changing the generator, demography or the schedule over time; the headline run (288c).

## Open questions
If a component cannot run past 100 years without a model change beyond horizon handling, stop at S1 and report what, with the line count.


## Ruling (guru, 2026-12-06, from the S2 diagnostic run 47695400590)
The 300-year stop is a rounding artefact, not a model error: at year 199 the family-value check passes (difference 5e-17 against 1e-7) and the pension check fails by 1.8e-12 with the largest pension 9,774, one unit in the last place at that size, against an absolute tolerance of 1e-12. You may change that one comparison in `arm.py` `_check` to a relative tolerance (about 1e-9 times the pension, matching the family check), no new line. Neutral check: the horizon-100 equality and 268c reproduced with 0 differences, and the tripwire hashes unchanged. 294c's failures above `tau_m` 1.1 (line D1, tax 0, family value equal to the class total) look like the same cause; the 294c agent confirms that with this fix before reporting the cap above 100% as a model limit.

## Implementation notes
<!-- progress:start -->
- **Done (S1, 2026-12-06):** audit and option. Where 100 is fixed: `runner.T = 100` (the default now; `core_run` takes its years from the rows of `g`, `headlines` from `r['gdp']`); `level1`, `level2` and the three `run.py` tornado draws use the new `Ctx.years`, read from the lever `horizon_years` by `runner.horizon` (whole number 100 to 300, else `RunnerError`); `levers.json` carries `horizon_years: 100` (`levers_sha256` re-pinned bc6c96b3); `results/council-scenario/run.py --horizon H` (the same stream drawn to H rows, `rows=H` to `council_two.core`, the wealth growth divisor from the rows). Core modules take their years from array shapes and needed no change; `revenue` P6 reads years 10, 25, 50, 100 only if they exist; `switches.HORIZON = 100` is the setup-time floor probe and stays (the first 100 years must not move). Not fixed and said so: the household arm settles liens at the last year, so year H of a longer run differs from year H of an H-year run (levers.json note, architecture 3.4); the windows `long` = years 51 to H, `P1 = T`, `short` stay as written (H is the last year). `runner.py` 409 of 410 (budget raised from 400 by this brief, with `test_horizon.py` 60 added; totals 7,750 and 5,503). Tests `test_horizon.py` H1, H2 (lever read and refused; a 160-year legacy-arm run equals the 100-year run in the first 99 rows of M1, M1a, M1b, M1d, gdp and the fund's S).
- **S1 first check (standard-checks 47669856420, commit 00ae1125): FAILED, read.** (1) `test_pool` passes a `SimpleNamespace` ctx with no `years`: `level1` and `level2` now read `getattr(ctx, 'years', T)`. (2) H2: year 100 differs between the 100-year and the 160-year run (a death in a run's last year is not taxed, the walk's `t < T`); the test now compares the first 99 years, and the lever note says so. Rerun 47672913593 (commit 6d8fa4f0) green (S1 closed).
- **Done (S2, 2026-12-06):** `results/horizon/run.py` (units in forked processes: neutral check at horizon 100 on 1,000 paths against 268c's 236 and 2, 193 and 0, stops on any difference; study 200 paths, horizons 100 and 300, both situations, none and A1 to A4; scale 50 to 1,000 paths at 300 and 200, 1,000 at 100 for seconds and peak memory), `results/horizon/tables.py`, `.github/workflows/horizon.yml` (starts on [run] or dispatch). 268c's x_used (23.7, 49.4), not re-solved. Study dispatched by the push of this commit ([run]): started, not read.
- **S2 read (study 47692589669, success; read 47695118635; tables.md sha256 e30b4972...):** the neutral check passed (a 236 and 2, b 193 and 0, 0 differences); every 300-year unit stopped at `arm.py` `_check` ("I1 fails", raised in `post` in the walk), horizon 100 units ran (200 paths 3.5 s, 339 MB; 1,000 paths 14.5 s, 1,472 MB). Which year and which half of the check (family value with relative tolerance 1e-9, or pension balance with absolute 1e-12) is not in the traceback. Per the brief ("if a component cannot run past 100 years without a model change beyond horizon handling, stop at S1 and report what, with the line count") nothing is changed in `arm.py` yet. Diagnostic run dispatched by the push ([run]): the failing year, line and check, and a ladder of 50-path runs at horizons 101, 110, 130, 160, 200, 250 (started, not read).
- **Next:** read the diagnostic; if the fix is a tolerance or a model change in `arm.py`, report it with its line count and ask; else S3.
- **Diagnosis read (run 47695400590, read 47700169941; tables.md sha256 e70af7f2...):** 50-path runs at horizons 101, 110, 130, 160 run; 200 and 250 stop at year 199 on one line of 7,000, in the pension half of `arm.py` `_check` only: difference 1.82e-12 on a pension of 7,814 (largest 9,774) against the absolute 1e-12; the family half passes (4.9e-17 against 1e-7). The guru's ruling (above) allows one comparison changed.
- **Done (S2b, 2026-12-06):** `arm.py` `_check`: the pension tolerance is `max(1e-12, 1e-9 * |pension|)` (same line, `arm.py` stays 330 of 330; the check only raises, so no run that passes today changes). Merged main (the other briefs' levers and rows); `levers_sha256` re-pinned ab010a2b (main's lever file plus `horizon_years`); budgets re-summed (7,750 and 5,553). The first rerun (47700383293) failed at once: a SyntaxError in my `arm.py` edit (the comment sat before the colon); fixed, compiled, and rerun by the push of the fix ([run]): started, not read. The neutral check at 100 years (236 and 2, 193 and 0) guards the tolerance change in the same run.
- **S2b read (run 47700723850 success, read 47702091450; tables.md sha256 7bf1a1af...):** with the ruled `arm.py` tolerance, situation a runs to year 300 in all five scenarios and the ladder to 250; neutral check 0 differences; first 90 years of the 300-year run equal the 100-year run (a, none: every decade measure and the finishing years, difference 0). Situation b stops in four units (none, A2, A4 at 200 paths; 1,000 paths at 300 years in a) at a second check of the same kind: `core/household.py` line 88, `np.abs(gap) > 1e-9`, the account's closing gap, absolute, with wealth at 1e4 and above (the printed gaps are 1e-12 to 1e-13; the element over 1e-9 is hidden by numpy's elision). Fix would be one edited line (89 of 120 lines): `> 1e-9 * np.maximum(1.0, np.abs(dnw))`. It is a second comparison, not the one the ruling allows, so author allowed it (2026-12-06, "i allow"): `household.py` line 88 now `> 1e-9 * np.maximum(1.0, np.abs(dnw))`, 89 of 120 lines; study rerun by the push of this commit ([run]): started, not read.
- **Done (S3, 2026-12-06):** final study 47702315343 (commit 18babbd2, success) read by 47704475317 (`tables.md` sha256 d789055d, `summary.json` e278abce, `units.json` 526a7f36): every unit ran, both situations, both horizons, 0 differences at 100 years, first 99 years equal. Report `results/horizon/report.md`, `tables.md`, `summary.json` committed; friction entry added.

## Change report

```
Change report
- Task: 295c, extend the horizon past 100 years: option, study at 100 and 300 years, cost, far-year statement
- Files changed: model/model_v3/runner/runner.py (horizon(), Ctx.years, core_run takes its years from the paths; 409 of 410); run.py (tornado draws use ctx years); core/household.py line 88 and runner/arm.py _check (relative tolerances, no new lines); levers.json (horizon_years, horizon_note); results/council-scenario/run.py (--horizon); results/horizon/ (run.py, tables.py, tables.md, summary.json, report.md); .github/workflows/horizon.yml; tests/model/model_v3/test_horizon.py (H1, H2); model-specs/architecture.md (3.4 sentence, budgets); project/restructure/move-tripwire-baseline.json (levers hash); project/agents/friction-log.md
- What is different now: lever horizon_years (100 to 300, default 100) and council --horizon. Default behaviour unchanged (0 differences against 268c's 236 and 2, 193 and 0 on 1,000 paths). Both situations run 300 years. Nine done by 300 years: a 80% (47% never within 100 years, 20% never within 300), b 100%; the six by year 100 in every path.
- New or changed interfaces: lever horizon_years; driver flag --horizon; Ctx.years
- Acceptance criteria: horizon_years 100 reproduces today's outputs: met (0 differences; the standard-checks tripwire on the PR). First 100 years of a longer run equal: met for the first 99 years (year 100 differs by construction: a death in a run's last year is not taxed, liens settle in the last year). Shares by 100 to 300 for both situations: met (report). Memory and time at 300 years and the settings for 10,000 paths: met (4.16 MB and 0.062 s a path; chunks of 1,000, two workers). What is held fixed: met (report).
- Deviations from the brief: (1) model code changed beyond horizon handling: two absolute tolerances made relative, `arm.py` _check (guru ruling 2026-12-06) and `household.py` line 88 (author allowed in session); outside Touches. (2) runner.py budget raised 400 to 410 (architecture, with test_horizon.py 60). (3) the neutral check is on 1,000 paths and the study on 200.
- Risks / follow-ups: the pace was not re-solved at 300 years; 200 paths, one seed. Fund and receipt levels past year 100 are arithmetic of a constant return premium, not forecasts. Other absolute tolerances may exist past year 300 or on other paths (none found to 300 in 1,000 paths in a). 288c should read the report before using 200 or 300 years. A 10,000-path run at 300 years needs chunks of 1,000 and two workers.
- Instruction friction: one entry added (absolute tolerances stop long runs one at a time).
- Verification: local, only check_agent_docs.py. Actions: standard-checks 47672913593 green (6d8fa4f0, before the tolerance edits); study 47692589669, 47695400590, 47700723850 (red on my syntax error, 47700383293), final 47702315343 read by 47704475317. standard-checks on the PR 47704726281 green (tripwire inside); rough-run 47705973055 job passed; timing-check dispatched after it (started, not read).
- Overview sections likely needing an update: horizon (OVERVIEW: 100-year runs); 268c headline caveat (the 75% line is a 100-year line)
- Commit / branch: code/295-horizon, PR below
```
- **Decisions:** the option is a lever (read in `context`) and a driver flag, not a change to `T`; the equality test is on rows that do not depend on the last year.
- **Gotchas:** nothing is run locally but `check_agent_docs.py`. A second dispatch of model-checks on a branch cancels the first run's standard-checks.
- **Not run:** everything that needs the model.
- **State:** branch `code/295-horizon`.
- **Resume:** branch `code/295-horizon`, first action `git fetch origin main`
<!-- progress:end -->
