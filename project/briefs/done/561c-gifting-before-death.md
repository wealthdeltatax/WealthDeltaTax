# 561: What giving before death saves

- **Status:** done; PR 380 merged and retired 2027-01-01
- **Agent:** 3
- **Needs:** none
- **Length:** 2
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-31
- **Depends on:** 554c
- **Read:** `project/WDT.md` 3.2, 3.10, 4.6, 4.8, 5; `core/kernel.py` (the death step); `results/554c-lien-as-ruled/report.md`, the attribution section

## Goal
Giving in life gets the giver a refund; an estate passing at death does not (3.2). The model has nobody give before death, so its burden at death is the burden with no planning. Sweep the share of estates given first.

## Decisions (author, 2026-12-31)
Sweep the share. Behaviour (who gives, when, why) is not modelled.

## Design
- Lever `death_gift_share`, 0 to 1, default 0: that share of each estate is given in the year before the death.
- The giver's fall is refunded under the usual rules: liens reduced first, the cap, the floor, the route's refund form. The refund is the giver's, so what is left of it passes at death and is taxed with the estate (3.10).
- A gift is a reset (4.6): the untaxed Route D gain on the part given is billed to the giver at the agreed figure (true value). That part takes no death auction.
- The recipient is taxed as an heir is now.
- The death year is known in advance, so 1.0 is an upper bound on what planning saves; say so. If the walk cannot split an estate by share, say what is done instead and the direction of the error.
- Sweep 0, 0.25, 0.5, 0.75, 1 on the two central scenarios and the worst of 508c's scenarios for tier 1, both assessment rules.

## Report
Burden with settlement at death (O2d) and in life (O2), by wealth band; receipts and refunds by period; the heirs' wealth after tax; fund, retirement year and both warning tiers; written-off and unpaid amounts. Say where giving does not pay the holder.

## Touches
`core/kernel.py`, `runner/switches.py`, `levers.json`, `lever-register.md`, a lever smoke entry, tests; `results/561c-gifting/`, a workflow named `561c-*`.

## Stages and session budget
S1: the lever and one hand case (a single line: given whole against left at death), pull request. S2: the sweep and report.

## Acceptance criteria
At 0 byte-equal to `main`; the hand case matches the rules; identity I1 passes at every share.

## Checks to run
The hand case; `standard-checks` on the pull request.

## Out of scope
Predicting take-up; gifts to many recipients; changing defaults.

## Conflicts
`core/kernel.py` is shared with 530c and 559c's fix: merge `main` first.

## Added (guru, 2027-01-01)
- Some long-run points stop on I1 (554c follow-up 2); 560c S1 fixes it. Build and test now; merge main after that fix before the full run, and list any point left out (`points_missing`).
