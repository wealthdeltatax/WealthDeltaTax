# Status board

Maintained by the guru. Last updated 2026-12-29 (current work is in Recently done, the order below and the lane plan). Plan view: `project/lane-plan.html`. Results dashboard: `results/230c-dashboard/index.html`.

## Where the project is
Model v3 is a range model (government revenue, taxpayer burden and non-payer savings, reported across labelled scenario axes, never a central forecast; the household arm is built). The council study is done to a provisional map: **run 10** (415c) shows breach at most 1% under the proactive council at the default, with the fund's return deciding it (435c: 4.74% and above holds); the nine fail to complete in 22 to 39% of paths in a without breach; the declaration study (428c), the route split (440c), the fund-rule map (436c) and the household block (434c) are merged, all provisional until the receipts and fund-return mix is calibrated. Success is a **beneficiary envelope** (443c, 444c). Current work is the **council design** (479c): pilot and scenario screen run (484c, 485c, PR 297), policies measured (486c, PR 300; the author's choice pending), then add one, leave one out (487c), confirmation (488c) and tails (489c), with year stepping (491c) to cut their cost. The model-of-record freeze (438c) waits for 488c. Old papers are not updated; the papers are being rebuilt.

## Agents
<!-- agents:start -->
| Agent | Now | Next |
|---|---|---|
| Agent 1 (guru prime) | reading finished briefs, merging on green checks, answering the author | read each brief as its pull request lands; retire it; brief the follow-ups |
| Agent 2 | 525c (The chart and the 3D explorer load 508c's…) | 538c, then 539c |
| Agent 3 | 552c (The 30 December lien, auction and outside-…) | 531c, then 534c, 536c, 514c, 546c, 549c |
| Agent 4 | 543c (How far can a declaration stray before it…) | 550c, then 544c |
| Agent 5 | 508c (The new design, rerun in full) | 554c, then 529w, 521c, 530c |
| Agent 6 | 553r (Evidence on the ruled auction design) | 555c, then 438c |
| OpenAI agent (notes only) | free |  |
<!-- agents:end -->

Six agents only. Agents change skill with the brief. Modes: Manual (default) or Automated, named in the session prompt (`AGENTS.md`).

## Runs started (not waited for; author reads them)

## Order of merges and runs (2026-12-29)
- **Model code merges in this order:** 508c (with 531c and 534c folded in), 536c, 514c, 546c, 549c, then 530c's later items and 543c S2. Each builds on the one before; 438c last, after its rework.
- **Large runs, one at a time:** 508c (core, central, tails), the 539c S2, 514c S2, 521c S2, 543c S2. 544c's measurement when nothing is running.
- **Meanwhile, with few runners:** 543c S1b, 545r, 525c S1, 530c items 4 to 6, 521c S1, and the builds (checks only).

## Recently done
- 2026-12-27: 524c (PR 342): the two views cannot read 508c unchanged; plan for 525c in results/524c-explorer-inputs/.
- 2026-12-27: 520r retired (OpenAI notes: equal company burden not supported at current levy rates); 522r moved to agent 2.
- 2026-12-27: 518c (PR 339, estate refunds, declared values, Route D auctions) merged and retired; 508c S2 is clear to start.
- 2026-12-26: 519c (PR 338, end-point bills stop at the threshold; units in the records) merged and retired; 518c is clear to start (S1 waits for the author's answer).
- 2026-12-26: 516c (PR 337) and 517c (PR 336) merged and retired.
- 2026-12-26: author ruled on estates, pre-508c faults, the corporate levy, units and the open items (decisions.md). 518c moved to agent 4; 519c, 520r and 522r briefed for agent 5, 521c and 523c for agent 2. 516c and 517c (PRs 337, 336) go to ops to merge.
- 2026-12-26: 506c, 507c, 510c, 509r and 513c (PRs 327 to 331) merged and retired; 512c in review (PR 332). Next full run is 511c then 508c (agent 6). 515c ready (agent 5).
- 2026-12-25: 505c (PR 322, the area-rule study) merged and retired; 504r retired; 506c moved to agent 4.
- 2026-12-25: 505c S1 (PR 320, the area-rule switch) and 504r (PR 319) merged; Route D, liens and refunds in fund units ruled (decisions.md); 499c and 500c rewritten.
- 2026-12-23: 487c (PR 307) merged and retired; 488c waits only for 494c.
- 2026-12-23: policies for 488c chosen (Fast T2, Fast T2 at the 40 to 80 band, Light-75 T2); 494c briefed (coverage top-up), agent 5.
- 2026-12-23: 493c (PR 306) merged and retired: coverage and the council's release are recorded; 488c waits for 487c and the 486c choice.
- 2026-12-23: 491c (PR 305) merged and retired: council levels are set in one walk by default, equal to the passes on seven cells; 487c can dispatch; 493c to agent 5.
- 2026-12-23: 490g (PR 302) ruled by the author (decisions.md); 493c (coverage and release records) briefed, 488c waits for it.
- 2026-12-23: 477r (T5d source read, OA-20261222-02) read and retired; the ledger ingest is in brief-suggestions.
- 2026-12-22: 486c (PR 300) merged and retired; 490g released to agent 4.
- 2026-12-22: 486c read (PR 300): Fast and Light-75, each with the T2 target, recommended. 487c and 488c now wait for 491c.
- 2026-12-22: 484c and 485c (PR 297) merged and retired; 487c released to agent 6. 486c's run 51052707731 is still to be read.
- 2026-12-22: 478c S2b read and accepted (PR 299, waits for checks): the zone holds at three seeds; S3 waits for 488c.
- 2026-12-22: 485c's screen read (PR 297, open): 140 scenarios, eight picked. 486c's run started. 491c S1 ruled, S2 released. 487c waits only for PR 297.
- 2026-12-22: agent instructions: long work runs on Actions only (on main); contradictions and repeats removed (PR 298, open).
- 2026-12-22: agent 2 is guru for now (agent 1 out of tokens); agent 5 takes the chain 484c, 485c, 486c; agent 6 478c S2b.
- 2026-12-22: 480c (PR 296) and 481c (PR 295) merged and retired, their readings confirmed; 484c released to agent 3; 490g (fund stock against flow) written, held behind 486c.
- 2026-12-22: 461c (run 12) retired unrun; its work moved to 480c, 488c and 478c; 478c released to agent 6; 487c runs in parallel with 486c.
- 2026-12-22: 482c retired (PR 294, the threshold calendar plus the council); 483c retired (PR 293, the window share vector); friction rules fixed (budget row for lever briefs, rough-run command).

Older entries are in `archive/project/2026-12-26/status-archive.md`.

## Open findings
See `project/OVERVIEW.md` section 6. Priority list carried over from `archive/project/2026-12-26/todo.md`: citation button, CLOSE updates, PDF title page, WFR refactor, WP Appendix B forward links, internal bibliography to Zenodo v2.

## Waiting on the author
- **417c:** judge the 19 findings (merged, PR 290; low priority).
- **457r:** drop files in `research/drop/` when you have them (low priority).
- **ONS Round 8 corrected workbook:** unpublished at last check; `compare.py` (405c) runs on it when it appears.
- **Parked:** the stock-wealth floor hypothesis (`model-specs/stock-floor-hypothesis.md` section 13).

