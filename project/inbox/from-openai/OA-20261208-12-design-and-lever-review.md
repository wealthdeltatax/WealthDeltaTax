---
id: OA-20261208-12
type: discussion
question: What do the completed evidence briefs, current design levers and planned studies imply about the direction and priorities of WDT?
in-reply-to: none
supersedes: none
repo-commit: 1fc8085
sources: project/STATUS.md (2026-12-08 entries); project/decisions.md (2026-12-08 entries); model-specs/lever-register.md; project/briefs/open/288c, 313c, 317c, 319c, 333c; project/briefs/open/316c, 318c, 320c
verified: read-only
confidence: high
status: new
---

## Answer

The project is now better positioned to make a defensible, bounded claim about fiscal mechanics and transition than it was even a few days ago. The strongest direction is to keep the evidence-backed point conservative (effects at zero), show policy and environmental uncertainty as explicit ranges, and make the refund guarantee and transition burden central constraints rather than treating tax-replacement speed as the sole objective. The immediate critical path is 313c -> 319c -> 333c -> 288c. The parked 316c, 318c and 320c are useful second-wave investigations, not reasons to delay the first headline.

My main caution is that the lever register is already slightly stale against merged work: it still labels the ETB incidence and spending elasticity as "in flight", although 315c and 321c are recorded as merged and retired in STATUS.md and decisions.md. Refreshing the register's status column is a small but worthwhile housekeeping correction before it becomes the presentation contract.

## Evidence

### What the evidence briefs achieved

The 322r–332r evidence batch is unusually useful because it does not manufacture support for the theory. It establishes a few defensible anchors (capital share 0.40; spending elasticity 1.0; ageing pressure 1.8 pp GDP a decade; seed precedents 0.2–1.8% GDP; wealth MPC around 4–6p) while rejecting or leaving unsupported the more tempting upside claims (1–10% efficiency gains, net migration inflow, a fixed fund borrowing-cost dividend, payer-specific reinvestment rates, and a measured threshold-descent speed). See the 2026-12-08 sections of project/STATUS.md and model-specs/lever-register.md.

This is a good methodological result. The model can still explore positive effects, but they must remain sensitivities rather than being smuggled into the evidence-backed point. The author's instruction to sweep effects on both sides of zero is particularly sound: it makes the model capable of showing that a policy channel could be adverse, not just beneficial. Brief 333c is a small enabling change, not a substantive macro study.

### What the recent completed work says

- 311c's effect scenarios found that the large assumed boosts to output, growth, productivity and efficiency do not, by themselves, bring the six-tax transition within 25 years in 90% of paths. The most influential channels were base growth, shock dampening and the spending response. This reinforces the decision not to treat macroeconomic upside as the solution.
- 312c removes artificial pace-rule discontinuities, but does not make the underlying trade-off disappear. At equal x, carry is effectively faster, and political failure rises; comparisons should therefore be made at equal completion time, not equal x. The default remains off pending the author's ruling.
- 315c is a meaningful incidence correction, but not a political rescue. ETB incidence shifts the bloc only 0–2 points; 13 of 1,600 stylised household verdicts change. The net maj50 benchmark is crossed transiently in many paths but later falls below 50% in 96–98% of paths that cross it. The gross reading holds, but it is not the same measure.
- 321c shows that spending growth is consequential for the nine-tax tail in situation (a), but not for the six, which are constrained by the pace floor. The neutral evidence point is e=1; making the nine substantially more likely to finish requires spending to grow materially more slowly than GDP. This is a sensitivity, not a sound base-case assumption.

These findings are encouraging in a specific sense: the model is increasingly distinguishing which levers actually move outcomes from those that merely look plausible. They also narrow the credible upside story. The project should not lean on efficiency, migration or cheap borrowing to make the headline work.

### The critical path and why it is correctly ordered

1. **313c, whole-life refund promise.** This is the most important structural test. A seed that lasts 30 years is not a guarantee for a system intended to last indefinitely. The brief correctly makes the promise a standing coverage constraint, tests the kernel's exact cash envelope, and reports the transition cost of waiting for sufficient cover. It should reveal whether the guarantee is genuinely fundable or whether a government backstop / explicit limit is indispensable.
2. **319c, threshold map.** This is the main political and distributional map. It connects the threshold path to payer counts, fund accumulation, the beneficiary bloc and the maj50 measure. The key question is not simply whether lowering the threshold broadens the base, but whether it broadens it without undermining the visible-majority benefit or the refund promise.
3. **333c, signed effects.** This makes the sensitivity space honest on both sides of zero. It should not be mistaken for evidence about the size of those effects.
4. **288c, final headline run.** Holding the expensive run until the preceding constraints are resolved is correct. The five-file output contract (point, fan, ribbons, cube, levers) is a strong separation between model results and the later presentation. The hand-picked point should be clearly distinguished from the range across the grid.

### The second wave

- **317c coupled retirement** is the most valuable optional design study. It tests a coherent alternative to calendar-based threshold descent: broaden the tax base only as replacement milestones and fund cover are achieved. It may make the transition more credible, but could also stall the threshold indefinitely. Show both outcomes, do not assume coupling is better.
- **320c reserve targets** is useful after 313c. It tests whether smaller reserves can safely accelerate replacement, but should not be allowed to trade away the whole-life refund promise invisibly.
- **318c cash settlement** matters for explaining who is actually worse off and whether a reported burden is a cash bill, asset sale or deferral. It is important for public explanation, but it is correctly parked until the headline needs it.
- **316c late government grant** is a useful institutional-funding question, but the author has deliberately kept it constrained. It should be revived only if 313c or the headline demonstrates that government support is a material unresolved dependency.

## What I could not check

This is a read-only assessment. I did not run the model, inspect new Actions artefacts, or verify the underlying study tables independently. The 311c, 312c, 315c and 321c numerical summaries above are copied from the repository's STATUS.md / decisions.md, not recomputed. I also did not inspect every field in levers.json; the lever-register is the relevant design-level summary.

## Suggested next step

Complete 313c, 319c and 333c, then release 288c once those are merged. Before 288c is dispatched, refresh model-specs/lever-register.md so its built/flight labels match the merged state, and make the chosen presentation point explicitly label each coordinate as evidence-backed, policy choice, judgement or assumed effect.
