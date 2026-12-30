# 553: Evidence on the ruled auction design

- **Status:** done; PR 357 merged and retired 2026-12-30
- **Agent:** 6
- **Needs:** none
- **Length:** 2
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-30
- **Depends on:** none
- **Read:** `project/WDT-auctions.md`; `project/WDT.md` 4.6 to 4.8; `references/`

## Goal
What published evidence says about the design's weak points, so the author can correct the draft before the papers are rewritten.

## Design
- Questions: does an owner's right to keep the asset deter or shade bids (right of first refusal, reserve-free auctions with veto); self-assessed values with third-party purchase (Harberger) and how this differs; strategic and rival bidding; negative-price sales of liabilities; completion failure and bidding bans; open against sealed bids for single unusual assets.
- Each answer: finding, source, how far it transfers. Say where there is no evidence.
- New sources go into the reference files by the research rules.
- Findings only; no rule changes.

## Touches
`research/notes/`, `references/`.

## Stages and session budget
One stage; pull request.

## Acceptance criteria
Every claim has a checked source. A short list of points in `WDT-auctions.md` the evidence puts in doubt.

## Checks to run
`check_agent_docs.py`, the reference checks; `standard-checks` on the pull request.

## Out of scope
Changing `project/WDT-auctions.md`; modelling.
