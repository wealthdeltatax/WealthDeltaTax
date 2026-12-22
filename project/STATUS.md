# Status board

Maintained by the guru. Last updated 2026-12-19 (current work is in Recently done and the lane plan). Plan view: `project/lane-plan.html`. Results dashboard: `results/dashboard/index.html`.

## Where the project is
Model v3 is a range model (government revenue, taxpayer burden and non-payer savings, reported across labelled scenario axes, never a central forecast; the household arm is built). The council study is done to a provisional map: **run 10** (415c) shows breach at most 1% under the proactive council at the default, with the fund's return deciding it (435c: 4.74% and above holds); the nine fail to complete in 22 to 39% of paths in a without breach; the declaration study (428c), the route split (440c), the fund-rule map (436c) and the household block (434c) are merged, all provisional until the receipts and fund-return mix is calibrated. The author has reframed success as a **beneficiary envelope**: the council keeps part of the last three taxes (rho), and the block of net financial beneficiaries is a measured outcome with four time measures (443c the model update, 444c the sweep and report). Next: the chamber measures (445c), the feasibility statement (437w), the source audits (416r, 417c, 418c), run 11 (442c, provisional confirmation) and the model-of-record freeze (438c). Old papers are not updated; the papers are being rebuilt.

## Agents
<!-- agents:start -->
| Agent | Now | Next |
|---|---|---|
| Agent 1 (guru prime) | reading finished briefs, merging on green checks, answering the author | read each brief as its pull request lands; retire it; brief the follow-ups |
| Agent 2 | 489c (The council design, Run 5) |  |
| Agent 3 | 480c (The council design, Build 1) | 484c, then 488c |
| Agent 4 | 481c (The council design, Build 2) | 464c, then 486c |
| Agent 5 | 485c (The council design, Run 1) |  |
| Agent 6 | 478c (The tolerant zone and the declaration reve…) | 487c, then 438c |
| OpenAI agent (notes only) | 477r (Source confirmation, the remainder) |  |
<!-- agents:end -->

Six agents only. Agents change skill with the brief. Modes: Manual (default) or Automated, named in the session prompt (`AGENTS.md`).

## Runs started (not waited for; author reads them)
- 2026-12-18: 445c S2 full run 50392023404 (dispatched on `code/445c-chambers`, tip ab339b6d, PR 257), started, not read. Its dry, run 50378726860, read: 78,212 rows, the four checks at 0 or 1e-15 in all four rows, 4 s. The push-triggered dry (50378456153) failed on a GitHub checkout 503 and a missing numpy, not on the driver.
- 2026-12-13: none dispatched and unread by the guru. Next: 392c part 0 (agent 4, after PR 205 merges and the arms are smoked), 400c identity and screen (agent 3, after PR 204), 404c S2 check part (agent 5, PR 206).
- Read: 389c S2 run 49103799839; 396c S3 run 49115515481; the 401c, 397c and 398c reports (merged).

## Recently done
- 2026-12-22: 480c (PR 296) and 481c (PR 295) merged and retired, their readings confirmed; 484c released to agent 3; 490g (fund stock against flow) written, held behind 486c.
- 2026-12-22: 461c (run 12) retired unrun; its work moved to 480c, 488c and 478c; 478c released to agent 6; 487c runs in parallel with 486c.
- 2026-12-22: 482c retired (PR 294, the threshold calendar plus the council); 483c retired (PR 293, the window share vector); friction rules fixed (budget row for lever briefs, rough-run command).
- 2026-12-21: 479c retired (PR 292, the council design); briefs 480c to 489c written and held (four builds, six runs); run 12 may be retired by the author.
- 2026-12-21: 479c written for agent 2 (the council as a policy, theory only); 438c suspended until it settles the design.
- 2026-12-21: 464c S1 and S2 merged (PR 291, the explorer page; walk-through next); 417c audit PR 290 green and held for the author's judgement of 19 findings; F1/F2 and F6 ruled.
- 2026-12-21: 473c retired (PR 284): the 160% is a denominator effect, tables 7.1 to 7.6 in run 11; 478c S1 and S2 merged (PRs 287, 289), S2 awaits the author; friction log triaged (all fixed, archived).
- 2026-12-21: 457r set up for the author: one drop folder `research/drop/` (README, WANTED.csv, `drop_status.py`); drop any of the 55 listed files, no reply needed for missing ones.
- 2026-12-21: 463c (chart generator) merged (PR 285) and retired; 464c (3D explorer) released to agent 4; 474r retired, 476r ready (agent 5); 477r (reader, T5d) held.
- 2026-12-21: 476r (H3f split, T6l gap) merged (PR 286) and retired by agent 5 on the author's word (the guru out of token); 461c no longer Needs it.
- 2026-12-21: 460r (rulings applied) and 418c (audit summary) merged (PRs 280, 282) and retired; the source-confirmation rules are in agent-research.md; 474r (R13 ingest, H3f) ready for agent 5.
- 2026-12-21: 472c merged (PR 278) and retired: cumulative burden statistic in run 11 R1; 451c unblocked (on hold by the author).
- 2026-12-21: brief audit parts C and D (469c, 470c) merged (PRs 279, 281) and retired; all five findings files on main; 418c S3 ready; 463c to agent 3, no wait on 451c.
- 2026-12-21: brief audit parts A, B, E (467c, 468c, 471c) merged (PRs 275, 277, 276) and retired; C (469c) in progress, D (470c) not started; 472c cleared for the `[r1]` re-extraction.
- 2026-12-21: 466c merged (PR 274) and retired: run 11 chart series committed (38.6 MB) and the block addendum; 472c (cumulative burden) next for agent 2; 451c on hold behind it.
- 2026-12-20: 442c (run 11, confirmation) merged (PR 271) and retired: base and p2 identical to run 10 in 2,164 pairs, 15-phase arm moves the 3.5 breach, n2 sync raises the peak refund; chart series moved to 466c (agent 2, then 451c); 463c and 464c to agent 4, 418c to agent 6.
- 2026-12-20: 462r merged (PR 272) and retired: R12 in the ledger, 67 rows routed; 460r ready (agent 5), 457r ready (the author's files, 74 rows), 465r held (seven public pages for the reader).
- 2026-12-20: visualisation plan: 442c R5 (per-year series for charts), 463c (chart generator, held), 464c (3D explorer, held).
- 2026-12-20: 442c S1 approved (change list; Q1 to Q8 answered); agent 6 proceeds to S2 (driver, predictions first). `coverage-gaps.md` and the OpenAI index brought up to date.
- 2026-12-20: 446c merged (PR 270) and retired: windows cut the peak refund against annual settlement and add no reserve breach at 15 death phases under the four crashes tested (one seed); the windows' PV cost is the return times the mean delay; n3 sync at 10 phases is a calendar artefact. Windows stay out of the run 11 base and run as a labelled arm (author, 2026-12-20); no three-seed rerun.
- 2026-12-20: 454r done: the author's 23 source rulings recorded (`results/416r-source-check/rulings-454r.md`); 460r applies them after 462r.
- 2026-12-20: 459r done (reader round R12); 462r (agent 4) writes it into the ledger and refreshes the routes.
- 2026-12-20: 456c merged (PR 268) and retired: the plain gate stays; the break-even-steered gate is no faster; the late cap fails by year 300 (and year 100 in situation b); a labelled run 11 arm only if the author accepts a year-100 criterion.
- 2026-12-20: 458r merged (PR 269) and retired: 364 open source rows classified and routed; 454r (23 author choices) ready, 459r (reader batch R12, 67 rows) ready for OpenAI.
- 2026-12-20: 450c merged (PR 267) and retired: the cap following the retired gap fails the promise (99.8 to 100% of paths); not in the base, not a run 11 arm. 442c's only Need is cleared.
- 2026-12-20: 454r split into 454r (author, authority), 457r (author, files), 458r (agent 5), 459r (OpenAI), 460r (agent 5 and guru), all held. Run 11 no longer waits for the source work (442c needs 450c only); run 12 (461c, held) is the conformed-sources run. 446c to agent 5.
- 2026-12-20: 455r (PR 266) retired: R11 and B09 in the ledger, header rule widened, nine proposed bibliography corrections and the group E table for the author (454r). All agent-checkable source work is done.
- 2026-12-20: 453r (PR 265) and 452r retired; ledger: hashed 323, reader 204, derived-verified 98, judgement 77, mismatch 197, open 73; 454r (the author's rulings, last) carries the results.
- 2026-12-19: 447r retired (the reader's source-reading batches).
- 2026-12-19: 446c S2 merged (PR 264): the assessment-window lever, off byte for byte; ledger rows N40 to N43 (ledger count 43); agent 2 goes on to the S3 normal-paths run.
- 2026-12-19: 416r (PR 263) and 448c (PR 261) merged and retired; the remainder of 416r is 452r, 453r, 454r (held); 442c now needs 450c only.
- 2026-12-19: the remainder of 416r is three held briefs: 452r (OpenAI re-reads about 25 register rows, 21 bibliography entries, and tries the CalPERS and Ofgem sources), 453r (agent 5: the held-file rows, judgement closure, derived-value recipes, the ranking), 454r (the author's rulings on 32 mismatches and the bibliography fixes, last). 450c S2 starts (agent 4).
- 2026-12-19: 417c and 418c moved after run 11 (separate validation); 450c briefed (the fund cap that follows the residual gap, agent 4; run 11 waits for its verdict); 451c written (rename the results folders to start with the brief number); the rule is in force for new folders.
- 2026-12-19: 449c merged (PR 262) and retired: the I1 check tolerance now allows for the rounding of huge units; the 54 failed cell-seeds re-run clean. OpenAI notes -23 to -30 indexed; 442c gained the evidence-integration register and reporting items R1 and R2.
- 2026-12-19: 444c merged (PR 260) and retired: the beneficiary envelope sweep and report (`results/beneficiary-envelope/report.md`). Funding viable everywhere; the block follows pace, shape, situation. A model bug (I1 at flat rates) found, briefed as 449c; 448c is ready.
- 434c and 439r retired (2026-12-19). 434c: the household-arm block, report of record now 444c. 439r: the coverage-gaps list, reviewed twice, the author's rulings recorded.
- 445c (PR 257, 2026-12-19): the DR pool and the TP bond on the household arm, idealised (net payers only): the pool's beneficiary share follows the receipts level and the wealth-income joint, not TP or acceptance; TP is 0.001 to 6% of adults; a Rich-List-only TP is cheap to control at 10%.
- 443c (PR 256, 2026-12-19): the beneficiary-envelope model update: `retired_share`, the individual block and its four time measures, the threshold raise; refunds counted (G12). Register row and ledger N36 to N39 written.
- 437w (PR 258, 2026-12-19): the feasibility statement and a 54-claim ledger: forgiving about failure, bounded by time; conditions on return and growth; breach by year 100 at most 2.6% in any cell.
- 441c (PR 259, 2026-12-18): the death-phase count on the headline (run 50377739171, 6, 10, 15, 30 phases): the 10-phase cell reproduces run 10 to the digit; levels are stable at 10, 15 and 30 (6 is the outlier on breach: 1.3 against 0.7%); the year-by-year M1a swing in years 5 to 30 is a phase-count artefact (sd 6.5 points of GDP at 10 phases, 0.16 at 30), so quote means or windows; mean M1a falls 0.14 to 0.21 points from 10 to 30. No model change.
- 435c (PR 252, 2026-12-18): what carries the nine: the fund carries it and its return decides; fund-free the WDT alone needs growth about 1 to 1.5 points over GDP by year 300; the breach that rises with growth is a late-horizon event (years 101 to 300), at most 2.6% in any cell by year 100 (1.2% as the largest mean over paces).
- 415c (PR 251, 2026-12-18): run 10, a provisional viability map: breach at most 1% under the proactive council at the default; the nine fail to complete in 22 to 39% of a paths without breach; pace above 100 not defined; two-phase council gives no faster six.
- 440c (PR 255, 2026-12-18): the route split as a range: headlines move modestly across UK-anchored mixes (tax years 1 to 30 4.1 to 5.1% a; the nine's year 22 years at x 34; fund about 15%); breach under 0.1%; block 93 to 94%; register split unchanged.
- 432c (2026-12-18): retired without a run, absorbed into 434c S5a.
- 436c (PR 254, 2026-12-18; brief open): the fund's size and the rules that limit it: a map of conditional viability over 1,248 runs; no default chosen.
- 434c (PR 253, 2026-12-18, parked not retired): the LDW block on the household arm: receipts peak 11 to 13% (a), 14 to 16% (b) of GDP; block 79 to 99% everywhere; no 50% block; provisional until the mix is calibrated.
- 427c (PR 249, 2026-12-17): base and pins verified for run 10; grid approved (2,730 cell-seeds, about 10 h); CGT basis identity test passes.
- 428c (PR 250, 2026-12-17): declaration study final report: understating self-defeating, revenue near honest, overstating comes mainly from the grandfathered opening value; claim (v) holds for understating only.
- 2026-12-17: 433c retired (PR 248): the pension-gain lien is on by default; `lien_netting` net or gross is a council arm; receipts +32%, breach moves at most 2 points.
- 2026-12-17: 431c retired (PR 246: three fund architectures compared; the gate, not the architecture, decides; the fund stays 4 to 16 x GDP at year 100). 433c S2 and S3 in draft PR 248.
- 2026-12-16: 426c retired (PRs 242, 247: the fund-size rule fails the replacement promise at every commitment basis; architecture is 431c). PRs 244 and 245 (429c, 430c) retired earlier today; 433c, 431c and 428c underway.
- 2026-12-16: 414w retired (PR 243, findings digest refreshed). 426c S1+S2 merged (PR 242: fund-size rule; S3 sweep with agent 6 continues).
- 2026-12-16 briefs 428c (tolerant zone, thorough), 429c (WFR fair), 430c (LDW majority block) written, unassigned.
- 2026-12-16 housekeeping: friction log triaged and the code guide updated; branch audit (113 deletable, listed for the author); pre-run-10 checks outlined in `next-phase.md`.
- 2026-12-16 425c retired (PR 241): the pension lien switch, off by default; receipts x1.4 with it on, fund and breach barely move.
- 2026-12-15 briefs 425c (pension lien gap) and 426c (fund size from actuarial rules) written, unassigned; `project/parked-levers.md` added; 415c needs both.
- 2026-12-15 423c retired (PR 240): the 401c/413c drift is 389c, intended.
- 2026-12-15 409c (PR 237), 424c (PR 238), 421c (PR 239) retired. 421c found a fault candidate (the tax on unit-free pension lines is charged to no route): for the author.
- 2026-12-15 brief 424c written (threshold indexed to asset values); 421c to agent 2, 423c to agent 5, 422r to agent 6, 424c to agent 4.
- 2026-12-15 briefs 421c, 422r, 423c written (unassigned); run 10 (415c) takes three seeds and per-path outputs.
- 2026-12-15 419c (PR 236, productivity trace) and 420c (PR 235, waterfall hooks) retired. Agents 4 and 6 free.
- 2026-12-15 408c retired after PR 234 (second reading of run 9). 409c to agent 3, 419c to agent 4, 420c to agent 6.
- 2026-12-15 base drift traced to 389c (PR 178, intended pack rebase: neutral counts 236/193 to 212/184); PR 230 closed; briefs 419c and 420c written (unassigned).
- 2026-12-15 hot lines after 407c (PR 233): ranking csv unranked rows sorted; `fund_switches.py` waterfall settings one to a line sorted by key (45 fund smoke entries byte-identical); budget rule in conventions.md.
- 2026-12-15: PRs 229, 228, 231, 232 merged; 410c, 411c, 412c, 413c retired (corporate coupling costs the fund; required-tax cuts move the nine's tail and the breach, never the six; the levy top-up trims borrowing only; the conclusions break below about a 4% fund return). Open: the base moved since 321c (not traced); PR 230 superseded.
- 2026-12-14: briefs assigned: 408c and 409c (agent 2), 410c (3), 411c and 412c (4), 413c (6), 414w (5, when it refreshes); all Automated.
- 2026-12-14: PR 227 merged; 407c retired (hot files, path gate, equality tests out of the default run, local check before pushing).
- 2026-12-14: PR 221 merged (407c S3): progress blocks and change reports moved to `project/progress/`; 407c continues with S2b and S4.
- 2026-12-14: PR 220 merged; 400c retired (the fastest rules under the 5% limit replace the six in 11 to 12 years but only a third stays replaced at year 100; no cap or schedule setting holds it; run 10 should measure whether replacement holds).
- 2026-12-14: PR 215 merged: workflows that belong to no brief start with `. ` (a full stop) so they sort first; `! ` did not work.
- 2026-12-14: audit briefs 416r, 417c, 418c written and held, to run before the papers (`project/next-phase.md`).
- 2026-12-14: 402r retired; OpenAI notes OA-20261214-01 to 10 copied and indexed (sources for I-D7e and I-D7j; no evidence for the reserve multiple, schedule family, horizon or threshold basis; `schedule_family` and `threshold_basis` are read by no code).
- 2026-12-14: PR 216 merged; 399c retired (rate default ruled, no benefit claimed beyond the pace). PR 215 (`. ` workflow names) awaits green.
- 2026-12-14: next phase written as eight held briefs (408c to 415c) staged after 407c; plan in `project/next-phase.md`; nothing started.
- 2026-12-14: 374c (the explorer) closed by the author.
- 2026-12-14: PRs 210 (399c S3 study), 214 (407c S2: one item to a line, tripwire drops the levers and pack hashes) and 209 (400c design stage) merged; PR 215 (`! ` workflow names) open.
- 2026-12-14: 406w closed with S1 (digest as of 2026-12-13; S2 deferred to the run 10 brief).
- 2026-12-14: 392c retired (run 9 read, 456 of 456 arm rows after the tolerance rerun; the council ends the breach to x 70); PRs 211 (374c S3), 213 (392c) and 212 (naming) merged.
- 2026-12-14: PRs 204, 206, 207, 208 merged; 404c retired (axes identical on the new pack lines); run 9 ran green (run 49184342133, report on PR 205), council ends the breach in all 14 cells; household closure tolerance ruled (1e-8).
- 2026-12-13 (night): 374c S1 explorer design merged (PR 203) and ruled by the author (parallel coordinates, computed cells only); S2 starts.
- 2026-12-13 (night): 400c S1 design approved (PR 204; budget staged, `rate_control` added, from-launch headline, all 14 cells kept); 392c S2 plan approved (2,197 weight in four parts, plus the flat-0.1 x thresholds cells and the 399c arm) and the run 9 predictions committed (`results/headline/run9-predictions.md`); PR 205 (392c arms) and PR 206 (404c S2) open.
- 2026-12-13 (night): 407c written (fewer merge conflicts: generated files out of branches, one item to a line, progress out of the brief); `AGENTS.md` gains the no-stacked-PRs and merge-early rules; friction log triaged (ten entries fixed, archived).
- 2026-12-13: 396c (the flow-limited fund rule) merged and retired: a ceiling does not help; 404c S1 (pack lines on the October outturn) merged.
- 2026-12-13: 405c (Round 8 cell map), 399c S2 (rate multiplier, PR 194), 404c S1 (pending PR 200), 396c S3 (pending PR 202) and 406w S1 (PR 197) merged or pushed.
- 2026-12-13: 406w S1: the findings digest is at `results/findings-digest.md` (blocks 4, 8 and run 9 wait on S2).
- 2026-12-13: 389c (pack rebased to the real vintage; S2 grid read) and 403c (older printers) merged and retired; 392c S1 grid approved.
- 2026-12-13: 394c (provenance table regenerable, sourceless rows tagged, not-evidenced rows ranked; PR 193) merged and retired.
- 2026-12-13: 393w cancelled by the author (old papers not updated); 390c base ruled: post-loss.
- 2026-12-13: 397c (control authority of the schedule, PRs 179, 186) and 401c (size-dependent return, PR 191) merged and retired; 189 (392c run 9 grid proposal) merged, grid awaits the guru's read.
- 2026-12-13: PRs 180, 185, 187 merged; 391c retired (caps below 5 x GDP break the council); OpenAI notes 01 to 06 indexed.
- 2026-12-13: Automated mode added to AGENTS.md; PR 178 merged (389c S1); 403c written; 401c ready for agent 2.
- 2026-12-13: PRs 176, 181, 177, 179, 182, 184 merged; 388c, 390c, 386c, 398c retired; 397c grid approved (three seeds); 178 and 180 conflict-fixing.
- 2026-12-13: PR 175 merged; 385c and 395r retired; 402r written; each agent's run of next briefs set in its briefs.

Entries dated 2026-12-12 and older are in `project/status-archive.md`.

## Open findings
See `project/OVERVIEW.md` section 6. Priority list carried over from `project/todo.md`: citation button, CLOSE updates, PDF title page, WFR refactor, WP Appendix B forward links, internal bibliography to Zenodo v2.

## Waiting on the author
- **Run 10:** the author expects a run 10 to explore further (pace to x 100); no brief until the open ones are finished.
- **Run 9:** the plan and predictions are approved; part 0 goes when agent 4 has wired the arms (nothing for you unless you want to change the grid).
- **ONS Round 8 corrected workbook:** unpublished; `compare.py` (405c) runs on it when it appears; OpenAI watches the page (402r). Optional: attach the November 2026 OBR databank workbook.
- **Old PRs and branches:** PRs 183, 3 and 4 closed (author, 2026-12-13). Still open: PR 2; old branches `docs/scaffold-audit` and `chore/markitdown-pdf-reader`: close or delete as you wish. `project/housekeeping/` has the scripts.
- **Register mismatches:** I-D4a wealth to GDP 5.94 against the pack's 6.14; I-D4b implies 1.77 adults per household against I-D4h's 1.93. Both in `project/brief-suggestions.md`.
- **Parked:** the stock-wealth floor hypothesis waits (`model-specs/stock-floor-hypothesis.md` section 13). Optional: rename the web role and skill to `wdt-site`.
