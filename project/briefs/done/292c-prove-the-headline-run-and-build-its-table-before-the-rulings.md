# 292: Prove the headline run is chunk-independent and build its table, before the rulings

- **Status:** done (retired, in `done/`); the Status line was left at `ready` and corrected 2026-12-21 by the guru on the audit findings (418c parts A and B)
- **Agent:** 6
- **Needs:** none
- **Length:** 3
- **Asks:** none to start. The proof is a 10,000-path run on Actions (the council `full` stage, about an hour of job time); the author's own 288c design requires it ("proved here, not assumed"), so the brief says why
- **Author/date:** K. Ogata with the guru, 2026-12-06
- **Depends on:** 268c, 279c, 287c (done)
- **Read:** `project/briefs/open/288c-*.md` (Design 1 to 3); `results/council-scenario/run.py` (stages, `--chunk`, `--sit`), `merge.py`, `report.md`; `.github/workflows/council-scenario.yml` (the `full` job, its time in run 47515711843); `results/replaced-revenue/` (`lines.csv`, `tables.py`); `results/final-run/how-to-run.md` step 7; `project/agents/friction-log.md` entries 212c and 188g

## Goal
288c, once the author has ruled, should be one run and one read. Two things in it do not wait for the rulings: proving that the 10,000-path council gives the same bytes however it is chunked, and a table builder with the layout fixed. Do both now, and clear two small guard gaps that the review of the final-run suggestions left open.

## Decisions (author, 2026-12-06)
"Sure, write that brief for agent 6." Scope reshaped by the guru after checking the files: of the three suggestions first proposed, `run_accept` now defaults to false and a path with no payer is left out and counted (234c), so neither is a task; the run 2 `validation.md` is still empty and nothing guards `decisions.md`.

## Design
1. **Chunk independence at full size.** On Actions, with the council's current default levers (those of 268c, so the result must also equal the stored 268c tables), run the `full` stage for both situations twice: chunk 1,000 (ten chunks, the model's own) and chunk 5,000 (two chunks), `--workers {nproc}`, seed 20261118. A chunk of one path is never used (279c: it differs in the last bits). Compare every output file of the two runs byte for byte, and the 1,000 run against the committed 268c tables. Read the `full` job seconds of run 47515711843 first: if one runner cannot do 10,000 paths inside the 350-minute limit, split by situation as that workflow does and say so. If the two chunkings differ, stop and report the first differing file and path; do not look for a cure here.
2. **The table builder.** `results/headline/tables.py` reads a council run's merged output and `results/replaced-revenue/lines.csv` and writes the layout of 288c Design 2, items 1 to 5: one page per situation, every row with columns for run id, brief, commit and a status label (settled, provisional, open) that the builder leaves as `provisional` until a reading sets it. A row needing a lever or a result not yet stored (the net effective rate from 286c, the levy default from 285c) is written as a stub naming its dependency, never as a number. Dry run on the stored 268c output so the layout is checked now; no lever value is chosen here.
3. **Guards.** (a) `results/final-run/2026-11-29-run2/validation.md` is 0 bytes (friction 212c): write the sha256 table of its `outputs.json` and one line saying the validator output was not kept; do not rerun the validator. A project test fails when any tracked file under `results/final-run/` is empty. (b) A project test fails when `project/decisions.md` loses a `##` heading listed in a committed `tests/project/decisions_headings.txt` (friction 188g: 551 lines cut to 14 passed every check); the guru appends a line to that list when adding a heading.
4. Not one brief: the three parts are independent, but each is small and the run is the long pole; they share the agent's session, so one brief with three stages.

## Touches
`results/headline/` (new: `tables.py`, `layout.md`), `results/council-scenario/` (a chunk-proof note only; no change to `run.py` unless `--chunk` cannot reach 5,000, then stop and report), `results/final-run/2026-11-29-run2/validation.md`, `tests/project/` (two tests, one list file), `.github/workflows/headline-chunking.yml` (the study caller, from `project/github/study-caller.yml.template`), `project/agents/friction-log.md`. Not `model/`, not `288c`.

## Stages and session budget
- S1: guards (3a, 3b) and the table builder with its dry run on stored output; push. Checkpoint: the builder and tests pushed; check: `python -I project/tools/check_agent_docs.py`.
- S2: the caller and the two chunkings dispatched; push. Checkpoint: both run ids as "started, not read".
- S3: read both; the byte comparison and the comparison with 268c; change report; pull request.
Stages are the order of work, not session limits (`AGENTS.md`, Sessions and stages): carry on through them, push after each, and end the session only where the next stage needs the output of a run just started. Nobody waits for any run but `rough-run`, and nothing runs by hand.

## Inputs and early check
The 268c outputs under `results/council-scenario/` exist and are the dry-run input. Early check in S1: the builder's stored-input rows reproduce 287c's table figures where the two overlap (net WDT, R and M1d, years 91 to 100, % of GDP: (a) 13.2, 30.0, 27.3; (b) 52.8, 39.1, 31.3). Stop and report the numbers if they differ.

## Acceptance criteria
1. Chunk 1,000 and chunk 5,000 outputs are byte-identical for both situations (every file), or the first difference is reported with its path and file.
2. The chunk-1,000 output equals the stored 268c tables, or the difference is reported.
3. `results/headline/tables.py` writes the layout for both situations from stored input; every stub names its dependency; no row carries a number that is not from a run.
4. The run 2 `validation.md` is not empty; the two tests pass in `standard-checks` and each fails on a fixture that breaks its rule.
5. Every run id is in the report as "started, not read" until read; every figure names run, brief and commit.

## Checks to run
`python -I project/tools/check_agent_docs.py` locally; `tests/project` through `standard-checks`; the two chunking runs. No whole suites.

## Out of scope
Choosing any lever, pace, rate or headline; paper text; the dashboard (282c); a model or kernel change; rerunning the validator for run 2; 288c's run itself.

## Open questions
None. If 280c's ruling changes the kernel after the proof, the proof is rerun once, by the guru's word, and the report says so.

## Implementation notes
<!-- progress:start -->
- All three stages done; the change report is below. State: branch `code/292-chunk-proof`, pull request 77 opened; `standard-checks` run 47642978637 started, not read.
- Resume: branch `code/292-chunk-proof`, first action `git fetch origin main`
<!-- progress:end -->

```
Change report
- Task: 292c, prove the headline run is chunk-independent and build its table. READY TO MERGE once standard-checks on the pull request is green (the two new tests have not run on Actions).
- Files changed: results/headline/ (tables.py, layout.md, chunking.py, dry-run/); results/council-scenario/chunk-proof-292c.md; results/final-run/2026-11-29-run2/validation.md; tests/project/test_repo_guards.py, decisions_headings.txt; .github/workflows/headline-chunking.yml; project/agents/friction-log.md; this brief.
- What is different now: the 10,000-path council is proved chunk-independent (1,000 against 5,000, byte for byte); a headline table builder with a fixed layout exists; two guards catch an empty file under results/final-run/ and a lost decisions.md heading.
- New or changed interfaces: tables.py INPUT... [--lines --run --lines-run --out --status]; chunking.py run --size N [--sits] / compare A B...; workflow headline-chunking.yml (dispatch or a [run] commit on code/292-*; [only5000] reruns chunk 5,000 only).
- Acceptance criteria:
  1. MET. Both situations, 1,260 arrays each, no difference (run 47634615195 chunk1000, commit 6f1a2fa; run 47636104326 chunk5000a/b and byte comparison, commit 401c3bf; chunk_proof.json). Read.
  2. DROPPED by the author (2026-12-06): the stored 268c tables predate 279c and 280c; not comparable.
  3. MET. tables.py writes both pages from stored input (76 rows per situation, 13 stubs, each naming its dependency; numbers only from the council json and lines.csv, run, brief and commit on every row). Early check: ties to 287c (13.2/30.0/27.3; 52.8/39.1/31.3). Dry run output in results/headline/dry-run/. The builder was not run on the new chunk output (it needs merge.py output, which expects ten 1,000 chunks; not needed for the proof).
  4. MET in part: run 2 validation.md written (sha256 of outputs.json; validator not rerun). The two tests and a failing-fixture test for each are written; run by hand once locally (4 passed, 0.02 s: against the rule), not yet on Actions: started with the pull request, not read.
  5. MET. Every run id below.
- Deviations: the 5,000 chunking needs a wrapper (run.py fixes CHUNK at 1,000), author accepted; 5,000-path chunks run at 1 worker and one situation per job (memory about 9.5 GB per worker; 4 workers were killed); comparison with 268c dropped (above).
- Risks / follow-ups: the compare job read the chunk-1,000 artifact from another run (47634615195; its id is in the workflow file for the [only5000] case): artifacts expire. 288c's run can use chunk 1,000 (40 min, 4 workers) or 5,000 (70 min per situation at 1 worker): the bytes are the same. The table builder's stubs (paths complete by year, by wealth band) need per-path arrays in a run's output.
- Instruction friction: one entry in project/agents/friction-log.md (the brief assumed --chunk reaches 5,000).
- Verification: check_agent_docs.py passes. Read: runs 47634615195 (chunk1000 success; chunk5000 failed, memory, superseded) and 47636104326 (all jobs success). Started, not read: standard-checks on PR 77, run 47642978637. No model code changed: no rough-run or timing-check.
- Overview sections likely needing an update: none; the headline run's chunking (288c, how-to-run step 7) can say chunk 1,000 and 5,000 give the same bytes.
- Commit / branch: branch code/292-chunk-proof; pull request in its description. PR 77. Not merged, no auto-merge.
```
