# 370: Pass-or-fail hygiene: report, do not fail, where a check asserts a result

- **Status:** ready (the author ruled on 382c's axes, 2026-12-12; agent 2 resumes when it has tokens)
- **Agent:** 2
- **Needs:** none
- **Length:** 1
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-11 (365c, rulings on G36, G44, G46)
- **Depends on:** 365c (done), 288c; 382c (the failure definitions it applies)
- **Read:** `project/gates-inventory.md` (the summary, G36, G44, G46, the section on where a result is asserted); `tests/model/model_v3/accept.sh`; `tests/model/model_v3/acceptance.md`; `project/tools/`

## Goal
The author is mapping the space and does not want a check that fails a run for a model result. The gates inventory found checks that assert a result: `accept.sh` step 5 (unfilled paths at most 5%, the author's number) and the studies' "neutral check" reproductions of stored numbers (which stop a run when the model has changed on purpose). Turn each into a reported value with a stated reference and a warning, and keep every invariant failing.

## Design
(1) `accept.sh` step 5: `unfilled_paths` becomes a reported share with a warning line above 5% (the number kept as the reference), no non-zero exit; `paths >= 1000` and the seed stay (they are about the run, not the result); say in `acceptance.md`. (2) The neutral checks: list every study that stops on a stored-number mismatch; give each a flag (`--expect-reproduction` default on) that prints the difference and continues when off, and say in the report header which was in force; no stored number changes. (3) Label the 1e-9 event flags "numerical, not material" wherever they print (the metrics and the table notes) until every table carries the materiality tiers. (4) Replace "never finishes" by "not by year N" in printed tables where the 300-year horizon is the cutoff. (5) Do not touch G36 and G44 (ruled: kept). List any further classifier a reader of the headline meets without a paired magnitude and write each as a brief suggestion.

## Stages
- S1: items 1 to 4, tests, `check_agent_docs.py`, the model tripwire if `model/` is touched (it should not be)

## Touches
`tests/model/model_v3/accept.sh`, `acceptance.md`, study scripts under `results/` (the flag only), `project/tools/` if the table printer lives there, `project/brief-suggestions.md`.

## Acceptance criteria
- The default run of `accept.sh` passes as before and prints the warning rule; no invariant check is weakened; every flag change is listed.

## Checks to run
`python3 project/tools/check_agent_docs.py`; `tests/model/model_v3/test_budget.py`; the tripwire.

## Out of scope
Any model change; any threshold value.

## Open questions
None.

## Author ruling on failure reporting (2026-12-12)
370c applies this ruling to the pass-or-fail tests and gates: reports and pages use the three axes of 382c (`results/failure-archetypes/report.md`), not the old flags: **severity** (maximum gap: under 5, 5 to 10, 10 to 20, 20% of GDP or more), **persistence** (years in breach: 1 to 9, 10 to 49, 50 to 99, 100 or more) and **lowest runway from year 50** (30 or more, 20 to 30, 10 to 20, 5 to 10, under 5 years), each as a share of paths, with a breach at 0.01% of GDP. The old flags (political failure, the 1e-9 fund flag, never finish) are retired from reports and headline pages and stay in the csv as labelled numerical diagnostics; earlier records (run 8, the predictions) are not rewritten. A figure that needs one number uses the share of paths in a stated tier, with the tier named. Censoring at 300 years is stated.

## Implementation notes
<!-- progress:start -->
- **Done:** nothing yet.
- **Next:** hold until 288c is merged.
- **Decisions:** none.
- **Gotchas:** none.
- **Resume:** none.
- **Not run:** everything.
- **State:** ready
<!-- progress:end -->
