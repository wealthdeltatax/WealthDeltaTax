# 428: The tolerant zone and the government's revenue: thorough, discounted, population-wide

- **Status:** underway; agent 3, Manual mode; S1 and the declaration switch done on `code/428c-declaration-thorough`; amended by the author 2026-12-16 (see Amendment); S2 may start
- **Agent:** 3
- **Needs:** none
- **Length:** 3
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-16
- **Depends on:** 267c; 274c; 425c; 431c (the fund, for the population run's cells only; not a Need)
- **Read:** `results/tolerant-zone/report.md` (267c) and `curve.csv`; `project/decisions.md` (the 2026-12-16 entry "Three parallel papers' headlines"); `model/model_v3/core/support.py` (`declaration_runs`, `declaration_curve`, `tolerant_zone`); `model/model_v3/core/kernel.py` (`run_lines`, `alpha_C`, `lam_C`, `verify_down`, `c_cap`); `model-specs/metrics.md` (M7, M7c, M7d); `research/notes/080r-declared-alpha-evidence.md`; `papers/legacy/5_Valuing_Wealth.md` section 7 (C.11, C.12: the nominal and the discounted result); `results/welfare-check/wfr.py` (the certainty-equivalent measure); `project/briefs/open/415c-*.md` (run 10's situations and seeds)

## Goal
The headline the author wants for the valuation paper: **the government needs no enforcement, and the taxpayer's loss follows the size of the misdeclaration**; honesty is the cheapest option for the taxpayer and a mild mistake either way costs little (about 10% valuation uncertainty is a tolerant zone); and the government's revenue is close to the honest revenue whatever the taxpayer declares (at a declaration of 0.1 it is close to 1.0). The old zone (0.10 to 1.85) is ignored: it rested on different assumptions (author, 2026-12-16). 267c and a guru reading of its driver (decisions, 2026-12-16) show the revenue half on one Route C line (net tax over honest 0.93 to 1.39 for declaration ratios 0.1 to 2), but not the second half: terminal wealth rises with the declaration (an undiscounted, nominal result, C.11), so honesty is not shown cheapest; and only one holding at a time. Make the study thorough: discounted, utility-based, population-wide, and on the situations run 10 uses.

## Decisions (author, 2026-12-16)
Commission a thorough study, with discounting and a wider scope, aligned with run 10. Model only: no enforcement, penalty or detection is added; the aim is to show none is needed.

## Amendment (author, 2026-12-16, after the S2 rough sweep)
Rulings; they replace the Goal's claim wording and parts of S2 to S4 where they differ.
1. **The hypothesis, as the author states it.** "No enforcement required" is a logical conclusion, not something the model can show by a response: taxpayers are incentivised by selfishness to declare within a zone where the government faces only a minimal revenue loss, small in magnitude beside today's loss to legal evasion (avoidance). The claim has two parts, each with its own verdict: (a) extreme misdeclaration is self-defeating for the taxpayer; (b) inside the tolerant zone, final wealth is only minimally affected and government revenue is only minorly affected. The author sets no boundaries: explore and present the ranges. Claim (iii) is reworded: not "honesty is cheapest" but "no taxpayer gains by understating; where overstating is not penalised, the state is better off". Check on the current base that overstating's taxpayer gain is not an artefact of the refund and basis mechanics, and say so.
2. **The headline taxpayer metric** is final wealth under the WDT at alpha as a ratio to final wealth under the current tax system on the same path (same death date), and as a ratio to honest declaration. People optimise final wealth, not tax paid. The author may still choose another headline after reading; show tax paid and the certainty equivalent beside it. Payoff window: **the household's own lifetime, ended at death and including the death settlement**, headline; a fixed 30-year horizon beside it. Check S1: does the model carry a death time per line? If not, say so and use the fixed horizon as the headline.
3. **The zone** is defined from the taxpayer's side: the range of alpha where final wealth stays within epsilon of honest declaration, epsilon in {1%, 2%, 5%} as a labelled sweep. Government revenue is then read across that range and beyond it. Ranges are reported as curves, not as one number.
4. **The government's measure**: the present value of WDT receipts at alpha over the full model horizon (all generations), as a ratio to the honest present value; true value received is the headline, credited pounds and the state's holding beside it (D3).
5. **Normalisation, for every number** (apples to apples): same paths and seeds across every alpha and arm; real terms only; ratios to the stated comparator; present values at three labelled rates: the safe rate (the current real gilt yield, cited to the Bank of England or the Debt Management Office), the fund return (4.74%, the model's parameter), and a social rate (HM Treasury Green Book social time preference rate, believed 3.5% real, declining beyond 30 years; verify against the current text); undiscounted % of GDP beside them. **Every rate, and every external figure, carries its citation** in the report.
6. **Persistence: two bookends, not a sweep.** *Persistent* (every generation declares at the same alpha: the conservative upper bound on revenue loss) and *one-shot* (alpha at entry; honest after the first death: the wash-out). Run both on the headline cell. Alpha is unknowable to taxpayer and government; the population spread in S3 covers that.
7. **Route mix** (the rough sweep's choice): the headline is **UK-anchored with sweeps**, anchored to the ONS Wealth and Assets Survey and the Wealth Tax Commission evidence paper 1 (cited as in `sweep.md`; fungible share 22% to 33%), swept across the sweep's UK mixes and the self-declared share (10%, register take-up, 100%); plus the **fully self-declared mix** (0/0/33/67) to show the extreme of the model; the register mix (50/25/8/17) stays as the reference only.
8. **The revenue sensitivity**: a haircut factor on the whole WDT's receipts (0 to 20% in steps), fed back into the revenue model and shown against current-system leakage on the same discounted basis (current avoidance and tax gap, cited to the latest HMRC tax gap publication; state which of its parts are legal avoidance and which are not). The author's expectation, to be tested not assumed: the nine's timing and breach are of minimal sensitivity to the haircut.
9. The report states what the model cannot show (alpha is a fixed strategy; nobody responds) and says that "no enforcement" is a logical conclusion from the incentive result, not a simulated outcome.

## Design
1. **S1: what is measurable and the design.** Read the code and say what `declaration_runs` and the household arm can carry: a per-line declaration ratio (alpha), consumption, the verification hazard `lam_C`, the Route A/B share, the pension lien (425c). List what is missing for a population run (a share of payers misdeclaring by band, a distribution of alpha, the household arm's accounts) and propose the smallest change (a switch off by default, neutral test). Decide with the guru before S2.
2. **S2: the measures.** For each declaration ratio alpha on a fine grid from 0.1 to 3 and a few beyond: (a) **the government's net revenue over the honest** (nominal, and discounted at the safe rate and at the fund return), (b) **the taxpayer's certainty-equivalent wealth** against honest at gamma 1, 2, 4 (the WFR measure, `wfr.py`), and the discounted terminal wealth, so that "honesty is the cheapest" is tested on a measure that does not rise with overstatement by construction; (c) the **zone** (the range of alpha with |change in the taxpayer's measure| under 2 points) on each measure; (d) the share of paths where each result holds; (e) the sign of the taxpayer's loss for understating and for overstating. Say plainly where the discounted measure supports the claim and where it does not (the old paper says overstating's nominal gain does not survive discounting, C.12: check that on this model).
3. **S3: the population.** On the household arm (or the smallest change that gets there): a share of payers misdeclaring at one alpha (10, 25, 50, 100%), and a spread of alpha (a normal around 1 with sd 0.1, 0.2, 0.4), by wealth band; the government's receipts and the fund over the run against all-honest, in situations a and b (the council scenario and its x grid cells run 10 uses: x 10, 20, 40, 70 at least) with three seeds. Report breach and the nine's timing against all-honest: does misdeclaration change the viability map? Include declaration as a candidate stress arm for run 10 (the author decides after reading).
4. **S4: sensitivities.** The schedule (217c, weaker, stronger), the Route A/B share (080r: 8%, 25%), the threshold index (424c: `gdp_pc`, `asset`, `none`), `pension_gain_lien` on and off (425c), consumption and verification on and off. State which of the claims hold in every one.
5. **Report** with the verdict on each of the author's claims: (i) revenue close to honest at any declaration; (ii) taxpayer loss proportional to the misdeclaration; (iii) honesty cheapest (discounted); (iv) mild error either way costs little; (v) no enforcement needed; and what the model cannot show (no enforcement, penalty or behaviour: alpha is a fixed strategy).

## Touches
`results/declaration-thorough/` (new: driver, report, csv, workflow `428c declaration thorough`); a switch in `core/support.py` or the household hook only if S1 says it is needed (off by default, neutral test, lever smoke file, register row, provenance row, budget rows: the 407c checklist). No default changes.

## Stages and session budget
- S1: the inventory and the design (read only). Checkpoint: pushed; the guru approves before S2.
- S2: the single-line measures, discounted and utility-based. Checkpoint: pushed.
- S3: the population runs (Actions; `[dry]` then `[run]`). Checkpoint: pushed.
- S4: sensitivities and the report. Checkpoint: pushed.
Stages are the order of work, not session limits; each stage ends with a push.

## Inputs and early check (build stages)
267c's driver (`results/tolerant-zone/zone.py`). Early check: reproduce its V20, g0, 217c, `asis` median zone 0.929 to 1.069 and the net tax over honest at alpha 0.5 (0.927) before any change; stop and report if not.

## Acceptance criteria
Every claim (i) to (v) has a verdict with numbers and the measure named; the discounted and utility measures are shown beside the nominal one; the population run reports breach and the nine against all-honest in both situations; the report names the tree and the run ids.

## Checks to run
The driver's smallest case (about 2 minutes) and its test file; any new switch's smoke entry, neutral test and `test_budget.py`; the full runs on Actions.

## Out of scope
Adding enforcement, penalties or detection; the v1 zone; the legacy papers (not updated); choosing the council's tolerance.

## Open questions
None.

## Implementation notes
Progress and change reports: `project/progress/428c.md`.
