---
id: OA-20261206-13
type: discussion
question: Clarify corporate levy evolution and outline practical coarse modelling of economic, behavioural and political effects for WDT
in-reply-to: none
supersedes: none
repo-commit: 5e2badf
verified: read-only
confidence: high
status: new
---

## Corporate levy clarification

The prior comparison described the corporate levy as a divergence from the legacy paper. That wording should not imply that the current model is wrong or must conform to the old design. The papers record an earlier design; the model is allowed to evolve the theory, as with the SWF redesign.

The precise technical difference identified was:
- Legacy CORP describes three ownership treatments: native attributed holders with personal WDT credit/reclaim; foreign attributed holders; and unattributed holdings.
- It also describes provisional company payments and downstream reconciliation based on beneficial ownership.
- The current simplified corporate-levy specification instead uses an aggregate inside-ownership share and a single rate/return proxy, without separately modelling all ownership tranches and reconciliation steps.

This is a difference in the level and structure of the implementation, not a normative objection. The relevant test for the evolving design is whether it preserves the underlying principles: no double taxation of wealth already assessed personally; no obvious foreign/unattributed escape route; practical collection under imperfect ownership information; and consistency between corporate collection and personal WDT settlement. The tranche investigation is a reasonable way to evolve the design.

## Coarse economic and behavioural investigation

The proposed approach is to avoid building a full macroeconomic or behavioural model prematurely. Use explicit sensitivity scenarios to measure the consequences of assumed effects, without claiming to estimate their causal magnitude.

For an illustrative 1–10% economic boost, distinguish:
- one-off GDP/output level increase;
- additional annual growth rate;
- productivity/output-per-hour increase;
- efficiency dividend from reduced tax-induced friction.

These are not interchangeable. Include a zero-effect case. Specify transmission into wages, profits, asset returns, consumption, taxable wealth accrual and WDT receipts rather than assuming a GDP increase converts one-for-one into revenue.

Likewise, behavioural sensitivities can initially sweep compliance, avoidance, migration, investment response and participation rather than endogenously simulating individual decisions. This makes assumptions transparent and tests how much the fiscal conclusions depend on them.

## Mathematical modelling of political and social systems

There is no single mathematical representation of society. Relevant approaches include:
- distributional microsimulation: household winners/losers and financial incidence;
- public choice/game theory: strategic interaction among government, wealth holders, workers, recipients, SWF and Council;
- agent-based modelling: heterogeneous agents making decisions and interacting, with aggregate outcomes emerging;
- system dynamics: aggregate stocks, flows and feedback loops such as reserves, trust, compliance and political support;
- institutional/state-transition modelling: constitutional powers, vetoes, capture risks, commitment failures and recovery.

For WDT, do not begin with a full agent-based model. A coarse political durability model can build on existing household incidence outputs.

An illustrative household support probability is logistic:

p_i = 1 / (1 + exp(-z_i))

z_i = a + b*N_i + c*R_i + d*F_i - e*X_i

where N_i is net financial position, R_i is confidence in refund guarantees, F_i is perceived fairness, and X_i captures perceived complexity, insecurity or unfair treatment. Parameters should initially be swept across ranges, not presented as empirically known.

Aggregate support is only one dimension. Keep separate:
1. public support;
2. political power and the influence of concentrated opposition;
3. institutional resilience under hostile governments or periods of low popularity.

A majority with a positive financial position does not guarantee political survival. Conversely, constitutional institutions may survive temporary low popularity. A later model could include a reversal/failure hazard that rises with falling support, broken fiscal commitments, concentrated opposition or capture.

## Suggested staged research architecture

1. Existing fiscal/household model: mechanism, refunds, reserves, tax replacement, distribution.
2. Coarse economic sensitivity: explicit level/growth/productivity/efficiency scenarios.
3. Coarse behavioural sensitivity: compliance, avoidance, migration, investment and participation scenarios.
4. Coarse political durability: support, trust, fairness, opposition power and institutional resilience.
5. Institutional stress tests: Council capture, government interference, broken commitments and recovery.

The purpose is not to predict WDT's exact political future. It is to identify conditions under which the system is robust or fragile, and test whether reciprocity and institutional design materially improve its resilience.

