# 565: What giving does: follow the refund and the recipients

- **Status:** ready; S1 done and accepted; S2 once pull request 389 has merged
- **Agent:** 3
- **Needs:** none
- **Length:** 2
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2027-01-02
- **Depends on:** 561c, 563c
- **Read:** `results/561c-gifting/report.md`; `results/563c-peak-rate/report.md` section 2; `project/WDT-attribution.md` 3, 5, 6

## Goal
561c and 563c read giving as a cost: tier 1 rises sharply. Giving is wanted, so measure both sides: what it costs the fund and who ends up with the wealth.

## Decisions (author, 2 January)
- A gift may earn the giver a refund. Spreading wealth improves lives and can lower government spending; the WDT is not judged by receipts alone.
- No cap on the giver's refund against the recipient's tax.
- Whether a gift is real (control and benefit given up) is covered by `project/WDT-attribution.md`; not studied here.

## Design
Area, end-point and peak side by side.
1. **Why tier 1 moves.** 561c has one recipient and still shows a large rise. Split the gift's effect into the giver's refund, the recipient's tax, their timing, and the later tax on growth. Say which drives tier 1.
2. **Follow the refund.** It stays with the giver: show how much is given on, taxed at death in the heirs' hands, or spent, and what of it returns as tax.
3. **Recipients.** One gift split among 1, 10, 100 and 10,000 recipients, some with no wealth and some rich, and a charity (see Charities below). Show how much of that the model can hold.
4. **Gift shares.** Realistic ranges beside 561c's 0, 0.5 and 1, each marked as assumed unless a source is found.
5. **What giving achieves.** Number who receive, how much each, and the concentration of wealth after, beside the fiscal figures. No claim about lower government spending: the model does not hold it.

## Touches
`results/565c-giving/`, a workflow named `565c-*`; `model/` only if S1 shows splitting needs it and the guru agrees.

## Stages and session budget
- S1: design and a small case: can several recipients be modelled without a model change? Stop for the guru.
- S2: runs. S3: report in plain words.

## Acceptance criteria
The tier 1 rise is explained or stated as unexplained. Costs and recipients are reported together. Share 0 reproduces 560c's cells.

## Checks to run
The driver's smallest case; `standard-checks` on the pull request.

## Out of scope
Changing the default or a rule; limits on giving or on its refund; the control test.

## Open questions
None.

## Added (guru, 2027-01-02): from OpenAI's review (OA-20270102-03)
- Per gift configuration, one reconciliation: value given; giver's refund; recipient's tax on receipt, apart from tax on later growth; net flow to the fund at the time; refund kept, spent or given on. Value is conserved at the transfer apart from WDT cash and unit flows.
- Per recipient group: starting wealth against the threshold, gift size, share above the threshold after, concentration before and after. Proportions are marked assumed.
- S1 says whether a gift can be modelled as a lifetime transfer in its own year. If only 561c's death-step form is possible without a model change, say so beside every figure.

## Charities (guru, 2027-01-02, from `project/WDT-attribution.md`)
- A charity has no owner: its wealth is carried by whoever controls it (3.1, 3.2), possibly several with stated shares (3.4). It counts in their net worth and towards their rate (5.1).
- What it holds at the assessment is a rise for the controller, taxed as any receipt (5.2, 5.3). Money spent on its work leaves that wealth (5.2): a gift spent before the assessment adds nothing; money held, taxed, then spent is a fall, refunded only up to what the fund received from that controller (5.4).
- A share nobody accepts pays the maximum rate on rises, with no refund, and the charity is liable (4.2).
- The corporate levy is not a second charge: a UK holder's levy on listed companies' gains is credited against their own WDT (`WDT.md` 9.4; `model-specs/corporate-levy.md`). It applies to a charity only through listed shares it holds, or as the collector where no one accepts (1.3, 4.2). A gift of cash does not meet the levy.
- A donor who still controls the charity carries the gift themselves, so has no fall on it (3.1, 5.1).
- Study cases: spends within the year; accumulates with one unrelated controller; accumulates then spends down; no one accepts.

## Added (guru, 2027-01-02): S1 released
- Run S1 now, without waiting for 560c, and stop for the guru. S2 waits for 560c and reads its cells.
- Also in S1, hand cases only (527g's open question, `project/brief-suggestions.md`): does a giver gain from a high agreed figure on a Route D gift? Check reset and gift netted in one window; cap or floor binding; other wealth below the threshold or very large; the recipient later resetting the figure down; giver and recipient choosing the figure together.

## Added (guru, 2027-01-02): S1 accepted, S2 released
- S1 read on `code/565c-giving`. Run S2 as `design.md` proposes, all four parts, once pull request 389 has merged. No change under `model/`.
- Say beside every figure which gift form it is (death-step, one recipient; or `top_gift`, rich list only).
- 527g is closed by S1's hand cases: no gain to a giver from a high agreed figure in any case tried; the pressure is towards a low one.
