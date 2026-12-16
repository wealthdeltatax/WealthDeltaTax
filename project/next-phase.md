# Next phase: what the model should show after run 9 (2026-12-14)

Status: plan, held. Staged after 407c, which itself waits for every open brief (399c, 400c, 402r) to finish. The author is not in a rush; run 10 is provisional and will grow. Model focus only: political and practical implementation is a separate problem, mostly solved.

## The reading so far
- The proactive council turns failure into slowness: breach ends in every run 9 cell to x 70; the nine and the six are slow.
- The six flatten at about 22 to 25 years (pace floor); no cell reaches 20.
- The fund return (fixed 4.74% on a fund of 18 to 31 times GDP) is the weakest assumption.
- The schedule curve is a strong lever.
- The author thinks run 9 is not fully read.

## Briefs, in order (all hold, Needs 407c)
| Brief | What |
|---|---|
| 408c | A second reading of run 9 (no run) |
| 409c | What limits the nine; a two-phase council |
| 410c | Required taxes that fall as a share of GDP: swept by channel (author's hypothesis) |
| 411c | Corporate levy `with_retirement` coupling and the company burden |
| 412c | A temporary levy top-up as a council instrument |
| 413c | The fund return and the asset base |
| 414w | The findings digest refreshed |
| 415c | Run 10, provisional viability map |

## The two ideas from 2026-12-14
- Spending side (410c): the identity L/GDP ≈ (D − take)/(r − g) means a lower required tax D and a higher r − g are the same lever. 321c found the six are pace-floor bound, so expect only the nine's tail and the breach tails to move.
- Corporate levy (411c, 412c): the levy is a pass-through for native holders, so the burden depends on corporation tax being retired alongside it. As a shortfall instrument it pays nothing in loss years, which are probably the shortfall years.

## Audit before the papers (author, 2026-12-14; held, run late)
Right before the author is ready to write papers. No source of truth: the author judges each inconsistency.
| Brief | What |
|---|---|
| 416r | Source confirmation: a claim ledger, fetched snapshots, quote and number matching, blind re-check, planted-error canaries, failures made obvious |
| 417c | The author explains the WDT in plain English (agent reads no code first), then the spirit is compared with the code |
| 418c | What each brief instructed and reported done, against the code at main, with the supersession chain; runs in parallel with 417c |

## Before run 10: the sanity checks (author, 2026-12-16; proposed, not yet briefed)
Run 9 was preceded by a base check (389c rebase, 390c household wealth base, 394c provenance, 395r source re-read, predictions written first). The same kind of pass before run 10, run late and read by the author:
1. **The base reproduces itself.** The neutral cell gives 212 and 184 (post-389c); a stored run 9 cell reproduces on main; every report names the tree it ran on (423c).
2. **Every parameter has a source or a reason** (416r: the claim ledger, snapshots, quote and number matching, canaries); the fund-size sources (OA-20261215-01) and 413c's B0 definitions included.
3. **The spirit against the code** (417c) and **each brief's instructions against the code** (418c), the author judging every difference.
4. **Fund size and lien settled:** 426c merged and its rule chosen as an arm; 425c's switch ruled on (default or not); the threshold index three-way switch in.
5. **Tests and pins fresh:** all lever smoke entries, the tripwire, budgets, the byte-equality tests, the 20-path numbers (re-pinned only on the author's word); dead metadata (`schedule_family`, `threshold_basis`) removed; the `n_one` range check in `replacement.check()`.
6. **Predictions committed first**, each naming its measure and axis (392c); three seeds; per-path council and shape outputs stored; the plan sized by an S1 and approved by the guru; one part dispatched and read before the others.
7. **Housekeeping:** stale branches removed (the author, by hand), STATUS, lane plan and decisions current, friction log triaged.

