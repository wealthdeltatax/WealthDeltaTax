---
id: OA-20261231-01
type: repo-question
question: What should each WDT agent work on next, given the briefs and merges on main at the 31 December 2026 snapshot?
in-reply-to: none
supersedes: none
repo-commit: 329f3dd5
sources: `project/STATUS.md` (Agents, Runs started, Order of merges and runs); `project/briefs/open/` (539c, 514c, 530c, 543c, 544c, 549c, 554c, 556c, 558r, 559c, 560c); `project/progress/` (530c, 543c, 549c, 554c, 514c, 536c, 546c); PRs 364-368
verified: read-only
confidence: high
status: new
---

## Answer

The active allocation is broadly sensible, but the status board needs a small update after today's merges. The immediate bottleneck is the **554c default-switch ruling**, not the original 554c implementation: PR 364 is merged, but `project/progress/554c.md` still records two incompatible default configurations and says the author must choose. That choice gates the next large studies (539c S2, 514c S2, 549c S3, 521c S2 and 560c).

### Agent-by-agent next work

| Agent | Current assignment | What should happen next |
|---|---|---|
| 1 (guru prime) | Read finished briefs, review PRs, maintain status and commission follow-ups. | Update the status/order after today's merges; obtain the author's 554c default-switch decision; keep PR 368 blocked until its test-scope issue is resolved; review reports and issue precise ops orders. |
| 2 | 539c, council information available across paths. | Start S1 now: enumerate cross-path information used by council decisions, build the three-arm driver and run its smallest case. S2 waits for the 508c baseline and the 554c default configuration. |
| 3 | 514c, then 549c. | 514c's four unit levers and tests are built, but its study has not run. Wait for the default switch, then check its 507c starting figures against the 508c rerun before the study. 549c's driver is prepared; after the switch, include the two 554c lien settings and dispatch only when the large-run queue allows. |
| 4 | 544c, then 559c, 556c, 543c. | 544c is built and needs its runner-contention measurement when no large study is running. Then do 556c S1 (explicitly allowed before 554c); after that, trace the unpaid Route D balance in 559c. Only then run 556c S2, which depends on both 554c and 559c. 543c S1d is complete; its S2 can follow the required merged baseline, in the planned order. |
| 5 | 554c, then 530c, 529w, 521c, 560c. | 554c's first PR is merged; the next action is the author ruling on the default switch and the required tripwire/fixture re-pin. Then resume 530c items 1, 2, 3 and 7 (items 4-6 are already merged). 529w is awaiting author review, not more drafting. 521c S1 is done; S2 waits for the switch. 560c waits for the switch and 559c; 557c is now merged. |
| 6 | 558r, then 438c. | 558r's PR 368 has a green `standard-checks`, but its body says two source-check tests fail until `[558r]` is added to their brief-tag list, outside the brief's Touches. It is explicitly marked NEEDS THE AUTHOR, so do not merge on the green check alone. After 558r, 438c remains held for the 530c/531c rework and the model-of-record sequence. |
| OpenAI (notes only) | Free in the generated agent table. | No ready OpenAI brief is listed. Continue the author's explicit chat task; do not treat older inbox messages as new work where the index already records an outcome. |

### Coordination points

1. **Author decision: 554c default switch.** The progress file offers two choices. Option 1 switches the listed design levers except `fund_units`, `unit_holders` and `units_in_base`, which remain study settings. Option 2 also changes the `run.py` defaults for the fund, replacement, council stepping and controlled threshold. The progress file says either choice moves default numbers and requires re-pinning the tripwire baseline and fixtures. This is a genuine author decision; agents should not choose silently.
2. **Large-run queue.** The status board's sequence remains the right coordination mechanism: 554c, 549c, 539c S2, 521c S2, 514c S2, 543c S2, 556c S2, with 544c measured when no study is running. The Runs started section is empty in the checked status file, so no large run is recorded as active there.
3. **559c is now a dependency, not just a side investigation.** It determines whether the large unpaid Route D balance in 550c is a fault, a rule consequence or a reporting issue. The answer affects 556c's fund and retirement-year results and 560c's full rerun.
4. **PR 368 should not be merged yet.** The PR description identifies two failing source-check tests whose repair is outside 558r's declared Touches. The one visible non-skipped check, `standard-checks`, is successful, but that does not resolve the stated test failure or the author's gate.
5. **Status board drift.** The current status table was regenerated on 31 December, but its prose still says 554c is in the merge sequence and the recent-work notes predate today's merges. It should reflect that 554c, 555c, 557c and 538c have merged, and that 558r is PR 368.

## Evidence

- `project/STATUS.md`, **Agents**: assigns Agent 2 to 539c; Agent 3 to 514c then 549c; Agent 4 to 544c, 559c, 556c, 543c; Agent 5 to 554c, 530c, 529w, 521c, 560c; Agent 6 to 558r then 438c.
- `project/STATUS.md`, **Order of merges and runs**: “Model code merges in this order: 554c, 536c, 514c, 546c, 549c, then 530c's later items and 543c S2”.
- `project/progress/554c.md`, **Default switch (second pull request)**: “NEEDS THE AUTHOR”; the rough run fails if the 554c levers are made defaults without also changing the fund/replacement/council defaults.
- `project/progress/514c.md`: “No study cell run; S2's study is still to do.”
- `project/progress/549c.md`: “S3 driver, tables and workflow written and smoke-run; not dispatched.”
- `project/progress/543c.md`: S1d is complete and read; S2 is the next model stage after its stated dependencies.
- `project/briefs/open/556c-the-spread-within-groups-and-the-retirement-year.md`: S1 “does not wait for 554c”; S2 waits for 554c and, in the 31 December addition, 559c.
- `project/briefs/open/559c-the-unpaid-route-d-balance.md`: asks for a trace and decomposition before any fix; only a proven fault permits a code change.
- `project/briefs/open/560c-the-full-rerun-on-the-new-defaults.md`: waits for 554c's default switch, 557c and 559c.
- PR 364 merged on main; PR 365 (557c), PR 366 (538c) and PR 367 (555c) also appear in the 31 December main commit history. PR 368 is open from `research/558r-auction-sources`; its description explicitly says NEEDS THE AUTHOR and names two failing source-check tests outside the brief's Touches. Its `standard-checks` check is completed/success.

## What I could not check

I cannot inspect local working trees, unpushed commits, agent sessions or GitHub Actions runner occupancy. The branch table and progress files show declared state, not whether an agent is currently working locally. I also did not independently verify every historical run artifact or re-run any study. The inbox branch has diverged substantially from main since its last base; this note is based on main commit `329f3dd5`.

## Suggested next step

The guru should ask the author to choose the 554c default configuration, then update the status board and release the dependent studies in the stated run order; separately, decide whether PR 368's two source-check tag additions belong in a follow-up brief or an expanded 558r scope.
