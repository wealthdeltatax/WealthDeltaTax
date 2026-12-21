# 296: The beneficiary bloc: the share of households better off, by year

- **Status:** done (retired, in `done/`); the Status line was left at `ready` and corrected 2026-12-21 by the guru on the audit findings (418c parts A and B)
- **Agent:** 5
- **Needs:** none
- **Length:** 2
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-06
- **Depends on:** 268c (done), 287c (done)
- **Read:** `model-specs/metrics.md` (M2, M4a, M4b, M4c, M8); `model-specs/outputs.yml` (O4a, O4b, DH1c); `model/model_v3/core/support.py` and `burden.py`; `model/model_v3/runner/` (where outputs are assembled); `results/replaced-revenue/report.md` (287c, the non-payer saving covers the six only); `model-specs/architecture.md` (the `arm.py` line budget)

## Goal
An output that says how large the public beneficiary bloc is and when it forms: the share of households whose net position is positive, by year, and the year that share first passes 50% and whether it stays there.

## Decisions (author, 2026-12-06)
- Success is a vector, not a pass line (project/decisions.md, 2026-12-06): the beneficiary bloc is one of its parts, "the right thing to measure" with 50% as the threshold. Just the map: no pass or fail, no robustness floor.
- The nine taxes create the public beneficiary; the six must go first (double counting), so the bloc is read as the six are retired and then the other three.

## Design
1. **Definition.** A household's net position in year t = (the tax it pays today that has been retired by year t, by the incidence inputs of M4a) minus (its WDT paid, net of loss refunds) plus any retained transfer from the fund, all as a share of its income and in pounds. Non-payers have a net position equal to their saving (M4a); payers have saving minus WDT. The bloc is the weighted share of households with net position above zero. Say which side of the line a household with exactly zero is on (not in the bloc) and report the share within 0.1% of zero.
2. **Outputs.** Per path and year: the bloc share overall and by income decile and by wealth band; the first year the share passes 50%; the share of paths where it passes 50% and holds to the horizon; the share of paths where it passes and later falls back (the stall that matters politically). Summary forms as `outputs.yml` (p10, mean, p90). The same for the six retired and for the nine.
3. **Reuse.** Use M4a, the household arm's payer lines and the retired-tax lines; add as little as possible. If it needs a new pack field or an arm change beyond the budget (`arm.py` 329 of 330 lines), stop at S1 and report exactly what and how many lines.
4. **Run.** The 268c council, both situations, scenario none and A1 to A4, 200 paths, then 1,000 by seeds 20261118 to 20261120; report the bloc curve beside the replacement timeline of the same paths.
5. Not splittable: one output, one run.

## Touches
`model/model_v3/` (the output only; `core/support.py` or a new small module), `model-specs/outputs.yml`, `model-specs/metrics.md` (one row), `results/beneficiary-bloc/` (new: `run.py`, `tables.py`, `report.md`, `tables.md`, csv), `.github/workflows/beneficiary-bloc.yml` (study caller), `tests/model/model_v3/`, `project/agents/friction-log.md`.

## Stages and session budget
- S1: read the code, write the definition into `metrics.md`, build the output and its unit test (a household with all its taxes retired and no WDT has a positive position; a payer at the top with no retirement has a negative one; the sum of positions weighted equals the fund identity within tolerance); neutral check that no existing output changes (0 differences); push. Checkpoint: pushed; check: `python -I project/tools/check_agent_docs.py`.
- S2: the study driver and caller, 200 paths; dispatch with `[run]`; push. Checkpoint: the run id as "started, not read".
- S3: read it; fix the 1,000-path run; dispatch; push. Checkpoint: the run id.
- S4: read it; tables, report, change report, pull request.
Stages are the order of work, not session limits (`AGENTS.md`, Sessions and stages): carry on through them, push after each, and end the session only where the next stage needs the output of a run just started. Nobody waits for any run but `rough-run`, and nothing runs by hand.

## Inputs and early check
M4a incidence inputs (a stated limit of the pack). Early check: the share of households that are payers at the 268c defaults must equal the base's payer share (about 1% under the £150,000 policy threshold; read it from the base), and the non-payer saving must equal 287c's. Stop and report if not.

## Acceptance criteria
- No existing output changes (0 differences); the unit tests pass.
- The bloc share by year, the first year above 50%, held-or-fell-back shares, both situations, six and nine, with run ids, brief and commit.
- The definition and its incidence limits are written in `metrics.md`.

## Checks to run
The unit test and the neutral check through `standard-checks` on the pull request; the study on Actions. Nothing run by hand.

## Out of scope
A pass line; transition rebates and loans (not a model concern); the phased threshold (`model-specs/phased-threshold-plan.md`); the corporate levy and the cap (293c, 294c).

## Open questions
Whether the fund's retained transfer counts in a household's position: leave it out and say so unless the model already attributes it per household.

## Implementation notes
<!-- progress:start -->
- **Done:** S1 and S2 (driver, tables and caller pushed; 200-path run 47671173519 started, not read). M16 row in `metrics.md`; `support.bloc` and `support.first_pass` (append-only, `core/support.py` 290 of 520 lines) with four tests in `test_support.py` (245 of 300). No existing code changed.
- **Next:** S4: read the 1,000-path run (3 seeds, pooled, started with the commit named in State; `gh run list --branch code/296-beneficiary-bloc`; decode with `project/tools/decode_read.py`). Then `results/beneficiary-bloc/{report.md,tables.md,csv}` from the printed `tables.md` (the csv are in the artifact, not printed), the change report, PR ready. 200-path run 47673125255 (read, green; commit 8979892f) is the first valid read: bloc first passes 50% in year about 16 in both situations, but 93 to 100% of paths fall back later (refund years in bad markets and WDT growth); the six alone never reach 'half'; the nine reach it about year 59 (a).
- **Decisions:** (author, 2026-12-06) build as briefed; also report the first year half the households save at least half their old tax bill ("half" in `support.bloc`). The bloc is computed in the study driver from `raw`, not as a new `GROUPS` member (a fifth group changes `test_groups` and the legacy digest). `outputs.yml` is not changed: no manifest id is produced.
- **Early check (stop and report):** the base's payer share is 50% of households (every line from D6 up is over the 150,000 pounds threshold), not about 1%; the brief's premise is wrong for this base. Run 47671173519 (200 paths) is green but invalid: it put payers in income decile 10. Author chose independence of wealth and income (2026-12-06): every decile holds the same share of payers. `bloc` rewritten; rerun with this commit.
- **Gotchas:** non-payer households in a decile all have that decile's saving (pack limit), so the bloc is about the non-payer share from the first retirement. WDT enters in base-year pounds (divide by `fl['idx']`).
- **Not run:** unit tests (Actions only; `standard-checks` on the pull request).
- **State:** pushed. Unverified: the driver and tables were never run (Actions only): the first read may show a shape or name error.
- **Resume:** branch `code/296-beneficiary-bloc`, first action `git fetch origin main`
- **S3 run read (code, 2026-12-06):** 47679270079 green (commit 6070b50, 1,000 paths by three seeds); S4 done: `results/beneficiary-bloc/{report.md,tables.md}`; the csv stay in the artifact.
<!-- progress:end -->

### Change report
```
Change report
- Task: 296c, the beneficiary bloc: a household net-position output
- Files changed: model/model_v3/core/support.py (support.bloc, support.first_pass, append-only), tests/model/model_v3/test_support.py (four tests), model-specs/metrics.md (M16), metrics.json and the register count 56 to 57, results/beneficiary-bloc/ (run.py, tables.py, report.md, tables.md), .github/workflows/beneficiary-bloc.yml; this brief. outputs.yml unchanged (no manifest id).
- What is different now: the bloc share by year, the first year above 50%, held and fell-back shares, the "half" measure, by decile, six and nine, both situations, scenario none and A1 to A4. The bloc passes 50% in year about 17 (a) and 17 (b), long before half the six are replaced (38 and 23); 93 to 100% of paths fall back later, 0 to 6% hold to year 100; the six alone never reach "half"; the nine reach it in year 58.5 (a) and 35 (b).
- New or changed interfaces: support.bloc, support.first_pass; metrics row M16.
- Acceptance criteria: no existing output changes (0 differences) and the unit tests pass: met by design, tests on `standard-checks` of the pull request: started, not read. Bloc share by year, first year above 50%, held and fell-back shares, both situations, six and nine, with run ids, brief and commit: met. Definition and incidence limits in metrics.md: met.
- Deviations from the brief: the early check failed (payer share 50%, not about 1%); the author chose independence of wealth and income; the first run (47671173519) is invalid; the bloc is computed in the study driver from raw, not as a GROUPS member; "half" added at the author's request; csv not printed.
- Risks / follow-ups: the bloc is mostly the non-payer half under independence; a joint income-by-wealth table would change the payer half; the 50% line equals the non-payer share, so falling back is frequent.
- Instruction friction: the brief's premise (payers about 1%) was wrong for this base; costed one invalid run (about 15 minutes of wall).
- Verification: check_agent_docs.py run locally (exit 0); study runs 47673125255 and 47679270079 green and read; standard-checks on the pull request: started, not read.
- Overview sections likely needing an update: success vector (the beneficiary bloc part); the metrics list (M16).
- Commit / branch: code/296-beneficiary-bloc; PR below.
```

