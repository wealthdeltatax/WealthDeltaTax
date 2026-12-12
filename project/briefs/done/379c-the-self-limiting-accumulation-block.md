# 379: The accumulation and price block (does the tax erode its own base?)

- **Status:** done; 342c's bracket is read (the failure map moves modestly, not in kind, at a small signed range); the author decides whether a larger stress or the block is wanted
- **Agent:** none
- **Needs:** none
- **Length:** 3
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-11 (the discussion of a full equilibrium model, self-limiting taxes and real data; held to refine over time)
- **Depends on:** 342c; 369r; 376r; 288c; 364c (optional)
- **Read:** `model-specs/effects.md`; `model-specs/capital-allocation-note.md`; 369r and 376r when they exist; `results/headline/`

## Goal
Replace the fixed wealth growth over GDP with an outcome: households by wealth and income band choose saving and portfolio given the after-tax return, so the map shows whether the tax erodes the delta it taxes, and whether the erosion is real accumulation lost or avoidance. Only if 342c shows the failure map moves across the evidence range; otherwise stop and say so.

## Design
A heterogeneous-agent accumulation block on the joint income-wealth table (369r), with a reduced-form price closure (price impact of forced sales and fund demand as a swept parameter, not a market model) and a government budget closure (borrowing with a swept cost). All behavioural parameters are swept levers with their evidence ranges (376r); each is a row in the parameter table (375c). Output is the shift in the x by N failure map across the range, never one forecast. The reactive council (364c) sits on top. Stages to be written when released.

## Stages
- S1: to be written when released

## Touches
`model/` (new block), `model-specs/lever-register.md`, tests.

## Acceptance criteria
To be written when released.

## Checks to run
To be written when released.

## Out of scope
A full general-equilibrium or DSGE model; any central value the evidence does not support.

## Open questions
Whether to build it at all: decided after 342c.

## Guru update 2026-12-12 (new information)
The gate is answered by 342c (run 48978048272, point x10 N1): situation (a) ever-breach 15.86% with zero effects, 13.30% upside, 17.78% adverse; 100+ years in breach 9.72 / 6.92 / 11.82%; runway under 5 years 15.91 / 13.33 / 17.85%; situation (b) about 1% throughout. Effects move the six-year median by about -5 / +6 years and the nine-year by -12 / +14: second order beside pace. So the stress question is the author's: a larger signed stress only if the author wants the corners beyond this bracket. Report failures on the three axes, not the retired flag.

## Implementation notes
<!-- progress:start -->
- **Done:** nothing yet.
- **Next:** none until released.
- **Decisions:** none.
- **Gotchas:** none.
- **Resume:** none.
- **Not run:** everything.
- **State:** done
<!-- progress:end -->

## Closed 2026-12-12
The author ruled the 342c bracket is enough; no larger stress run.
