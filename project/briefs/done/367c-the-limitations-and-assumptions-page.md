# 367: The limitations and assumptions page that goes with the results

- **Status:** done (PRs 149, 159)
- **Agent:** 3
- **Needs:** none
- **Length:** 2
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-11 (OA-20261211-01 and -02, the author's post-run review)
- **Depends on:** 358c (done), 366c (done), 288c (for S2)
- **Read:** `model-specs/assumptions-ledger.md`; `results/ledger-sizes/report.md`; `results/headline/predictions.md`; `project/gates-inventory.md`; `project/inbox/from-openai/OA-20261211-01-reporting-severity-and-assumption-direction.md`, `-02-what-the-results-establish-and-next-steps.md`; `model-specs/lever-register.md`

## Goal
The results are a map, not a forecast, and the author will judge every assumption for conservatism after the first run. A page published with the results states what they do and do not establish. It is the limits made as visible as the results (OA-20261211-02, item 3).

## Design
`model-specs/limitations.md`, written for a reader who has not followed the project. Sections: (1) what the model is (a fiscal-accounting instrument for the mechanism's design, not a forecast of the UK economy), what it maps (x by N by situation, the swept levers) and what it does not (behavioural responses, avoidance, valuation disputes, emigration, legal and administrative feasibility); (2) the assumption table: one row per ledger row and per swept lever, the class (reported evidence, derived, judgement, scenario choice, convenience), the value, its source, the measured size where it exists (366c) or "not measured" with the reason, and its direction as a measured effect on failure and on completion time (not a judgement: the author makes it), with the unmeasured and the cannot-be-switched-off rows listed together; (3) the long-horizon limit (years past about 100 are a mechanical extrapolation; L over GDP and (b)'s wealth/GDP at year 300 reported as stress); (4) the unreactive baseline (no policy response, 364c) and what that makes failure mean; (5) the classifiers and what sits beside each (the gates inventory), the reading rule (severity beside every share); (6) one seed for the point against three for the grid, the in-life reading of M5 and M8, income by wealth an approximation, the bloc and `maj50` as proxies; (7) a short "which three assumptions matter most for how often failure appears" that quotes the measured sizes and the OpenAI note, labelled as the guru's reading. No claim that the model is conservative or optimistic as a whole.
S2: after 288c, add the run's numbers (the predictions marked held or failed, the severity read) and the figures the page quotes, each with its run id.

## Stages
- S1: the page from the ledger, the sizes and the notes, every figure sourced
- S2: the run's numbers and the predictions result added (after 288c)

## Touches
`model-specs/limitations.md` (new), `model-specs/assumptions-ledger.md` (labels only), `project/OVERVIEW.md` (one link line).

## Acceptance criteria
- Every ledger row appears with its class and its size or "not measured" and the reason; no direction is stated beyond a measured difference.
- Every figure has a source file; the three-assumptions paragraph is marked as a reading.

## Checks to run
`python3 project/tools/check_agent_docs.py`

## Out of scope
Changing any assumption or number; the model.

## Open questions
None.

## Implementation notes
<!-- progress:start -->
- **Done:** S1 (merged). S2: section 8 of `model-specs/limitations.md`: the run (8.1), the statements with their numbers (8.2), the predictions held and failed (8.3), the severity read with the P11 caveat (8.4), what a failure looks like from 382c (8.5), why L grows and what its size means from 383c (8.6), what run 8 does not establish (8.7); the sources line extended.
- **Next:** none.
- **Decisions:** run 8's numbers are headline and provisional; 359c's figures stay quoted with their settings (8.2 says how they differ); no threshold on size (OA-20261212-01 found none).
- **Gotchas:** the 382c "L falls 10%" column is quoted by its name, not interpreted.
- **Resume:** none.
- **Not run:** nothing needed.
- **State:** done
<!-- progress:end -->

## Change report

- **What changed:** new `model-specs/limitations.md`; one sentence of class labels in the ledger header (no row changed); one link line in `project/OVERVIEW.md` (the brief's Touches names it). No number, model file, test or default changed.
- **Result:** S1 done; S2 (the run's numbers) waits for 288c.
- **Checks:** `check_agent_docs.py` and lane plan `--check` run locally (below); nothing else needed.
- **Instruction friction:** while on 365c in this session I started subagents (they died at the usage limit and produced nothing) against the no-subagents rule of 2026-12-10; the author told me to ignore that work.
- **Verdict:** READY TO MERGE for S1 (diff inside Touches).

### Change report (S2)
- **What changed:** section 8 of `model-specs/limitations.md` replaced ("what S2 adds") by the run's numbers; the header sentence and the sources line updated. No other file, number, model file, test or default changed.
- **Result:** S2 done: every figure carries its source file and run id; the predictions are marked held, failed or not assessed as the run record has them; the 382c and 383c findings are quoted with their reports; no size threshold is stated.
- **Checks:** `check_agent_docs.py` and lane plan `--check` run locally (rc 0); nothing else needed. `standard-checks` on the PR: started, not read.
- **Instruction friction:** none.
- **Verdict:** READY TO MERGE (diff inside Touches).
