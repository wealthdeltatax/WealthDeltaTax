# 422: Evidence for how a very large fund's return falls with its size, and the size of the asset base

- **Status:** ready; assigned to agent 6 (author, 2026-12-15), Automated mode; waits only on its Needs line
- **Agent:** 6
- **Needs:** none
- **Length:** 1
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-15
- **Depends on:** 413c
- **Read:** `results/fund-return-asset-base/` (the 413c report); `results/return-size/report.md`; `model-specs/returns-method.md`, `model-specs/returns-gap.md`; `data/input-register/` rows I-D1a, I-D1a2, I-D1b; `project/inbox/from-openai/` OA-20261214-11 and -13

## Goal
413c found the conclusions break below about 4% fund return, and that how large a fund the asset base tolerates depends on the elasticity z of the return to the fund's share of the base (z 5: about 20% of the base in a at year 100; z 0.2: under 3%). The asset base sizes are web reads and z has no evidence at this horizon. Source both, labelled by quality, so run 10 can use evidenced ranges.

## Decisions (author, 2026-12-15)
Research brief; the research lane.

## Design
Two blocks, each a table with source, vintage, value, how read, and a grade (measured, derived, assumed):
1. **The asset base:** the UK's investable assets (financial wealth, housing, pensions, business equity, the wealth tax's own base) and the world's investable markets (equity, bonds, property), at the vintage the pack uses, with the share the WDT fund holds at years 50, 100 and 300 under each base definition. Replace 413c's web reads with sourced ones where they differ.
2. **The return against size (z):** published evidence on how returns of the largest funds change with size: sovereign wealth and public pension funds (Norway's fund, GPIF, CalPERS, Temasek, the Future Fund), studies of fund size and returns, market impact of a fund at 5 to 30% of a market, and the alternative-asset capacity limits. Give a range of z with the sources behind it, and say what size range the evidence covers (nothing reaches 20 times GDP).
Each claim carries its source link and a short quote; claims that cannot be confirmed are marked so. Follow the 416r practice where it exists. No model run.

## Touches
A new `results/fund-return-evidence/` (the two tables and a short report); `data/input-register/` rows only if the author rules; the register is not edited by this brief.

## Stages and session budget
- S1: block 1 (the asset base). Checkpoint: pushed.
- S2: block 2 (z and the size range). Checkpoint: pushed.
Stages are the order of work, not session limits; each stage ends with a push.

## Inputs and early check (build stages)
413c's stored base sizes and z grid (0.2, 1, 5). Early check: list which of the 413c bases are confirmed, replaced or not found.

## Acceptance criteria
Every number has a source and a grade; a range of z is stated with what is not covered; the report says which of 413c's cases the evidence favours.

## Checks to run
The docs checks only (`check_agent_docs.py`); no model suite.

## Out of scope
Changing the model; the return default (4.74%); political and practical implementation.

## Open questions
None.

## Implementation notes
Progress and change reports: `project/progress/422r.md`.
