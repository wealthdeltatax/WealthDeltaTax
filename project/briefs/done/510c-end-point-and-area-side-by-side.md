# 510: End-point and area side by side, with unit refunds under both

- **Status:** done; PR 327 merged and retired 2026-12-26
- **Agent:** 2
- **Needs:** none
- **Length:** 2
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-25
- **Depends on:** 499c, 505c (merged)
- **Read:** `results/499c-share-refunds/`; `results/505c-area-rule/`; `results/502c-checks-smoothing/` (branch or main); `OA-20261225-07`, `-08`; `project/mechanism-current.md`

## Goal
Compare the two rate rules as complete designs, test a tighter refund cap, and set both beside what happens to the same holder today.

## Decisions (author, 2026-12-25)
- Explore all of it. Area stays the recorded rule; end-point is under comparison.
- Test the cap that counts unsold shares at the lower of their value when received and their value at the refund.
- Judge the designs against the present system as it is, not against a perfect tax.

## Design
1. **Units under end-point.** `refund_form units` runs under `assessment_rule endpoint`. The floor there keeps the tax on the gain still left over the start at the end-point rate: (now + paid and not refunded - start) x tau(now + paid and not refunded), when positive. Say if this reading fails a case, and why.
2. **The cap.** A lever for unsold shares: value when received (today's build, default) or the lower of that and their value at the refund; shares sold count at their proceeds. Sale after 0 years, 3 years, never.
3. **Hand cases**, each under both rules and each refund form (today's, units with each cap): one jump and a steady rise, declared regularly or held; 10, 100, 10 and 10, 100, 2; a declared spike before a known fall; a holder taxed at the top who keeps and who sells; a holder who sells part, spends or gives before a declared spike (added to 502c too late for its run). Say plainly what each rule does to a round trip: the cap and floor limit a refund and cannot raise one.
4. **Today's system** as a column for the same paths: capital gains tax on sale only, no charge and a stepped-up value at death, losses carried forward (and back three years at death). Rates and rules from GOV.UK, cited. An annual stock wealth tax as a second, labelled, comparator. Inheritance tax **is included** (guru, 2026-12-26: it is one of the six retired taxes, and S1's columns leave it out): the headline rate and bands from GOV.UK, shown with and without business relief.
5. **Population:** the two centrals, 3 seeds of 1,000 paths, both rules with units and both caps.

## Touches
`results/510c-rate-rules/`, a workflow named `510c-*`; `core/kernel.py`, `levers.json`, the runner, their tests, a smoke file and `model-specs/` rows. 507c also edits these: merge main before the pull request.

## Stages and session budget
- S1: end-point floor, cap lever, hand cases. Push. S2: study, report, pull request.

## Acceptance criteria
- New levers at their defaults: byte-identical.
- Refunds never exceed the cap in any path; a test.
- One table a reader can take in: each case, each rule, and today's system.

## Checks to run
The changed test files and the rough run; `standard-checks` on the pull request.

## Out of scope
Choosing the rule; an interest charge on late values; recalibrating rates; changing a default.

## Open questions
None.
