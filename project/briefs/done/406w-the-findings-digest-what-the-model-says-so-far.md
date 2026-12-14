# 406: The findings digest: what the model says so far, from the reports on main

- **Status:** done; S1 PR 197 merged 2026-12-13; S2 not done: closed by the author (2026-12-14) to finish open briefs first; the digest is as of 2026-12-13 (before run 9) and is brought up to date by the run 10 brief
- **Agent:** 3
- **Needs:** none
- **Length:** 2
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-13 (393w cancelled: the old papers are not updated, so the findings need one current home)
- **Depends on:** the merged reports (378c, 383c, 385c, 386c, 388c, 390c, 391c, 397c, 398c, 401c); 392c and 399c later
- **Read:** `results/INDEX.md`; `project/decisions.md` (2026-12-12 and 2026-12-13); `project/agents/agent-write.md`; the report of each result named below

## Goal
One document, `results/findings-digest.md`, that says what the model currently shows, in the order the author asks the questions, each finding with its number, its basis (situation, pace, levy, council, paths, base) and the report it comes from. It replaces the paper rewrite: the papers stay as they are; this is where a reader finds the present state.

## Design
Sections, one short block each: (1) what is replaced (D about 31% of GDP, 378c real series, 390c post-loss base); (2) where the money comes from over time (398c: the take falls, the fund's return carries the replacement in a; in b the take rises); (3) failure on the three axes and the definitions (382c, retired flags); (4) the councils (unreactive, proactive, multi-instrument when 399c lands); (5) fund size and caps (391c: caps below 5 x GDP break the council); (6) the return assumption (4.74%, 401c size-dependent stress); (7) the schedule and threshold levers (385c, 397c control authority); (8) the pack and its vintage (389c, 404c, 405c, 402r); (9) what is not known (provenance gaps, 394c ranking). Every number is copied from its report with the file path; none is recomputed or rounded differently. Each block ends with "Not yet read" where a study is open.

## Touches
`results/findings-digest.md`; a link from `results/INDEX.md`; `project/STATUS.md` (one line).

## Stages
- S1: the digest from the reports on main today, blocks 1 to 3 and 5 to 7 and 9; sources named for every number. Checkpoint: pushed; check: a script lists each number in the digest with its source path and finds it in that file
- S2: the blocks that wait (4 on 399c, 8 on 389c/404c/405c), then run 9 (392c) as its own section once the guru has read it

## Acceptance criteria
Every number appears in its named source file; no claim rests on a retired flag; the situations a and b are never pooled; the basis is stated beside every headline.

## Checks to run
The source-number script above; `python3 project/tools/check_agent_docs.py`.

## Out of scope
New runs; edits to the papers; choosing a policy setting.

## Open questions
None.

## Next in this agent's plan
After S1, 400c S1 (finish the search design once 399c S2 has merged), then S2 of this brief as the blocks unblock. Mode: Manual unless the author says otherwise.

## Implementation notes
<!-- progress:start -->
- **Done:** S1: `results/findings-digest.md` (blocks 1 to 3, 5 to 7, 9; 4 and 8 are stubs), linked from `results/INDEX.md`; one STATUS line.
- **Next:** S2: block 4 after 399c; block 8 after 389c, 404c, 405c, 402r; run 9 as its own section after the guru reads 392c.
- **Decisions:** breach share is read from the three-axes reports; no retired flag is quoted.
- **Gotchas:** the number check matches tokens in the named file, not their meaning; it does not check the wording of a claim.
- **Resume:** none.
- **Not run:** no study, no test suite; `standard-checks` on the pull request is started, not read.
- **State:** done (S2 deferred)
<!-- progress:end -->

### Change report (S1)
- Task: 406w S1, the findings digest.
- Files changed: `results/findings-digest.md` (new); `results/INDEX.md` (link); `project/STATUS.md` (one line); this brief; `project/brief-suggestions.md` (one entry).
- New or changed interfaces: none.
- Acceptance: every number is in its named file (327 checked, 0 not found, token match by a local script not committed, as it is outside Touches). No claim rests on a retired flag. a and b are in separate rows or columns. Basis stated beside each headline.
- Deviations: two statements of the brief's Design are worded as the reports have them: in (b) the take rises to about year 200 and then falls (398c); caps break the unreactive council at every size tested, and with the proactive council 5 x GDP stays near the uncapped failure rate only at x 20 (391c).
- Risks / follow-ups: the 378c comparison with the current system is not one of the nine blocks, so only its vintage and receipts are used. Later studies' reports do not state their pack vintage.
- Instruction friction: none.
- Verification: `check_agent_docs.py` and `build_lane_plan.py --check` passed; number check passed.
