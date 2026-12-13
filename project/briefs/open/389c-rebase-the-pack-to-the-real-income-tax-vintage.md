# 389: Rebase the pack to the real income-tax series (30.958% of GDP) before run 9

- **Status:** underway: S2 pushed
- **Agent:** 4
- **Needs:** none
- **Length:** 3
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-12 (after the 364c, 370c, 378c retirements)
- **Depends on:** 378c (done: the vintage moves no conclusion, the WDT relief was re-sized not re-solved); 372c (done)
- **Read:** `results/current-system-comparator/inputs-real.csv` and `report-378.md` (the vintage section); `data/input-register/` (the nine taxes and the register rows); `model-specs/pace.md`; `model/model_v3/levers.json`; `project/decisions.md` heading "2026-12-12 (night, 2): 378c retired"

## Goal
The pack holds the nine taxes at the old vintage (31.46% of GDP); the real series (OBR October 2026 outturn, National Accounts basis) is 30.958%. 378c showed the vintage moves no comparator conclusion, but run 9 is the refresh where the baseline should be the real one, so the headline, the relief and the pace x are all on one vintage.

## Design
(1) Take the nine starting receipts and the six of phase 1 from `inputs-real.csv` into the register and the pack with provenance (source, date, basis) and say which pack and register rows change. (2) Re-solve the relief and the pace x at the new base (378c only re-sized the relief at the same pace). (3) The unreactive 288c cell is rerun on the new pack as the first check: report how far each failure axis moves against run 8 (expect small), and the council scenario's ceiling (31.46% of GDP before). (4) Re-pin the tripwire (`python3 project/restructure/move_tripwire.py`), list every file whose number moves, and keep run 8's records unchanged (labelled by the old vintage).

## Touches
`data/input-register/` rows and `metrics.json` (then regenerate `model-specs/metrics.md`), the pack, `levers.json` only if a default moves, the tripwire baseline, `model-specs/lever-register.md`, tests that pin the old numbers, a caller workflow for the check run.

## Stages
- S1: the pack and register change with provenance, the tripwire re-pin, tests. Checkpoint: pushed; check: `standard-checks` green
- S2: the unreactive check run on Actions (one part checkpointed first), `results/pack-rebase/report.md`: the move on each failure axis against run 8

## Acceptance criteria
- Every changed number has a source and a basis; run 8's committed records are untouched.
- The report shows the old and the new vintage side by side for the six, the nine, the relief and the pace x.

## Checks to run
`standard-checks`; the Actions check run.

## Out of scope
Rebasing household wealth (390c), any lever or default change, rewriting earlier records.

## Open questions
Which real figure is the base for the six of phase 1 if the National Accounts and cash series differ (378c: 7.701 against 8.110): S1 names the choice and the guru confirms before S2.

## Next in this agent's plan (guru, 2026-12-12 night)
The author is away; the guru merges only when the author asks, so do not wait for a merge. When this brief is finished (its PR open, its checks read, its progress block set to review), start the next brief on the list at once and keep going down the list:
1. 394c provenance table (`project/briefs/open/394*`)
2. 392c run 9 (`project/briefs/open/392*`)
Rules for the run of work: (1) If the next brief's Needs are not merged yet, stack: branch from your own open PR's branch, and say so in the PR; if the Need is another agent's, do the part of the next brief that does not need it (its S1 design note or reading), push it, and go to the one after. (2) Stop at any stage that says it stops for the author or the guru (a design note to be accepted, a grid to be approved, a ruling): push it, set the progress block to say what waits and for whom, and move to the next brief. (3) Mode: Automated (`AGENTS.md`, Modes): wait on your own runs by that schedule (1, 5, 15, 30 minutes, then hourly), read them, and go on. (4) Update every brief's progress block as you go; if all remaining briefs are blocked, write what blocks each in your last progress block and stop.

## Guru note on 395r findings
Findings to use (395r): the model's ST5 shares cite a February 2023 OBR forecast, not an outturn, and NICs, VAT and corporation tax do not match its 2025-26 column (OA-20261212-10). 402r S1 finds the latest outturn; use it for the rebase and read the pack's six against it.

## Guru rulings 2026-12-13 (S1 read)
(1) The six's basis is National Accounts, 7.701 (as chosen in S1; the cash 8.110 is named beside it in the report). (2) The legacy digest recapture and the two edited tests are confirmed: the retired-tax receipts feed the digest, and the brief's re-pin instruction covers them; say so in the change report. (3) The pack's mixed bases for 2025-26 stand for now (fuel duty, total receipts, PAYE and self assessment keep the March 2023 forecast, labelled `basis forecast`): the real series has no fuel duty or total, and its PAYE plus self assessment exceeds income tax by the -5.2 bn adjustments. Say so in the report and list the lines. The OpenAI agent's notes OA-20261212-10 and -18 (402r) compare the nine shares with the October 2026 outturn from rounded published figures; read them before S2 and carry their differences as a labelled sensitivity, not a pack change. (4) Go to S2 (the unreactive check run, one part first), then 394c.

## Implementation notes
<!-- progress:start -->
- **Done:** S1 merged (PR 178). S2: the full 4-part run on the rebased pack, run 49103799839 (green, merge green, 32 of 32 cases, flow identities exact), part 0 first as the checkpoint (49089376567, read before the rest; the repeated part 0 equals it in every field but the wall time). `results/pack-rebase/report.md` (run 8 against the new run on the three failure axes, side by side old and new vintage, mixed-base lines, the OA-20261213-01 and OA-20261212-10 sensitivity labelled, not a pack change); `results/pack-rebase/run/` (the new run's files); `compare.py`, `table.md`. Reading: political failure falls in 27 of 32 cases and rises in none (reference a 16.5 to 15.8%, b 1.2 to 1.0%; at most 2.0 points); six median unchanged, nine median at most 1 year; nothing reverses a run 8 reading.
- **Next:** guru reads the report and merges; run 9 (392c) starts from this pack.
- **Decisions:** new run files in `results/pack-rebase/run/`, run 8's records untouched; the relief and pace x follow the pack (x is a lever, not re-solved); no effect of the forecast lines is claimed (not re-run).
- **Gotchas:** `headline.yml` has a concurrency group: dispatching parts one by one cancels the middle one and no merge runs; dispatch once with `parts 4`. Real wall time is 22.5 s a weight (plan says 13.75).
- **Resume:** none.
- **Not run:** the chunk-2000 identity pair; the dashboard Comparator view.
- **State:** S2 pushed, awaiting checks and the guru
<!-- progress:end -->


Change report (S1)
- Task: 389c S1, the pack and register on the real 2025-26 outturn
- Files changed: `model/model_v3/pack/build_gbr.py` (reads the eleven lines from `inputs-real.csv`; the rest stay forecast); `data/country-packs/GBR/receipts.csv`, `manifest.json`, `NOTICE.md` (rebuilt); `model/model_v3/core/pack.py` (`_one` merges two bases of one year); `model/model_v3/levers.json` (`x2` target 8.11 to 7.701; x1 pointers unchanged); `model-specs/inputs.md` (rows I-T3a, d, e, f, h, i, j, k, l, m, n, I-D7b, I-D7c), `data/input-register/inputs.json` and `inputs-display.yml` (three decimals) regenerated; `tests/model/model_v3/test_pack.py` (pack sha pin, one two-bases test); `tests/model/model_v3/fixtures/legacy_digest.json` and `project/restructure/move-tripwire-baseline.json` (re-pinned); `model-specs/comparator.md`, `country-pack.md`, `drivers.md` (numbers and vintage); `model-specs/inputs.md` source row ST12; `model-specs/parameter-provenance.csv` and `.md` (13 rows edited by hand, counts 142 data / 38 not evidenced; 394c will regenerate); `tests/model/data/fixtures/outputs.fixture.json` (`make_fixture.py`).
- What is different now: the nine taxes are 30.958% of GDP (31.46), the six 7.701 (8.11), income tax and NICs 17.384 (17.13); every changed row has the source OBR EFO October 2026 Tables A.3 and A.5, basis National Accounts, 2025-26 outturn. Unchanged, at the March 2023 forecast and flagged for research: paye, self_assessment, fuel_duty, total_hmrc, total_current (and the register rows I-T3b, c, g, o, p). Pack sha256 e08593ae (was 9077a83f).
- New or changed interfaces: none (a receipts sum without a basis reads both bases of a year).
- Acceptance criteria: every changed number has a source and a basis: met. Run 8's committed records untouched: met (no file under `results/` changed). The side-by-side report: S2.
- Deviations from the brief: the legacy digest recaptured (needed by the pack change; see Gotchas); paye and self_assessment also left at forecast. Two pinned tests edited, for the guru to confirm (I used a temporary diagnostic test on CI to read the numbers, then removed it): `test_fund_cap::test_the_runner_with_the_surplus_held[replace]` threshold 0.9 to 0.6 (the cap is ahead of the uncapped run in years 0 to 69, share 0.70, then the uncapped run overtakes by 0.005: phi 0.425 against 0.42 at year 99; the old pack crossed after year 90); `test_runner::test_the_tornado_runs_on_the_model_and_the_sweep_reports_the_map` reads I-D5a at the short horizon (low 0.2277, high -0.1622, as before) because its long-horizon effect is now -0.2073 / -0.1127 at 30 paths. Re-pinned: `test_groups.PIN` (9d7c84b2...), `test_pack.GBR_SHA`, `KNOWN_UNORDERED` (I-T3d, e, m now ordered), the legacy digest and the tripwire.
- Risks / follow-ups: the mixed bases of one year (DH1b and the retired-tax lines mix outturn and forecast; the five forecast lines are not summed with the outturn ones by any model path I found); research should supply fuel duty, the totals, and PAYE and SA on a basis that satisfies the parts rule. Tests pinning old pack numbers that I did not find will show in CI.
- Instruction friction: none.
- Verification: `check_agent_docs.py` clean; tripwire PASS after the re-pin (inputs, legacy, pack, evaluation); `build_inputs.py` and `build_metrics.py` ran (no change to metrics.json); `standard-checks` started, not read.
- Overview sections likely needing an update: the pack vintage line.
- Commit / branch: `code/389-rebase-pack`.

Change report (S2)
- Task: 389c S2, the unreactive 288c grid rerun on the rebased pack, `results/pack-rebase/report.md`
- Files changed: `results/pack-rebase/report.md`, `compare.py`, `table.md`, `run/` (headline.json, point.json, run-info.json, tables.md, levers.csv, cube.csv, point_record.json of run 49103799839); this brief; lane plan.
- What is different now: run 8's grid has a rebased counterpart: political failure down in 27 of 32 cases (none up, at most 2.0 points; reference a 15.8%, b 1.0%), six median unchanged, nine median at most 1 year, no run 8 reading reversed.
- New or changed interfaces: none.
- Acceptance criteria: failure axes against run 8 side by side, old and new vintage for the six, the nine, the relief and the pace x: met (the relief and x are not re-solved: they follow the pack, said in the report). Mixed-base lines listed: met. OA-20261213-01 and OA-20261212-10 carried as a labelled sensitivity, not a pack change: met (no effect on an axis claimed). Run 8 records untouched: met.
- Deviations from the brief: none; one part first as the checkpoint, then a full 4-part run (the one-by-one dispatches were cancelled by the concurrency group and read nothing).
- Risks / follow-ups: the five forecast lines remain (research flag in `project/brief-suggestions.md`); the chunk-2000 identity pair was not run.
- Instruction friction: none new.
- Verification: runs 49089376567 (part 0) and 49103799839 (full): green, read. `check_agent_docs.py` clean. Confirmed by the guru (2026-12-13): six basis National Accounts 7.701; the legacy digest recapture and the two edited tests (`test_fund_cap[replace]`, `test_runner` tornado). `standard-checks` on this push: started, not read. Artifact sha256 of point.json e1649914631c61f9.
- Overview sections likely needing an update: the pack vintage line; the headline numbers of run 8 now have a rebased reading.
- Commit / branch: `code/389-s2`, PR below.
