# Inbox index

One row per note from the OpenAI agent. Written by the guru. Outcomes: `promoted`, `recorded`, `answered`, `archived`; `new` until read.

| id | type | question | outcome | where it went |
|---|---|---|---|---|
| OA-20261127-01 | web-research | Fund-size caps and release of excess | promoted | `research/notes/OA-20261127-01-fund-caps-and-excess-release.md`; spot-checked FDIC DRR (2%, minimum 1.35%, dividend threshold 1.5%, no upper limit) and Alberta (C$32.0bn at 31 March 2026, plan C$250bn by 2050, income retained unless Treasury Board authorises) against the pages |
| OA-20261127-02 | web-research | Reserves sized against outflows | promoted | `research/notes/OA-20261127-02-reserve-sizing-and-outflow-cover.md`; FDIC 2020 ratio 1.30% and the restoration plan confirmed |
| OA-20261127-03 | web-research | Drawdown rules; protection and failure | promoted | `research/notes/OA-20261127-03-drawdown-smoothing-and-protection.md`; sources not spot-checked beyond those shared with 01 |
| OA-20261127-04 | discussion | Change report for 185r | archived | stays in `project/inbox/from-openai/` |
| OA-20261128-01 | discussion | Is the OpenAI workflow coherent? | promoted | stays in `project/inbox/from-openai/`; checked against `agent-openai.md` and `openai-session-start.md` (two read orders, confirmed); fixed: `agent-openai.md` points to the session-start card, and the card says a chat task comes before a ready brief |
| OA-20261128-02 | performance-review | Further speed-up opportunities | recorded | `research/notes/OA-20261128-02-speedup-opportunities.md`; its lead point (share the household year loop, 152c) was measured the same day by Agent 5: 1.7x on `core_run`; ideas B (allocation overhead), C (chunk and worker balance) and D (shared derived masks) are held until 189c's stop note and 152c merge show a residual; no float32 or compiled rewrite, as already ruled |
| OA-20261129-01 | web-research | Schedules of real tax cuts (204r) | promoted | `research/notes/OA-20261129-01-tax-cut-schedules.md` (with the erratum line); spot-check by the guru from his own knowledge, not re-fetched: UK corporation tax 30 to 19% (2008 to 2017), Ireland 32 to 12.5% (1998 to 2003), Canada GST 7 to 5% (2006, 2008), Estonia 26 to 21% (2005 to 2008, 2009 step suspended), Japan 34.62 to 29.74%, North Carolina 4.99 to 3.99%, UK employee NIC 12 to 8% (2024) all match; the costings and the Sweden, Kansas and Australia details are unverified |
| OA-20261129-02 | web-research | Funding, pauses, reversals, council control (204r) | promoted | `research/notes/OA-20261129-02-funding-triggers-and-stakeholders.md`; no precedent found for a council drawing down a fund to retire taxes in sequence; sources not spot-checked |
| OA-20261129-03 | discussion | Branch state under 204r | archived | stays in `project/inbox/from-openai/` (the inbox branch had diverged from main; no action) |
| OA-20261129-04 | discussion | Erratum: eleven episodes, eight jurisdictions | archived | applied as a line in the promoted note |
| OA-20261129-01-full-run-time-projection | performance-review | Full-run time projection | recorded | superseded by the measured run (203c): 12 min 25 s split wall, 6,986 job seconds; the 17,600 to 18,600 projection was a work figure and held in order of magnitude (actual lower) |
| OA-20261129-05 | web-research | Annual volatility, first draft (205r) | archived | superseded by OA-20261129-07; stays in `project/inbox/from-openai/` |
| OA-20261129-06 | web-research | Wealth-receipts link, first draft (205r) | archived | superseded by OA-20261129-09; stays in `project/inbox/from-openai/` |
| OA-20261129-07 | web-research | Volatility of wealth-based receipts (205r) | promoted | `research/notes/OA-20261129-07-annual-volatility-revised.md`; sources not spot-checked; France ISF 2008-09 fall and the Spain 2008-11 zero-tax period agree with the guru's own knowledge |
| OA-20261129-08 | discussion | Branch state, 205r | archived | superseded by OA-20261129-10 |
| OA-20261129-09 | web-research | Wealth stock and receipts, valuation, refunds (205r) | promoted | `research/notes/OA-20261129-09-wealth-receipts-link-revised.md`; sources not spot-checked |
| OA-20261129-10 | discussion | Final 205r handoff | archived | stays in `project/inbox/from-openai/` (the inbox branch has diverged from main; the guru copies notes, never merges it) |
| OA-20261130-01 | performance-review | Speed-up data review | recorded | stays in `project/inbox/from-openai/`; its open point (compare run 46291247976) is closed by 212c; the figures were not rechecked |
| OA-20261130-02 | discussion | Assessment of the SWF design | recorded | stays in `project/inbox/from-openai/`; written before notes 03 and 04, which withdraw its view that L never pays refunds |
| OA-20261130-03 | discussion | 188g clarifications: reserve hierarchy, sizing, release, A | held for the author | records chat statements the guru did not see; conflicts with spec sections 3 to 5; no change made |
| OA-20261130-04 | discussion | Reserve waterfall: L backs up refunds | held for the author | conflicts with spec sections 3 and 4 and the 207c ruling 7.1; asked in 208c |
| OA-20261130-05 | discussion | Cash or fund-unit refunds | archived | superseded by 06 |
| OA-20261130-06 | discussion | Cash or unit refunds with the reserve rules | held for the author | new design element, in no spec; the two spec quotes checked and correct |
| OA-20261130-07 | decision-clarification | When the cash or unit split is chosen | held for the author | as 06; pushed to `main` (1349b3a), against `agent-openai.md`; its label "Author ruling" is not a ruling in the decision log |
| OA-20261130-08 | discussion | Annual assessment and settlement cycle | held for the author | new design element, in no spec |
| OA-20261130-09 | web-research | What the fund costs to run (218r) | promoted | stays in `project/inbox/from-openai/`; guru checked the four GOV and GOV.B quotes against `papers/legacy/` (all present; a search of GOV.A found no further cost figure) and NBIM's 2025 cost on the web page (4 basis points, consistent with 3.9); the NZ, Alaska, Somerset and FDIC figures were not rechecked; the 5 / 20 / 55 basis point range is labelled a guess |
| OA-20261201-01 | performance-review | Speed-up final assessment | recorded | filed on main as `project/inbox/from-openai/` copy not needed; facts match the ledger (final split run 64 min to 12 min 25 s, then 10 min 57 s; quick loop target not shown); superseded in part by full run 4 (23 min with market paths) |
| OA-20261201-02 | discussion | Review of the SWF redesign state | recorded | most points overtaken (213c to 221c, 217c, 233c done); two still open: the held cash-or-unit and annual-cycle clarifications (OA-20261130-06 to 08, with the author) and whether fund returns are gross or net of costs before o is charged (double count risk) |
| OA-20261202-01 (dashboard) | discussion | Dashboard v2 visualisation review | promoted | `research/notes/OA-20261202-01b-dashboard-v2-visualisation-review.md`; folded into 230c (retired) |
| OA-20261202-01 (population) | web-research | UK adult population evidence (226r) | promoted | `research/notes/226r-uk-adult-population-evidence.md` |
| OA-20261202-02 | decision | Model run sequence | applied (changed) | `research/notes/OA-20261202-02-model-run-sequence.md`; the author's rule differs in detail (rough before the push; quick and speed started, not waited for; the guru does not wait either); written into `AGENTS.md` Tests rules 2 and 4, `agent-code.md`, `agent-guru.md` |
| OA-20261202-03 | web-research | UK wealth over GDP (236r) | promoted | `research/notes/OA-20261202-03-uk-wealth-gdp-evidence.md`; cases 0%, 1.1%, 2.1% a year for 237c |
| OA-20261202-04 | hypothesis | Further L-drain hypotheses | promoted | `research/notes/OA-20261202-04-l-reserve-behaviour-hypotheses.md`; brief 244c |

