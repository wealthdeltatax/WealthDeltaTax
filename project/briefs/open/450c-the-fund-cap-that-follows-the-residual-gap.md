# 450: The fund cap that follows the residual replacement gap

- **Status:** underway; assigned to agent 4 (the guru's choice 2026-12-19, the author may swap); S1 done and accepted with rulings 1 to 7 below (2026-12-19), S2 may start; the verdict decides whether run 11 (442c) takes it in the base, as a labelled arm, or not
- **Agent:** 4
- **Needs:** none
- **Length:** 3
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-19
- **Depends on:** 436c (the break-even fund F*); 336c, 361c, 391c (the caps and their release); 426c (the rule this may replace); 436c's report; OA-20261219-24 and -25
- **Read:** `results/fund-rules/report.md` (section 5 and the break-even definition); `results/fund-size-rule/report.md` (426c) and `model-specs/fund-size-rule.md`; `results/fund-cap-council/` and `results/fund-cap-fix/`; `model-specs/lever-register.md` (fund cap, fund cap in GDP terms, fund-size rule, proactive council rows); `project/inbox/from-openai/OA-20261219-24-residual-gap-fund-sizing-rule.md` and `-25`; `results/run10/design.md` (the cell axes this must fit)

## Goal
436c reports the fund the combined-funding condition T + pF >= D needs: F* = max(D - T, 0) / p, where T is the net WDT flow available for replacement, D the receipts of the taxes already retired and p the sustainable distribution rate. Today F* is a diagnostic. Make it a **live cap**: the fund accumulates until it reaches (1 + margin) x F*_t, and the excess is released through `cap_release` (to replacement, or to the rebate, or `replace_safe`), under the existing refund and reserve protections. The cap follows the gap: it falls as T grows and the retired D is covered, and it rises as the council retires more. The fund may still fail on some paths; that is measured and disclosed, never driven to zero by raising the cap (OA-20261219-25). Replace nothing silently: the new lever sits beside `fund_cap`, `fund_cap_gdp` and the 426c rule (not with them), off by default.

## Decisions (author, 2026-12-19; guru)
1. A labelled lever `fund_cap_gap`, with `fund_cap_margin` (0 to 1.0; the study sweeps 0, 0.25, 0.5, 1.0) and `fund_cap_p` (`r_minus_g` the 436c default, or `r`); a smoothing window `fund_cap_k` of years for T and D (1, 3, 5; the council reads a smoothed flow, so does the cap; k 3 first).
2. The aim is a **defensible upper cap**, not a size that prevents failure. Report breach, the share of paths with an unpaid refund, the share not finishing the nine, and the cap's cost and benefit as 336c and 391c did (years saved on the nine; reversals; release in % GDP).
3. **The proactive council is in.** The study and run 11's arm run in the reference arm (run 10's arm C: proactive council, lag 1, N1), because the council's retirement pace sets D and so the cap, and the council's reversal reacts to the fund. S3 reports the interaction: the council's reversal year and `cap_skipped` with and without the cap, and the early drain's effect on the council's runway reading. The forward target is a labelled variant in S3, not deferred: `fund_cap_gap_signal` on, the council reads the fund's gap to F*_t as one more runway signal (lag 1), beside the cap-only version; S2 builds it only if S2's design note (one paragraph) shows it is a small change to the council's signal; otherwise S3 reports the cap alone and the guru briefs the signal separately.
4. Both situations (a and b), the council scenario, pace x 34 first and 10 and 70 beside; return 4.74 with 3.5 and 5.5 beside.
5. Compare with: uncapped, cap 5 `replace_safe`, `fund_cap_gdp` at the cap its study found, the gate, and the 426c rule at the reference cell. A range where the evidence gives no single margin.

## Rulings on S1 (guru, 2026-12-19; the design is accepted)
1. **D from `y.D`** (what the fund actually backs). S3 prints F* from `y.D` and from M1d on the reference cell; the gap is reported.
2. **A council reversal year skips the release**, as the other forms.
3. **A causal p** (year t, window k), not 436c's year t+1 peek; S2 reports the F* difference on the reference cell.
4. **The early drain is real and predicted, so measure it and give the cap two labelled switches, both off in the first version of the table and swept in S3:** `fund_cap_gap_from` (the cap is off before year m; m 0, 10, 20) and `fund_cap_gap_ahead` (D is the retired share plus the council's already-planned steps h years ahead; h 0, 5, 10; only where the walk holds the plan; if it does not, S2 says so and the switch is dropped). A cap built on D already retired cannot be the whole answer if the fund must be in place before the taxes go; the study says whether it is. Prediction 2 (the cap hurts early) is tested, not assumed.
5. **Floor Lt and S**: accepted.
6. The verdict for 442c stays as brief: base, labelled arm, or not. Prediction 6 (not in the base) is the likely outcome; the author decides.
7. The results folder is `results/450c-fund-gap-cap/` (already so).

## Stages
- **S1 (read and design, no code).** A file `results/450c-fund-gap-cap/design.md`: the definition and the accounting (what T and D are in the code, which array, which year; the timing of the release inside the year walk); how it differs from `fund_cap_gdp` (a fixed multiple of GDP) and 426c (a provisions-based target); where it enters the walk; the interactions with the council's reversal year (`cap_skipped`) and with the gate; the checks (the cap equals the identity when margin 0 and p as 436c; no effect when off); the predictions with the numbers they should land near (from `results/fund-rules/tables.md`: the identity is 289% GDP at year 100 in the a x 34 reference cell, uncapped fund 225%). Stop for the guru.
- **S2 (build).** The lever, its register row (sorted), the ledger rows for every number added (margin, p, k), unit tests (off is a no-op to the digit; margin 0 reproduces the identity on a toy path), the dashboard test count if a ledger row is added.
- **S3 (study).** The grid in decision 4 at 1,000 paths and three seeds; the report `results/450c-fund-gap-cap/report.md` with tables printed per the print rule.
- **S4 (verdict for run 11).** One page: does the cap hold the fund near the identity with breach and refund failure at or near zero; at what margin; what it costs; and the recommendation for 442c: base, labelled arm, or not. The author decides.

## Touches
`model/model_v3/` (the cap in the fund step; the lever key and validator), `model-specs/lever-register.md`, `model-specs/assumptions-ledger.md`, `results/450c-fund-gap-cap/`, `tests/model/model_v3/`, the workflow `450c fund gap cap`.

## Acceptance criteria
Off reproduces main to the digit (the 436c base cell: 162 fields, 0 differ; the 443c check); margin 0 at p = r - g holds the fund at F* on the toy path; the study's tables name every cell, seed and run id; the verdict states the failure rate that remains.

## Checks to run
`standard-checks`; `python3 project/tools/build_lane_plan.py --check`; `python3 project/tools/check_agent_docs.py`; the study's own `--check`.

## Out of scope
Changing 436c's findings; the council's own rules beyond decision 3; assessment windows (446c); the rho mechanism (443c, 444c); a calibrated p from the joint downside (a later brief, `brief-suggestions.md`).
