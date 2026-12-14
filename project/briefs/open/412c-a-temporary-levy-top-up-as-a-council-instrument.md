# 412: A temporary levy top-up as a council instrument

- **Status:** unassigned; Staged (author, 2026-12-14): the author wants every open brief finished and 407c done before any of this starts. Staged after 407c. Nothing here is released until the guru says so.
- **Agent:** none
- **Needs:** 411c, 407c
- **Length:** 2
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-14
- **Depends on:** 399c; 293c; 411c
- **Read:** The 399c design and report (the multi-instrument council); `model-specs/corporate-levy.md` (the tranche rule and `K`); `model/model_v3/core/levy.py`

## Goal
Another lever for the reactive council: for a small, temporary shortfall, raise the levy on foreign and unattributed holders for a while instead of relying on government loans or backstops. Test whether it helps and how much.

## Decisions (author, 2026-12-14)
The author cannot cover every possibility; this is one more lever for the council, swept.

## Design
A new instrument in the 399c menu: on a shortfall trigger the council raises `tau_h` (optionally `tau_f`) by a swept step, up to the `tau_m` ceiling, and returns it after a dwell once the shortfall closes. It acts only through `K = f(a tau_f + (1 − a) tau_h) m`. Compare with the loan or backstop alternative on the same shortfalls.
**The caveat to test, written before the run.** The levy pays nothing in a loss year and shortfalls probably cluster with loss years, so the receipt in the shortfall years may be far below its average. Report the receipt in the shortfall years, not only the average. The guru's back-of-envelope (not a model result) puts a 22-point rise on `tau_h` at about 0.2% of GDP in an average year, small against breach severities of 5 to 20%; expect a trimming tool, and say if the run shows otherwise.
Sweep the trigger, step, ceiling and dwell, with the foreign and unattributed shares.

## Touches
The council rule and `levy.py` (the 407c Touches checklist: runner row, `levers.json`, budget rows, `lever-register.md`); `results/levy-top-up/` (new); a workflow caller.

## Stages and session budget
- S1: the lever, off equals today byte for byte. Checkpoint: pushed; check: neutral test, tripwire.
- S2: the sweep and report with the predictions scored.

## Acceptance criteria
The report gives the change in breach share, severity and the receipt in shortfall years against the loan alternative.

## Checks to run
`standard-checks`; the neutral test; the run on Actions.

## Out of scope
Domicile moves and holder behaviour (named as unknown).

## Open questions
none

## Implementation notes
<!-- progress:start -->
- **Done:** none. **Next:** wait for the Needs line to clear, then the guru sets Status to ready and names the agent. **State:** not started.
<!-- progress:end -->
