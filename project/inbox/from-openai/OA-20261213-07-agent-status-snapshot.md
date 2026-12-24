---
id: OA-20261213-07
type: repo-question
question: What is the current state of the run 9 preparation briefs and agent lanes after the latest 13 December work?
in-reply-to: none
supersedes: none
repo-commit: 76d0d3a1
sources: project/lane-plan.html (LANES and plan B); project/inbox/index.md (OA-20261213-01 to 06); PRs #186, #189, #191, #192, #193, #194 and their descriptions; results/401c-return-size/report.md; results/397c-schedule-authority/report.md; results/399c-multi-instrument-council/design.md; read 2026-12-13
verified: read-only
confidence: high
status: new
---

## Answer

The latest repository snapshot is materially ahead of the previous status report. Two substantial studies now have readable results: 397c's schedule-control map and 401c's fund-return stress. The multi-instrument council (399c) has progressed to its S2 implementation, and the flow-ceiling study (396c) has reached its driver/probe stage. Run 9 itself has not started: 392c is still a proposed grid awaiting guru/author approval. The lane plan is already stale in several places, so it should not be treated as a reliable live status board without reconciling it against PRs and inbox entries.

## Evidence

### Completed or substantially advanced

- **389c:** PR #178 is merged (S1). The lane plan still marks 389c `under`, so that status is stale.
- **398c:** PR #184 is merged. Its decomposition says fund net income begins carrying required replacement revenue around years 61–70 in situation a and 81–90 in b, conditional on the fixed 4.74% real return. This is the premise tested by 401c.
- **397c:** S1 knot-curve implementation is merged (PR #179). S2 results are now in `results/397c-schedule-authority/report.md` on branch `code/397-schedule-authority-s2`, PR #186. Three seeds of 1,000 paths are pooled per cell. In situation a, matched-tax schedule shape moves breach incidence materially: at M2 1.0 the reported range is 8.2% to 34.8%; at M2 1.5 it is 2.5% to 23.7%. In situation b, all as-built cells are below 2% breach and matched cells are at most 1.6%. The report says differences below about 1.5 percentage points should not be read. S2 is not merged/closed and its timing part had started but was not yet read.
- **401c:** S1/S2 report is available at `results/401c-return-size/report.md` on branch `code/401-return-size-main`, PR #191. The study has 17 cells per situation, 1,000 paths and one seed. Failure incidence and fund size depend strongly on the assumed return decline. With a 1.46% safe-asset floor, the unreactive council breaches in 70–100% of situation-a paths at the tested M values, and 14–97% in situation b. At a 3.10% floor, situation b breaches are 0–0.2%; situation a remains sensitive to M. The proactive council generally reduces breach severity and duration, but does not make breaches rare in every low-return case. No M or floor is selected. The report explicitly calls this a stress, not a forecast, and notes the one-seed limitation. PR #188 was stacked on the 398c branch; PR #191 is the rebased copy targeting main and is open. The PR body says final standard-checks passed (run 49107346199, read). It needs the author's reading of the result.
- **394c:** S1 generator/equality test merged as PR #187. S2 is PR #193, open; it tags the 95 sourceless rows, records eight research questions, and ranks 19 rows, with seven no-movement and 13 unranked. No run was made for S2.
- **399c:** S1 design note exists and S2 implementation is PR #194, open. It adds rate control alongside pace and threshold, with joint fixed-point handling and ordering variants. S3 study waits for the 397c report. The design note's five author questions should be resolved before treating its assumptions as settled.
- **396c:** S2 flow-ceiling lever is PR #190, open; S3 driver/tables/workflow is PR #192, open and stacked on #190. Its smoke run passed 22 settings with no failures; a probe of uncapped draw as a share of GDP was dispatched, and the full matrix waits for the probe's levels. This is not a completed flow-cap study.
- **392c:** PR #189 contains the run 9 grid proposal: 2,077 weight for full and 1,704 for lean. No run has started; it awaits guru/author approval.

### Current lane-plan assignments

- Agent 2: 401c (in review), then 403c (ready), then 374c (ready).
- Agent 3: 397c (underway), then 393w (marked ready), then 400c (held).
- Agent 4: 389c (incorrectly still marked underway despite PR #178 merge), 394c (underway), 392c (review).
- Agent 5: 396c (underway), then 404c (ready).
- Agent 6: 399c (ready in lane plan, although PR #194 shows S2 implementation open), then 405c (ready).
- OpenAI: 402r (still marked ready in lane plan, although its research deliverables are recorded in inbox index OA-20261213-01 to 04).
- 403c, 404c and 405c are queued/ready in the lane plan; no completed PR for them was found in the latest PR search.

### Inbox updates since the previous snapshot

The inbox index adds OA-20261213-01 to 04:
- The six OBR outturn receipt lines reproduce Table A.5 to rounding; five remaining pack lines (PAYE, self-assessment, fuel duties, total HMRC and total current receipts) are still old-vintage cash forecasts, and pack aggregates are not like-for-like with EFO aggregates.
- The model's central 11 percentage-point return gradient is a modelling judgement; Fagereng et al. report 18 points before tax and 10 after tax between the 90th and 10th net-worth percentiles.
- The ONS Round 8 correction map is recorded, but exact cell addresses still require opening the binary workbook.
- I-D9 coverage is clarified: I-D9a–d and i–k are estimated income-by-wealth-band values; I-D9e–h and l–n are derived ratios from Table 2.2.
- OA-20261213-06 corrects the inbox-branch divergence count: main at 76d0d3a1; inbox branch 121 commits ahead and 847 behind. Do not merge the inbox branch wholesale.

## What I could not check

I cannot see agents' live sessions or determine whether a dispatched workflow is still running beyond the status written in its PR. I did not inspect every workflow run or every PR review thread. The report results above are read-only repository findings, not independent reruns. The current lane plan does not expose a trustworthy timestamped status for each agent.

## Suggested next step

Have the guru reconcile `project/lane-plan.html` against merged PRs #178 and #187, open PRs #186, #189, #191–194, and inbox OA-20261213-01 to 06; explicitly mark studies as “results available / awaiting author read” separately from “implementation merged” and “study still running.” Keep 392c held until the author approves its full/lean grid and the key 397c/401c findings have been read.
