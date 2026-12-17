# 427: The base and the pins before run 10

- **Status:** ready; assigned to agent 6 (author, 2026-12-17); the briefs before run 10 that it waits on (426c, 431c, 433c) are done; run once, before run 10 starts; the audit briefs 416r, 417c and 418c stay after run 10, before the papers
- **Agent:** 6
- **Needs:** 426c, 431c, 433c
- **Length:** 2
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-16
- **Depends on:** OA-20261216-03; 426c; 431c; 433c
- **Read:** `project/next-phase.md` ("Before run 10: the sanity checks"); `results/pack-rebase/report.md` (389c); `results/return-size-drift/report.md` (423c); `project/decisions.md` (base drift entries); `model-specs/parameter-provenance-ranking.csv`; `project/brief-suggestions.md`

## Goal
The checks that make run 10 trustworthy, run on main as it stands once every other brief is done: the base reproduces itself, the pins and tests are fresh, and the dead code and unchecked inputs found along the way are removed. Run 9 had its pass (389c, 390c, 394c, 395r); this is run 10's. Nothing here changes a number the model reports unless the author says so.

## Decisions (author, 2026-12-16)
Yes to the pass; run it after all briefs are finished and before run 10.

## Design
1. **The base reproduces itself.** **The base now has `pension_gain_lien` on (433c, PR 248, 2026-12-17).** The neutral cell (horizon study, 1,000 paths, scenario none) gives 212 and 2 (a), 184 and 0 (b) **with the lien off**, and 433c S4's lien-on cells (`results/pension-lien-default/base-tables.md`) are the new reference: reproduce both; one stored run 9 cell (a cheap one from `results/288c-49184342133-chunk-1000`) reproduces on main; the 423c cells (15.1% in a, 0.5% in b) reproduce. Each report that follows names the tree it ran on.
2. **Pins and tests fresh.** All lever smoke entries (`model/model_v3/lever_smoke/`), the tripwire, the byte-equality tests (marker `equality`), budgets, and the 20-path numbers, all green on main as one full run (`standard-checks` with the full path, not a gate skip). A pin is recaptured only on the author's word.
3. **Dead code and unchecked inputs.** Remove `schedule_family` and `threshold_basis` from `levers.json` (read by no code) with their register rows; add the range check on `n_one` in `replacement.check()`; read `project/brief-suggestions.md` and list every entry that bears on a run 10 number (a list for the author, not a change).
4. **Switches and defaults stated.** A one-page table of every switch that run 10 reads: its default, whether the run sets it, and the brief that added it (425c and 433c `pension_gain_lien`, now on by default, and `lien_netting`, net by default, a council decision; 424c threshold `index`; 426c `fund_size_rule` and `commit_basis`; 431c ring-fence, backstop recovery and the replacement gate, all off by default; 409c two-phase control; 413c `return_size`). If 428c's declaration switch has merged by then, add it, so the author can see what a run 10 cell means.
5. **Run 10 plan sized.** The cost and memory of the planned grid (a dry run on Actions at one part's size), the cases to drop or merge, and the storage of per-path council and shape outputs (408c); the guru approves the grid.
6. **The CGT basis identity and a trace of the kernel (author, 2026-12-16; OpenAI OA-20261216-03, a known defect from 429c S1).** (a) A small deterministic test, with the realised share phi in {0, 0.25, 0.5, 1}, that reconciles opening basis, proceeds, tax paid, reinvested net proceeds and closing basis, for the rule the model uses (cash reinvested in the same holding: closing basis = (1 - phi) B + phi Wg - T, not (1 - phi) B + phi (Wg - T)). Put it beside the welfare scripts' `uplift` (`results/welfare-extension/ext.py`; the known fault is reported, not fixed: the old papers are not updated) and show both forms. (b) **Trace the main model**: find every place `model/model_v3` updates a cost basis after a partial realisation or a sale (the kernel's gain and basis handling; the lien and the household arm), write the identity each one implements and state whether it matches the reinvested-net-proceeds convention or another stated one. Report pass or fail per place; if one fails, stop and report to the guru before any change (a fix moves run 10's numbers and needs the author). No fix in this brief.
7. **Report** `results/pre-run-10/report.md`: each item, pass or fail, what failed and what was done.

## Touches
`results/pre-run-10/` (new); `model/model_v3/levers.json`, `lever-register.md` and `core/replacement.py` for item 3; their tests. No change to a default.

## Stages and session budget
- S1: items 1 and 2 (read only; a failure is reported and stops the brief).
- S2: items 3 and 4.
- S3: item 5 and the report.
Stages are the order of work, not session limits; each stage ends with a push.

## Inputs and early check (build stages)
The state of main now (426c, 431c, 433c and 414w merged; 428c and 434c still underway: if either merges before the S3 report, rerun the item 4 table). Early check: S1's neutral counts; stop and report to the guru on any difference.

## Acceptance criteria
Items 1 and 2 pass, or each failure is named with its cause; items 3 and 4 done; the plan fits the runners' limits (memory and the six-hour job limit) with a stated margin; the report ends with a line "ready for run 10: yes or no, and why".

## Checks to run
The local pre-push check; the full `standard-checks` on the pull request.

## Out of scope
Any change to a default or to a result; choosing the arms (415c).

## Open questions
None.

## Implementation notes
Progress and change reports: `project/progress/427c.md`.
