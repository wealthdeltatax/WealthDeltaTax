# 529: Outline the rebuilt papers and draft what the rerun cannot change

- **Status:** hold (author, 2027-01-02); S1 to S3 done on `write/529w-outline-rebuilt-papers`; the author reviews `papers/rebuilt/mech.md` and `corp.md` once code work has mostly stopped
- **Agent:** none
- **Needs:** none
- **Length:** 2
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-27
- **Depends on:** none
- **Read:** `project/WDT.md`; `project/WDT-attribution.md`; `project/agents/reference/writing/style-guide.md` and `prose-rules.md`

## Goal
A plan for the new set of papers, with draft text for the parts that rest on rulings, so that after 508c only the results need writing.

## Decisions (author)
The legacy papers are not edited. Theory and argument may be drafted from them; where they differ from `WDT.md` or the attribution note, the rulings hold (author, 27 December). No wealth or fund figure past year 100 is quoted (27 December).

## Design
In `papers/rebuilt/`:
1. `outline.md`: which papers, what each is for and who reads it, its sections, and for each section whether it rests on rulings, on 508c, on another open brief, or on an author decision. Every point of WDT.md has exactly one home. Offer one main alternative split.
2. Draft text for purpose, tax base, routes, refunds and attribution, only where the point carries no [open] or [testing] mark. Where one does, leave a one-line gap naming it. Model results are not quoted.
3. No claim of literature support: mark where a citation is wanted.

## Touches
`papers/rebuilt/`, `project/progress/529w.md`, `project/brief-suggestions.md`. Not `papers/legacy/`, not `website/`.

## Stages and session budget
- S1: `outline.md`. Push, and stop for the author to rule on the split.
- S2: the draft sections.
- S3: redraft `mech.md` and `corp.md` in the voice of WP and MF (read a chapter of each first; the author dislikes the S2 style). Apply the rulings of 27 December now in `WDT.md` and `WDT-attribution.md`: reset, sale and auction bills wait for the window's end (4.6); unaccepted shares (ATT 4.2). The register has no disclosure discount and no privacy premium: leave both out. No ruled content changes. Push and stop for the author.

## Acceptance criteria
Each WDT.md point appears once in the outline; every drafted sentence on the mechanism traces to a point number; nothing added that the baseline does not say.

## Checks to run
`check_agent_docs.py` and `build_lane_plan.py --check`.

## Out of scope
Publishing, the site, the crosslink registry, results.

## Open questions
The split between papers (S1).

## Added (guru, 2026-12-31): what the finished briefs change
- Ruled since S3: declaring high at entry accepted, with 543c's sizes (`WDT.md` 10.2); a keeper pays a negative price; a move to Route D starts the grace period.
- State as limits: one household per group understates receipts in years 1 to 30 by 3 to 18% (550c); 508c's long-run figures predate 554c's lien fix, which barely moved the two central cases (tier 1 in situation a rose about 3 points).

## Added (guru, 2026-12-31): from the results in since
- 555c: area against end-point on timing depends on the measure (present value end-point by 0.5 points, end wealth area by 1.4, GBP 10m, with checks); write no claim that either resists timing better.
- State that the model's new defaults include the lien, refund and Route D rules once `code/554-defaults` merges; figures from before it are on the old defaults.

## Added (guru, 2027-01-01): what the latest studies change
- 549c: taxing inflation (a council decision, off by default) raises receipts in years 1 to 30 (area rule, situation a: 3.74, 4.32, 4.88% of GDP at 0, 2, 4% a year) and brings the retirement year forward; every decile's rate in life rises. Quote only as a sensitivity.
- 514c: whether holders take units is not predicted. Unit levers are sensitivities only (author, 1 January): name none as a proposal, and say their sizes are illustrative.
- 543c S2: a check whose chance follows the declared-to-true ratio barely moves honest holders; declaring high raises early receipts and lowers late net tax slightly. It covers holders who redeclare every 5 years only; declare once and hold is not studied. Declarations are still under discussion: leave a gap.
- 554c: the lien rules are now defaults; figures before pull request 369 are on the old defaults and some carry 559c's fault. Quote none of them.

## Added (guru, 2027-01-02)
Declare once and hold is now studied (562c, repeated under peak in 563c), so the drafts' gap on it can be filled: `results/562c-claim-ratios/report.md`.
