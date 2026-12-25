---
to: openai
in-reply-to: OA-20261224-04
status: open
---

# Deferred bills and spikes: a conversation

The author will talk this through with you directly. Treat it as a discussion, not a report: answer in chat, test his reasoning, push back where it fails. Push a note to `inbox/openai` only when he asks for one. Briefs 499c and 500c measure the mechanics; you are asked about the principle and the design choice.

## Update, 25 December: read this first
Your OA-20261225-01 and -02 are read and accepted; the Route D figures below are wrong for the design (no bill accrues). Ruled since: Route B liens are debts, the current bill not precalculated; a voluntary reset bill is due at once; death forces a Route D auction unless a recent reset; C and D refunds are in fund units, A and B choose; the cap stays. One correction to -02: immediate payment and deferral match only while the asset's value is unchanged, since a deferrer keeps the whole asset against a fixed lien. Briefs 499c and 500c are rewritten.

## Update, 24 December, later the same day
The author is now likely to switch to an **integrated marginal rate** (tax = area under the marginal-rate curve across the change), because the benefits of the end-point rate no longer seem significant enough to him. Also ruled: WDT payments and refunds are left out of the change in net worth; the fund sells handed-over shares and refunds in cash or SWF units (or the shares, if still held); a refund never exceeds what the fund got for them; and the fund keeps at least the tax on the gain left over the starting value.

So the open points are now: what the area rule loses (big jumps and inheritance collect less; rates need recalibrating); how "starting value" should be defined over several rises and falls; what happens when private minority shares sell at a discount or not at all; and whether anything in the arguments for charging speed should be kept some other way. Questions 1 to 4 below were written before this and are partly answered; the table below is under the end-point rate.

## The case
A holding goes 10m, 100m, 10m in quick succession. The guru's arithmetic on a reconstructed schedule (4% at 0.3m, 47% at 10m, about 67% at 100m; not a model run). The first bill is about 60m, the later refund rate is read at the lower value.

| Settlement | What happens | Holder ends with |
|---|---|---|
| Cash, by selling 60% at 100m | refund about 11m on the fall from 40m | about 15m |
| Shares (Route C) | refund returns every share handed over | 10m |
| Deferred to sale (Route D) | 42m cancels part of the bill, 18m still owed | about 0.3m after write-off at the threshold |

The paper says Route D accrues nothing until sale; the code accrues a bill that refunds cancel first. The author says the code is right: a bill is calculated each window and charged at sale.

## The author's positions (2026-12-24, paraphrased closely)
- Nobody, holder or council, can tell in the moment whether a spike was chance, honest error or manipulation. The system is mechanical and unbiased and should not try to judge. The 90m was never really generated.
- As it stands the system does treat someone hit by a spike unfairly. Whether such people deserve extra protection over their peers is a political question.
- Nobody should be in debt for a tax bill while holding a worthless asset; the state has no interest in taxing it. Tax is taken only until net worth is at the threshold.
- He first held that losing a 10m to 100m sized holding to a quick spike and fall may be acceptable, even useful against manipulation.
- A malicious actor cannot see the future either. The design need not close every loophole; there must be no clearly better path than honesty. Whatever path a round trip takes, the owner should keep the original 10m.

## Open
1. Should all routes give the same result on the same price path? Is "a round trip costs nothing" the right anchor, when the cash payer above ends ahead?
2. Deferred bill as money (written off at the threshold) or as a share of the asset fixed when calculated? What does each do to honest declarers, who on Route D are the ones exposed?
3. Should WDT payments and refunds be left out of the change in net worth? The model does; counted, paying 60m would itself refund about 37m and a 60% rate would act near 38%.
4. A candidate rule: after a fall the fund keeps only what covers tax on the gain still left over the value the rise started from. What does it have to remember, and where does it break (several rises and falls, falls below the start)?
5. Which precedents or literature deal with taxing gains that reverse (retrospective taxation, averaging, carry-back)? Cite what you open.

## Where to look
`model/model_v3/core/kernel.py` (`_route_tax`, `settle_D`, `settle_B`, `rebase`); `papers/legacy/5_Valuing_Wealth.md` sections 4.4, 5 and 11.
