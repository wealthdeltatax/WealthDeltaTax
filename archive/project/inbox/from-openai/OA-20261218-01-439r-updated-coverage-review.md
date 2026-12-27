---
id: OA-20261218-01
type: brief-deliverable
question: Does the updated coverage-gaps document correctly implement the author's ten rulings and meet 439r's acceptance criteria?
in-reply-to: 439r
supersedes: none
repo-commit: 9e38ca7
sources: project/briefs/open/439r-the-coverage-gaps-what-the-model-does-not-yet-measure.md; project/coverage-gaps.md; model-specs/limitations.md; model-specs/assumptions-ledger.md; project/STATUS.md; project/decisions.md (all main, read 2026-12-18)
verified: read-only
confidence: high
status: new
---

## Answer

**The updated document is a useful synthesis, but I would not retire 439r yet.** It records the author's ten rulings and correctly identifies the current fund/asset-base work as the main coverage priority. However, three substantive changes are still needed: align the joint-distribution recommendation with the author's ruling; promote death-phase timing to a before-papers sensitivity; and make the row-by-row coverage inventory auditable against the brief's acceptance criteria. There is also a stale CGT-basis entry that should be corrected.

## Evidence

### 1. Joint income-wealth distribution: the recommendation is still too strong

The brief's ruling 3 says: “a labelled copula or quintile range is enough for the first model of record; not a pre-paper requirement.”

project/coverage-gaps.md records that ruling correctly near the top. But its detailed table later says the joint-distribution gap should be **“Cover now before making precise distributional or majority-coalition claims.”** That is not quite the ruling: it risks making this a paper blocker.

Suggested correction: classify the current labelled copula/quintile range as sufficient for the first model of record, with a clear warning against precise payer-incidence or majority-coalition claims. Better microdata and alternative dependence structures can remain later work. The author has accepted a bounded representation, not a claim that the dependence structure is known.

### 2. Death-phase timing: the detailed recommendation does not implement the ruling

The brief's ruling 9 says a death-phase timing sensitivity is wanted **before the papers**. The detailed table currently says “Cover later for phase timing if it changes headline annual flows materially.”

That makes the sensitivity conditional and deferrable, whereas the author has explicitly requested it. Promote it to the pre-paper sequence and create a small, paired sensitivity study. A sensible first design is to compare the existing six-phase convention with 10, 15 and 30 phases, holding paths/seeds and other settings constant. Report the effect on annual household-arm receipts and refunds, pension-lien settlement, the combined funding condition for the nine, and the relevant fund/refund and payer/block headlines. The prior 149c static M1a comparison is useful motivation, but it does not answer the current calibrated headline question: limitations.md explicitly says the phase-count effect was not measured on headline measures.

Do not reopen spouse transfers or defined-benefit schemes. The ruling excludes both.

### 3. The coverage inventory does not yet demonstrate that it meets 439r's acceptance criteria

439r requires every unmeasured item in limitations.md and every A/J row in the assumptions/inputs ledger to appear once, with a recommendation and an effect-size label.

The current project/coverage-gaps.md is organised as a thematic list of headline gaps. That is useful for readers, but it does not provide an auditable crosswalk to the source rows. In particular, the detailed table does not explicitly identify most of N1-N33; the ledger also contains N34, while limitations.md still only carries N1-N33. The document itself acknowledges the N34 omission as something to resolve, but does not include N34 as a row in its coverage inventory.

Suggested correction: add a compact appendix/crosswalk with one entry per source ID (N1-N34 and each relevant A/J row), pointing to the thematic gap row that covers it. Where an item is subsumed by another item, say so explicitly rather than silently omitting it. Include “no material headline effect identified” or “not measurable with current model” where appropriate, and retain the evidence/derived/estimated/unknown distinction. This need not duplicate the long prose; it needs to prove completeness and avoid double counting.

### 4. The CGT basis-identity row is stale

project/coverage-gaps.md still describes the partial-realisation basis identity as a “known defect” and asks for the deterministic identity test to be run. project/STATUS.md says 427c merged on 2026-12-17 and that the CGT basis identity test **passes**.

Update this row to record 427c as completed, subject to the precise scope of that test. It should no longer appear as an open coverage gap unless 427c's report identifies a residual limitation.

### 5. The main fund/asset-base priority is directionally right, but distinguish completed study from remaining synthesis

The updated document correctly puts fund scale, investable-asset capacity and size-dependent returns first. project/STATUS.md records 436c merged (PR 254) on 2026-12-18, with the brief still open; 435c and 437w are also part of the current nine/fund synthesis. So the inventory should distinguish what 436c has measured from what remains to be reconciled in the combined feasibility statement. A completed study is not the same as a fully settled model-of-record claim.

The author's ruling 2 is also recorded correctly: the nine-tax test is the combined, time-varying household-arm take plus the fund contribution actually distributable, against the replacement flow. Keep the condition as T_t + p_t F_t >= D_t; do not revert to the legacy-arm take.

## What I could not check

- I did not run code, tests, or model studies. This is a read-only review of the current main text.
- I did not perform a full code-path audit of every approximation, lever, and parked suggestion. The coverage document itself says its earlier inventory did not exhaustively search areas such as runner/sweeps.py, core/pension_lien.py and core/effects.py.
- I did not verify the numerical results of 436c, 427c, or the earlier phase-count study; I used the current project status and document statements to assess whether the coverage register is internally consistent.

## Suggested next step

Before retiring 439r, ask the guru to revise project/coverage-gaps.md in four places: (1) downgrade the joint-distribution item to the author's accepted labelled-range standard; (2) put the death-phase sensitivity before the papers and brief it; (3) add the source-ID crosswalk for all N and A/J rows, including N34; and (4) mark the 427c basis-identity item as completed. Then the guru can check the acceptance criteria and retire 439r without requiring OpenAI to repeat the original inventory.