---
id: OA-20261130-02
type: discussion
question: Are the SWF problems identified in 188g understood, and are the author's proposed fixes and current implementation direction sensible?
in-reply-to: none
supersedes: none
repo-commit: b40474e
sources: model-specs/swf-redesign.md (sections 2-5, 11, read 2026-11-30); project/briefs/done/188g-swf-redesign-specification.md; project/briefs/open/207c-fund-cap-and-excess-release.md; results/207c-fund-cap/report.md; model/model_v3/core/fund_design.py; model/model_v3/core/revenue.py
verified: read-only
confidence: high
status: new
---

## Answer

The underlying problem is understood: the redesigned fund must preserve a ring-fenced refund reserve, use a separate long reserve to stabilise committed tax cuts, cap total fund accumulation, and release excess to accelerate tax replacement. The hardest unresolved design risk is not the cap itself but the mismatch between a reserve target based on average positive receipts and the cumulative cash needed to survive a multi-year adverse sequence. The author's rulings are internally coherent: retain the ring-fence, accept a recorded short-reserve failure rather than silently borrowing from L, use A2 as the default, and define the cap reference as a mid-run measure. I would keep those as the current specification, but not claim the reserve is adequately calibrated yet.

## Evidence and assessment

### 1. What 188g is solving

model-specs/swf-redesign.md, sections 1-6, defines S as a ring-fenced refund reserve, L as the stabiliser for revenue lost to cuts already made, a cap at S+L, release of excess, and staged tax replacement. Section 11 makes F1 a secondary reversal check rather than a feasibility gate. The headline is replacement time, not whether the fund can be kept alive indefinitely by changing the rules.

This is a coherent separation of roles. It prevents a model from hiding a reserve failure by raiding the long reserve, and makes the political trade-off visible: a failure can mean slower tax replacement or a recorded inability to meet a refund obligation.

### 2. A2 is a sensible default, but it does not solve reserve adequacy

fund() in model/model_v3/core/revenue.py uses a trailing mean of the positive part of net receipts (a_window, default 5), so it is A2, not A3. results/207c-fund-cap/report.md, section 2, records this code/text discrepancy: metrics P1 says refunds, while the implementation uses positive net receipts.

A2 is preferable to A1 as a default because a current-year fall does not immediately collapse the reserve target. But it is a smoothing convention, not a risk-based reserve-sizing method. It also lags sustained deterioration. Five years is a defensible starting value, not an empirically established optimum.

### 3. The short-reserve failure is a real structural trade-off

results/207c-fund-cap/report.md, sections 3 and 7, reports one breach in 200 legacy paths at s=3, with the breach accepted by the author as a recorded rare failure. The report attributes it to three consecutive years of net receipts near minus £500bn while L remained full; the rule forbids using L to pay refunds.

This is not evidence of a coding defect. It follows from the strict separation between S and L. But one event in 200 paths is not a reliable estimate of the tail probability. A rough binomial 95% interval for 1/200 is wide (approximately 0.01% to 2.8%); this is a derived interval, not a model result. Larger Monte Carlo samples and deterministic multi-year stress sequences are needed before describing the failure as reliably rare.

I agree with accepting the event as a visible failure state rather than silently changing the ring-fence. I would distinguish in reporting: S below target, S exhausted, and an actual refund obligation that cannot be paid. These are not equivalent events. The code already has separate below and breach event fields, which should be preserved.

### 4. The alternative reserve candidates should be downgraded

results/207c-fund-cap/report.md, section 3, reports the following legacy-arm breach counts out of 200:

- A2, s=3: 1.
- A2, s=1: 69.
- A2, s=0.5: 141.
- A2, s=6: 0.
- A2 with stress-refund multiplier s_b=1.5: 164.
- A3: 180.

These results make A2 with s=3 the sensible provisional default among the tested options. A2 with s=6 is a useful protective comparator, though its year-10 cap is 61.2% of GDP. A3 and s_b=1.5 should remain documented experimental alternatives, not be presented as equally plausible candidates. The constructed one-off stress-spike test for s_b does not represent the simulated multi-year loss sequence, which is why its unit test passing does not establish path adequacy.

A better follow-up experiment would size S against cumulative downside over selected multi-year stress horizons, e.g. compare max(3A, D_n) across several n and tail quantiles. Here D_n should be a clearly defined cumulative net cash shortfall under the chosen stress sequence, not simply the largest single-year refund. This preserves the ring-fence and tests the actual failure mechanism. It is a hypothesis to test, not a proposed replacement rule.

### 5. The cap reference is a policy choice, not a stable GDP ratio

The author accepted the 23-31% of GDP reference as a mid-run range (years 25-50). The same report gives a legacy cap of 40.8% at year 10, 31.4% at year 25, 22.6% at year 50 and 16.5% at year 100. This is consistent with a cap defined as a multiple of A, because A follows receipts rather than GDP. The author's ruling is coherent, but papers should not imply the fund stays within 23-31% of GDP throughout the horizon.

The A2 trailing window and optional cap ratchet are the right places to test procyclicality. Do not add a second release buffer unless the first runs demonstrate stop-start replacement and the author explicitly changes the invariant that excess leaves the fund.

### 6. Immediate release and permanent cuts

The specification acknowledges that a one-off stock release can finance a permanent tax reduction, with later recurring shortfalls drawing on L and causing pauses. This is not automatically wrong: it is precisely the intertemporal consequence the model should expose through P7a/P7b, pause duration and replacement time.

A useful labelled comparison is immediate release versus release spread over three or five years. This tests the timing of tax replacement without changing the cap principle. It should be a later experiment, not inserted into 207c or 208c without evidence of stop-start behaviour.

### 7. Implementation caveats visible in the current tree

- results/207c-fund-cap/report.md says the runner does not pass design, so the switch is not yet exercised by an ordinary run; the guru was to write a wiring brief.
- The household early check drops the public ledger and is explicitly approximate. The household arm's normal ledger is refused by capped_fund; a complete design needs a deliberate ledger treatment, not a silent fallback.
- A3 is refused on the household arm because refunds are booked inside the tax line and the separate refund series is absent.
- The switch-off comparison was rough-size only, with inputs_sha256 changing because new register rows were added; quick-size comparison and the full model_v3 suite were not run.
- fund_design.py receives net = wdt + levy, with -run['refund'] passed separately only for A3/stress sizing. The fund's cash evolution therefore uses net receipts, not a separately booked refund payment stream. This may be a valid net-cash convention, but the specification's phrase "S is paid out only as refunds" should be reconciled explicitly with the implementation and ledger treatment before the household arm is wired.

## What I could not check

Read-only review of main at b40474e only. I did not inspect the user's local working tree, any unpushed branch, run the model, or verify a new proposed patch. The assessment of current implementation status is limited to the committed 207c report and the main-branch files.

## Suggested next step

Before wiring 208c and the household ledger, ask the full agent to do two focused checks: (1) define and test a multi-year downside reserve diagnostic for S, reporting S-target shortfalls separately from actual unpaid refunds; (2) reconcile the specification's refund-only use of S with the current net-receipts cash-flow implementation, including the household ledger. Keep the author's current ring-fence and A2/s=3 default unless those diagnostics provide evidence for a new ruling. Then complete the quick-size switch-off byte comparison and a normal run through the wired switch.
