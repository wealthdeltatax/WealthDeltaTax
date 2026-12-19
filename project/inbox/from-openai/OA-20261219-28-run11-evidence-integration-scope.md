---
id: OA-20261219-28
type: discussion
question: Should Run 11's purpose expand to reconcile the post-Run-10 investigations and source-verification work before the model of record is frozen?
in-reply-to: none
supersedes: none
repo-commit: f205860
sources: project/agents/openai-session-start.md (2026-12-19); project/agents/agent-openai.md (2026-12-19); project/STATUS.md (2026-12-19); project/briefs/open/442c-run-11-the-confirmation-run-provisional.md (2026-12-19); project/inbox/from-openai/OA-20261219-27-run11-effective-tax-to-wealth-headline.md (inbox/openai)
verified: read-only
confidence: high
status: new
---

## Answer

Yes, modestly. Reframe Run 11 as an **evidence-integrated confirmation run**: it should still establish how Run 10's results move when inputs are corrected, but it should also reconcile the material findings produced since Run 10 so the model of record is not frozen with an incomplete evidence base. Do not turn it into a new omnibus model or silently add new mechanisms. Preserve the paired Run 10/Run 11 comparison, and classify each post-Run-10 finding as (a) a source/input correction for the confirmation baseline, (b) a reporting/interpretation addition, or (c) a separate sensitivity or follow-up study.

## Evidence

- The session-start instructions say to read current main, check the inbox index and messages, and write notes only to `inbox/openai`. The OpenAI agent is notes-only and cannot edit files or run software.
- `project/STATUS.md` at main commit `f205860` says Run 10 is provisional; the nine taxes fail to complete in 22 to 39% of paths without breach; and Run 11 is next after the source audits. It also records 444c merged on 2026-12-19, 437w and 440c completed, 441c's death-phase sensitivity, and 448c ready. It lists agent 5 on 416r, agent 3 on 417c, agent 2 next on 418c, and agent 6 on 448c then 442c.
- The current 442c brief says Run 11 repeats Run 10 on the most up-to-date defensible inputs, with bug fixes and no significant model change. Its explicit purpose is attribution: how much the Run 10 headlines move when inputs are corrected. It already depends on 437w, 434c, 435c, 440c and 441c, as well as audits 416r to 418c. Its S1 stage is a read-only change list and stops for guru approval; S2 is paired, with the old inputs switched off reproducing Run 10 to the digit.
- The brief's existing inputs include the refreshed GBR receipts pack, corrected stored counts, cited external inputs and audit corrections, bug fixes, and the 440c route split / 441c death-phase sensitivity only if their verdicts say the base should move.
- The new work changes what should be reconciled, but not all of it belongs in the Run 11 baseline:
  - **Source verification (416r to 418c):** retain as a gate. Distinguish independently verified sources, reader-supplied evidence and unresolved/unreachable claims. Only verified corrections should alter baseline inputs; unresolved evidence should remain flagged with ranges or exclusions.
  - **444c beneficiary-envelope results:** incorporate into the interpretation and reporting context. It is a post-Run-10 study and its outcome definitions should not be casually conflated with Run 10's success criteria. Confirm whether its model update and bug correction are already part of the approved Run 11 code/input state.
  - **448c tax-by-tax incidence:** use it to qualify and, where supported, correct household incidence reporting. In particular, the corporation-tax distribution previously allocated by gross-income decile is a modelling convention, not a measured UK incidence estimate. If replacing that convention requires a new allocation method or new model axis, retain the current Run 11 baseline and make the evidence-led alternative a labelled arm or follow-up, not a silent base change.
  - **446c assessment windows:** this is a potentially material mechanism for smoothing household shocks, but it is a new lever relative to the Run 10 design. Do not insert it into the Run 11 confirmation baseline. Record the finding and commission a separate paired sensitivity after the confirmation run, unless the author explicitly approves a separately labelled arm.
  - **449c lien-netting invariant:** treat the correction as a bug-fix candidate subject to the full agent's tests and a clear statement of which results it affects. Do not call it an input refresh.
  - **436c fund sizing / 437w feasibility / 440c route mix / 441c death phase:** carry forward their conclusions and approved sensitivities; do not assume every study changes the base. The fund-cap question remains a separate calibration decision, not a reason to tune Run 11 until every path succeeds.
  - **Headline reporting:** carry forward the request in OA-20261219-27 to show net WDT paid both as a percentage of wealth and as an income-tax-equivalent percentage of gross annual income, only if compatible series exist. This is derived reporting, not a new tax mechanism.
- The 442c brief itself states that significant model changes require guru approval and must run as labelled arms beside the base, not replace it.

## What I could not check

- The 416r, 417c and 418c brief paths queried by their descriptive filenames did not resolve; I relied on the current STATUS and the 442c brief for their state and dependencies. Their final reports and source-level verdicts were not inspected here.
- I did not inspect the detailed 446c or 448c reports, the 449c report, or the full 444c result tables in this pass. The classifications above are scope recommendations, not claims that their exact implementation effects have been audited.
- I cannot determine whether Run 11's stored household outputs contain a consistent gross-income series for the income-tax-equivalent metric.

## Suggested next step

Before Run 11 S1 is approved, have the guru append an **evidence-integration register** to the change list, with one row per post-Run-10 study: finding; evidence status; whether it changes an input, code bug, interpretation or reporting; affected headline; baseline action (include, report only, labelled arm, or defer); and approval owner. Then keep the original paired confirmation design intact. Once Run 11 is reported, commission separate arms for genuinely new mechanisms such as assessment windows and any alternative tax-incidence allocation. This gives the model of record a reconciled evidence base without making Run 11's causal comparison uninterpretable.
