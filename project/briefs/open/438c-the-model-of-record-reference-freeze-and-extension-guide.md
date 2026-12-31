# 438: The model of record: reference, freeze and extension guide

- **Status:** hold; agent 6 (author, 2026-12-28); last: after 530c and 531c; to be reworked first
- **Agent:** 6
- **Needs:** none
- **Length:** 3
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-17
- **Depends on:** 479c (the council design and the outputs the model of record would freeze); 437w; 416r; 417c; 418c; 442c; 451c; 460r; 461c; 427c
- **Read:** `model-specs/architecture.md`, `lever-register.md`, `limitations.md`, `assumptions-ledger.md`, `parameter-provenance.md`; `results/427c-pre-run-10/report.md` (427c, its switch table); `project/agents/agent-code.md`; the audits' reports

## Goal
The author wants a fully comprehensive model so future work can be built on it. This brief makes the model a **model of record**: one reference a new agent or paper can build on without re-deriving anything, frozen at a tagged state with reproducible reference runs. Most of the pieces exist scattered (architecture, lever register, limitations, ledger, provenance, the switch table of 427c); this brief gathers them, closes what the audits found, and freezes. Coverage gaps are a separate brief (439r and its rulings), not this.

## Decisions (author, 2026-12-17)
Comprehensive means both a reference and coverage; this is the reference part. It follows the audits and the feasibility statement.

## Design
1. **The model book** (`model-specs/model-book.md`): what the model is (the household arm, the council, the fund and its rules, the replacement, the pack); a table of every lever with its default, range, evidence kind, the brief that added it and where it is read; the situations and what they stand for; the output records and what each field means; the assumptions and the limits (from the ledger and `limitations.md`); where each result lives and on which base. Short pages with links, not a copy of the specs.
2. **The reference runs and pins**: a small stored set of reference cells (the neutral cell, the headline cell, the lien-on base, one cell of each rule) with their expected outputs and tolerances, a one-command check that reproduces them (`project/tools/` or the workflow), and the pins refreshed on `main`.
3. **The audit findings closed**: every finding of 416r, 417c, 418c either fixed (code, doc or ledger), or listed with a reason and an owner. Dead code and unread keys removed.
4. **The extension guide**: how to add a lever (the 407c checklist), a run, a study, and a result record; the naming, budgets, smoke and tripwire rules; the traps found along the way (`agent-code.md` and the friction archive, summarised).
5. **The freeze**: tag the state of `main` (`model-of-record-1` or the author's name), record the tag, the pack vintage and the reference run ids in `project/STATUS.md` and the book; say how a later change updates the record.

## Touches
`model-specs/model-book.md` (new); `project/tools/` and a workflow for the reference check; `lever-register.md`, `limitations.md`, `architecture.md` as the audits require; `project/STATUS.md`; a git tag (by the guru, after the pull request merges).

## Stages and session budget
- S1: the model book (drafted from the existing files). Checkpoint: pushed.
- S2: the audit findings closed and the dead code removed. Checkpoint: pull request green.
- S3: the reference runs, the check and the extension guide. Checkpoint: pull request green.
- S4: the freeze (the guru tags). Checkpoint: tag recorded.
Stages are the order of work, not session limits; each stage ends with a push.

## Inputs and early check (build stages)
The state of `main` after the audits. Early check: 427c's base reproduces; stop and ask on any difference.

## Acceptance criteria
A new agent can find any lever's default, meaning and evidence in the book without reading the code; the reference check reproduces the stored cells within tolerance in one command; every audit finding is closed or owned; the tag and its pack vintage are recorded; no default or result changes unless the author says so.

## Checks to run
The full `standard-checks`; the reference check; `check_agent_docs.py`; `build_lane_plan.py --check`.

## Out of scope
New model coverage (439r); changing a default or a result; papers; political and practical implementation.

## Open questions
The name of the tag (the author).

## Implementation notes
Progress and change reports: `project/progress/438c.md`.

## Added after 454r (guru, 2026-12-20)
The author's source rulings (`results/416r-source-check/rulings-454r.md`) change one input the model reads (`I-T1d`, the reported OH1b2 cell), the register's reference rows, eight bibliography entries and one sentence of the feasibility statement (the Norway fund, C44: the range 3.81 to 3.86). The freeze reads the statement and the register after 460r has applied them, so S1 must start from the 460r report, not from the ruling file; `I-H3f` is held pending the author (open point 3 in the rulings).

## Dependencies checked (guru, 2026-12-20 22:45)
- **Added 451c:** the book says where each result lives; the folders are renamed first, so the paths are written once.
- **Added 460r:** S1 starts from the statement and register after the rulings are applied (above), so 460r must be merged, not just the ruling file.
- **Not needed: 466c, 463c, 464c** (chart series and tools; the book may name them).
- **For the author:** run 12 (461c, conformed sources) may change inputs the reference runs pin. The freeze can precede it (tag `1`, run 12 then a later tag) or wait for it; today it does not wait. Say which.
- Agent 6 is named in the header from 2026-12-17; all agents are free, so the author may reassign when the lanes are arranged.

## Run 12 (author, 2026-12-20 22:45)
The freeze waits for the council-design confirmation run (488c; run 12, 461c, was retired unrun on 2026-12-22): the reference runs pin its inputs, so there is one tag, not two.

## Needs trimmed (author, 2026-12-21)
417c and 451c are held and run in the author's own time; they are not Needs of this brief. 418c, 460r and 442c are retired. The audit findings (417c, 418c) and the rename (451c) are read if present; the freeze waits for 461c only.

## To fold in at the rework (guru, 2026-12-23)
`council_stepping` on by default (491c); coverage and release records (493c, 494c, 495c); `short_reserve_return` and the author's ruling on its default (495c); the Run 3 findings (487c); the confirmed policies (488c). References to 461c (run 12) mean 488c.

- The recommended policy (author, 2026-12-24) is Fast with T2 and the runway band 40 to 80. Fold in 497c (the safe rate on S is the default, with the funding-figure fix).
- Guru recommendation: rework and freeze after 478c S3.

## After 508c's rerun (guru with the author, 2026-12-28)

Rework before release: reference cells are pinned on the code with 508c's fixes and 534c's; fold in the yearly lien cap and the two-worker sizing (540c).

## Added (guru, 2026-12-31): what the finished briefs change
- At the rework: `model-specs/limitations.md` is out of date (it predates the behaviour levers and the new design). Add 550c's and 552c's limits and the pins re-set by 554c's default switch.
