# 403: The older study printers and the metrics rows on the three failure axes

- **Status:** ready
- **Agent:** 2
- **Needs:** ~401c
- **Length:** 2
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-12 (after the 364c, 370c, 378c retirements)
- **Depends on:** 388c (done: the headline printer, page and dashboard); 382c (the axes)
- **Read:** `project/brief-suggestions.md` (the entries on the 14 older study printers and the 75% success line); `results/council-scenario/run.py`; `results/corporate-levy*/run.py`; `model-specs/metrics.json` (P10 and P11 rows); `results/headline/dry_tables.py` and its change report (388c)

## Goal
388c moved the headline run, printer, page generator and dashboard to the three failure axes; the older studies that the first paper's figures still lean on, and the P10 and P11 rows of `metrics.json`, still report the old political-failure flag and the bare 75% success share. Every table a reader can meet reports severity, persistence and lowest runway, with the old flags only as labelled diagnostics.

## Design
(1) List the printers: the 14 older study printers named in the suggestions entry, `results/council-scenario/run.py` and the `corporate-levy*` drivers (the `LINE = 0.75` share, gates inventory G32). (2) For each, add the three axes beside the share it already prints, from the data the study already holds (a path's max gap, years in breach, lowest runway from year 50: where a study did not keep the per-path series, say so and print "no axes" and never fall back to the old flag). (3) Pair every 75% share with the size of the shortfall of the failing paths (the median and 90th-percentile gap), as run 8's severity tables do. (4) Re-label P10 and P11 in `metrics.json` (regenerate `model-specs/metrics.md`): a diagnostic, not a verdict; add the three axes as the failure measures. (5) No earlier record is rewritten; a printer change reads the committed data, and a study is not rerun.

## Touches
The listed printers and their tests, `model-specs/metrics.json` and `metrics.md`, `project/brief-suggestions.md` (Status lines of the two entries); no model file.

## Stages
- S1: the printers and the metrics rows. Checkpoint: pushed; check: each printer runs on its committed data with no old flag as a verdict

## Acceptance criteria
No printer in the list prints the old flag or the bare 75% share as a verdict; each prints the three axes or "no axes"; `metrics.md` regenerates.

## Checks to run
The changed tests; `python3 project/tools/check_agent_docs.py`; the dashboard check if its inputs change.

## Out of scope
Rerunning a study, rewriting a record, any model change.

## Open questions
None.

## Next in this agent's plan (guru, 2026-12-13 afternoon)
This is the last brief on your list now. When it is finished (PR open, checks read, progress block set to review), write what you would do next in the progress block. Mode is the author's (`AGENTS.md`, Modes), Manual unless named.

## Implementation notes
<!-- progress:start -->
- **Done:** nothing yet.
- **Next:** S1.
- **Decisions:** none.
- **Gotchas:** none.
- **Resume:** none.
- **Not run:** everything.
- **State:** not started
<!-- progress:end -->
