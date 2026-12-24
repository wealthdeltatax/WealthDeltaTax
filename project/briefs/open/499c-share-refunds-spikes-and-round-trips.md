# 499: Share-settlement refunds: spikes, round trips and the Route C auction

- **Status:** ready; agent 2
- **Agent:** 2
- **Needs:** none
- **Length:** 2
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-24
- **Depends on:** none
- **Read:** `model/model_v3/core/kernel.py` (module docstring, `_refund_cash`, `_route_tax`, `verify_C`, `declare`, `rebase`); `papers/legacy/5_Valuing_Wealth.md` sections 4.3, 5.2, 11; `7b_Constitutional_Governance_Operational_Appendix.md` G.1 to G.4; `project/inbox/from-openai/OA-20261224-04-consolidated-external-review-and-response.md` sections 2.4A, 3.1, 4.1

## Goal
Find a Route C rule under which no declaration path is clearly better than declaring honestly. Today an owner can declare a high value for one year, hand over shares at it, declare the true value, and get every share back, including those owed on real growth. Measure the fixes; the author chooses.

## Decisions (author, 2026-12-24)
- No authority can say in the moment whether a valuation, spike or crash was real, mistaken or malicious. The rule is mechanical and unbiased and judges no intent. It need not close every loophole: there must be no clearly better path.
- A real or unreal round trip (10, 100, 10) ends the same way: the owner keeps the original 10.
- Extending the auction to Route C is open to him.

## Design
1. **S1, reproduce first.** On the model kernel (hand cases, one line, no study): true value 5 then 8, declared 8 (honest), 15, 50, 150 for one year then 8; a real 10, 100, 10; a rise, partial fall and second rise; a path ending below its start. Report what the holder ends with and what the fund keeps, against the guru's arithmetic (`decisions.md` 2026-12-24; a reconstructed schedule, not a run). Stop and report if the spike case does not reproduce.
2. **S2, rules, each a study lever, default off:**
   - R0 today (`c_cap` units);
   - R1 the corrective auction on Route C (GOV.B G), with its no-refund rule. Say what must be flagged: the spike, the later fall, or both, since the reversal is the owner's own next declaration;
   - R2 start-value rule: after a fall the fund keeps only the shares that cover tax on the gain still left over the value the rise started from (round trip: none). Define "start" mechanically; show how it treats several rises and falls and a fall below the start;
   - R3 refunds converted at the price the shares were paid at (the 2026-10-01 plan's wording), for comparison: it takes part of a real round trip.
3. For each: the S1 cases, verification at 0 and 5%, and the gain or loss against honesty over a grid of spike size and true growth. State what each rule must remember per holder, and how it survives share splits, dilution and part sales (define it on the fraction of the holding).
4. Say what the papers and the model say about the fund selling a handed-over stake before a refund falls due, and what the payer then gets.

## Touches
`results/499c-share-refunds/`, a workflow named `499c-*` if a run exceeds 2 minutes; for the levers `model/model_v3/core/kernel.py`, `levers.json`, the runner, their tests, a smoke file and `model-specs/` rows.

## Stages and session budget
- S1: reproduction and hand table. Push. S2: the levers and the comparison, report, pull request.

## Acceptance criteria
- Levers off: rough run byte-identical.
- A table of every S1 case under every rule, each figure from the kernel.
- For each rule, the largest advantage over honest declaration found, and where.

## Checks to run
The changed test files and the rough run; `standard-checks` on the pull request.

## Out of scope
Changing a default; the papers; the deferred routes (500c).

## Open questions
None. The choice of rule is the author's, after the report.
