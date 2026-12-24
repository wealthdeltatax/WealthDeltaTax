# Decisions index

A topic map of `project/decisions.md` (the "Decisions digest"). Each dated entry of the digest is listed here once, under one primary topic, with a one-line summary and its line number in `decisions.md` as of commit `b5da15d8` (2026-12-10). The digest itself is unchanged and stays the record; this file only helps to find things. Maintained by the guru.

- An entry that touches several topics is listed under the one that decided it (its main subject), not repeated.
- Entries are in file order within a topic (newest first, as in the digest). The file is not strictly chronological: the 2026-12-07 and 2026-12-08 entries interleave.
- Line numbers go stale when `decisions.md` gains entries above them. Regenerate or search by the date and the summary words.
- Entry means a line that opens with a date: a `## date` heading, a `- date` bullet, or a paragraph starting with a date. Total: 367 entries (183 headings, the rest bullets and paragraphs).

## Topics

- [Pace and replacement (phase two, retirement order, council, stall rules)](#pace) (28)
- [Fund (SWF, short and long reserve, waterfall, cap, lien)](#fund) (39)
- [Promise (refund promise, failure marks, never-finish share, borrowing)](#promise) (20)
- [Corporate levy](#levy) (16)
- [Headline, threshold, benchmark, success vector, gates](#headline) (25)
- [Effects, levers and scenario axes (household arm, paths, returns, growth, sweeps)](#effects) (80)
- [Data, inputs, register and pension basis](#data) (50)
- [Runs, speed-up, checks and outputs (CI, tolerances, dashboard, tables)](#runs) (26)
- [Repository, layout, site and papers](#repo) (10)
- [Research notes and evidence](#research) (5)
- [Process (assignments, lanes, briefs written and released)](#process) (68)

## pace

Pace and replacement (phase two, retirement order, council, stall rules).

- L13 2026-12-07: 294c relaxed burden cap retired (PR 87)
- L67 2026-12-07: a smooth pace rule is wanted (author); brief 312c
- L135 2026-12-07: 295c, 298c and 300c retired (PRs 83, 82, 84)
- L159 2026-12-06: success vector, the beneficiary bloc and the phased threshold
- L219 2026-11-20: I-D14c (3.5%) abandoned as the central assumption
- L231 2026-11-20: 055c range runner merged; no schedule closes (briefs 055c, 083c to 089c)
- L243 2026-11-16: model v3 design review and stage A2 (brief 011)
- L381 2026-11-18: feasibility constants (A5)
- L512 2026-11-23: Author: 057c null cells, general rule
- L538 2026-11-24: Author: 089c merged and archived (`docs/model-v3/feasibility-map.md`, `docs/model-v3/of1-ck1/`
- L624 2026-11-27: Author: C1 mean limit loosened from 0.10 to 0.15 (acceptance.md section 5 and Q2, and `test_converge.py`)
- L626 2026-11-27: Guru: 151c merged…
- L639 2026-11-27: Guru: 154c merged…
- L665 2026-11-28: Author: 152c: accept a tolerance of 1e-6 relative for the household-arm burden outputs…
- L677 2026-11-28: Guru: 191c merged…
- L685 2026-11-29: Guru: 194c merged…
- L693 2026-11-29: Guru: 198c merged…
- L913 2026-12-03: 249c and 250c retired and merged (PRs 38, 39)
- L927 2026-12-04: 255c retired and merged (PR 44)
- L929 2026-12-04: author rulings: council stall brief and robustness brief agreed
- L933 2026-12-04: author: headline results are p10, median, mean and p90 over paths (four numbers)
- L937 2026-12-04: author ruled the policy threshold is £150,000
- L945 2026-12-05: 266c retired. Order of retirement: irrelevant at equal pound pace
- L950 2026-12-05: 276c retired (PR 64, `standard-checks` 47518546060 on the synced head and 47520072628 on main green)
- L953 2026-12-05: author: the phase-two pace under one-at-a-time retirement is a council decision
- L955 2026-12-05: 277c retired (PR 66, `standard-checks` green on the head
- L974 2026-12-06: 292c retired (PR 77; `standard-checks` 47643047514 green on its head, `tests/project` ran)
- L993 2026-12-08: 312c retired: the smooth pace rule

## fund

Fund (SWF, short and long reserve, waterfall, cap, lien).

- L39 2026-12-07: the threshold map before the headline; the reserve dial (author)
- L87 2026-12-07: 304c and 307c retired (PRs 91 and 90)
- L115 2026-12-07: the fund and government depend on each other; running cost (304c)
- L192 2026-11-27: 185r SWF precedents (OpenAI agent pilot), closed
- L250 2026-11-16: model v3 stage A passed (brief 011, stage A)
- L477 2026-11-22: Author: tax a line cannot pay from non-pension wealth…
- L479 2026-11-22: Guru review of 132c (merged, `516777a`): the lien carries the class-payment case…
- L483 2026-11-22: Author: lien deferral rate (134r)
- L487 2026-11-23: Author: 133c merged (kernel-cap lien via `Book.cap_cb`, default off
- L493 2026-11-23: Author: (1) heir's share: the pension-secured lien settlement stays uncapped (senior claim) in the base case
- L505 2026-11-23: Author: 140c merged (`safe` fund case
- L518 2026-11-23: Author: 057c, O1e. O1e cannot be computed under the household arm at the default `safe` fund: the…
- L524 2026-11-23: Author: 139c merged and archived
- L530 2026-11-23: Author: 089c block 1 reviewed…
- L574 2026-11-25: Author: the strict closure failure is read as the Sovereign Wealth Fund's reserves not being allowed to cover…
- L580 2026-11-25: Author: 166c merged and archived (`docs/model-v3/reserve-diagnostic.md`, script and CSVs
- L584 2026-11-25: Author: sequencing and purpose
- L586 2026-11-25: Author: the fund is capped. The SWF holds the short reserve plus the long reserve and no more…
- L596 2026-11-25: Author: 163c merged and archived…
- L622 2026-11-26: Author/guru: speed-up programme briefed (176c to 183c, 151c to 154c)
- L675 2026-11-28: Guru, answering the author's questions on 190c: "replacement time" is the SWF redesign's headline outcome…
- L697 2026-11-29: Author (discussion of 188g, SWF redesign
- L699 2026-11-29: Guru: division of labour for the SWF redesign…
- L703 2026-11-29: Guru: 204r reviewed and retired (OpenAI notes OA-20261129-01 and 02, promoted to `research/notes/`
- L705 2026-11-29: Author (188g discussion, recorded by the guru): the modelling rule for replacement
- L711 2026-11-29: Guru: briefs updated with the research
- L715 2026-11-29: Guru: repo health pass before the 188g group, at the author's request
- L728 2026-11-30: decision log restored; 188g checked
- L855 2026-12-02: 229c and 228c retired
- L859 2026-12-02: dashboard v2 (author's review)
- L873 2026-12-02: analysis of the screen and the follow-up briefs (author approved all)
- L904 2026-12-02: author's design views on the L drain; briefs 246c to 249c
- L909 2026-12-03: 237c, 239c, 241c, 242c, 244c retired
- L921 2026-12-03: author rulings: the headline for 1.1% growth quotes the range…
- L936 2026-12-04: 256c, 258c, 259c retired (PRs 46, 48)
- L956 2026-12-05: 278c retired (PR 67, `standard-checks` green on the head)
- L958 2026-12-05: 279c and 280c briefed from 278c
- L961 2026-12-05: 279c retired (PR 69; `standard-checks` 47552690223, `timing-check` job and split-equivalence 47552612844 green
- L1077 2026-12-09: Author rulings: fund calibration and the political block; brief 340c

## promise

Promise (refund promise, failure marks, never-finish share, borrowing).

- L24 2026-12-08: the spending-growth hypothesis; 321c; 317c revived (author)
- L56 2026-12-07: author rulings after 309c and 310c; briefs 313c to 318c
- L82 2026-12-07: 306c retired (PR 92)
- L93 2026-12-07: failure marks are tiers; the promise is a constraint; the model maps a space (author)
- L180 2026-11-30: 188g SWF redesign specification, ruled
- L366 2026-11-18: return model, refund rule, merges
- L411 2026-11-19: I1 and I2 restated
- L481 2026-11-22: Author: 128c merged (per-path market returns
- L508 2026-11-23: Author, 135c: (1) `revenue.py` line 146 (128c) and the refund routing in `HouseholdHook._pay` accepted: a…
- L510 2026-11-23: Author: 135c merged (OW1 a labelled marker under per-path returns
- L582 2026-11-25: Author: SWF terms and outcome (after 166c)
- L745 2026-11-30: SWF waterfall, L backstop and failure events (author's discussion with the second guru)
- L774 2026-12-01: 214c finding and ruling (household refunds)
- L780 2026-12-01: author: the household headline carries market risk
- L821 2026-12-01: author's answers on the open questions (night)
- L831 2026-12-02: 224c and 225c retired
- L863 2026-12-02: 231c retired; OpenAI dashboard review folded in; 221c part B rulings
- L938 2026-12-04: 257c, 260c, 261c, 262c, 263c, 265c, 267c retired
- L1017 2026-12-08: Author rulings: chart, descent, promise, 319c scope, spend levers, fund cap
- L1113 2026-12-09: Author: the refund promise may fail; measure the borrowing instead

## levy

Corporate levy.

- L9 2026-12-06: corporate levy rulings; briefs 300c and 301c
- L47 2026-12-07: author answers on the headline (levy default, bloc, take shape, redistribution)
- L61 2026-12-07: 309c and 310c retired (PRs 97 and 96)
- L104 2026-12-07: 301c retired (PR 86)
- L110 2026-12-07: 299c retired (PR 89)
- L152 2026-12-06: 293c corporate levy by holder tranche retired (PR 81)
- L163 2026-12-06: author rulings after 285c and 286c; briefs 293c to 295c
- L169 2026-12-06: 285c credited corporate levy sensitivity and 286c higher net effective rate retired
- L396 2026-11-19: revenue stage inputs
- L408 2026-11-19: the statistic behind 7.34
- L935 2026-12-04: author: the corporate levy is another lever
- L941 2026-12-05: 269c, 270c, 271c, 272c, 273c retired
- L942 2026-12-05: council scenario (268c) fixed: two full runs (1.1% net financial and pension
- L960 2026-12-05: author: check the corporate levy is what paper 6 says…
- L962 2026-12-05: 287c retired (PR 68; study 47547597082 on 512f3dc, read 47550110043
- L963 2026-12-05: 283r and 289r retired (notes OA-20261205-07 and -08, promoted to `research/notes/`)

## headline

Headline, threshold, benchmark, success vector, gates.

- L34 2026-12-07: keep the ambition constrained; run the headline as few times as possible (author)
- L43 2026-12-07: the political benchmark is a visible majority (author); brief 315c extended
- L53 2026-12-07: the headline gate (author asked to stay on goal)
- L144 2026-12-06: 296c beneficiary bloc retired (PR 80)
- L149 2026-12-06: transition burden in the success vector
- L316 2026-11-16: restructure of the series (013g)
- L332 2026-11-17: spoke template approved; figures framework
- L375 2026-11-18: acceptance plan approved
- L414 2026-11-20: burden metrics (053c)
- L429 2026-11-21: rulings after 103r (accounting)
- L450 2026-11-21: 110c income gap
- L456 2026-11-22: D.8 base accepted; wiring design next
- L522 2026-11-23: Author: 140c archived (both cases are on main: `safe` via ceba677 and `market` via 12956a0
- L536 2026-11-24: Author: 147c blocks 0 to 3 reviewed, not merged
- L588 2026-11-25: Author/guru: 165c merged and archived…
- L647 2026-11-28: Author: 177c budget rule: `QUICK_BUDGET_S` = 1670 s (the slowest of three runs plus 25%), gate on the 4-core…
- L653 2026-11-28: Guru: 178c merged (`run.py --parts level1,map,tornado,o1e`, default all four, `map` required
- L673 2026-11-28: Guru: 190c merged (`run.py --size rough`: 20 paths, the central point, parts level1 and map
- L794 2026-12-01: author: household headline varies market returns only, for now
- L809 2026-12-01: 217c waits for 223c, not for 221c
- L917 2026-12-03: 252c and 254c retired and merged (PRs 41, 40)
- L948 2026-12-05: author ruled on 274c (PR 62, not merged: the legacy digest moved): the new declaration settings apply to the…
- L1081 2026-12-09: 319c retired: the threshold map
- L1117 2026-12-10: Guru: 343c, 345c merged and retired; 288c S0 merged; 351c gates 288c
- L1121 2026-12-10: Guru: 344c merged and retired; 350c gates 288c; register refreshed

## effects

Effects, levers and scenario axes (household arm, paths, returns, growth, sweeps).

- L5 2026-12-06: rough-run folded into standard-checks (302c)
- L20 2026-12-08: the lever register and the presentation data contract (author)
- L28 2026-12-08: 311c and 314c retired (PRs 95 and 98)
- L70 2026-12-07: 305c and 308c retired (PRs 93 and 94)
- L76 2026-12-07: two layers: the grounded case and the effects as differences (author)
- L120 2026-12-07: 303c retired (PR 88)
- L131 2026-12-07: 302c retired (PR 85)
- L140 2026-12-06: briefs 297g, 298c, 299c; coarse-effects plan
- L197 2026-11-22: tail pension ceiling (119c), a labelled scenario
- L209 2026-11-21: parameter-map phase approved; pension wealth is in the WDT base
- L214 2026-11-21: Scenario B and the household-flow plan
- L237 2026-11-17: research inputs merged, ONS decile data read (briefs 022r to 024r)
- L255 2026-11-16: site architecture doc refreshed (brief 004)
- L260 2026-11-16: audit stage D merged (brief 001c)
- L329 2026-11-17: 012r retired
- L338 2026-11-17: author answers on the added outputs
- L356 2026-11-17: tornado, 028r, site.md approved
- L362 2026-11-18: model v3 stage C1 decisions (brief 035g; `docs/model-v3/stage-c-decisions.md`)
- L369 2026-11-18: architecture approved, return sample ends 2019
- L399 2026-11-19: base tail and identity I3
- L405 2026-11-19: closing I1
- L444 2026-11-21: scenario return ranges
- L453 2026-11-22: pension accrual on income
- L462 2026-11-22: decile mix and the debt return
- L473 2026-11-22: Author: signed off the W7 manifest amendment (`arms: [legacy]` on O3, OH1b, OH1c, OW1, OW3, OM1
- L475 2026-11-22: Author: household-arm paths and the longitudinal hypothesis
- L485 2026-11-23: Author: pension valuation basis (131r)
- L489 2026-11-23: Author: 136c merged (household vs legacy decomposition, diagnosis only)
- L491 2026-11-23: Author: first official run. (1) Household arm
- L495 2026-11-23: Author: (1) per-path GDP growth is a labelled scenario axis, a brief after 142c (JST-based, default off)
- L499 2026-11-23: Author: 145r accepted. (1) Pension withdrawal (148c range): retired stage only, % of the opening pension…
- L501 2026-11-23: Author: 137c merged (zero-unit lines restart from the year's positive saving, in `HouseholdHook._restart`
- L503 2026-11-23: Author: 146r merged and rulings
- L507 2026-11-23: Author: 057c rulings. OR1 point = share over paths, range = P10 to P90 across paths
- L516 2026-11-23: Author: 138c merged. (1) M2, M2d (and M2c, O5, O8, OS1 from them) divide by total wealth including the…
- L520 2026-11-23: Author: 150c merged (`docs/model-v3/run-cost.md`
- L532 2026-11-23: Author: speed-up plan, from a guru profile of the household arm (call overhead in many small array operations
- L534 2026-11-24: Author: 057c rounds 4 and 5 reviewed (`--size smoke|quick|final`, `--o1e-draws`, `--workers`, `--point`
- L552 2026-11-24: Author: how a move stage proves it broke nothing
- L556 2026-11-24: Author: 148c merged and archived
- L564 2026-11-24: Author: 044c R1 reviewed (1,096 files mapped, 13 review cases, nothing moved
- L578 2026-11-25: Author: 161c merged and archived…
- L602 2026-11-26: Author/guru: 164c merged and archived…
- L604 2026-11-26: Author: 168c reviewed (stages A and B merged with the workflow on `main`, draft PR 3 not to be merged)
- L606 2026-11-26: Author: 169c stop rule answered
- L610 2026-11-26: Guru: 173c merged (25 reading copies
- L612 2026-11-26: Author: 170c merged to main. Numerics path forced everywhere…
- L618 2026-11-26: Author: 172c stage B answered. The legacy arm always fails the feasibility rule…
- L634 2026-11-27: Author: both proposals accepted to keep the `quick` target under 10 minutes
- L643 2026-11-27: Author: 180c stopped after stage A (A: stop)
- L645 2026-11-28: Guru: 186c merged…
- L649 2026-11-28: Author: 171c zero tolerance absolute 1e-9 (in the quantity's own units), approved with the movement from the…
- L655 2026-11-28: Guru: 179c merged (re-profile after 151c, 154c, 186c
- L661 2026-11-28: Guru: 189c merged as a stop note, no model change
- L669 2026-11-28: Author: 183c stages B to D merged (the split run: `run.py` is plan, units, merge
- L671 2026-11-28: Guru: 152c merged (household arm: one year loop, `revenue.run_lines(..., tap=)` feeds a `burden.Tap`
- L681 2026-11-28: Guru: 192c merged as a stop/proof report…
- L683 2026-11-29: Guru: 193c merged…
- L687 2026-11-29: Author/guru: five exploration briefs from the time-savings compilation: 195c…
- L689 2026-11-29: Guru: 195c merged…
- L691 2026-11-29: Guru: 196c merged as a report…
- L719 2026-11-29: Guru: full run 46291247976 (dispatched on 7338ea5e, after 200c) finished green in 11 min 1 s wall against 12…
- L757 2026-12-01: second sweep: 215c and 218r retired; 208c reviewed, fix E3; 209c waits for the author
- L806 2026-12-01: 222c retired
- L851 2026-12-02: 227c retired (population sensitivity)
- L878 2026-12-02: full run 4 read
- L882 2026-12-02: 235c and 236r retired
- L894 2026-12-02: 240c retired
- L911 2026-12-03: 245c, 246c, 247c, 248c retired
- L943 2026-12-05: author: minimise needless repeats of long runs
- L949 2026-12-05: 274c retired (PR 62, `standard-checks` 47516733647, `timing-check` 47516683399 green)
- L951 2026-12-05: 268c retired (PR 65, `standard-checks` 47519251647
- L968 2026-12-06: 281c retired (PR 71; study 47549474117 on 07189e0, `standard-checks` green on the head)
- L970 2026-12-06: 290c retired (PR 74, `standard-checks` 47632755111 green on its head
- L985 2026-12-08: Labour-share drift stays a sweep
- L989 2026-12-08: Effects are swept on both signs
- L1001 2026-12-08: 321c retired: government spending that does not grow with GDP
- L1005 2026-12-08: 317c retired: coupled retirement
- L1045 2026-12-08: 335c finding and ruling: lines that keep their place
- L1085 2026-12-09: 338c retired: lines that keep their place

## data

Data, inputs, register and pension basis.

- L203 2026-11-21: 100r JST cash yield and holding-gain split (data design)
- L264 2026-11-16: audit stages B and C merged (brief 001c)
- L270 2026-11-16: model audit and the v3 reframe (brief 001)
- L288 2026-11-15: model folder cleanup (brief 006)
- L293 2026-11-15: docs and naming housekeeping (brief 008)
- L319 2026-11-17: briefs are split for parallel work
- L322 2026-11-17: 012r and 013g stage B merged
- L326 2026-11-17: author decisions on 012r and 013g stage B
- L335 2026-11-17: output definitions merged; stage D and research follow-ups split
- L341 2026-11-17: added outputs integrated
- L350 2026-11-17: spoke checker questions (020w)
- L372 2026-11-18: file layout
- L378 2026-11-18: model v3 build briefs approved
- L384 2026-11-18: pack hash error message (P2) and pack mappings
- L387 2026-11-18: register corrections from the source check
- L390 2026-11-19: review of the first site tooling and the UK pack
- L393 2026-11-19: base inputs
- L402 2026-11-19: I1 and I2 gap
- L417 2026-11-20: M7e
- L420 2026-11-20: check of MISSING flags in the design files
- L426 2026-11-21: stage, physical wealth and register fixes after 101r and 102r
- L432 2026-11-21: I-D4b refit, adult age, I-W3 citations
- L435 2026-11-21: I-D4b refitted; I-D4c to follow
- L441 2026-11-21: settlement ruling replaced
- L447 2026-11-21: first cell run inputs
- L459 2026-11-22: kernel wiring design rulings (112r)
- L469 2026-11-22: Author: tail-line pension. The 118c account table showed RL1 to RL3 unable to pay in year 69 because they…
- L471 2026-11-22: Author: review of 119c. I-D1l stays an opening-stock allocation assumption (starting stock only
- L497 2026-11-23: Guru, at the author's request: briefs 141c to 144c retired unstarted and replaced by research briefs 145r and…
- L528 2026-11-23: Author: medium-term order. (1) 057c and the first official run
- L540 2026-11-24: Author: 147c merged and archived
- L550 2026-11-24: Author: 009c and 044c combined, then split into briefs: 009c (R0 retire `model_v1`, `model_v2`, `audit_d0`
- L562 2026-11-24: Author: 009c merged and archived
- L576 2026-11-25: Author: 160c merged and archived (306 files moved to `data/`, `literature/`, `research/`
- L594 2026-11-25: Author: 162c merged and archived…
- L608 2026-11-26: Guru: first GitHub Actions run (45803742165, main, before the pins) read
- L637 2026-11-27: Author: C1 limits to be set from measured noise, not guessed
- L679 2026-11-28: Guru: 181c merged as the provisional baseline, not the first official run
- L695 2026-11-29: Guru: 203c done: the full split run at final size on main (66b851b2
- L739 2026-11-30: Guru: 207c reviewed and retired under the author's rulings…
- L743 2026-11-30: Guru: after the lane plan fix, `fast` failed at the tripwire (run 46494754092): the register hash pin was…
- L764 2026-12-01: author's answers: 209c, E1, running cost
- L931 2026-12-04: correction (author): the bounds to relax are the wealth-tax equivalent and income-tax equivalent…
- L944 2026-12-05: author agreed GitHub adoptions for 275c (Part A3): opt-in long runs with a [run] marker, reusable study and…
- L965 2026-12-05: 280c stage 0 merged (PR 70, results only, `standard-checks` green)
- L971 2026-12-06: 291c retired (PR 73, `standard-checks` 47614304325 green on its head)
- L972 2026-12-06: sessions carry on through a brief's stages and stop only when the next step needs the output of a run just…
- L997 2026-12-08: 315c retired: decile incidence and `maj50`
- L1033 2026-12-08: 319c waits on D1 to D3 data (337r)
- L1089 2026-12-09: Author ruling: external wealth anchor (341c); OpenAI notes 2026-12-09 recorded; 342c

## runs

Runs, speed-up, checks and outputs (CI, tolerances, dashboard, tables).

- L186 2026-11-27: 176c speed-up bench and the rules every speed-up follows
- L225 2026-11-20: after the output-group briefs (085c to 088c, 090c; 093r)
- L283 2026-11-15: output and CI hygiene (brief 003)
- L344 2026-11-17: shortcodes, concentration output dropped, stage D accepted
- L353 2026-11-17: ledger in shortcodes (025w), navigation (021s)
- L465 2026-11-22: W4 merged; W5 split
- L526 2026-11-23: Author: first official run scope for O1e
- L542 2026-11-24: Author: 148c code goes in a new `runner/flow_switches.py` (budget 200), since `switches.py` is 195 of 200…
- L590 2026-11-25: Author: if it can be done safely, skip the stage briefs 162c, 163c and 164c
- L592 2026-11-25: Author: 167c dropped before it started
- L620 2026-11-26: Author: speed-up goals and order (planning, no brief yet)
- L628 2026-11-27: Author: 182c design merged (`results/182c-split-run/design.md`)
- L632 2026-11-27: Author: an OpenAI agent joins as a notes-only collaborator
- L641 2026-11-27: Guru: 183c stage A merged (`model/model_v3/out/split.py` 133 lines and `test_split.py` 17 tests
- L651 2026-11-28: Guru: 171c merged (zero tolerance, absolute 1e-9, `kernel.neg`, `kernel.pos`, `ZERO_TOL`
- L663 2026-11-28: Author: 187c rulings: O4a P10 and P90 (constant in every seed) get a floor of 1e-9, the 171c zero tolerance,…
- L667 2026-11-28: Author: 153c closed unmerged (bar of 2x not met: Illinois 1.44x at quick, 1.05x with draws
- L713 2026-11-29: Guru: 200c reviewed and retired (merged by its agent under the AGENTS.md auto-merge rule
- L737 2026-11-30: Guru: 212c reviewed and retired
- L789 2026-12-01: 219c retired; 216c ready
- L827 2026-12-02: dashboard and population
- L939 2026-12-04: author accepted the guru recommendation for 267c: `declaration_runs` takes consumption, the verification…
- L940 2026-12-04: friction log triaged (19 archived, 3 open)
- L966 2026-12-05: every brief has Stages, each ending in a push
- L973 2026-12-06: 282c retired (PR 75, `standard-checks` 47639181551 green on its head
- L975 2026-12-06: 284c retired (PR 76; `standard-checks` 47642664149 green on its head with suites, model suite and tripwire run

## repo

Repository, layout, site and papers.

- L278 2026-11-15: model folders renamed (brief 010)
- L298 2026-11-15: repo triage (brief 002)
- L303 2026-11-15: tools and skills cleanup (brief 005)
- L308 2026-11-15: agent scaffold
- L557 2026-11-24: Author: 057c paused for the repository tidy
- L560 2026-11-24: Code (009c): the legacy models are removed from the tree (model_v1, model_v2, audit_d0), kept in git history
- L566 2026-11-24: Author: 044c R1 round 2 merged (the brief stays open as the programme's umbrella)
- L600 2026-11-26: Author: (1) the O8 cell marker is renamed `reform_not_defined`…
- L630 2026-11-27: Guru: 184c merged. The lane plan (`project/lane-plan.html`) and the STATUS agent table are generated from the…
- L798 2026-12-01: 222c reviewed and sent back

## research

Research notes and evidence.

- L709 2026-11-29: Guru: 205r reviewed and retired (OpenAI notes OA-20261129-07 and 09 promoted to `research/notes/`
- L741 2026-11-30: Guru: not decided. 208c is on its branch
- L977 2026-12-08: Research briefs for the evidence gaps (322r to 332r)
- L981 2026-12-08: Research briefs 322r to 332r done: what the evidence supports
- L1013 2026-12-08: OpenAI notes 12 to 15 recorded

## process

Process (assignments, lanes, briefs written and released).

- L99 2026-12-07: briefs 305c, 306c, 307c written; all agents available
- L127 2026-12-07: 299c released, 303c written
- L174 2026-12-06: 280c route dust in `assess`, relative 1e-12 adopted
- L347 2026-11-17: four calls
- L359 2026-11-17: order.md approved, restructure plan complete
- L423 2026-11-20: M7e dropped; the alpha 1.1 claim retracted
- L438 2026-11-21: 104r rulings; build starts
- L514 2026-11-23: Author: 149c merged (`docs/model-v3/death-phases.md`
- L544 2026-11-24: Author: 009c then 044c start after 057c and 148c have merged, on Agent 3, with no other branch open…
- L546 2026-11-24: Author: 044c rewritten. Rulings: the model keeps the import name (`model/model_v3`, no package rename)
- L548 2026-11-24: Author: 044c rewritten again (supersedes the earlier 2026-11-24 entry)
- L554 2026-11-24: Author: lane change. 148c moves to Agent 4 at session 0
- L559 2026-11-24: Author: Agent 2 takes 009c, then the 044c inventory (R1)
- L568 2026-11-24: Author: a rehearsal of the whole move on a scratch worktree (Agent 2, no new brief): apply the full map, then…
- L570 2026-11-24: Author: the rehearsal is skipped (Agent 2 ran out of tokens and pushed nothing
- L572 2026-11-24: Author: the rehearsal is back on, as brief 165c for Agent 6…
- L598 2026-11-25: Author: 057c rulings. (O8) A target that is not met is recorded with the marker `target_not_met`…
- L614 2026-11-26: Author (answers on the 173c and 174r follow-ups): (1) `public_expenditure.csv` is used: `runner.py` reads its…
- L616 2026-11-26: Guru: 175r reviewed and retired with 174r
- L657 2026-11-28: Author: signs the O1e root tolerance rule (within 2 x tol = 1e-2): 153c released, to Agent 2
- L659 2026-11-28: Author: 190c: named outputs as proposed (headlines, O1f, O2b, O2c, F1 closure share, replacement time)
- L701 2026-11-29: Guru: lanes reassigned at the author's word: Agent 6 is on 200c (was Agent 2)
- L707 2026-11-29: Guru: 206r reviewed and retired (research notes and scripts only, no model change
- L717 2026-11-29: Guru: 210r reviewed and retired (Agent 4
- L721 2026-11-29: Guru: the author released 188g…
- L723 2026-11-30: sweep, 211c retired, 188g to Agent 2
- L733 2026-11-30: lanes for the code group and 212c
- L752 2026-12-01: 213c reviewed and retired; 208c released
- L769 2026-12-01: 208c and 220c retired; 209c released
- L783 2026-12-01: 209c and 214c retired; 222c written
- L802 2026-12-01: 221c part A accepted; 223c written; 216c sent back
- L812 2026-12-01: 216c retired; 217c released for the legacy arm
- L817 2026-12-01: 223c retired; 221c part B and 217c (both arms) released
- L836 2026-12-02: 226r retired; 227c released
- L841 2026-12-02: provisional dashboard briefed
- L844 2026-12-02: 217c retired; 229c written; 228c on the full data
- L868 2026-12-02: 230c, 233c, 234c retired
- L888 2026-12-02: run sequence rule; 243c default; briefs assigned
- L899 2026-12-02: 238c retired
- L915 2026-12-03: 251c to 254c written (author agreed): headline cases 50% and 85% run directly
- L919 2026-12-03: 253c moved from agent 4 to agent 6 (agent 4 low on tokens)
- L923 2026-12-03: 251c and 253c retired and merged (PRs 43, 42
- L925 2026-12-03: P14a to P14d adopted into the metric register as proposed by 240c (author agreed)
- L946 2026-12-05: author: guru works by pull request after the ruleset import
- L947 2026-12-05: 275c retired. Not exercised yet: auto-merge, reusable workflows, lane-plan.yml
- L954 2026-12-05: author: no branch ruleset for now (this replaces the earlier import and guru-by-pull-request rulings)
- L959 2026-12-05: author: the WFR gets an extension and the dashboard is refreshed
- L964 2026-12-05: agent 4 out of tokens. 281c to agent 2 (handover in the brief: the rerun 47549474117 is green, not read),…
- L967 2026-12-05: 281c and 290c back on agent 4 (author)
- L1009 2026-12-08: Agents assigned
- L1021 2026-12-08: More author rulings
- L1025 2026-12-08: Hand-picked point draft
- L1029 2026-12-08: Point values confirmed
- L1037 2026-12-08: 337r reassigned to agent 2
- L1041 2026-12-08: 333c and 334c retired
- L1049 2026-12-08: 313c, 335c and 337r retired; assignments
- L1053 2026-12-08: Assignments changed by the author
- L1057 2026-12-09: 316c retired; 339c and 319c code merged
- L1061 2026-12-09: 319c to agent 5
- L1065 2026-12-09: Assignments
- L1069 2026-12-09: 318c and 336c retired
- L1073 2026-12-09: 288c: agent 5 sets up the branch; the run waits
- L1093 2026-12-09: Author: 320c stays with agent 3; 288c purpose and pre-release audit; capital allocation is stage two
- L1097 2026-12-09: Guru: secondary briefs 343c to 348c written, all hold
- L1101 2026-12-09: Guru: 320c, 339c, 340c merged and retired; 349c proposed
- L1105 2026-12-09: Author: 349c gates 288c; assignments
- L1109 2026-12-09: Guru: 349c merged and retired; 350c proposed; secondary briefs released
- L1125 2026-12-10: secondary briefs released to the free agents: 348c (papers against the record) to agent 4, 347c…

## Proposal for `STATUS.md` (S2, waits for the guru's agreement)

`STATUS.md` is 306 lines, of which 262 (lines 30 to 291) are the "Recently done" log, about 20 dated sections back to 2026-11-19. Proposed split, by section:

| Section (lines) | Proposal |
|---|---|
| Header and "Where the project is" (1 to 7) | keep; refresh the "Last updated" line (it still says 2026-12-06) |
| "Agents" table (8 to 24, generated between `<!-- agents:start -->` and `<!-- agents:end -->`) | keep; `build_lane_plan.py` writes it |
| "Runs started (not waited for)" (25 to 29) | keep the unread runs; the "Read:" line and the 2026-12-06 item are history, move them |
| "Recently done" (30 to 291) | keep the entries from 2026-12-08 to today (15 bullets, lines 30 to 45); move everything older (2026-12-07 and before, lines 46 to 291) to `project/status-archive.md`, same wording, same order, under the heading "Recently done, until 2026-12-07" |
| "Open findings" (292 to 294) | keep |
| "Waiting on the author" (295 to 306) | keep |

If agreed, S2 moves the text unchanged (no entry lost, checked by a line count before and after), puts a one-line pointer to `status-archive.md` under "Recently done", and runs `check_agent_docs.py` and `build_lane_plan.py --check`. `decisions.md` is not touched either way.
