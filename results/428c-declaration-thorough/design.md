# 428c S1: what is measurable, and the design

**Revised after the author's rulings of 2026-12-16 (section 6). Sections 2 to 4 are superseded: they rest on a single line with assumptions the main model no longer uses (section 7). Section 8 is the current design.**

Read of the code at `main` `9a589b0e`, plus a small probe (`probe.py`, `probe.txt`). The probe is not a study: one Route C line, V0 £20m, 217c, no extra growth, 1,000 paths, seed 20261118. **Nothing under `model/` changed. S2 waits for the guru (section 5).**

Early check (brief, Inputs): `zone.py --paths 1000` on this tree gives V20 g0 217c `asis` median zone 0.929 to 1.069 and net tax over honest at alpha 0.5 of 0.927. Both reproduce 267c.

## 1. What runs today

| Piece | What it carries | What it does not |
|---|---|---|
| `support.declaration_runs` (O7, OD1) | One Route C line; alpha per line; consumption, hazard `lam_C`, Route A share; 31 years with a sale at true value | Route D, bands, deaths, household accounts, opening basis other than alpha; returns credited pounds, not true value |
| `kernel.run_lines`, `Book` | alpha_C and alpha_D as a number or a per-line array; opening basis `alpha0`; verification of C and auction of D | nothing needed here |
| `revenue.run_lines` (household arm) | All four routes (I-D13a to d: A 50, B 25, C 8, D 17%), bands, death phases, `lam_C` 5%, `lam_D` 5%, ledger, fund, replacement | alpha is fixed at 1: `alpha0={'C': 1.0, 'D': 1.0}` and `step_year(..., 1.0, 1.0, ...)`, in the loop and in `_walk_batched` |
| `burden.line_flows`, `burden.Tap` | burden by line; the household arm uses the Tap on the revenue walk | alpha fixed at 1 |

Facts that bear on the claims:
- **Who can misdeclare.** Only Routes C and D: 25% at the register's shares (in the household arm, of non-pension wealth). A and B are true by rule.
- **Death does not verify Route C in a run.** The kernel can (`death_verify`), the runner does not pass it. Death does auction Route D.
- **No sale year on the household arm.** The horizon settles D and B only, so a C declaration is never trued up except by the 5% hazard.
- **Revenue on the household arm is true value** (`revenue._value`), not credited pounds.
- **The household arm carries market risk by default** (`paths: true`, 221c): net financial and pension deviate with the path's return; property and physical do not. (This corrects the first version of this note.)
- **The 425c pension lien and consumption** already reach the household arm. They do not reach a single line (no pension).
- Situations a and b are growth of payer wealth over GDP of 1.1% and 2.1%.

## 2. Probe: what the measures say (ratios to honest; full table in `probe.txt`)

"asis" is c 0 and no hazard; "both" is c 3.5% and hazard 5% (what O7 computes on the household arm since 274c). Opening basis at alpha, as the model does:

| | alpha 0.1 | 0.5 | 0.9 | 1.1 | 2 | 3 |
|---|---|---|---|---|---|---|
| Credited net tax, asis / both | 1.29 / 1.39 | 0.93 / 1.24 | 0.98 / 1.04 | 1.03 / 0.97 | 1.32 / 0.83 | 1.78 / 0.89 |
| True value received, asis / both | 2.00 / 1.86 | 1.40 / 1.50 | 1.07 / 1.09 | 0.93 / 0.92 | 0.35 / 0.36 | -0.19 / 0.03 |
| State's holding at horizon, asis / both | 1.23 / 1.66 | 1.13 / 1.41 | 1.03 / 1.08 | 0.97 / 0.93 | 0.74 / 0.53 | 0.53 / 0.32 |
| Family terminal wealth, asis / both | 0.41 / 0.52 | 0.66 / 0.71 | 0.93 / 0.95 | 1.07 / 1.05 | 1.65 / 1.37 | 2.20 / 1.56 |
| CE gamma 4, asis / both | 0.39 / 0.65 | 0.66 / 0.85 | 0.93 / 0.98 | 1.06 / 1.02 | 1.48 / 1.09 | 1.65 / 1.10 |

Entering honestly and misdeclaring from year 1 (asis / both): family terminal wealth at alpha 1.1 is 1.02 / 1.03, at 2 it is 1.04 / 1.12, at 3 it is 1.05 / 1.19.

## 3. What this means for the claims (provisional, one line only)

1. **Certainty equivalent does not test "honesty is cheapest".** Brief S2(b) expects a measure that does not rise with overstatement by construction. CE of terminal wealth is monotone in terminal wealth, and overstatement raises terminal wealth on 88 to 100% of paths at alpha 1.1 and above, in all four settings. CE at gamma 1, 2, 4 rises with alpha too.
2. **Discounting terminal wealth changes nothing:** a discount factor at one date cancels in the ratio. With no consumption the terminal-wealth gap is the true value handed over, compounded at the line's own returns, so discounting those flows at that return restates it. Only a discount rate above the line's return could reverse it, which is a choice.
3. **Discounted credited pounds (the C.12 form) is not the taxpayer's cost** when she pays in units: at alpha 2, asis, it is 1.43 at the safe rate (she "pays more") while her terminal wealth is 1.65 (she ends richer).
4. **Claim (i), revenue close to honest, depends on the measure.** On credited pounds it is roughly so from 0.5 to 1.25. On true value received it is not: 2.00 at 0.1 and 0.35 at 2 (asis).
5. **Claim (ii), loss proportional to the error,** holds on understatement asis: about 7% of terminal wealth per 0.1 of alpha near 1, 59% at 0.1.
6. **Claim (iv), a 10% error either way costs little,** holds on C.1 (M7, 2 points) only with the run settings: the median zone is 0.93 to 1.07 asis and 0.90 to 1.13 both (267c). On terminal wealth it does not hold: 0.9 and 1.1 move it by about 7% asis and 5% both.
7. **The opening declaration drives much of the overstatement gain.** It is grandfathered untaxed (VAL 5.1), so an overstater gets a higher base free. At alpha 1.25 asis the gain is 17% with it and 3% without.

## 4. Proposed design

**S2 (single line, no model change).** New driver `results/428c-declaration-thorough/line.py`, building the `Book` itself as `probe.py` does, so the opening basis is a setting. Grid 0.1 to 3 in steps of 0.025 near 1, coarser outside, plus 4 and 5. Report all the measures of section 2, the zone on each (|change| < 2 points), and the share of paths. Both opening bases; `asis` and `both`; Route C share 1, 0.25, 0.08; V0 20, 5, 1.

**S3 (population): one switch, off by default.** `declare = (alphas[K], weights[K, L])` in `revenue.run_lines`: K declaration types per line, carried as extra blocks of the batched walk, as the death phases are now, each with its weight and alpha (opening basis and yearly).
- A share s of a band misdeclaring at one alpha is K = 2 with weights (1 - s, s). A normal spread is K quadrature nodes (7, checked against 15 once).
- It needs no copy of the base's lines or of the stored household inputs, and the `asset` threshold index still sees all lines together.
- Changes: `core/revenue.py` (538 of 550 budget lines, so the budget row will need raising), the lever wiring, neutral test, smoke file, register and provenance rows.
- `burden.Tap` is not weighted by type: burden outputs (M2, M4) are withheld when the switch is on. To check while building: that breach and the nine's years read nothing from the Tap with `eta` off.
- Cost rises with K. Measure it on the rough run before fixing the grid.
- Taxpayer side by band: line-level terminal wealth per type from the same walk; CE only with `paths: true`.

## 5. Decisions for the guru (or the author)

| | Question | Options | Proposed |
|---|---|---|---|
| D1 | What measures "cheapest", given that CE and discounted terminal wealth cannot reverse the sign? | (a) report terminal wealth and CE and give claim (iii) its verdict as measured; (b) add a discount rate above the asset's return as a labelled choice; (c) another measure the author names | (a) |
| D2 | Opening declaration | at alpha (model and VAL 5.1) / honest at entry / both | both, at alpha as the headline |
| D3 | The government's revenue measure | true value received / credited pounds / state's holding | true value received as headline, the other two beside it |
| D4 | The S3 switch as in section 4 | yes / S3 on single lines only | yes |

(v) "No enforcement needed" cannot be shown by this model under any choice above: alpha is a fixed strategy and nobody responds. The report can say only what a fixed misdeclaration costs and what it does to receipts.

## 6. Author's rulings, 2026-12-16

- **D1:** (a). Report terminal wealth and certainty equivalent; give claim (iii) its verdict as measured.
- **D2:** show both openings. The initial declaration is a compromise to start the system; over generations its error is reduced and spread.
- **D3:** true value received is the headline; credited pounds and the state's holding beside it.
- **D4:** yes, the switch, off by default.
- 3.5% consumption is superseded in the main model: check it and all other assumptions; the study is likely to be rebuilt on the current model.

## 7. Assumption audit: the S1 line against the current base

"Current base" is the headline driver `results/292c-headline/run.py` (run 9; run 10 starts from it).

| Assumption | 267c and the probe | Current base |
|---|---|---|
| Consumption | 0, or 3.5% of net worth a year (I-D14c) | Household accounts: saving ratio out of income (register median 1.0%) and yields consumed. 3.5% abandoned as central (2026-11-20); the household arm does not read it |
| Growth of a holding | One risky return, 4.74% mean, 8.22% sd (I-D1a, I-D1b) | By class (net financial and pension 5.2% with the yield consumed, property 1.65%, physical 0); market risk on net financial and pension only; `line_growth: cohort`; `line_anchor: external` (GDP index plus 1.1% a, 2.1% b) |
| Horizon | 30 years and a sale at true value | 300 years, death every 30 by phase, heir taxed on the receipt at declared value, no sale |
| Who is modelled | One holding, £20m, £5m or £1m | The pack's lines (389c rebase) |
| Routes | 100% Route C (shares as sensitivities) | A 50, B 25, C 8, D 17% (framing judgements) |
| Verification | None, or 5% on C | 5% on C and 5% on D; D auctioned at death; **C not verified at death** (the runner does not pass `death_verify`) |
| Schedule and threshold | 217c, £150,000 | Same point; index GDP per head (424c gives `asset` and `none`) |
| Pension gain lien (425c) | No pension | Switch off by default; run 10 plans it on in every arm |
| Council, levy, fund | None | Proactive council, tranche levy, fund with backstop; rate only rises (399c) |

**Still in the current model's outputs:** O7 and OD1 (`runner/out_support.py`) run the single line with `consumption=raw.c`, which is I-D14c, 3.5% (274c, ruled 2026-12-05). Logged in `project/brief-suggestions.md`; not changed here.

**The base is still moving:** 426c (fund size) and 427c (base and pins) are open and run 10 (415c) is held.

**On the generations point.** In the kernel a death resets the basis and taxes the heir on the declared receipt, so the free opening base lasts only until the first death. The wash-out the author describes is in the model; a 30-year line without deaths cannot show it. A persistent strategy (the heir declares at the same alpha) does not wash out.

## 8. Current design (replaces section 4)

- **The line's verdicts are withdrawn.** `probe.txt` stays as a record. 267c is kept only as a reproduction.
- **S2: the switch.** `declare = (alpha_open[K], alpha[K], weights[K, L])` in `revenue.run_lines`, K types per line as extra blocks of the walk, off by default. Neutral test, smoke file, register and provenance rows, budget row. Measure the cost per type on the rough run.
- **S3: runs on the current base** (the headline driver's cell, so it inherits run 10's settings), situations a and b, three seeds. First everyone at one alpha, both openings (opening at alpha, or honest); then shares (10, 25, 50, 100%) and spreads (sd 0.1, 0.2, 0.4).
  - Government: true value received over honest (headline), credited pounds, the state's holding, fund, breach, the nine's timing.
  - Taxpayer, by line: terminal wealth and CE at gamma 1, 2, 4 across paths, at years 30, 60, 100 and 300, to show the opening error washing out.
  - Zone on each measure.
- **S4:** schedule, route shares, threshold index, lien, verification hazard, and verification of C at death on and off. No consumption sensitivity at 3.5%.
- **Expected, not measured:** only C and D (25% of non-pension wealth) can be misdeclared here, so effects on receipts should be much smaller than on the all-C line.
