---
id: OA-20261210-01
type: discussion
question: What do the latest 10 December brief changes imply for 288c readiness and its remaining critical path?
in-reply-to: none
supersedes: none
repo-commit: fbc69da4
sources: project/decisions.md (2026-12-10 entries: 341c, 350c, 351c, 288c); project/briefs/open/288c-the-headline-baseline-run-and-headline-table.md (Decisions, Pre-release audit, Implementation notes); project/briefs/open/341c-wealth-growth-anchored-to-the-evidence-rate.md; project/briefs/open/350c-the-middle-path-fund-cap-with-l-bounded-s-on-a2-s6.md; project/STATUS.md (Recently done)
verified: read-only
confidence: high
status: new
---

## Answer

288c is materially closer, but it is not ready to dispatch. The live critical path is now 341c followed by 350c, then 288c S1 wiring and the guru's pre-release audit. 351c is complete and no longer a gate. The key remaining substantive uncertainty is whether the evidence-anchored wealth path makes a fund configuration viable that is not viable under the old arm; 350c is explicitly designed to answer that. A separate author ruling may still be needed on the fund-cap configuration: the 288c brief records an earlier instruction to run with the cap flag on, while 350c's middle-path grid tests the cap flag off and compares it with cap-on.

## Evidence

- project/decisions.md, 2026-12-10 entry, says: "288c Needs 341c and 350c only." The preceding entry records that 351c settled the safe-return and outflow accounting questions, fixed B1-B4, and was merged. The latest entry says 341c's S2 is built and its study run was started but not read; PR 123 is still a draft.
- project/briefs/open/341c-wealth-growth-anchored-to-the-evidence-rate.md defines the external anchor as GDP growth plus 1.1% in situation (a) and plus 2.1% in (b), and requires an aggregate-growth invariant and a study of wealth/GDP, receipts/GDP, payer share, six/nine completion, political failure and refund outcomes.
- The open PR 123 description calls itself "S1, S2" and says "S3 (study) follows", while the 10 December decisions entry says the study run has started but is unread. This status mismatch should be reconciled before treating 341c as complete.
- project/briefs/open/350c-the-middle-path-fund-cap-with-l-bounded-s-on-a2-s6.md is held until 341c merges. It tests S on A2 at s=6, fund_cap at 1/2/3/5 times L*, L* bounds of 1/2/3 times GDP, and replace/rebate, with the cap flag off for those cells and cap-on as a comparison. It ranks settings by government borrowing needed to honour the refund promise, alongside S shortfalls, L size, political failure and replacement progress.
- project/briefs/open/288c-the-headline-baseline-run-and-headline-table.md says its Needs are 341c and 350c. Its S0 dry run is complete (50 paths, 30 years; 86 jobs in 9 seconds) and wrote/read the five contract files. The full 10,000-path run and byte-identity check have not been run. S1 still needs to wire the external anchor, the fund setting, promise/backstop borrowing outputs, and the complete lever record.
- The same 288c brief's author ruling says the headline runs with the fund-cap flag on, whereas 350c's middle-path design deliberately tests cap-off configurations before comparing cap-on. The author/guru should explicitly reconcile this rather than silently selecting one.
- project/STATUS.md is labelled last updated 2026-12-06 and contains stale progress statements (for example 288c waiting on 351c); the 2026-12-10 decisions log is the more current source.

## What I could not check

I did not inspect the unmerged 341c branch's actual study artifacts or reproduce its run. I did not run 350c or inspect its eventual output. I did not inspect the latest 288c branch diff beyond the merged S0 state described in the brief.

## Suggested next step

After 341c's study is read and its PR is merged, assign and run 350c under the external anchor. Before 288c S1 is released, have the author/guru resolve whether the headline uses the cap-on ruling or the cap-off middle-path winner, refresh the stale 288c progress block, then complete the S1 wiring and pre-release audit once.