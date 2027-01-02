# Every power and setting, and who holds it

**Draft 2, 2 January 2027 (brief 567g).** With the author's rulings of that day. Holders: constitution, council, another body, taxpayer, model assumption only, undecided. Rulings (`WDT.md` and its companions) hold over the legacy papers. Where a row's only source is a legacy paper, its holder is the legacy one and stands until ruled.

Paper short names: WP 1, VAL 5, CORP 6, CORP.A 6a, GOV 7, GOV.B 7b, RATES 8, SWEEPS 9, CLOSE 11, POL 12, PHASE1 13, ENV 14, SCOPE 17, ADD 18 (`papers/legacy/`). "Register" is `model-specs/lever-register.md`.

## A. Base, rate, threshold and windows

| # | Power or setting | Holder | Source | Legacy against rulings | Model lever |
|---|---|---|---|---|---|
| 1 | Tax base: the change in net worth, debts included | constitution | WDT 3.1, 8.1; GOV 5.2(1) | — | — |
| 2 | Unit of taxation: the individual | constitution | GOV 5.2(7); WDT 3.9 | — | — |
| 3 | Gifts and inheritance are the recipient's rise; a giver in life is refunded | constitution | WDT 3.2, 3.10 | — | — |
| 4 | Rating rule: area, end-point or peak | undecided | WDT 3.4, 8.1 (constitution once ruled) | WP and RATES use end-point | `assessment_rule` |
| 5 | Rate function: a bounded logistic in wealth | council | SWEEPS 10; SCOPE 5 | Author, 2 January 2027 | — |
| 6 | Entry rate τ0 | council | WDT 3.3, 8.1; SCOPE 5 #17 | Legacy τ0 is also the corporate withholding floor | `tau_0` |
| 7 | Rate ceiling τm | council | WDT 3.3, 8.1; SWEEPS 10 | Legacy reference 70%; model illustration 90% | `tau_m` |
| 8 | Steepness k of the rate curve | council | SWEEPS 10 | Author, 2 January 2027 | `k_ln` |
| 9 | Rate changes in response to strain, or after the fund fills | council | WDT 8.3; RATES 9.5 | — | `rate_control` |
| 10 | Threshold level, and whether to start higher and bring it down | council | WDT 3.5, 8.1; SCOPE 5 #17; ADD 2 | Legacy canonical £2m; no floor in theory; author's judgement for today half median house price per adult | threshold ratio; `threshold_path` `descending`, `controlled` (386c, 482c) |
| 11 | Threshold index (what it moves with) | council | ADD 3; register 424c | Author, 2 January 2027 | `threshold_path` `index` |
| 12 | Nothing taken or assessed below the threshold; the rest written off | constitution | WDT 3.6 | — | `settlement_floor` |
| 13 | Watched zone below the threshold: width and what is reported | undecided | WDT 3.6, 11.4 | — | — |
| 14 | Which window lengths are offered (1, 2, 3, 5, 7 years) | constitution | WDT 3.7; WP 4; VAL 3.2 | Author, 2 January 2027 | `assessment_window` |
| 15 | Which window a household takes | taxpayer | WDT 3.7 | — | `window_shares` |
| 16 | Charge on a longer window | constitution | WDT 3.7 | VAL 14.5, SCOPE 5 #24: council sets a deferral charge and flexibility levy. Ruling: the fund's return, no extra levy | `window_deferral`, `window_levy` |
| 17 | Tax the cash change or the change after inflation | council | WDT 8.1, 11.6 | — | `inflation_tax` |

## B. Valuation, routes, auctions and liens

| # | Power or setting | Holder | Source | Legacy against rulings | Model lever |
|---|---|---|---|---|---|
| 18 | The four routes and what each allows | constitution | WDT 4.1, 4.2, 8.1 | — | — |
| 19 | Which route an asset takes, and moving it | taxpayer | WDT 4.1, 4.2 | — | — |
| 20 | How a bill is paid (cash, sale, lien, private loan, shares) | taxpayer | WDT 4.3 to 4.5 | — | — |
| 21 | Number of Valuation Bodies and how checks rotate | undecided | WDT 4.7; GOV 5.2(8), 6.1 | Legacy: exactly three required at least, constitutional; ruling: as many as practical, rotation to be detailed | — |
| 22 | Appointment and removal of Valuation Bodies | another body | GOV.B B.1 (tender, chamber confirmation) | — | — |
| 23 | Auction only when all bodies consulted agree, in the same direction | constitution | WDT 4.7; GOV 5.2(8) | — | — |
| 24 | Margin that calls an auction (1σ at entry, 2σ later) | council | WDT 4.7; GOV 7.5 | Author, 2 January 2027 | — |
| 25 | How often an old declaration is looked at | another body | WDT 4.7 | — | — |
| 26 | Auction time charge (zero now) | council | WDT 4.7, 8.1 | — | — |
| 27 | Auction and administrative fee schedule | council | GOV 7.5; GOV.B G.6 | Author, 2 January 2027 | — |
| 28 | Auction conduct: open bids, no reserve, no forced sale, one-year ban | constitution | `WDT-auctions.md` 2, 3, 4 | — | — |
| 29 | Form of the financial check on a positive bid | undecided | `WDT-auctions.md` 2.8 | — | — |
| 30 | Death auction grace period | council | WDT 4.8; CLOSE 9.5; GOV 7.5 | VAL 6.4 and CLOSE: hard reset only; ruling: soft or hard | `death_waiver`, `waiver_years` |
| 31 | When an estate is valued, and heirs bringing the cycle forward | constitution | WDT 3.10 | — | — |
| 32 | Delaying an assessment while an estate is in dispute | another body | WDT 3.10 | Author, 2 January 2027 | — |
| 33 | Checking effort on estates and gifts | undecided | decisions.md (562c): council and Valuation Body capacity | Ruled as both; not in WDT 8.1 | — |
| 34 | Lien rate: the fund's return | constitution | WDT 4.10 | — | `lien_rate_fund` |
| 35 | Who may have a lien, and its terms (no term, no margin call, no limit) | constitution | WDT 4.10 | — | — |
| 36 | Design of the ring-fenced lien and bond fund | undecided | WDT 4.10 (experts) | — | — |
| 37 | Closure bond sizing ratios (three variants) | council | CLOSE 9.5; GOV 7.5 | Author, 2 January 2027 | — |
| 38 | Forfeiture resolution award to enforcement staff | council | CLOSE 9.5 | Author, 2 January 2027 | — |
| 39 | Whether records are disclosed | another body | WDT 2.2 (a body with jurisdiction) | — | — |
| 40 | Privacy election: rate differential | undecided | GOV 7.5; GOV.B B.4.7 | Author, 2 January 2027: dropped | — |

## C. Attribution, companies and the corporate levy

| # | Power or setting | Holder | Source | Legacy against rulings | Model lever |
|---|---|---|---|---|---|
| 41 | Who carries an asset or body, and shares of it | taxpayer | `WDT-attribution.md` 2.3, 3 | — | — |
| 42 | A share nobody accepts: maximum rate, no refunds | constitution | WDT 3.9; attribution 4.2 | CORP.A B.2: council sets τh between a deterrence floor and τm. Ruling: the maximum rate | — |
| 43 | τh ramp: window and the steps that fire it | undecided | CORP.A B.2.8; CORP 9.5 | Author, 2 January 2027: gone; the maximum rate applies (WDT 3.9) | — |
| 44 | Whether to collect through a corporate levy, and its form | undecided | WDT 9.4 (under development) | Legacy: the delta levy, settled | `corporate_levy` |
| 45 | Corporate levy rate | council | WDT 8.1, 9.4; CORP.A B.1 | Legacy τprov is withholding floored at τ0 | `levy_top_up` |
| 46 | Foreign holder rate (listed and unlisted) | council | WDT 9.4, 9.6; CORP.A B.2 | Legacy τc/τh range; ruling: a flat council rate | — |
| 47 | Corporate levy pace and phase-in | council | WDT 9.4; decisions.md | — | `levy_phase`, `levy_phase_years`, `levy_phase_lines` |
| 48 | Intermediary provisioning floor | council | CORP 9.5; CORP.A B.3 | Not in any ruling | — |
| 49 | Attribution on-ramp in the pilot | undecided | CORP 9.5; CORP.A | Author, 2 January 2027: dropped | — |
| 50 | Liquidity threshold: thinly traded company goes to Route B | council | CORP 9.5; SCOPE 5 #19 | WDT 4.1 asks only whether the asset is fungible | — |
| 51 | Corporate loan facility: price averaging window | council | CORP 6.4; GOV.B H.5 | Author, 2 January 2027: kept, folded into the liquidity facility (WDT 4.10) | — |
| 52 | Corporate loan facility: interest rate | council | CORP 6.4; GOV.B H.5 | Author, 2 January 2027: kept, folded into the liquidity facility (WDT 4.10) | — |
| 53 | Corporate loan facility: minimum repayment | council | CORP 6.4; GOV.B H.5 | Author, 2 January 2027: kept, folded into the liquidity facility (WDT 4.10) | — |
| 54 | Corporate loan facility: margin call threshold | council | CORP 6.4; GOV.B H.5 | Author, 2 January 2027: kept, folded into the liquidity facility (WDT 4.10) | — |
| 55 | Corporate loan facility: maximum holding period | council | CORP 6.4; GOV.B H.5 | Author, 2 January 2027: kept, folded into the liquidity facility (WDT 4.10) | — |

## D. Refunds and fund units

| # | Power or setting | Holder | Source | Legacy against rulings | Model lever |
|---|---|---|---|---|---|
| 56 | Refunds exist and mirror the charge | constitution | WDT 5.1; GOV 5.2(2) | — | — |
| 57 | Refund cap: never more than the fund received from that person | constitution | WDT 5.3, 8.1; GOV 5.2(3) | CLOSE lets the council consider going beyond the cap; ruling: constitution | — |
| 58 | Refund floor | constitution | WDT 5.4, 8.1 | — | — |
| 59 | Liens reduced first, by any refund | constitution | WDT 5.1 | — | `lien_falls_pension`, `lien_refunds`, `lien_refunds_routes` |
| 60 | Refund in cash or units (A and B; D by event) | taxpayer | WDT 5.2 | — | `refund_form`, `refund_unit_share` |
| 61 | How unsold shares count in the cap | constitution | WDT 5.3 | — | `refund_cap_shares` |
| 62 | What may fail: the refund promise, and government borrowing to cover it | undecided | WDT 9.3; register 339c | GOV 5.2(4): refunds take precedence; ruling: an unpaid refund is an outcome to keep small | `promise_regime` |
| 63 | Units pay WDT at once at the official price | constitution | WDT 7.3 | — | — |
| 64 | Unit vesting period before cash redemption | council | WDT 7.4, 8.1 | — | `unit_holders` |
| 65 | New issue or split of units | another body | WDT 7.2 (vote of holders) | Author, 2 January 2027 | — |
| 66 | Unit-holder rights on a solvency breach | another body | GOV.B E.4 (fund's own documents) | Not in any ruling | — |
| 67 | Encouraging take-up: bill premium | undecided | WDT 7.7 (testing) | — | `unit_bill_premium` |
| 68 | Encouraging take-up: dividend | undecided | WDT 7.7 (testing) | — | `unit_dividend` |
| 69 | Limit on redemption in a year or after a crash | undecided | register 514c | WDT 7.4 only: waits if L cannot pay | `unit_redemption_cap` |
| 70 | Units count in net worth | constitution | WDT 7.6 | — | `units_in_base` |

## E. The fund

| # | Power or setting | Holder | Source | Legacy against rulings | Model lever |
|---|---|---|---|---|---|
| 71 | A fund exists, pre-funds refunds, and refunds come first | constitution | WDT 6.1; GOV 5.2(4) | ADD 10 reads this as barring grants | — |
| 72 | How the fund starts (loan, grant, donation, one-off levy) | council | WDT 6.3, 8.1; ADD 10 | ADD 10: interest-bearing bridge loan only, no grant; ruling: the council chooses | opening reserve; `fund_units` loan |
| 73 | Fund target L* | council | WDT 8.1, 8.2; SCOPE 5 #10 | Legacy: LRR floor 3× | `council_target`, `l_bound` |
| 74 | Reserve multiple for S | council | WDT 6.2, 8.1; SWEEPS 10 | Legacy 3×; ruling six times A | reserves s |
| 75 | Reserve unit A: five-year average of net receipts | model assumption only | WDT 6.2 | — | `reserve_unit_gdp` |
| 76 | SRR and LRR fill criteria, and start of relief | council | RATES 9.5 | WDT 8.2 selects a model policy instead | — |
| 77 | Solvency floor ratio and what follows a breach | council | GOV.B E.1 | Author, 2 January 2027 | — |
| 78 | Drawdown conditions, stress scenarios, stewardship cycle and snapshot dates | another body | GOV 6.3, 7.5; GOV.B E.2, E.9 | Author, 2 January 2027 | — |
| 79 | Investment mandate; when to sell what is received | council | WDT 6.4; GOV 6.3 | Author, 2 January 2027 | — |
| 80 | Inflationary rotation: trigger and faster holding period | another body | GOV 7.5; ENV 9.5; GOV.B E.7 | Author, 2 January 2027 | — |
| 81 | Asset composition baseline and review trigger | another body | ADD 8 | Author, 2 January 2027 | — |
| 82 | Custodian's institutional form and leadership pay terms | undecided | GOV 6.3, 7.5; SCOPE 5 #10 | Legacy: pilot decision | — |
| 83 | Fund cap and release of surplus | council | register 336c to 450c; RATES 6.3 | RATES: growth past the floor breaches clauses 4 and 6; WDT 6.5: size may be needed | `fund_cap`, `cap_release`, `fund_cap_gdp`, `fund_cap_gap` (+margin, p, k, from, ahead), `fund_size_rule` (+confidence, horizon, `commit_share`, `commit_basis`) |
| 84 | Draw ceiling on L in a year | council | register 396c | Not in any ruling | `flow_cap`, `flow_cap_level`, `flow_cap_k` |
| 85 | Floor on L held against refunds | council | register 431c | Not in any ruling | `ringfence`, `ringfence_confidence`, `ringfence_horizon` |
| 86 | Repaying a government backstop | undecided | register 431c | Terms would be the lender's and council's | `repay_share`, `repay_rate_pct` |
| 87 | Using opening reserves to retire public debt | constitution | register 410c | Author, 2 January 2027: not allowed | `debt_paydown_share`, `debt_paydown_fund` |
| 88 | Who pays the fund's running cost | undecided | register 304c | Not in any ruling | `fund_cost` |

## F. Retiring taxes and managing strain

| # | Power or setting | Holder | Source | Legacy against rulings | Model lever |
|---|---|---|---|---|---|
| 89 | Net revenue goes to cutting taxes on labour and consumption | constitution | GOV 5.2(6) | Author, 2 January 2027 | — |
| 90 | Which taxes, and the order | constitution | WDT 8.1, 9.1, 9.2 | Register and stage-c notes: a council decision; ruling: constitution | `retirement_order`, `retirement_pace`, `incidence_scope` |
| 91 | How much of the last three taxes to retire | undecided | register 443c | WDT 9.2: if the fund allows | `retired_share` |
| 92 | Pace of retiring taxes | council | WDT 8.1, 8.2; CORP.A B.2.9 | Legacy ties it to the τh ramp | pace x; `council_control`, `council_policy`, `fund_release` |
| 93 | Conditions for a step to open or reverse | council | WDT 8.2, 8.3 | Not separately ruled | coupled retirement; `sustain_gate` (+`gate_*`); `promise_cover` |
| 94 | Responses to strain: pause, lower threshold, raise rate or levy, reinstate a tax | council | WDT 8.3 | — | (levers above) |
| 95 | Annual distribution of surplus: recommendation | another body | GOV 6.2 (Allocator) | No ruling on the Allocator beyond WDT 8.4 | — |
| 96 | Annual distribution of surplus: decision | council | GOV 6.2; ADD 4 | — | — |

## G. The council itself, its bodies and the launch

| # | Power or setting | Holder | Source | Legacy against rulings | Model lever |
|---|---|---|---|---|---|
| 97 | Three chambers and executive bodies | constitution | WDT 8.4; GOV 3, 6 | — | — |
| 98 | List of protected clauses, and the Tier 2 process | constitution | GOV 5.2, 5.3 | GOV's list differs from WDT 8.1 | — |
| 99 | Classifying a proposal as structural | another body | GOV 5.3 (chambers, any DR member) | — | — |
| 100 | Split of vote share between TP and FS | council | GOV 7.5 | — | — |
| 101 | Notice period and frequency of structural votes | council | GOV 7.5 | — | — |
| 102 | DR floor size, and Phase Two size | council | GOV 7.5; GOV.B A.3.4; SCOPE 5 #10 | — | — |
| 103 | DR dissolution: floor, windows, step, ceiling | council | GOV.B A.3.3 (later change is Tier 2) | — | — |
| 104 | Rebalancing increment and lower bound | council | GOV 7.5; SCOPE 5 #10 | Set at the pilot; later change is Tier 2 | — |
| 105 | Signatures for a draft to reach quorum | council | GOV 7.5 | — | — |
| 106 | Appointment of Allocator, Custodian, Administrator | another body | GOV.B B.2 to B.4 (chambers vote) | — | — |
| 107 | Publication format and record | council | GOV 5.2(10); GOV.B B.4 | The duty to publish is constitutional; the format is the council's | — |
| 108 | Adopting the pilot's evaluation standards | council | ADD 9; PHASE1 6.5 | Not in any ruling | — |
| 109 | Disclosure of interest in Allocator publications | council | ADD 4 | Not in any ruling | — |
| 110 | Information statement to DR members | council | ADD 5 | Not in any ruling | — |
| 111 | DR eligible-pool monitoring trigger | council | ADD 6 | Not in any ruling | — |
| 112 | Pilot cohort, starting threshold and rate, launch figures | council | POL 5; PHASE1 6; WDT 9.5 | Author, 2 January 2027: the council is formed first and writes the constitution | — |

## Model levers that are study switches, not choices

| Lever | What it is |
|---|---|
| `council_stepping` | solver method; same numbers |
| `pace_carry` | arithmetic smoothing of the pace rule |
| `horizon_years` | length of a run |
| `incidence` | how a retired tax is spread over deciles (a data method) |
| `short_reserve_return` | assumed return on S |
| `return_size_effect` settings, `l_target_less`, `unit_price_rule` | stresses and comparison arms |
| `fund_running_cost` (`o`) | a cost assumption |
| `declaration`, `declaration_check` | assumed declaring behaviour and check accuracy |
| `route_d_timing`, `route_d_resets` | `annual` is a comparison arm; reset habits are behaviour (the rule is WDT 4.6) |
| `route_d_auctions`, `auction_fall`, `estate_refund` | switches for rules WDT 3.10 and 4.7 already fix |
| `forced_reset_lien`, `route_b_payment` | payment behaviour (WDT 4.4 leaves it to the taxpayer) |
| `route_b_to_d_share`, `route_d_sale_share`, `death_gift_share` | assumed behaviour |
| `top_gift`, `top_spending` | assumed behaviour of the very rich |
| `refund_share_sale`, `refund_start` | when shares are sold; where the floor is measured from |
| `lien_netting`, `pension_gain_lien` | how the model books the pension lien (`lien_netting`: author, 2026-12-16, a council decision; netting ruled constitutional, 2 January 2027) |

## The author's rulings (2 January 2027)

All 14 questions of draft 1 are answered; the rulings are in `WDT.md` and `decisions.md`, and in the rows above.

Later the same day: liquidity loans are for companies and individuals, terms to be reasoned in the papers (WDT 4.10); every issued unit votes, unissued ones do not (7.2).

## Searched

- `project/WDT.md`, `WDT-attribution.md`, `WDT-auctions.md`: read in full.
- `project/decisions.md`: searched for council and setting rulings.
- `model-specs/lever-register.md` section 2 (and the unit holders row): read. `model/model_v3/levers.json`: keys and notes. Other `model-specs/*.md`: searched for council wording only.
- `papers/legacy/`: every section headed calibration parameters; GOV 5.2, 5.3, 7.5, 6.1 to 6.4; SCOPE 5; SWEEPS 10; CORP.A B; GOV.B A.3.3, A.3.4, E.1, E.2, E.4, G.6, H.5; ADD sections 3 to 10 (openings); all papers searched for sentences giving the council a choice. Papers not otherwise read in full.
- Effect levers (register section 3), environment levers (section 1) and judgement constants (section 4) are assumptions, not choices, and are not listed.
