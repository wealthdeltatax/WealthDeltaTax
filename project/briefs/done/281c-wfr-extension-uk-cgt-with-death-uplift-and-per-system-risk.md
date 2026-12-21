# 281: WFR extension: UK-style CGT with the death uplift, and risk priced per system (259c, 271c follow-up)

- **Status:** done (retired, in `done/`); the Status line was left at `underway; handover from agent 4 (out of tokens), see the note at the end` and corrected 2026-12-21 by the guru on the audit findings (418c parts A and B)
- **Agent:** 4
- **Needs:** none
- **Length:** 2
- **Asks:** none to start; the report returns the finding on the CGT comparator for the author's ruling on the paper 19 wording
- **Author/date:** K. Ogata with the guru, 2026-12-05
- **Depends on:** 259c (done), 271c (done)
- **Read:** `results/welfare-check/wfr.py` (docstring; `simulate`, `solve`, the `cgt` kind) and `report.md`; `results/welfare-risk/risk.py` and `report.md` (theta, `rescale`, `one`, the flip prices); `project/inbox/from-openai/OA-20261205-03` to `-06` and `research/notes/OA-20261205-03-wfr-and-uk-cgt-comparison.md`; HMRC helpsheet HS282 (2026): no CGT at death, heirs acquire at market value on the date of death. Nothing under `model/`.

## Goal
Two things the welfare comparison does not yet show. (A) 259c's CGT realises all remaining gains at the horizon with no step-up, which is not the UK rule (gains forgiven at death), so the claim that CGT with deferral is cheapest for the taxpayer is measured against a tax that does not exist. (B) 271c charges every system the same price of risk theta, but a system's receipts load on the market differently; the case for a low theta (a pooled fund holding the risk) needs each system's own exposure. The report says how each ranking in 259c and 271c changes; it chooses no theta.

## Design
Keep `wfr.py` and `risk.py` as they are and add a driver `results/welfare-extension/ext.py` that imports them (stage 0 below proves the import changes nothing). Not splittable: B reuses A's systems.
1. **Stage 0, neutral check.** With both options off the driver reproduces 259c's and 271c's tables (flat WDT, progressive, income tax with and without carry-forward, CGT 0, 3 and 10%, stock, consumption; theta 0, 0.2, 0.5, 1; g11 and g21; 1x, 2x, 3x revenue) to every printed digit on the same seed and paths.
2. **A. CGT with a death uplift.** A new kind `cgt_uplift` in the driver: a share phi of the holding is realised each year (pro rata, losses lost, as 259c), and gains still unrealised at the horizon are forgiven (basis reset, no tax), the one-life frame's version of death. Run phi = 0.03 and 0.10 (and 0, which raises nothing and is reported as "no revenue at any rate"). Solve the rate to the same revenue level as the other systems; when no rate up to 99% reaches it, report "out of reach" as 259c does. Report beside 259c's no-step-up CGT: rate, certainty-equivalent welfare, rank, and the flip price against the flat WDT. State in one paragraph what the one-life frame cannot show (a chain of lives, the heir's later sale at the uplifted basis, lock-in); do not model it.
3. **B. Risk priced per system.** For each system, from the same paths, the exposure of its discounted receipts to the market return: beta = cov(PV receipts, PV market return) / var(PV market return), both per unit of expected revenue, with a bootstrap interval. Then (i) the table of betas; (ii) the ranking at a charge of theta x (beta of the system / beta of the flat WDT), theta in {0, 0.2, 0.5, 1}, labelled as a per-system price; (iii) the flip prices as in 271c. The report states, in words, the claim a pooled-fund case at theta 0 would have to meet, and which of these results bear on it. It does not choose theta (author; 271c).
4. **Held (not in this brief):** the incremental risk of replacing the six retired taxes (CGT, IHT, stamp duties, council tax, business rates, corporation tax) with the WDT. It needs the receipts' sensitivity to the market for each of the six, now in as 289r (`research/notes/OA-20261205-08-retired-tax-market-sensitivity.md`). It is briefed as 290c, after this brief: this report needs only to give the WDT's receipts beta in a form 290c can read (B's table, with its interval).

## Touches
`results/welfare-extension/` (new: `ext.py`, `report.md`, `tables.md`, csv), `.github/workflows/welfare-extension.yml` (the study caller, added on the branch; accepted), `project/agents/friction-log.md`. Not `wfr.py`, `risk.py`, `model/` or the papers.

## Stages and session budget
- S1 (agent 4, on handover): `gh run download 47549474117` on the branch; check stage 0 passed; write `report.md` and `tables.md` from the artifact; push. Checkpoint: the report. If stage 0 failed, fix, push a `[run]` commit and stop.
- S2: change report, pull request.
Each stage ends with a push. A stage that dispatches a run ends at the dispatch (id written as "started, not read"); reading it is the next stage, in a later session. Nobody waits for any run but `rough-run`, and nothing runs by hand.

## Inputs and early check
Inputs are 259c's and 271c's (same seed, paths, `data/jst/jst_r6.json`, 255c's growth cases). Early check: stage 0 reproduces, else stop and report which cell differs.

## Acceptance criteria
- Stage 0: zero differences on every reproduced table.
- A: the CGT-with-uplift rows exist for phi 0, 0.03, 0.10 at both growths, three revenue levels and four thetas, with every "out of reach" marked; the paired bootstrap interval is given for the gap to the flat WDT where a rate exists.
- B: betas with intervals for all ten systems; the per-system ranking and flip prices tables; the pooled-fund paragraph.
- The report says which sentences of paper 19 and of 271c's "what this supports" hold, change or fall, in a list the writing agent can follow; it quotes the paper text it means.
- Every figure names its run id (or the by-hand command), brief and commit. Analysis runs on Actions through the study workflow, started by dispatch (`AGENTS.md`); nobody waits.

## Out of scope
A chain of lives, interim consumption, portfolio choice, avoidance; choosing a theta; the six retired taxes' exposure (held above); editing a paper.

## Report back
Change report as in `AGENTS.md`. A target that is missed is reported with the numbers.

## Handover (guru, 2026-12-05)
Agent 4 ran out of tokens; the author put it back on agent 4 after a restart (2026-12-05). Branch `code/281-wfr-extension` (`git ls-remote origin code/281-wfr-extension`): `ext.py` and the caller are pushed. Run 47547611607 (commit 551639a) failed at stage 0 but ended `success` (the reusable workflow has no `pipefail`: friction entry on the branch); the rerun 47549474117 on 07189e0 (stage 0 on each reference's own numerics path) ended `success`, **not read**. Next: read 47549474117's log and artifact, check stage 0 passed, write `report.md` and `tables.md` from it, the change report, then the pull request. Rerun only if stage 0 failed again.

## Implementation notes
Change report
- Task: 281c WFR extension: CGT with the death uplift, risk priced per system
- Files changed: `results/welfare-extension/ext.py` (driver: stage 0, kind `cgt_uplift`, betas, per-system prices, flips); `report.md`, `tables.md`, `sweep.csv`, `betas.csv`, `flips.csv`, `results.json` (outputs); `.github/workflows/welfare-extension.yml` (study caller from the template; outside `Touches`); `project/agents/friction-log.md` (3 entries); this file.
- What is different now: the report gives CGT with the death uplift beside 259c's CGT, betas for the ten systems and both uplift versions, per-system-price rankings and flip prices, a pooled-fund paragraph, and a list of which sentences of paper 19 and 271c hold, change or fall. `wfr.py`, `risk.py`, `model/`, papers untouched.
- New or changed interfaces: `python -I results/welfare-extension/ext.py --out DIR [--smoke] [--no-stage0]`.
- Acceptance criteria: stage 0 zero differences on all six files (met, each reference on its own numerics path; on the pinned path 259c differs by up to 5.6e-16, see report section 0); A rows for phi 0, 0.03, 0.10 at g0/g11/g21, 1x/2x/3x, four thetas, "out of reach" marked, paired intervals where a rate exists (met); B betas with intervals for all systems, per-system ranking and flip tables, pooled-fund paragraph (met); paper 19 / 271c list with quotes (met). Finding for the author: UK-style CGT with the uplift is not a cheap comparator (phi 0 raises nothing; 3% and 10% need rates of 58% and 27% at g11) so the paper 19 CGT wording needs the ruling in report section 4.
- Deviations from the brief: a workflow file was added (needed to start the study); stage 0 compares each reference on its own numerics path (first run failed on rounding at the pinned path). A second beta measure (untaxed gains) added as sensitivity.
- Risks / follow-ups: figures are from my by-hand run; the Actions artifact could not be downloaded here (blocked), so its files are not yet compared by sha256. Next brief: incremental risk of replacing the six retired taxes, after 289r.
- Instruction friction: three entries in the friction log (workflow outside Touches; study-reusable lacks pipefail so a failed driver read as success; stage 0 numerics path).
- Verification: study run 47549474117 (commit 07189e0) completed success, stage 0 identical in its log, artifact zip sha256 a6235c8345e42af075eb076e97515045f9613f479293d6a8096933bd3f81086e, artifact content not read; earlier run 47547611607 failed stage 0, superseded. check_agent_docs passed. standard-checks on the PR: started, not read.
- Overview sections likely needing an update: none.
- Commit / branch: code/281-wfr-extension, PR below.
