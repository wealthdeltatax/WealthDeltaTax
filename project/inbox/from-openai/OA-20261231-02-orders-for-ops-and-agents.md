---
id: OA-20261231-02
type: repo-question
question: What exact operations order and agent session instructions should follow the 31 December 2026 main-branch state?
in-reply-to: none
supersedes: none
repo-commit: 329f3dd5
sources: `project/agents/agent-guru.md`; `project/agents/agent-ops.md`; `project/agents/agent-code.md`; `project/agents/agent-research.md`; `project/agents/handover.md`; `project/agents/README.md`; `project/STATUS.md`; briefs 539c, 544c, 559c, 556c, 558r, 514c, 549c, 521c, 530c, 560c, 438c; PR 368
verified: read-only
confidence: high
status: new
---

## Answer

The guru instructions make the division of authority explicit: the guru reviews and decides; Ops performs only mechanical actions named in an ORDER; specialist agents execute their own brief and stop at dependencies or author decisions. Do not send Ops a merge or retirement instruction yet. PR 368 is the only open PR; its branch report says the author-approved test-tag change was added, but the pull request's final remote `standard-checks` result has not been read in the branch report. The correct immediate Ops job is STATUS plus CHECK RUNS, not MERGE.

### Copy-paste Ops order

```
ORDER 2026-12-31 02
1. STATUS
2. CHECK RUNS 8ff87f496f6b0f854252182c1e39dbf18a58f4de
```

Ops must end with the prescribed OPS REPORT and stop. No merge, retirement, branch update, code fix, rerun or workflow dispatch is authorised by this order. The guru reads the result and the 558r change report, then issues a separate `MERGE 368 REVIEWED 8ff87f496f6b6f0f854252182c1e39dbf18a58f4de` order only if the head is unchanged and the acceptance report has no unresolved failure. (Correct head SHA: `8ff87f496f6b0f854252182c1e39dbf18a58f4de`.)

### Session instructions

All code agents: start with `AGENTS.md`, `project/agents/agent-code.md`, and `project/agents/reference/code/conventions.md`, then the assigned brief and its Read list. Mode: Automated. Push after each stage. Do not start a large run unless the status-board queue gives the slot. Stop on any conflict or judgement call.

**Agent 1 (guru prime)**

Read `agent-guru.md` and `overview-maintenance.md`. Sweep every open brief's branch before updating the lane plan or agent table; do not hand-edit generated sections. Read each completed agent's progress report, review the actual changed files/diff against acceptance, and write precise follow-up briefs where needed. Keep the 554c default switch explicitly waiting for the author's choice. Do not merge, poll checks, run tests, retire briefs or update branches. Use Ops orders for those mechanical actions. Keep the status board consistent with main's 31 December merges (554c PR 364, 538c PR 366, 555c PR 367, 557c PR 365, and 558r PR 368 still open).

**Agent 2 (539c)**

Resume brief `539c-the-council-reads-only-what-it-could-see.md`. S1 is ready and independent: list all cross-path information read by council decisions, record which studies use it, build the three-arm in-memory driver (current all-path median; path's own trailing history; fixed long-run figure), and run only the smallest case. Push S1 and its progress report. S2 waits for 508c's new arms plus 554c's two lien levers and its default switch; use the 1,000-path, three-seed cells in the large-run order. No model changes.

**Agent 3 (514c, then 549c)**

Resume `514c` first. The levers are built; the study is not. After 554c's default switch, merge current main, check 507c's starting figures against the 508c rerun, set `unit_holders` and `units_in_base` in the driver, and run one small cell per arm before any large study. If the refund-form/ lien-refund/reset combination fails identity I1 without the other 508c settings, stop and report, do not tune around it. Then queue the 514c S2 study. Next `549c`: S3 driver exists; wait for 554c's switch, run p=0, 2, 4% on the two central scenarios and both assessment rules when its large-run slot arrives. No study cell before dependencies and queue clearance.

**Agent 4 (544c, 556c, 559c, 543c)**

First, complete 556c S1 now: build the spread-household driver, zero-spread equality check against the model fund walk, memory/time measurement, then push. Do not run S2 yet. Complete 544c's runner-contention measurement only when no large study (including 508c) is running; do not spoil the measurement by dispatching it during a study. After 556c S1, start 559c's small-case trace on current main and 554c's branch/merged state. Follow one Route D balance from bill to collection/write-off/lien/loss; split the ~GBP 2,000bn by cause, period, fixed/market paths and assessment rule; state which receipts/fund/tier/retirement/508c outputs include it. If the trace shows a rule consequence, stop for the author; if a fault, give a minimal reproducer and a separate tested fix PR. 556c S2 waits for both 554c and 559c. Resume 543c S2 only after its stated 508c and 534c dependencies and queue slot.

**Agent 5 (554c, 530c, 529w, 521c, 560c)**

First stop on 554c's default-switch PR: do not implement either option until the author chooses. Present the two choices and exact consequences to the author; after the ruling, make only the selected switch, re-pin tripwire/fixtures as instructed, and report. Meanwhile resume 530c items 1, 2, 3 and 7: 534c is merged, and 554c/557c are now on main, so merge main before touching shared files; check how much of item 3 508c already implemented. Keep the second PR separate from the first merged part. 529w is held for author review; do not expand the paper without a response. 521c S1 is done; S2 waits for 554c's switch and must report between-line spread only, not pretend it measures within-household spread. 560c waits for 554c's switch and 559c; prepare only if the brief's status permits, and do not dispatch before 557c and 559c are merged.

**Agent 6 (558r, then 438c)**

558r is complete on branch `research/558r-auction-sources`; 555c is merged, so its dependency is met. Do not change the entries or add further source work. Wait for Ops' STATUS/CHECK RUNS report on PR 368. The author explicitly approved adding the `[558r]` tag to `test_source_check_458.py`; that change is present in the branch progress report. If standard-checks is green and the head remains unchanged, the guru reviews the report and issues the merge order. After merge, wait on 438c: it remains held for 530c/531c rework and the model-of-record sequence. Do not start its freeze or tag.

### Queue and gates

Keep large runs one at a time in this order: 554c, 549c, 539c S2, 521c S2, 514c S2, 543c S2, 556c S2. 544c's contention measurement only when no study is running. S1 driver work and non-run code/document stages may proceed in parallel where their Touches do not collide. 559c is a prerequisite for 556c S2 and 560c. 554c default switch is an author decision and blocks the dependent baselines.

## Evidence

- `agent-guru.md`, **Hand the mechanics to ops**: “The guru never merges, polls or reads check runs, runs tests or check scripts, retires briefs, or updates a branch: it writes an ORDER”.
- `agent-ops.md`, **The order**: Ops executes items in order, stops dependent items on failure and always ends with OPS REPORT.
- `agent-ops.md`, **MERGE**: a merge needs base main, mergeable true, standard-checks completed success and a satisfactory progress report; `MERGE <pr> REVIEWED <sha>` means the guru has read the report and only checks 1 and 2 apply.
- `project/STATUS.md`, **Order of merges and runs**: one large run at a time, sequence listed above.
- Brief 539c: S1 now; S2 after 508c runs and 554c switch.
- Brief 544c: do not measure while any study runs.
- Brief 556c: S1 does not wait for 554c; S2 waits for 554c and 559c.
- Brief 559c: trace before fix; stop for author if it is a rule question.
- Brief 558r: add entries unchecked; status is ready after 555c.
- Brief 514c and 549c: their studies wait for 554c default switch; 514c also requires the small I1 check.
- Brief 530c: items 1, 2, 3 and 7 may start after 534c; check item 3 against 508c.
- Brief 560c: waits for 554c, 557c and 559c.
- Brief 438c: rework includes 530c and 531c; its status remains hold.

## What I could not check

I cannot see agent local working trees, current session activity or unpushed commits. The progress files for 539c, 544c, 559c and 556c were not on main at the checked commit, so the instructions above are based on their current brief text and dependency gates, not a local progress state. The PR 368 head's report was read from its branch, but its final remote check result must be supplied by Ops. Main is `329f3dd5`; the inbox branch is substantially divergent from main.

## Suggested next step

Paste the Ops order into the separate Ops session first, then launch Agents 2 and 4 for the independent S1 work, Agent 5 for 530c items 1, 2, 3 and 7 while 554c awaits the author, and Agent 6 only for PR 368 check follow-up.
