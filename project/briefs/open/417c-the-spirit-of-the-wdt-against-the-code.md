# 417: The spirit of the WDT in the author's plain English, compared with the code

- **Status:** ready (run 11 merged 2026-12-20); moved after run 11 (442c) as a separate validation of it (author, 2026-12-19: run 11 will change to absorb the new findings, so the audit reads the code and briefs that produced it; corrections it finds go to a validation run, briefed when it reports); assigned to agent 3 (author, 2026-12-18); starts when its Needs clear. Staged (author, 2026-12-14): to be run late, right before the author is ready to start writing papers. Not before the model briefs 408c to 415c are done.
- **Agent:** 3
- **Needs:** none
- **Length:** 3
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-14
- **Depends on:** none
- **Read:** Nothing before S1: the agent must not read the code, the papers or the briefs before the author has spoken. After S1: the model code under `model/model_v3/`, `model-specs/`, `model-specs/lever-register.md`

## Goal
Find where the code does not do what the author means. The author explains the WDT in plain, simple English; the agent compares that spirit with what the code actually does. This brief is run live with the author, and in parallel with 418c, by a different agent.

## Decisions (author, 2026-12-14)
No source of truth: not the code, not the author's English, not a brief's instructions. The agent lists inconsistencies and the author judges each one as it is found.

## Design
**S1, the statement (live, author present; the agent reads nothing).** The author explains what the WDT does in plain English. The agent records it verbatim in `project/audit/spirit/statement.md`, asks only clarifying questions about meaning (not about the model), and splits it into numbered claims of intent, each one sentence, for example "a household that pays tax now should never pay more under the WDT than a fixed share of what it gets back". The author confirms the list. The statement is then frozen (no edits; later corrections go in a dated addendum).
**S2, the code, read cold.** Only now does the agent read the code, specs and lever register. For each numbered claim write: what the code does about it, with file and line, test name and the default value; whether the claim is `matched`, `partly`, `not in code`, `in code but different` or `cannot tell`. Run the code where a claim can be checked by a number (a short run on the 20 paths, a unit test), and give the output.
**S3, what the code does that the statement does not say.** Read the code for behaviours, defaults and levers no claim covers (for example a cap, a floor, a switch that is on by default) and list each with its effect on a headline number.
**S4, the list.** One table: claim or behaviour, what the code does, the status, the evidence, and a column for the author's judgement, left blank. No recommendation to change either side. The agent does not fix anything.

## Touches
`project/audit/spirit/` (new: statement, claims, comparison, findings). No model code.

## Stages and session budget
- S1: the live statement and the claim list. Checkpoint: pushed; check: the author confirms the numbered claims.
- S2: the code against each claim. Checkpoint: pushed.
- S3: behaviour the statement does not cover. Checkpoint: pushed.
- S4: the findings table. Checkpoint: pushed; the author then judges each row (outside the agent's work).

## Acceptance criteria
Every claim has a status with evidence. Every default-on behaviour that moves a headline number is either matched to a claim or listed in S3.

## Checks to run
`standard-checks` (docs only).

## Out of scope
Changing code, specs or the author's statement; the papers; political and practical implementation (the statement is about what the mechanism does).

## Open questions
none

## Implementation notes
Progress and change reports: `project/progress/417c.md` (the agent's file, 407c).
