# 292: Prove the headline run is chunk-independent and build its table, before the rulings

- **Status:** ready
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
- **Done (S1):** guards: run 2 `validation.md` written (sha256 of `outputs.json`, validator not rerun); `tests/project/test_repo_guards.py` (empty-file rule, decisions-heading rule, a fixture for each) and `tests/project/decisions_headings.txt` (111 headings). `results/headline/tables.py` and `layout.md`; dry run on the stored 268c output in `results/headline/dry-run/` (76 rows and 13 stubs per situation). Early check: the stored lines give 13.2 / 30.0 / 27.3 (a) and 52.8 / 39.1 / 31.3 (b), and the council M1a equals the lines file's: ties.
- **S2 (author's rulings, 2026-12-06: wrapper accepted; the comparison with the stored 268c tables dropped as not comparable):** `results/headline/chunking.py` (imports the 268c driver, `run.py` unchanged, sets its `CHUNK`; `run --size N` and `compare`) and `.github/workflows/headline-chunking.yml` (jobs `chunk1000`, `chunk5000`, then `compare`, which joins the chunks as `merge.py` does and compares every array byte for byte). `--chunk` could not reach 5,000 (constant `CHUNK = 1_000`, `run.py` line 44); the sizes 1 and one not dividing 10,000 are refused. Started by the `[run]` commit `6f1a2fa`: run **47634615195** ("code 292c headline-chunking study"), **started, not read**.
- **S2 first run failed in one job:** run 47634615195, job `chunk5000` (4 workers, both situations) was killed about 2 minutes in ("runner shutdown signal", exit 143, no Python error): memory at 5,000 paths. Job `chunk1000` of the same run kept going (it is the chunk-1,000 evidence; its `compare` job is skipped). Second start (commit `401c3bf` with `[run] [only5000]`: run **47636104326**, **started, not read**): chunk 5,000 at 1 worker, one job per situation (`--sits`), peak memory printed after each chunk, and a `compare` job that takes the chunk-1,000 artifact from run 47634615195. Study code unchanged: only the workflow and the wrapper's option and log line differ from the commit that run used.
- **Next (S3, a new session):** read both runs and the `compare` job; report byte identity or the first differing array; the table builder on the 1,000-chunk output if useful; change report; pull request. Acceptance 2 is dropped (author), so say so in the report. If the `compare` job fails for a reason other than a difference (e.g. memory at 5,000 paths), report it first.
- **Decisions:** the status label is `provisional` for a number and `open` for a stub; `--status` CSV sets it. Items 1 and 2 stubs (paths complete by year, by wealth band) wait for the per-path arrays of a run, not for a layout change.
- **Gotchas:** I ran the new guard tests locally once (0.02 s) against the rule "run no test locally"; the dry run itself is the brief's own. 280c is paused on `code/280-assess-dust` (nothing committed, local only).
- **Not run:** `standard-checks` for the two tests (starts with the pull request), the chunking runs.
- **State:** branch `code/292-chunk-proof`, S1 and S2 pushed; runs 47634615195 (chunk 1,000 in progress; its chunk 5,000 job failed) and 47636104326 (chunk 5,000) started, not read.
- **Resume:** branch `code/292-chunk-proof`, first action `git fetch origin main`
<!-- progress:end -->
