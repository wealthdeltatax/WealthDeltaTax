# 437: The feasibility statement: run 10 and the studies brought together

- **Status:** ready; assigned to agent 3 (author, 2026-12-17); 415c and 435c merged; no longer waits for 434c or the envelope (author, 2026-12-18)
- **Agent:** 3
- **Needs:** none
- **Length:** 2
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-17
- **Depends on:** 415c; 435c; 436c; 428c; 434c; 414w
- **Read:** `project/inbox/from-openai/OA-20261217-01` to `-06`; the reports of those briefs; `results/findings-digest.md` (414w); `project/decisions.md`; `model-specs/limitations.md`; `model-specs/assumptions-ledger.md`

## Goal
Bring the results together as one statement the papers and the audits can rest on. The author's expectation is a relatively forgiving region within which the WDT is viable, bounded by replacement time; this brief says whether the evidence supports it, where it holds and where it breaks, and under what conditions on growth, return and the fund's rule. It also states what carries the nine, how large the fund must be, the tolerant zone and the majority block, from the studies that exist. Writing only: **no model code and no new run**; every number is copied from a report that exists.

## Decisions (author, 2026-12-17)
The last brief of the run 10 set; it also refreshes the findings digest (the second refresh the author deferred, 414w).

## Design
0. **Scope note (author, 2026-12-18):** the statement does not wait for the beneficiary envelope (443c, 444c). It uses 434c's merged household-arm report (PR 253, provisional) as it stands and says in one line that the block is being redefined as an outcome of the envelope; the envelope is added to the statement when 444c merges.
1. **The feasibility statement** (one page): the viable region (run 10's map, 415c); what bounds it (time to six and nine); the conditions on growth and return (415c, 435c); which of the nine the WDT carries and which the fund carries (435c); the fund's size under each rule (436c); the tolerant zone and the incentive result (428c); the majority block (434c S5a, 434c).
2. **A claims ledger**: one line per claim: the claim, its number, the study and run id, the base it was on (pack vintage, lien default, seeds), a confidence (measured, derived, assumed), and the file. The audits (416r, 417c, 418c) take it as their start.
3. **A consistency pass**: put the headline numbers side by side on their bases; list every pair that disagrees and say why (a different pack, lien setting, seed count); where two should agree and do not, stop and report to the guru.
4. **The scale paragraph**: the fund against observed sovereign funds and against the horizon identity (OA-20261217-05 and -06; flag each external figure for 416r), and the return evidence for the fund-return axis (regulated infrastructure 3 to 6% real, unlisted 4 to 8%; envelopes, not forecasts).
5. **What the model cannot say**: the assumptions the statement rests on (the fixed return, the legacy-arm parts, no behavioural response), taken from `limitations.md` and the ledger, with the council decisions that remain.
6. **The digest**: refresh `results/findings-digest.md` to the present state, in its own format.

## Touches
`results/feasibility/` (new: `statement.md`, `claims-ledger.csv`, `consistency.md`); `results/findings-digest.md`; no code.

## Stages and session budget
- S1: the claims ledger and the consistency pass. Checkpoint: pushed.
- S2: the statement, the limits and the digest. Checkpoint: pushed.
Stages are the order of work, not session limits; each stage ends with a push.

## Inputs and early check (build stages)
All Needs merged and retired. Early check: every number in the ledger traces to a file; none from memory.

## Acceptance criteria
The statement answers the forgiving-region question with its conditions; every claim is in the ledger with a source and a base; disagreements are listed; the digest is refreshed; no number is new.

## Checks to run
`check_agent_docs.py`, `build_lane_plan.py --check`; a script check that each ledger row's file exists.

## Out of scope
New runs; model changes; papers; political and practical implementation.

## Open questions
None.

## Implementation notes
Progress and change reports: `project/progress/437w.md`.
