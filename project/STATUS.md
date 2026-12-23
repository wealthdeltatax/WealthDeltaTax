# Status board

Maintained by the guru. Last updated 2026-12-22 (current work is in Recently done and the lane plan). Plan view: `project/lane-plan.html`. Results dashboard: `results/dashboard/index.html`.

## Where the project is
Model v3 is a range model (government revenue, taxpayer burden and non-payer savings, reported across labelled scenario axes, never a central forecast; the household arm is built). The council study is done to a provisional map: **run 10** (415c) shows breach at most 1% under the proactive council at the default, with the fund's return deciding it (435c: 4.74% and above holds); the nine fail to complete in 22 to 39% of paths in a without breach; the declaration study (428c), the route split (440c), the fund-rule map (436c) and the household block (434c) are merged, all provisional until the receipts and fund-return mix is calibrated. Success is a **beneficiary envelope** (443c, 444c). Current work is the **council design** (479c): pilot and scenario screen run (484c, 485c, PR 297), policies measured (486c, PR 300; the author's choice pending), then add one, leave one out (487c), confirmation (488c) and tails (489c), with year stepping (491c) to cut their cost. The model-of-record freeze (438c) waits for 488c. Old papers are not updated; the papers are being rebuilt.

## Agents
<!-- agents:start -->
| Agent | Now | Next |
|---|---|---|
| Agent 1 (guru prime) | reading finished briefs, merging on green checks, answering the author | read each brief as its pull request lands; retire it; brief the follow-ups |
| Agent 2 | 488c (The council design, Run 4) |  |
| Agent 3 | 491c (Step the council's rate and threshold year…) |  |
| Agent 4 | 490g (The fund's stock and the combined-funding…) | 464c, then 489c |
| Agent 5 | 492c (Make standard-checks faster) |  |
| Agent 6 | 487c (The council design, Run 3) | 438c, then 478c |
| OpenAI agent (notes only) | free |  |
<!-- agents:end -->

Six agents only. Agents change skill with the brief. Modes: Manual (default) or Automated, named in the session prompt (`AGENTS.md`).

## Runs started (not waited for; author reads them)
- 2026-12-22: 491c equality and timing study 51160549639 (branch `code/491-year-stepping`), started, not read.
- 2026-12-22: 486c policy run 51052707731 (PR 297 branch, 48 jobs, about 114 runner-hours), started, not read.

## Recently done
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

Older entries are in `project/status-archive.md`.

## Open findings
See `project/OVERVIEW.md` section 6. Priority list carried over from `project/todo.md`: citation button, CLOSE updates, PDF title page, WFR refactor, WP Appendix B forward links, internal bibliography to Zenodo v2.

## Waiting on the author
- **486c:** choose the policies for 488c (recommended: Fast with T2, Light-75 with T2), and whether Fast runs with the 40 to 80 runway band (`results/486c-policies/report.md`).
- **464c S3:** the walk through the explorer page (low priority, 2026-12-22); the boundary surface follows.
- **417c:** judge the 19 findings (merged, PR 290; low priority).
- **457r:** drop files in `research/drop/` when you have them (low priority).
- **ONS Round 8 corrected workbook:** unpublished at last check; `compare.py` (405c) runs on it when it appears.
- **Parked:** the stock-wealth floor hypothesis (`model-specs/stock-floor-hypothesis.md` section 13).

