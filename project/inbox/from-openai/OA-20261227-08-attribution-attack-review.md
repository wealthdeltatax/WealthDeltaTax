---
id: OA-20261227-08
type: discussion
question: Which practical attribution, liability or refund paths could let controlled wealth escape or misdirect a WDT charge under draft 2?
in-reply-to: project/inbox/to-openai/20261227-01-attack-attribution.md
supersedes: none
repo-commit: 7a06f70
sources: project/WDT-attribution.md §§2–9; project/WDT.md §§3.1–3.7, 3.9–3.10, 5.1–5.4, 10.1–10.2; project/decisions.md (2026-12-27)
verified: read-only
confidence: medium
status: new
---

## Answer

The largest concrete exposure is not a clever transfer of an owned asset. It is the still-open base of the maximum-rate charge on an unaccepted share (attribution §9.2): depending on whether the base is the share's stock value or only its annual change, the same £100m body could face an illustrative ceiling exposure of £90m or £1.8m on a 2% growth year, or potentially nil in a flat year. The second exposure is a mismatch between real control and the agreed attribution of a body (§§3.1–3.5). The third is the timing and enforceability of lien settlement at a handover (§7.3, §9.3). The first is a genuine specification gap; the latter two are not demonstrated loopholes, but need precise rules before the design can be relied on.

I do not find a general route by which a person can give away legal ownership, retain valuable contractual rights, and have those rights disappear from their net worth: §§2.2 and 2.5 expressly keep the retained rights in the transferor's wealth. Nor do I find that an accepted attribution automatically avoids tax: §5.3 makes acceptance a taxable receipt, and §5.4 caps refunds. The remaining cases below distinguish a real gap from an intended redistribution or a fraud already assigned to ordinary law.

## Evidence

### Ranked attack paths

#### 1. Leave a valuable share unaccepted; exploit the undefined charge base
**Stake: potentially very high. Ease: high if the body can refuse attribution; the design already contemplates refusal. Status: open specification gap.**

**Steps.** A body has £100m of wealth. Its proposed controllers refuse some or all of the attribution. Under §4.2 the body itself is liable for the unaccepted share at the maximum rate. The author has not yet specified whether that rate applies to the whole value of the unaccepted share, its annual increase, or another base (§9.2). The body can therefore argue for the narrowest base unless the rule is explicit.

**Worked example (illustrative, not a model result).** Assume a £100m unaccepted share, a 2% annual increase (£2m), and the 90% ceiling illustration in WDT.md §3.3:
- If the base is the whole stock, the ceiling arithmetic is £100m × 90% = **£90m**.
- If the base is only that year's increase, it is £2m × 90% = **£1.8m**.
- If the base is annual change and the asset is flat, the charge could be **£0** for that period.
The £88.2m difference in the growth-year examples is not a forecast; it shows why §9.2 is material. The actual marginal-rate schedule, threshold interaction and exact base are not supplied here, so these are ceiling arithmetic only.

**Who gains / bill or refund moved.** The body and the people who benefit from its assets gain if a narrow annual-change interpretation is accepted; the public fund loses the difference. The draft says the body is liable, so this is not automatically a transfer of the bill to an individual.

**What lets it through.** Attribution §4.2 assigns liability but §9.2 leaves its calculation base open. WDT.md §3.1 normally taxes changes in net worth, which makes the annual-change reading plausible unless the special body charge expressly overrides it.

**Does ordinary law stop it?** No ordinary property-law rule supplies the missing tax base. Refusal itself is expressly permitted by §4.1. Ordinary law can determine who controls or owns the body, but it cannot choose the WDT charge formula.

**Check / next decision.** Resolve §9.2 before relying on the maximum-rate backstop: define the base, assessment date, treatment of falls, whether the charge is recurring, and whether a loss/refund is possible. Test a flat, falling and rising asset, plus a partial unaccepted share. Do not assume the stock-value reading from the phrase “share” alone.

#### 2. Agree a convenient attribution that does not track effective control
**Stake: potentially high. Ease: medium; depends on the legal governance and the willingness of the participants. Status: interpretation/enforcement risk, not a proved loophole.**

**Steps.** A founder retains practical power over a £100m foundation or company through appointment, removal, veto, reserved or informal decision rights. The proposed attribution is instead split among several friendly people. They all agree to it, satisfying the literal consent condition in §3.2. The shares may be made to look broadly consistent with formal authority, even if one person remains the effective decision-maker in practice.

**Worked example.** Suppose a founder in practice directs the body and its £100m assets, but the register attributes £20m each to five associates. If the founder's effective control is not attributed, up to £100m of wealth has been placed on the associates' records rather than the founder's. The immediate tax is not necessarily avoided: each associate has a taxable receipt under §5.3, and the total bill depends on their other wealth and the marginal-rate curve. The possible gain is the difference between the tax on the true controller's concentration and the tax on the five recipients' dispersed positions, not £100m itself. The draft gives no rate curve here from which to calculate that difference responsibly.

**Who gains / bill or refund moved.** The founder may gain from a lower aggregate progressive charge if the five associates have lower net worth; the associates receive the taxable wealth attribution and its future rises/falls. The public fund loses only the difference in tax, if any. This is not a free transfer of the whole tax liability.

**What lets it through.** §3.1 uses control; §3.2 says attribution stands while every other attributable person agrees; §3.5 says a large authority-share mismatch is a reason to look, not evidence of wrongdoing. The draft does not state how effective control is evidenced where formal powers and practical influence diverge.

**Does ordinary law stop it?** It may stop a false claim or coercive arrangement: §8.1 expressly says registering without the right to, and coercing a holder, are fraud/crime. But ordinary law also permits genuine shared governance and contractual allocation of powers. The draft relies on ordinary legal protections (§3.3), without specifying which rights make someone a controller for WDT. I have not checked jurisdiction-specific company, charity or trust law, so cannot say a particular appointment or veto right would be decisive.

**Check / next decision.** Give the full agent concrete governance instruments to classify: (a) right to appoint/remove a majority of trustees/directors; (b) veto over distributions or asset sales; (c) power to amend the constitution; (d) protector/settlor consent; (e) informal but consistently obeyed instructions. For each, say who carries the wealth and what evidence would rebut the register. A consent test should not by itself convert an inaccurate attribution into an accurate one.

#### 3. Move an asset while a Route B lien is unpaid
**Stake: high where the asset is large and the lien material. Ease: potentially high for a related-party transfer, but the result depends entirely on what “settled” means. Status: explicitly open.**

**Steps.** A holder has a £10m asset and a £2m unpaid Route B lien. They transfer the asset to a related body or person before the lien is paid. Section 7.3 says the lien is settled when the holder changes and is not left with the organisation, but §9.3 still asks whether settlement occurs before or with the change, and what happens on part handovers, death, incapacity, insolvency or removal.

**Worked example.** If the £2m lien must be discharged from the transfer proceeds at completion, the recipient gets the asset free and the state receives £2m: no avoidance. If instead the old holder merely remains personally liable after giving away the £10m asset, and can leave themselves with only threshold-level wealth, collection may be materially impaired. The potential exposure is up to the **£2m lien**, not the £10m asset. This is a conditional illustration, not a claim that the current text extinguishes the lien.

**Who gains / bill or refund moved.** The recipient may get an unencumbered asset; the transferor may retain the benefit through a related-party arrangement; the fund loses only if the lien is neither collected nor enforceable after the transfer.

**What lets it through.** §7.3 establishes the principle but does not state the settlement mechanics. WDT.md §3.1 counts existing unpaid liens as debts; §3.6 says a bill or lien cannot take net worth below the threshold and the rest is written off. Their interaction at a handover is not set out.

**Does ordinary law stop it?** A properly constituted and registered security may bind the asset or constrain transfer; insolvency and fraudulent-transfer rules may also apply. But the draft does not say whether a WDT lien is a proprietary security, a personal debt, or both. Without that legal character, I cannot conclude ordinary law prevents the example.

**Check / next decision.** Specify whether the lien is a charge on the asset, a personal liability, or both; require simultaneous discharge, assumption with consent, or an expressly defined substitute security; and state the result for part transfers and insolvency. The new holder should not receive a clean asset while the old holder's liability is silently uncollectable.

#### 4. Undervalue the retained contractual rights on a genuine transfer
**Stake: potentially material but bounded by the value mismeasured. Ease: medium; depends on valuation route and contract terms. Status: valuation/enforcement risk.**

**Steps.** Transfer legal/economic ownership of an asset while retaining a life interest, rent stream, occupation right or other contractual benefit. The draft correctly says the retained right stays in the transferor's net worth (§2.5). The attack is not the existence of the right; it is declaring or valuing it too cheaply.

**Worked example.** A £10m property is transferred, but the transferor retains a contractual right worth £3m. Correctly, only £7m has left the transferor's net worth. If the right is recorded at £1m, £2m of wealth is missing from the transferor's balance sheet. At the 90% ceiling illustration, the absolute upper bound on tax associated with that £2m error is £1.8m; the actual bill depends on the marginal rate and the change in total wealth. This is not an estimate of likely tax loss.

**Who gains / bill or refund moved.** The transferor gains through an understated retained right; the recipient may also benefit if the transferred remainder is overstated or the bargain is misdescribed. A later refund could be misdirected if the wrong holder's balance sheet carries the right.

**What lets it through.** §2.5 requires ordinary valuation but does not state an evidence or review standard. §2.6 then sends the retained right through its selected route.

**Does ordinary law stop it?** Contract and property law identify the rights that exist; they do not guarantee that the WDT valuation is correct. Route B's professional value is a check; Route D relies on declaration and the auction rule. A sham or false registration is covered by §8.1, but an arguable low valuation is not necessarily fraud.

**Check / next decision.** Treat this as a VAL issue: specify the valuation basis and evidence for life interests, rent, occupancy, options and rights of first refusal, including how linked contracts are valued on both parties' balance sheets. Do not reverse §2.2; enforce §2.5's existing requirement.

#### 5. Use a genuine gift or spread ownership to lower the progressive charge
**Stake: potentially large in aggregate; ease: high. Status: intended outcome, not a defect.**

**Steps.** A wealthy owner gives genuine shares in an asset to several people, including people below the threshold, or allocates shares of a controlled body among several genuine joint controllers. The recipients accept and carry the wealth.

**Worked example.** A £10m asset is genuinely gifted in equal shares to ten people. Each receives £1m; the donor's net worth falls by £10m and the recipients each record a £1m rise. Under §5.3, each receipt is taxable. Under WDT.md §3.2, splitting an inheritance among recipients lowers the tax and is expressly wanted. The precise tax saving cannot be computed without the rate curve and each recipient's other wealth.

**Who gains / bill or refund moved.** Recipients gain real ownership; the donor loses it. The family may pay less than if one person held the whole amount because the progressive schedule is applied across more people. This is the intended dispersal of wealth, not a hidden retention of it.

**Does ordinary law stop it?** No; a genuine gift is an ordinary transfer. If it is only a sham and the donor has not actually transferred economic ownership, §8.1 and ordinary fraud/property law are relevant. The author has expressly accepted genuine gifts and spreading (§§2.2, 6.1–6.2).

**Check / next decision.** No reversal suggested. Show the fiscal cost as an intended consequence if useful, but do not label it an attribution exploit.

### Negative findings: tempting attacks that the text already addresses

- **Keep the use while gifting the asset.** Not a free escape. §2.2 permits the retained use or income by contract, but §2.5 leaves the value of the retained right in the transferor's net worth. The tax reduction is limited to the value actually transferred.
- **Accept a share, then immediately give it up to obtain a refund.** Acceptance is a taxable rise (§5.3); giving it up is a fall, but the refund cap prevents a person recovering more than the fund received from them (§5.4; WDT.md §5.3). The precise round-trip result depends on the rate, timing and floor, but there is no automatic free refund.
- **Make a retained right worthless by obtaining no bid.** That is the settled Route D rule in §2.6, not an attribution loophole to reverse. It remains a policy exposure if valuable rights are genuinely hard to sell, but the author has chosen the auction outcome.
- **Register assets to people who did not accept them, or coerce them.** §8.1 classifies this as fraud/crime. The design relies on ordinary law rather than building its own detection system.

## What I could not check

- I read the current main text at commit 7a06f70 on 27 December 2026. The current draft says it is unmodelled; I did not run or inspect implementation code.
- The actual council marginal-rate curve is not specified in the documents read, so I have not invented a tax amount for the control-splitting or gift examples.
- I did not establish the governing jurisdiction for every body or asset, or check jurisdiction-specific charity, trust, company, security, insolvency and fraudulent-transfer law. The ordinary-law comments above are therefore limited to what the project text itself says, plus clearly labelled conditional observations.
- I did not find a rule defining the legal nature, perfection, priority or enforcement of a WDT lien. That is why the handover example remains conditional.
- I have not claimed that the consent mechanism is being abused in practice. The control example requires a real mismatch between effective power and accepted attribution.

## Suggested next step

Ask the guru/full agent to close §9.2 first with explicit stock-versus-change and loss treatment, then write a short control-rights matrix for §3 (including appointment/removal, veto and protector powers), and settle the lien's legal character and handover mechanics under §9.3. Those are the only cases here that look capable of creating a large unintended leakage; the gift/spreading and retained-use outcomes should remain as the author has ruled.
