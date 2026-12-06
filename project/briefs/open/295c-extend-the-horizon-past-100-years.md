# 295: Extend the horizon past 100 years

- **Status:** ready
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
- **Done:** / **Next:** / **Decisions:** / **Gotchas:** / **Not run:** / **State:** (pushed commit)
- **Resume:** branch `code/295-horizon`, first action `git fetch origin main`
<!-- progress:end -->
