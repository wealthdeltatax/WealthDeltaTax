# Assessment windows (446c)

The lever `assessment_window` turns on VAL §3.2: a household elects one window of 1, 2, 3, 5 or 7 years for its whole portfolio, and formal assessment and settlement come at the window's end. Off (the default) is annual assessment, every number as before (a test compares the runs byte for byte). Code: `core/window.py`; it is called from both walks of `core/revenue.py` (`run_lines` and `_walk_batched`) at the point where each line's yearly payment is sorted into tax and refund. Household arm only: the legacy arm raises.

## What the lever does

The kernel keeps its annual year: the wealth path, the basis, the rate read each year and the burden's line flows (`tap`) are the annual ones (ruling W2, a labelled approximation: the deferral does not feed back into the household's balance sheet). Only the CASH of the year changes: a line's payment `pt` (+ tax, - refund) is replaced by zero inside its window and by the settlement at its end. The fund therefore sees gross receipts and gross refunds on the window's dates.

Per line, an unpaid balance `b <- b (1 + rd) + pt` each year (the deferral charge, symmetric: a deferred refund grows by the same rate). At the window's end:

| `window_base` | settlement |
|---|---|
| `overlay` | `b` (the yearly payments' sum and the deferral: timing only, the equivalence claim) |
| `delta` | `b + rate_end x (sum of the window's deltas) - (sum of the window's yearly L)`, floored at minus the window's gross flows: the window's net delta at the rate read once, at its end (the paper's reading). Credited pounds are taken as value (q = 1). On a flat schedule it equals `overlay` |

then the flexibility levy `phi1 x (n - 1)` on a positive settlement (phi(1) = 0). A line with n = 1 settles every year and is untouched bit for bit. A death closes the line's window in its own year (the memo `due` and `owed` are zero after) and the heir's window starts the year after. Route D is not windowed: the kernel settles D at realisation (`death_D`).

## Levers (all in `levers.json`; with `assessment_window` on, the four marked * are needed, no default)

| Key | Values |
|---|---|
| `assessment_window` | `off`, `n1`, `n2`, `n3`, `n5`, `n7` (one length), `even` (a fifth each), `short` (60% annual), `long` (60% seven years) |
| `window_shares` | `off`, or with `assessment_window: shares` a map over `sync2`, `stagger2`, ... `sync7`, `stagger7` (483c, below) |
| `window_base` * | `overlay`, `delta` |
| `window_stagger` * (off with `shares`) | `sync` (every window starts in year 1 and ends with its length's multiples), `stagger` (the lines of a length spread evenly over its phases) |
| `window_deferral` * | percent a year real, at or above 0 (the study sweeps 0, 1, 2 = the safe return) |
| `window_levy` * | phi1, percent of a positive settlement per year beyond the first, at or above 0 (0, 0.25, 0.5) |
| `window_select` | `even` (default: lengths dealt over the lines by a golden-ratio sequence, uncorrelated with wealth) or `volatile` (annual for 5 years, then the most volatile lines, by the std of delta over wealth within each block, take the longest windows of the mix: adverse selection, a labelled switch) |

The premium is not calibrated (VAL §8: a Governing Council parameter once election data exist) and the model recommends none.

## The share vector (483c)

`assessment_window: shares` takes the mix from `window_shares`: the share of lines with each length 2, 3, 5, 7, synchronised or staggered; annual lines are the remainder. A vector equal to a named mix with its stagger reproduces it to the digit (a test). The sweep axes are read off the vector (`window.axes`): mean length over all lines, synchronised share, staggered share. Three axes do not fix eight shares: a study states the vector it ran. The six points of 479c's design (section 3.1) are named mixes: W0 `n1`, W1 `short` stagger, W2 `even` stagger, W3 `long` stagger, W4 `long` sync, W5 `n2` sync.

**Limits.** Windows settle cash only: the wealth path does not feel the deferral (gap G10, ruling W2). Shares are dealt over the household lines (types are by line, the same in every phase and path), so a share is met in whole lines of 14 and not weighted by adults or wealth. Under `window_select: volatile` the vector's order puts the more volatile of two lines of one length on the staggered one.

## Memo lines (billions of pounds a year, in the `run_lines` output when the lever is on)

`win_prem_in` (the premium paid: deferral on a positive balance and the levy, a receipt), `win_prem_out` (the deferral adjustment on a refund balance, negative), `win_due` (unpaid positive balances after the year: receipts delayed), `win_owed` (unpaid refund balances, as a positive number: the accrued refund liability). The cash is already in `tax` and `refund`. The accounting identity of `run_lines` is not reconciled to the assessed series while windows are open: the open balance at the horizon is `win_due - win_owed` in its last row.

## Not modelled, stated

The deferral's effect on the household's own balance sheet (W2); the rolling-average delta of VAL's glossary; Route C's in-kind settlement date (it follows the line's payment); the election's switching and minimum period (the election is fixed for the run); any behavioural choice of window except the labelled `volatile` switch.
