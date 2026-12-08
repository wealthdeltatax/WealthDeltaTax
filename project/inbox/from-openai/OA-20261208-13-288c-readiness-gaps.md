---
id: OA-20261208-13
type: discussion
question: What gaps remain before 288c can run once and produce a successful definitive headline dataset?
in-reply-to: none
supersedes: none
repo-commit: c0bda78
sources: project/briefs/open/288c-the-headline-baseline-run-and-headline-table.md; project/STATUS.md; model-specs/lever-register.md; model-specs/phased-threshold-plan.md; briefs 313c, 319c, 333c
verified: read-only
confidence: high
status: new
---

## Answer

288c is close, but it should not be released until 313c, 319c and 333c are merged and their results have been read. The other original gates (312c, 315c and 321c) are complete. I would not wait for parked 316c, 317c, 318c or 320c: the 288c ruling explicitly says they are open questions to label, not gates.

There are two substantive design risks to resolve before dispatch: how the 288c headline represents the threshold map without arbitrarily selecting a descent, and what refund-promise regime is used if 313c finds that no coverage setting can hold the promise in every tested cell. There are also important pre-run consistency checks around the hand-picked point, lever register, defaults, and output contract.

## Remaining gates

### 1. 313c: whole-life refund promise

This is the most consequential dependency. It changes the replacement gate and therefore can change pace, fund reserves, unpaid-refund severity and political failure. 288c should use the merged 313c rule and the author's resulting interpretation, not the pre-313c reserve behaviour.

If no tested coverage level protects every path for 300 years, the 313c brief asks for the residual failure mechanism and identifies a government backstop or early refund cap as separately labelled alternatives. That finding cannot be silently glossed over. Before 288c, the author needs to decide what the headline treats as the operative promise: the strongest feasible standing rule, an explicit backstop, or an explicitly qualified promise. The 288c table can report failure, but it cannot resolve the constitutional meaning of the guarantee by itself.

### 2. 319c: threshold map

The phased-threshold plan says 288c should read from the phased design, with fixed threshold as the limiting case. 319c is therefore not merely an optional sensitivity: it establishes the relevant threshold paths and their effects on payer numbers, receipts, fund fill, beneficiary bloc and maj50.

The current 288c wording says "fixed against one descent", but 319c maps a grid of starts, durations, shapes and endpoints. The one descent must not be selected opportunistically. Either:
- the author specifies a representative descent and explains why it is the hand-picked policy point; or
- 288c reports fixed plus a clearly defined representative set/range, with the full map left to 319c.

The brief should state how the 288c point, ribbons and cube encode the phased threshold. The 319c map itself does not choose a path; the phased-threshold plan explicitly leaves that choice to the council.

### 3. 333c: signed effects

This is a technical gate for completeness of the data contract. T1, S1 and S1d must accept negative values and pass their opposite-direction tests and invariants. 288c's effect ribbons must then cover both signs around zero. Effects remain zero at the evidence-backed point; the signed sweeps are sensitivities, not evidence that negative or positive effects will occur.

## Pre-run decisions and checks

1. **Hand-picked point:** the lever register says the presentation's point is the author's choice, while 288c currently permits a grounded placeholder until that choice is supplied. To avoid a second expensive headline run, settle the point before dispatch if possible. Every coordinate should be tagged as evidence-backed, policy choice, judgement or assumed effect, with missing evidence explicit. If the placeholder is used, label it provisional and do not describe it as the author's final point.
2. **Pace rule:** 312c leaves pace_carry off by default, with the author yet to rule. The 319c centre cell compares on/off. 288c must state which is the point/default and avoid quietly treating the faster carry result as equivalent at the same x; equal-completion-time comparisons are more informative.
3. **Levy and fund-cost defaults:** confirm the current defaults against the latest merged register and author rulings: tranche levy N 3/2/1 with constant 2.82% comparator; fund_cost: government g=1, Y=10 in the headline design. The register still lists the constant levy and own fund cost as defaults, so it is stale and conflicts with 288c's later author design. Resolve this explicitly in the register and point file before the run.
4. **Incidence:** 315c leaves proportional as the model default, while the 288c headline design says the 319c map is ETB with proportional at centre. Decide and label the incidence used for the headline point and sweeps. Do not let a centre-cell comparator accidentally become the headline default.
5. **Threshold and retirement:** specify how the selected threshold path interacts with six-first replacement and the standing refund floor. 317c coupled retirement is explicitly parked and does not gate 288c; use the decoupled/calendar design unless a new ruling changes that.
6. **Run contract:** check that every lever in the current register is included in levers.csv and its ribbon, including new 333c signed bounds and the 321c e lever. The cube.csv axes and any alternatives need exact definitions. Keep policy ranges labelled as design ranges, not probability intervals.
7. **Reproducibility and provenance:** preserve the established chunk-1,000 approach; 10,000 paths at the point, 1,000 per ribbon cell, and at least three seeds where required. The two chunkings must be byte-identical. Every output and headline number needs run id, brief and commit; status must be settled, provisional or open.
8. **Operational checks:** run the standard checks and smoke tests on the final commit before dispatch. Confirm the run driver, workflow, output directories and table builder reflect the merged code and do not rely on stale artefacts.

## What does not need to block 288c

The briefs 316c (late government grant), 317c (coupled retirement), 318c (cash settlement) and 320c (reserve target choices) are parked by the 288c author ruling. They should be named as open design questions in the headline record where relevant, not pulled into the critical path. The same applies to compensation/rebates/loans, which 288c explicitly treats as an investigation rather than a model concern.

## Recommendation

Keep the release sequence simple:

1. Merge and read 313c, 319c and 333c.
2. Resolve the 313c promise/backstop interpretation and select or explicitly defer the headline threshold path.
3. Reconcile the lever register with actual defaults and author rulings, then freeze the hand-picked point.
4. Run 288c once, with its complete point, fan, ribbons, cube and levers outputs; rerun only if a later merge changes a quoted headline number.

There is also a documentation inconsistency worth fixing: 288c's header says it is released when "all six Needs" are merged, but its explicit Needs field currently lists only 313c, 319c and 333c. STATUS.md identifies the six as 312c, 313c, 315c, 319c, 321c and 333c. Update the header/Needs field so the gate is explicit and auditable.

The largest avoidable risk is not a failed simulation. It is spending the expensive run before the headline's policy point and threshold representation are defined, or using stale defaults that make the resulting "baseline" different from the intended design.
