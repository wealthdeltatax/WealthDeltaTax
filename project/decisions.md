# Decisions digest

One entry per finished brief or settled question, at most 8 lines each. Newest first. Maintained by the guru.

## 2026-11-30: 188g SWF redesign specification, ruled
- `model-specs/swf-redesign.md`: A (current receipts, trailing mean with window w, or mean refund), short reserve as a multiple of A or of a stress-year refund (months of outflow is the same option rescaled), long reserve with a smoothed pause test, cap at (s + l) A with release of the excess, one percentage rule for all taxes with a cash bound, pause below p and resume above r, the retired-tax switch per tax (eta grid, sign evidence only), outcomes (replacement time headline), a report-only realism check.
- Author rulings: the feasibility rule stands (F1 at least 75%, M2 short at most 2.0, M4a short at least 0) as a secondary check, not a gate; the step is a fixed share of the original a year (not of the remaining tax). The author's example figures are guesses: no test or target relies on them.
- Guru proposals, not yet overruled: A as a 5-year trailing mean; pause 0.75 of the long target, resume 1.0, no maximum pause; cuts only while the short reserve is at target; the state starts paused so the fill is the first pause; fixed GDP share for corporation tax, business rates, council tax and VAT.
- Cap and release: no novelty claim (210r); precedents are for the destination of the excess. A council of taxpayers choosing the order is novel: no precedent. F1 now measures long-reserve exhaustion, not cut speed. Briefs 207c to 209c rewritten and on hold until the author starts the code group.

## 2026-11-30: sweep, 211c retired, 188g to Agent 2
- Guru: 211c reviewed and retired (merged by its agent; Actions run 46293482533 on 90d84ab: fast and speed passed). Rerun here: `project` 40 and `tools` 18 passed, `check_agent_docs.py` exit 0, `conventions.md` 103 lines with no legacy names, tripwire PASS on a full clone, its one-line message in a shallow one. `archive/` added to the overview map and README.
- Author: 188g goes to Agent 2 (it was Agent 1's). No `brief/188` branch yet. 207c to 209c stay on hold until the specification is written.
- Open: `architecture.md` 5.1 omits four modules the layer test lists (211c follow-up); run 46291247976 outputs not compared with run 2 (artifact download blocked from the guru's sandbox); `brief/101-parameter-map-flows` got a commit on 2026-11-29 although 101r was retired on 2026-11-21: not merged, for the author.
