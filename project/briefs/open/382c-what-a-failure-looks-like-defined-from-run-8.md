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
- **Done:** S1 and S2. Full run 48949806128 (success) read: both jobs decoded, sha256 verified, identity residual 2.9e-16. Data under `results/failure-archetypes/data/`; `analyse.py` writes `tables/*.csv` and `report.md`; S2 proposals in `project/gates-inventory.md`.
- **Next:** the author's ruling on the proposed axes and cut points; then 370c applies a ruled definition to the tests.
- **Decisions:** archetype rules in `analyse.py` (never, early collapse by year 100, recover, long hole at a spell of 100 years, late drain); the last two are one mechanism split by spell, so the split is a horizon effect; indicators are read from year 50 and year 1; false alarms are counted over never-breach paths.
- **Gotchas:** the artifact host is blocked: files are read from the log with `decode_read.py`; same-named files of two jobs collide, so decode per job. Cash against cost fires on every path (no information); L against its target leads by 1 to 2 years.
- **Resume:** nothing to resume unless the author rules.
- **Not run:** the late-drain study at other points than run 8's (grid shares are in the report at 1,000 paths a cell).
- **State:** S1 and S2 done; PR open
<!-- progress:end -->

Change report
- Task: 382c, what a failure looks like, defined from run 8's paths
- Files changed: `results/failure-archetypes/run.py` and `.github/workflows/failure-archetypes.yml` (other agent, S1 driver); `data/` (decoded features csv, meta); `analyse.py`; `tables/*.csv`; `report.md`; `project/gates-inventory.md` (proposals section only); this brief
- What is different now: failure at the point of run 8 is described by five archetypes, runway indicators with lead times and false-alarm shares, and three tier axes proposed for a ruling; the old flags are shown beside them
- New or changed interfaces: none
- Acceptance criteria: every path in one archetype and shares sum to 100% (asserted in `analyse.py`; a 84.1/0.03/1.5/7.9/6.4, b 99.1/0/0.8/0.1/0): met. Each indicator has lead time, false-alarm share and path count (indicators tables): met. No threshold chosen, each proposed with evidence: met
- Deviations from the brief: early collapse is 3 paths in a and none in b; late drain and long hole are one mechanism split by spell length; political failure is not in the features and is not compared
- Risks / follow-ups: 300-year horizon censors late spells; grid cells use 1,000 paths; the author must rule on axes and cut points before 370c
- Instruction friction: none
- Verification: `python3 -I project/tools/check_agent_docs.py` (see commit); `analyse.py` is a read of the committed csv (no model run); full run 48949806128 read, smoke 48949636760; no later `[run]`
- Overview sections likely needing an update: the failure definitions (gates inventory)
- Commit / branch: `code/382-failure-archetypes`, PR to follow
