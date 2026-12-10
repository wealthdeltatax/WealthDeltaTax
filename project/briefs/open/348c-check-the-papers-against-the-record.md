# 348: Check the papers against the record

- **Status:** review (secondary; released by the author 2026-12-10 while 288c waits)
- **Agent:** 4
- **Needs:** none
- **Length:** 2
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-09
- **Depends on:** none
- **Read:** `papers/` (the papers and appendices), `project/decisions.md`, `results/` reports, `model-specs/lever-register.md`, `project/STATUS.md`

## Goal
Before the papers bridge note ('what the model says so far') is written after 288c, list every place the papers state something the model work has since changed or contradicted, and every claim that cites a result that no longer stands.

## Design
For each paper, read its numerical and mechanism claims about replacement time, the fund, the refund promise, the political block, the effects and the corporate levy. Compare with `decisions.md` and the reports (for example 335c, 336c, 338c, 339c, 319c findings). Write `results/papers-check/report.md`: paper, section, claim, what the record now says, a file and line for both, and a proposed action (edit, add a limit, leave). Do not edit the papers.

## Stages
- S1: the comparison
- S2: the report and the action list

## Touches
`results/papers-check/report.md` (new)

## Acceptance criteria
- Each paper is covered; each listed claim has two references.
- No paper changed.

## Checks to run
`python3 project/tools/check_agent_docs.py`; the tripwire if any file under `model/` is touched (it must not be).

## Out of scope
Any change to a model default or result; anything that touches the 288c run or its driver; a rerun of any study.

## Open questions
None.

## Implementation notes
<!-- progress:start -->
- **Done:** S1 and S2: `results/papers-check/report.md` (14 findings F1 to F14, every paper in the coverage table); branch `code/348-papers-vs-record`.
- **Next:** the guru merges once `standard-checks` on the pull request is green; the bridge note after 288c uses the report.
- **Decisions:** one row per claim with every paper line that states it; actions are mostly "add a limit" because the papers already call their figures pre-behavioural; coverage by topic search, not an end-to-end read.
- **Gotchas:** the papers' fund and replacement figures come from one historical-sweep source (RATES, 73 start years), the model's from stochastic runs, so a mismatch lists the claim and does not say the arithmetic is wrong.
- **Resume:** nothing to resume.
- **Not run:** `standard-checks` on the pull request (started by the push, not read); the tripwire (no file under `model/` touched).
- **State:** review
<!-- progress:end -->

Change report
- Task: 348c, check the papers against the record
- Files changed: `results/papers-check/report.md` (new: answer, 14 findings with two references each, coverage by paper, limits); this brief
- What is different now: a list of every place the papers state something the model work has since changed or bounded, with a proposed action each; no paper, model file or default changed
- New or changed interfaces: none
- Acceptance criteria: each paper covered (33 of 33 in the coverage table, 15 with findings, 18 with a stated reason for none); each listed claim has a paper line and a record file and line (checked by script: every line exists and is non-empty); no paper changed (the diff touches only the report and this brief): met
- Deviations from the brief: none. Subagents were not used for the comparison (the author asked for none).
- Risks / follow-ups: coverage is by topic search with the hit lines read in context, not an end-to-end read of 2.3 MB of papers, so a claim that uses none of the topic words can be missed; F12 is a limit (different objects); the five main findings (F1 to F4, F6) all rest on STATUS lines, so a later STATUS edit moves the line numbers
- Instruction friction: none
- Verification: `python -I project/tools/check_agent_docs.py` passed (exit 0); tripwire not needed (no `model/` file touched); `standard-checks` on the pull request: started by the push, not read; no study run started
- Overview sections likely needing an update: none
- Commit / branch: `code/348-papers-vs-record`, pull request opened after this commit
- READY TO MERGE
