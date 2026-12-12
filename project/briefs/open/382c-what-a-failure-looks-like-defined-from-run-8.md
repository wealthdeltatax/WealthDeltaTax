# 382: What a failure looks like: define it from run 8's paths, replacing the binary flag

- **Status:** ready (S1 run done and green, run 48949806128; continued by agent 4 after agent 2 ran out of tokens, 2026-12-12): the analysis, the report and the S2 proposals remain
- **Agent:** 4
- **Needs:** none
- **Length:** 2
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-12 (the 288c read)
- **Depends on:** 288c (done); `results/final-run/2026-12-11-run8/`; 370c (applies the result)
- **Read:** `results/final-run/2026-12-11-run8/run-record.md`, `tables.md` section 2b; `project/gates-inventory.md`; `project/inbox/from-openai/OA-20261211-01-*`; the fan, completion and shortfall_fan files on branch `results/288c-48854526971-chunk-1000`

## Goal
The failure markers (political failure, the fund flag at 1e-9, never finish) were put in so we could look at a failure while we did not know what one looks like. Run 8 shows it: a path holds or opens a large, long hole, mostly after year 100. The author wants failure defined from what the paths do, in terms a real council would care about, so later runs report the new definitions and not the old flags. Nothing is chosen for the author: definitions are proposed with their evidence.

## Design
Part 1, archetypes. From run 8's per-path records (the point's 10,000 paths and the grid), group the paths by what they do: never breach; late slow drain of L (first breach after year 100); early collapse; breach and recover; long persistent hole. For each group give its share, the typical year L starts falling, the year the runway (years L covers the structural gap) drops under 30, 20, 10 and 5, the year of the first breach, the gap size and the spell. Part 2, leading indicators: for the late-drain group, which observable (L against its target, the runway, receipts against the cost of cuts) moves how many years before the first breach, so a proactive council (364c) has a signal; report the lead time and how often the signal fires without a later breach. Part 3, proposed definitions: a short set (for example a severity tier by maximum gap, a persistence tier by years in breach, a runway tier by the lowest runway reached) each with a threshold taken from the archetypes, plus what each would have said for the old markers' cases; the old flags kept as labelled numerical diagnostics. The guru brings the proposals to the author for a ruling; 370c applies it.

## Stages
- S1: the archetypes and the leading indicators (a report with tables)
- S2: the proposed definitions and their evidence, for the author's ruling

## Touches
`results/failure-archetypes/` (new: report, a script, csv), `project/gates-inventory.md` (the proposals only).

## Acceptance criteria
- Every path of the point run is in exactly one archetype; the shares sum to 100%.
- Each indicator has its lead time and false-alarm share, with the path count.
- No threshold is chosen; each is proposed with its evidence.

## Checks to run
`python3 project/tools/check_agent_docs.py`

## Out of scope
Changing any model setting or the unreactive baseline; applying the definitions to the pass-or-fail tests (370c).

## Open questions
None.

## Implementation notes
<!-- progress:start -->
- **Done:** S1 driver `results/failure-archetypes/run.py` (imports 288c's `results/headline/run.py`, changes nothing in it) and `.github/workflows/failure-archetypes.yml`; smoke green (run 48949636760, decoded, sha256 verified). The full run is started by the `[run]` commit that carries this note: started, not read.
- **Next:** decode the printed `features_point_{a,b}.csv` and `features_grid_{a,b}.csv` per job (split the log by job first), commit them under `results/failure-archetypes/data/`, write `analyse.py` (archetypes, leading indicators, proposed definitions) and the report; S2 proposals into `project/gates-inventory.md`.
- **Decisions:** run 8 kept quantile fans, not per-path records, so the point is re-run (same code, seed 20261118, chunks of 1,000) and per-path features are written from the year-by-year fund series; breach = replaced revenue not raised above 0.01% of GDP (288c's materiality tier; the 1e-9 reading kept as fb9); runway = L at the start of the year / (D - cash paid) in years; the classification rules live in `analyse.py`, so they can change without a re-run; the grid is the other 22 cells at 1,000 paths (constant levy not included).
- **Gotchas:** the artifact host is blocked: files are read from the log with `decode_read.py`; same-named files of two jobs collide, so split the log per job.
- **Resume:** read the run, then the analysis.
- **Not run:** the study (started), the analysis.
- **State:** S1 run started, not read
<!-- progress:end -->
