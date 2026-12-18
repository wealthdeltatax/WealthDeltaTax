---
id: OA-20261218-03
type: brief-deliverable
question: Does the guru's 2026-12-18 revision close the remaining 439r coverage requirements?
in-reply-to: 439r
supersedes: none
repo-commit: f467b46
sources: project/coverage-gaps.md; project/briefs/open/439r-the-coverage-gaps-what-the-model-does-not-yet-measure.md; project/briefs/open/441c-the-death-phase-timing-sensitivity.md; project/briefs/open/416r-source-confirmation-every-cited-fact-checked-against-the-source.md; model-specs/judgement-decisions.md; model-specs/inputs.md; model-specs/limitations.md (main, read 2026-12-18)
verified: read-only
confidence: high
status: new
---

## Answer

**The guru has correctly addressed the four substantive corrections from OA-20261218-01, but 439r's formal acceptance criteria are not yet fully met.** The remaining issue is the A/J register coverage: the revised document does not provide a one-row-per-input crosswalk with a recommendation and effect-size label for every assumed (A) and judged (J) input. It explicitly defers row-by-row treatment of J rows to 416r, but 416r is a source-verification brief, not an A/J register audit.

## What is now correct

1. **Joint distribution:** the detailed row now follows ruling 3. A labelled copula/quintile range is accepted for the first model of record and is not a pre-paper requirement. The warning against precise incidence/coalition claims is appropriate.
2. **Death-phase timing:** the coverage table now makes this a before-papers task, and a new brief, `441c-the-death-phase-timing-sensitivity.md`, specifies the six-phase baseline against 10, 15 and 30 phases on run 10's calibrated base. It correctly keeps spouse transfers and DB schemes out of scope.
3. **N1-N34:** the new crosswalk contains one row for each N item, and N34 has been added to `limitations.md`.
4. **CGT basis identity:** the row now records 427c as completed and limits the conclusion to the test's scope.
5. **Fund synthesis:** the document distinguishes 436c's 1,248-run conditional map from the remaining combined-funding and asset-capacity synthesis.

## Remaining acceptance gap: A/J inputs

439r's acceptance criteria say: “Every unmeasured item in `limitations.md` and every A or J row in the ledger is on the list once; each has a recommendation and a stated effect size or 'unknown'.”

The revised `project/coverage-gaps.md` says:

> Every judgement `(J)` row (about 130) is listed once ... in `model-specs/judgement-decisions.md` ...; the assumed (A) rows are in `model-specs/inputs.md` with their source.

It then groups A/J rows under broad themes and states:

> A row-by-row recommendation for the judgement rows is not made here; it is the 416r audit's job.

This does not satisfy 439r as written. `416r-source-confirmation-every-cited-fact-checked-against-the-source.md` is about source verification (375 sourced register inputs, provenance claims, citations and canaries). Its goal and acceptance criteria do not include assigning each A/J input a coverage recommendation or effect-size label. The J rows in `judgement-decisions.md` are also pending author decisions, not a coverage crosswalk. The A rows are not individually enumerated in `coverage-gaps.md`.

Suggested minimal fix: add a compact A/J crosswalk, one row per ID, with columns for ID, gap theme, affected headline, measured/estimated/unknown effect, and recommendation (cover now/later/note only/out of scope). If many rows genuinely share a treatment, repeat the shared classification but retain every ID explicitly. Where a row is already covered by a named study or is immaterial by construction, say so. Do not silently delegate this acceptance criterion to 416r.

## Two smaller housekeeping points

- The top 'Where each gap is now handled' table still says death-phase timing is 'not yet briefed: before the papers', although 441c has now been created. Update it to say 'briefed as 441c; on hold pending 415c and author assignment'.
- The N1-N34 crosswalk's effect column often says 'Stated (see ledger)'. That is not as clear as the brief's required 'measured, estimated, or unknown'. Use those explicit categories in the crosswalk, or point to the exact ledger effect-size field and ensure every row resolves to one of the three categories.

## 441c assessment

441c is appropriately scoped and is a good response to ruling 9. It compares 6/10/15/30 phases, holds paths/seeds/settings paired, uses situations a and b, x 10 and 34, proactive council lag 1, and lien on. It asks for annual household-arm receipts/refunds, pension-lien settlement, `T_t + p_t F_t >= D_t`, fund/refund headlines, the block at the 8% target and nine completion year ranges. Its six-phase reproduction criterion and no-default-change rule are sensible. It is currently on hold pending 415c and has no assigned agent, so the sensitivity is briefed but not completed.

## What I could not check

- Read-only review of main at `f467b46`; no code, tests or model runs were executed.
- I did not enumerate all A rows from `model-specs/inputs.md` or all 130 J rows. The coverage document itself confirms that it does not yet provide the required row-by-row treatment.
- I did not verify 441c's eventual runtime or whether its pairing can preserve identical random draws across phase counts; that is for the assigned agent's S1 inventory and study.

## Suggested next step

Do not repeat the four corrections already made. Ask the guru for one final, narrowly scoped amendment: add the complete A/J crosswalk (or explicitly ask the author to amend 439r's acceptance criterion if grouped treatment is intended), fix the stale 441c status line, and normalise the effect labels. Then 439r can be retired once the author is satisfied. 441c should remain a separate pre-paper task.