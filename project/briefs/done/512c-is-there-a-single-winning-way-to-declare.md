# 512: Is there a single winning way to declare

- **Status:** done; PR 332 merged and retired 2026-12-26
- **Agent:** 4
- **Needs:** none
- **Length:** 2
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-26
- **Depends on:** 510c, 506c, 502c (read their reports and hand cases)
- **Read:** `results/510c-rate-rules/{report.md,hand.py,hand.md}`; `results/506c-tolerant-zone-width/{report.md,tables.md}`; `results/502c-checks-smoothing/report.md`; `project/mechanism-current.md`; `OA-20261226-01`

## Goal
Test the author's standard: under today's taxes declaring low, or not at all, pays whatever you hold and whatever happens next. Does the WDT have any such single correct choice?

## Decisions (author, 2026-12-26)
"Honest revenue" is a made-up number: it needs the true value of every asset. Some holders, with some assets and futures, will gain against declaring truly; that is inevitable. The test is that no one way of declaring is the logically and strategically right one. Today's system fails it: any dishonesty pays.

## Design
1. **Strategies:** low, high, hold the last figure, enter high (grandfathered opening), enter low, not declare where the rules allow it; fixed sizes (0.8, 0.95, 1.05, 1.2, 2).
2. **Futures,** per asset route A to D: rise, flat, fall, rise then fall, fall then rise, volatile; ended by sale, death or nothing within the horizon; checks and auctions both never firing and firing at their rates. Futures are listed, not weighted into one forecast.
3. **Measure:** the holder's end wealth against the same path declared at its true value (a reference point inside the model, not a revenue claim). For each strategy: the futures where it gains, loses, or neither, and by how much, discounted and not.
4. **Verdict per strategy:** pays in every future; pays in most (name where it fails); depends on what happens. List any strategy that needs knowledge or control the holder would not normally have.
5. **Today's system,** same strategies and futures: capital gains tax, inheritance tax, gifting; once with no detection and once with stated detection and penalties, sources cited. Give the WDT the same two readings.
6. Beside each, what the state collects more or less, for information; no pass band.
7. **Accepted residual (author, 2026-12-26): declaring high at the grandfathered opening.** Only conventional valuation standards regulate it: a known concession to existing wealth so that it joins, part of the bootstrapping phase. Show its row, marked accepted; it does not count against the test, and no remedy is proposed.
8. **Detection is not free (author).** The first reading is with no active detection. The reading with detection states what it costs: money, a more adversarial relation between state and taxpayer, and that either side can use it strategically.

## Touches
`results/512c-declaration-test/`; no model change (hand cases on the kernel, as `hand.py`; a `512c-*` workflow only if population runs are needed).

## Stages and session budget
- S1: strategy and future table, `today` rules with sources. Push. S2: results, report, pull request.

## Acceptance criteria
- Reproduces 510c's hand cases where they overlap.
- One table per system: strategy by future, sign and size.
- A plain answer to the question, for each system.

## Checks to run
`check_agent_docs.py`; `standard-checks` on the pull request.

## Out of scope
New rules; reopening delayed declaration as a residual (it is tested here as one strategy, with no late charge proposed).

## Open questions
None.
