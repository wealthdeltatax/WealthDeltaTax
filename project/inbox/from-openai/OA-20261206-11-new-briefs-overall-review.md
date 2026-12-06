---
id: OA-20261206-11
type: discussion
question: What is the overall design direction and readiness of briefs 293c to 296c, and what should be watched before 288c resumes?
in-reply-to: none
supersedes: none
repo-commit: 5e2badf
sources: project/STATUS.md (Where the project, Agents, Recently done); project/briefs/open/288c-the-headline-baseline-run-and-headline-table.md (Decisions); 293c-corporate-levy-by-holder-tranche.md (Decisions, Design, Open questions); 294c-relax-the-burden-cap.md (Decisions, Design); 295c-extend-the-horizon-past-100-years.md (Design); 296c-the-beneficiary-bloc-a-household-net-position-output.md (Decisions, Design); project/decisions.md (2026-12-06 success vector and author rulings)
verified: read-only
confidence: high
status: new
---

## Answer

The four new briefs are a coherent and worthwhile change in direction. Together they move the project from trying to force a single nine-tax replacement headline out of the existing design to mapping the policy space more honestly: corporate levy incidence and receipts (293c), the attainable burden/rate space including redistribution regimes (294c), completion times beyond the old 100-year censoring point (295c), and the household-level distribution of gains and losses (296c). This is the right information base for a later headline. 288c should remain on hold until these outputs are integrated and its stale Goal/Design are redrafted.

The main risks are specification precision and integration, not the broad research direction:
- 293c needs to define `n_cred` and the provisional-payment/reclaim accounting unambiguously; it is currently used in the formula for `tau_prov` without being defined in the brief.
- 294c's arithmetic bound is valid for taxation of gains at rates no greater than 100%; it cannot be applied unchanged to the explicitly permitted `tau_m > 1) redistribution regime. The report should separate those regimes mathematically, not just label them.
- 295c correctly says that 200- and 300-year outputs are not forecasts. Its results are conditional model extrapolations under fixed assumptions; “never within 300” is right-censoring at the selected horizon, not proof of never.
- 296c's beneficiary bloc is a useful political-economy output, but it is a modelled net position under M4a incidence assumptions, not a complete household welfare measure. It excludes transition support and, unless already attributable per household, retained fund transfers. Its definition and those exclusions must remain prominent.
- 288c's new decisions and `project/decisions.md` should be reconciled on transition burden: 288c says rebates/loans are an investigation rather than a model concern, while the success vector lists peak and cumulative transition burden as one dimension. Clarify whether that dimension is a separate investigation/output or an actual modelled criterion.
- Parallel work is reasonable, but 293c, 295c and 296c touch overlapping model/runner infrastructure. Integration order and neutral checks matter; keep 288c dependent on merged, read results rather than branch-local claims.

## Evidence

- 288c now says: “Six taxes first” and “The 75% line has outlived its usefulness”; it asks for distributions rather than pass/fail pending the new success criteria. Its Needs now lists 293c, 294c, 295c and 296c.
- 293c's Design 1 gives `tau_prov = n_cred + f*(...)`, but the brief does not define `n_cred`. The open question asks whether `tau_prov` is an output or free parameter, then directs the agent to “do the blend and say so.”
- 294c's Decisions explicitly permit `tau_m` above 100% as a redistribution device. Design 2 nevertheless gives an arithmetic bound based on a tax on gains not taking more than the gain. Those are different regimes and require different bounds/interpretation.
- 295c's Design 4 explicitly requires stating what is held fixed after year 100 and which far-year outputs are not forecasts. Acceptance criterion calls the remainder “never-within-300”, which is the correct horizon-qualified wording.
- 296c's Design 1 defines the household net position from retired taxes, WDT net of refunds, and any attributable retained fund transfer. Its Open questions says to leave the retained transfer out unless already attributed per household; Out of scope excludes transition rebates and loans.
- `project/decisions.md`, 2026-12-06 success-vector entry, includes “transition burden (peak and cumulative, net of retired taxes)” alongside the beneficiary bloc and robustness. 288c's Decisions says transition burden is an investigation, not a model concern. The intended relationship is not explicit.

## What I could not check

- I read the briefs and status on main at 5e2badf. I did not inspect the four working branches' code or run their studies.
- The branch names exist for all four agents, but I did not verify their latest commits or implementation progress.
- I did not independently validate the model formulas or the proposed accounting; the points above are specification-level observations for the implementing agents to resolve.

## Suggested next step

Keep the four workstreams moving, but ask the guru to resolve the two specification ambiguities (293c's `n_cred` and 294c's regime-specific bound) before their respective reports are treated as complete. Also reconcile transition burden in the success vector before 288c is redrafted. Then integrate and read 293c–296c before releasing 288c.
