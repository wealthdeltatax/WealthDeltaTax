# 418c S1: the supersession chain

Written by code, 2026-12-20, from `model/model_v3/levers.json`, `project/briefs/{done,open}/` and `project/decisions.md` at main. One section per lever. Mechanical: the cue words list entries where a later brief or ruling may have replaced an earlier rule; the parts judge each one. `superseded` is only assigned from a brief or `decisions.md` entry that names the change.

Levers and sub-levers in `levers.json`: 113. With no brief and no decisions entry naming them (orphan candidates): 10.

**No brief names these by their own key** (each is read by code and named in `model-specs/`; the family brief is the likely origin, the parts confirm): 

- `debt_real_rate_pct`: model-specs 4 files, code and tests 2 files; family note briefs: none
- `debt_stock_gdp_pct`: model-specs 4 files, code and tests 2 files; family note briefs: none
- `fund_base_elasticity`: model-specs 5 files, code and tests 2 files; family note briefs: 413c
- `fund_base_growth`: model-specs 5 files, code and tests 2 files; family note briefs: 413c
- `fund_size_confidence`: model-specs 5 files, code and tests 2 files; family note briefs: 426c
- `fund_size_horizon`: model-specs 5 files, code and tests 2 files; family note briefs: 426c
- `return_size_base`: model-specs 4 files, code and tests 2 files; family note briefs: 401c, 413c
- `return_size_floor`: model-specs 4 files, code and tests 2 files; family note briefs: 401c, 413c
- `return_size_q`: model-specs 4 files, code and tests 2 files; family note briefs: 401c, 413c
- `pack_mappings.parts_tol`: model-specs 1 files, code and tests 2 files; family note briefs: none

### `assessment_window`
- Origin (levers.json note or first brief naming it): 446c; first brief by number: 446c
- Briefs naming it (1): 446c
- Decisions entries (oldest first):
  - 2026-12-19 line 39: briefs 446c

### `axes`
- Origin (levers.json note or first brief naming it): none in note; first brief by number: 085c
- Briefs naming it (46): 085c, 089c, 125c, 145r, 146r, 174r, 175r, 260c, 286c, 288c, 334c, 342c, 364c, 370c, 374c, 378c, 379c, 382c, 383c, 385c, 386c, 388c, 389c, 391c, 392c, 393w, 394c, 396c, 397c, 399c, 400c, 401c, 403c, 404c, 406w, 408c, 415c, 419c, 425c, 435c, 436c, 442c, 443c, 444c, 450c, 464c
- Decisions entries (oldest first):
  - 2026-12-12 line 295: briefs 288c, 342c; **cue**: retired
  - 2026-12-12 line 301: briefs 342c, 364c, 378c, 382c
  - 2026-12-12 line 308: briefs 382c; **cue**: retired
  - 2026-12-12 line 309: briefs 342c, 364c, 370c, 373c, 385c
  - 2026-12-12 line 363: briefs none
  - 2026-12-12 line 364: briefs 370c, 373c
  - 2026-12-13 line 215: briefs 374c, 397c
  - 2026-12-13 line 229: briefs 403c
  - 2026-12-15 line 131: briefs 409c, 410c, 411c, 413c
  - 2026-12-15 line 132: briefs 421c, 422r, 423c
  - 2026-12-15 line 146: briefs 411c; **cue**: retirement
  - 2026-12-17 line 82: briefs 415c, 416r, 418c, 432c, 435c, 436c, 437w, 438c, 439r
  - 2026-12-20 line 8: briefs 442c, 463c, 464c

### `cap_release`
- Origin (levers.json note or first brief naming it): none in note; first brief by number: 288c
- Briefs naming it (7): 288c, 336c, 344c, 361c, 426c, 450c, 456c
- Decisions entries (oldest first):
  - 2026-12-11 line 444: briefs 361c; **cue**: replace, replace_safe
  - 2026-12-19 line 41: briefs 415c, 416r, 417c, 418c, 436c, 438c, 442c, 446c, 448c, 450c, 451c

### `commit_basis`
- Origin (levers.json note or first brief naming it): none in note; first brief by number: 427c
- Briefs naming it (2): 427c, 436c
- Decisions entries (oldest first):
  - 2026-12-17 line 94: briefs 426c, 427c, 431c, 433c

### `commit_share`
- Origin (levers.json note or first brief naming it): none in note; first brief by number: 426c
- Briefs naming it (1): 426c
- Decisions entries: none

### `corporate_levy`
- Origin (levers.json note or first brief naming it): 284c, 285c, 293c; first brief by number: 284c
- Briefs naming it (4): 284c, 285c, 293c, 302c
- Decisions entries (oldest first):
  - 2026-12-02 line 1465: briefs 280c, 284c, 285c; **cue**: retired
  - 2026-12-06 line 643: briefs 268c

### `council_control`
- Origin (levers.json note or first brief naming it): 364c, 409c; first brief by number: 364c
- Briefs naming it (3): 364c, 386c, 391c
- Decisions entries (oldest first):
  - 2026-12-12 line 301: briefs 342c, 364c, 378c, 382c
  - 2026-12-15 line 126: briefs 409c; **cue**: replace

### `debt_paydown_fund`
- Origin (levers.json note or first brief naming it): 410c; first brief by number: none
- Briefs naming it (0): none
- Decisions entries: none

### `debt_paydown_share`
- Origin (levers.json note or first brief naming it): 410c; first brief by number: none
- Briefs naming it (0): none
- Decisions entries: none

### `debt_real_rate_pct`
- Origin (levers.json note or first brief naming it): none in note; first brief by number: none
- Briefs naming it (0): none
- Decisions entries: none

### `debt_stock_gdp_pct`
- Origin (levers.json note or first brief naming it): none in note; first brief by number: none
- Briefs naming it (0): none
- Decisions entries: none

### `declaration`
- Origin (levers.json note or first brief naming it): 428c; first brief by number: 016g
- Briefs naming it (15): 016g, 054c, 080r, 081g, 087c, 196c, 232c, 267c, 274c, 282c, 427c, 428c, 434c, 439r, 440c
- Decisions entries (oldest first):
  - 2026-12-02 line 1423: briefs 260c, 262c, 263c, 265c, 266c, 267c, 268c, 269c
  - 2026-12-02 line 1438: briefs 274c
  - 2026-12-16 line 115: briefs 415c, 428c, 429c, 430c
  - 2026-12-16 line 116: briefs 259c, 267c, 271c, 281c

### `effect_asset_pass`
- Origin (levers.json note or first brief naming it): 311c, 321c; first brief by number: none
- Briefs naming it (0): none
- Decisions entries: none

### `effect_base_pts`
- Origin (levers.json note or first brief naming it): 311c, 321c; first brief by number: none
- Briefs naming it (0): none
- Decisions entries: none

### `effect_capital_share`
- Origin (levers.json note or first brief naming it): 311c, 321c; first brief by number: 323r
- Briefs naming it (3): 323r, 410c, 411c
- Decisions entries: none

### `effect_debt_pct`
- Origin (levers.json note or first brief naming it): 311c, 321c; first brief by number: 321c
- Briefs naming it (4): 321c, 325r, 333c, 410c
- Decisions entries: none

### `effect_efficiency_pct`
- Origin (levers.json note or first brief naming it): 311c, 321c; first brief by number: none
- Briefs naming it (0): none
- Decisions entries: none

### `effect_growth_pts`
- Origin (levers.json note or first brief naming it): 311c, 321c; first brief by number: none
- Briefs naming it (0): none
- Decisions entries: none

### `effect_inflow_pct`
- Origin (levers.json note or first brief naming it): 311c, 321c; first brief by number: none
- Briefs naming it (0): none
- Decisions entries: none

### `effect_inflow_years`
- Origin (levers.json note or first brief naming it): 311c, 321c; first brief by number: none
- Briefs naming it (0): none
- Decisions entries: none

### `effect_level_pct`
- Origin (levers.json note or first brief naming it): 311c, 321c; first brief by number: none
- Briefs naming it (0): none
- Decisions entries: none

### `effect_productivity_pct`
- Origin (levers.json note or first brief naming it): 311c, 321c; first brief by number: 411c
- Briefs naming it (1): 411c
- Decisions entries: none

### `effect_ramp_years`
- Origin (levers.json note or first brief naming it): 311c, 321c; first brief by number: 321c
- Briefs naming it (2): 321c, 410c
- Decisions entries: none

### `effect_shock_absorb`
- Origin (levers.json note or first brief naming it): 311c, 321c; first brief by number: 333c
- Briefs naming it (1): 333c
- Decisions entries: none

### `effect_spend_elast`
- Origin (levers.json note or first brief naming it): 311c, 321c; first brief by number: 321c
- Briefs naming it (3): 321c, 324r, 410c
- Decisions entries (oldest first):
  - 2026-12-08 line 515: briefs 288c, 311c, 321c; **cue**: replace, replaced

### `effect_spend_share`
- Origin (levers.json note or first brief naming it): 311c, 321c; first brief by number: 321c
- Briefs naming it (5): 321c, 325r, 326r, 333c, 410c
- Decisions entries: none

### `flow_cap`
- Origin (levers.json note or first brief naming it): 396c; first brief by number: none
- Briefs naming it (0): none
- Decisions entries (oldest first):
  - 2026-12-13 line 221: briefs 396c

### `flow_cap_k`
- Origin (levers.json note or first brief naming it): 396c; first brief by number: none
- Briefs naming it (0): none
- Decisions entries: none

### `flow_cap_level`
- Origin (levers.json note or first brief naming it): 396c; first brief by number: none
- Briefs naming it (0): none
- Decisions entries: none

### `fund_base_elasticity`
- Origin (levers.json note or first brief naming it): none in note; first brief by number: none
- Briefs naming it (0): none
- Decisions entries: none

### `fund_base_gdp`
- Origin (levers.json note or first brief naming it): 413c; first brief by number: none
- Briefs naming it (0): none
- Decisions entries: none

### `fund_base_growth`
- Origin (levers.json note or first brief naming it): none in note; first brief by number: none
- Briefs naming it (0): none
- Decisions entries: none

### `fund_cap`
- Origin (levers.json note or first brief naming it): 313c, 336c, 361c; first brief by number: 288c
- Briefs naming it (13): 288c, 336c, 344c, 349c, 350c, 359c, 360c, 361c, 364c, 373c, 391c, 426c, 450c
- Decisions entries (oldest first):
  - 2026-12-10 line 480: briefs 350c; **cue**: replace, replacement
  - 2026-12-11 line 466: briefs 288c, 360c; **cue**: replace
  - 2026-12-11 line 470: briefs 288c, 360c; **cue**: replace
  - 2026-12-17 line 90: briefs 336c, 360c, 361c, 391c, 415c, 426c, 431c; **cue**: replace, replace_safe

### `fund_cap_gap`
- Origin (levers.json note or first brief naming it): 313c, 336c, 361c, 436c, 450c; first brief by number: 450c
- Briefs naming it (2): 450c, 456c
- Decisions entries (oldest first):
  - 2026-12-19 line 41: briefs 415c, 416r, 417c, 418c, 436c, 438c, 442c, 446c, 448c, 450c, 451c
  - 2026-12-20 line 26: briefs 442c, 450c, 456c; **cue**: retired

### `fund_cap_gap_ahead`
- Origin (levers.json note or first brief naming it): 313c, 336c, 361c, 436c, 450c; first brief by number: 450c
- Briefs naming it (1): 450c
- Decisions entries: none

### `fund_cap_gap_from`
- Origin (levers.json note or first brief naming it): 313c, 336c, 361c, 436c, 450c; first brief by number: 450c
- Briefs naming it (2): 450c, 456c
- Decisions entries (oldest first):
  - 2026-12-20 line 20: briefs 456c; **cue**: dropped, retired

### `fund_cap_gdp`
- Origin (levers.json note or first brief naming it): 313c, 336c, 361c, 391c; first brief by number: 391c
- Briefs naming it (4): 391c, 394c, 436c, 450c
- Decisions entries (oldest first):
  - 2026-12-17 line 90: briefs 336c, 360c, 361c, 391c, 415c, 426c, 431c; **cue**: replace, replace_safe

### `fund_cap_k`
- Origin (levers.json note or first brief naming it): 313c, 336c, 361c; first brief by number: 450c
- Briefs naming it (1): 450c
- Decisions entries: none

### `fund_cap_margin`
- Origin (levers.json note or first brief naming it): 313c, 336c, 361c; first brief by number: 450c
- Briefs naming it (1): 450c
- Decisions entries: none

### `fund_cap_p`
- Origin (levers.json note or first brief naming it): 313c, 336c, 361c; first brief by number: 450c
- Briefs naming it (1): 450c
- Decisions entries: none

### `fund_cost`
- Origin (levers.json note or first brief naming it): 304c; first brief by number: 288c
- Briefs naming it (7): 288c, 304c, 310c, 313c, 319c, 320c, 321c
- Decisions entries (oldest first):
  - 2026-12-07 line 578: briefs 304c
  - 2026-12-07 line 607: briefs 301c, 304c

### `fund_size_confidence`
- Origin (levers.json note or first brief naming it): none in note; first brief by number: none
- Briefs naming it (0): none
- Decisions entries: none

### `fund_size_horizon`
- Origin (levers.json note or first brief naming it): none in note; first brief by number: none
- Briefs naming it (0): none
- Decisions entries: none

### `fund_size_rule`
- Origin (levers.json note or first brief naming it): 426c; first brief by number: 426c
- Briefs naming it (4): 426c, 427c, 431c, 436c
- Decisions entries: none

### `gate_basis`
- Origin (levers.json note or first brief naming it): 431c, 436c, 456c; first brief by number: 456c
- Briefs naming it (1): 456c
- Decisions entries (oldest first):
  - 2026-12-20 line 20: briefs 456c; **cue**: dropped, retired

### `gate_commitment`
- Origin (levers.json note or first brief naming it): 431c; first brief by number: none
- Briefs naming it (0): none
- Decisions entries: none

### `gate_cover`
- Origin (levers.json note or first brief naming it): 456c; first brief by number: none
- Briefs naming it (0): none
- Decisions entries (oldest first):
  - 2026-12-20 line 20: briefs 456c; **cue**: dropped, retired

### `gate_k`
- Origin (levers.json note or first brief naming it): 456c; first brief by number: none
- Briefs naming it (0): none
- Decisions entries (oldest first):
  - 2026-12-20 line 20: briefs 456c; **cue**: dropped, retired

### `gate_retention`
- Origin (levers.json note or first brief naming it): 431c; first brief by number: none
- Briefs naming it (0): none
- Decisions entries: none

### `gate_return_pct`
- Origin (levers.json note or first brief naming it): 431c; first brief by number: none
- Briefs naming it (0): none
- Decisions entries: none

### `gate_tolerance`
- Origin (levers.json note or first brief naming it): 431c; first brief by number: none
- Briefs naming it (0): none
- Decisions entries: none

### `gate_years`
- Origin (levers.json note or first brief naming it): 431c; first brief by number: none
- Briefs naming it (0): none
- Decisions entries: none

### `gov_cooperates`
- Origin (levers.json note or first brief naming it): none in note; first brief by number: 304c
- Briefs naming it (2): 304c, 316c
- Decisions entries (oldest first):
  - 2026-12-07 line 578: briefs 304c

### `gov_cost_floor`
- Origin (levers.json note or first brief naming it): none in note; first brief by number: 304c
- Briefs naming it (3): 304c, 316c, 344c
- Decisions entries: none

### `gov_cost_share`
- Origin (levers.json note or first brief naming it): none in note; first brief by number: 304c
- Briefs naming it (2): 304c, 316c
- Decisions entries: none

### `gov_cost_years`
- Origin (levers.json note or first brief naming it): none in note; first brief by number: 304c
- Briefs naming it (2): 304c, 316c
- Decisions entries: none

### `horizon_years`
- Origin (levers.json note or first brief naming it): 295c; first brief by number: 295c
- Briefs naming it (2): 295c, 302c
- Decisions entries (oldest first):
  - 2026-12-07 line 626: briefs 268c, 295c

### `incidence`
- Origin (levers.json note or first brief naming it): 315c; first brief by number: 011g
- Briefs naming it (30): 011g, 012r, 016g, 027r, 053c, 055c, 084c, 086c, 266c, 270c, 285c, 286c, 287c, 288c, 293c, 296c, 305c, 315c, 318c, 319c, 354c, 357r, 358c, 411c, 430c, 434c, 442c, 443c, 444c, 448c
- Decisions entries (oldest first):
  - 2026-12-02 line 1425: briefs 260c, 270c; **cue**: retired
  - 2026-12-02 line 1452: briefs 268c, 287c, 288c; **cue**: replaced, retired, retires
  - 2026-12-07 line 549: briefs 313c, 314c, 315c, 316c, 317c, 318c; **cue**: retirement
  - 2026-12-07 line 562: briefs none
  - 2026-12-19 line 38: briefs 415c, 417c, 418c, 442c, 443c, 444c, 445c, 446c, 448c, 449c, 452r, 454r; **cue**: retired
  - 2026-12-19 line 40: briefs 260c, 416r, 442c, 448c, 451c, 452r, 453r, 454r; **cue**: retired
  - 2026-12-19 line 45: briefs 417c, 434c, 439r, 444c, 446c, 448c; **cue**: retired, retires

### `incidence_scope`
- Origin (levers.json note or first brief naming it): 315c, 354c; first brief by number: 288c
- Briefs naming it (3): 288c, 354c, 430c
- Decisions entries (oldest first):
  - 2026-12-10 line 492: briefs 288c, 354c; **cue**: no longer, retired

### `l_bound`
- Origin (levers.json note or first brief naming it): 349c; first brief by number: 288c
- Briefs naming it (6): 288c, 344c, 349c, 350c, 360c, 361c
- Decisions entries (oldest first):
  - 2026-12-10 line 480: briefs 350c; **cue**: replace, replacement
  - 2026-12-10 line 481: briefs none; **cue**: replace

### `levy_phase`
- Origin (levers.json note or first brief naming it): 301c, 411c; first brief by number: 301c
- Briefs naming it (3): 301c, 344c, 411c
- Decisions entries (oldest first):
  - 2026-12-07 line 596: briefs none
  - 2026-12-15 line 146: briefs 411c; **cue**: retirement

### `levy_phase_lines`
- Origin (levers.json note or first brief naming it): 301c, 411c; first brief by number: none
- Briefs naming it (0): none
- Decisions entries: none

### `levy_phase_years`
- Origin (levers.json note or first brief naming it): 301c, 411c; first brief by number: 301c
- Briefs naming it (1): 301c
- Decisions entries (oldest first):
  - 2026-12-07 line 596: briefs none

### `levy_top_up`
- Origin (levers.json note or first brief naming it): 412c; first brief by number: none
- Briefs naming it (0): none
- Decisions entries: none

### `lien_netting`
- Origin (levers.json note or first brief naming it): 425c, 433c; first brief by number: 415c
- Briefs naming it (3): 415c, 427c, 433c
- Decisions entries (oldest first):
  - 2026-12-16 line 106: briefs 433c; **cue**: dropped
  - 2026-12-17 line 92: briefs 415c, 426c, 427c, 428c, 431c, 432c; **cue**: replaced
  - 2026-12-17 line 94: briefs 426c, 427c, 431c, 433c
  - 2026-12-17 line 96: briefs 423c, 427c, 433c; **cue**: retired

### `line_anchor`
- Origin (levers.json note or first brief naming it): 255c, 338c, 341c, 435c; first brief by number: 288c
- Briefs naming it (8): 288c, 341c, 350c, 356c, 358c, 359c, 363r, 435c
- Decisions entries (oldest first):
  - 2026-12-18 line 56: briefs 435c, 437w; **cue**: no longer, retired
  - 2026-12-18 line 65: briefs 415c, 435c, 440c; **cue**: dropped

### `line_anchor_pct`
- Origin (levers.json note or first brief naming it): 255c, 338c, 341c, 435c; first brief by number: 341c
- Briefs naming it (1): 341c
- Decisions entries: none

### `line_growth`
- Origin (levers.json note or first brief naming it): 335c, 338c; first brief by number: 288c
- Briefs naming it (9): 288c, 338c, 340c, 349c, 350c, 356c, 359c, 363r, 410c
- Decisions entries: none

### `pace_carry`
- Origin (levers.json note or first brief naming it): 312c; first brief by number: 288c
- Briefs naming it (7): 288c, 312c, 319c, 344c, 359c, 361c, 385c
- Decisions entries (oldest first):
  - 2026-12-07 line 558: briefs 268c, 311c, 312c
  - 2026-12-11 line 435: briefs 288c, 359c
  - 2026-12-11 line 452: briefs 288c; **cue**: replace
  - 2026-12-11 line 459: briefs 288c, 361c; **cue**: replace
  - 2026-12-11 line 462: briefs 350c, 356c, 359c
  - 2026-12-11 line 467: briefs 288c
  - 2026-12-15 line 135: briefs 408c; **cue**: replaced

### `pension_gain_lien`
- Origin (levers.json note or first brief naming it): 138c, 419c, 421c, 425c, 433c; first brief by number: 425c
- Briefs naming it (7): 425c, 427c, 428c, 431c, 433c, 434c, 449c
- Decisions entries (oldest first):
  - 2026-12-16 line 108: briefs 414w, 415c, 421c, 427c, 433c
  - 2026-12-16 line 119: briefs 419c, 421c, 425c, 426c
  - 2026-12-17 line 96: briefs 423c, 427c, 433c; **cue**: retired

### `promise_cap_form`
- Origin (levers.json note or first brief naming it): none in note; first brief by number: 339c
- Briefs naming it (1): 339c
- Decisions entries: none

### `promise_ceiling`
- Origin (levers.json note or first brief naming it): none in note; first brief by number: 339c
- Briefs naming it (2): 339c, 350c
- Decisions entries: none

### `promise_cover`
- Origin (levers.json note or first brief naming it): 313c; first brief by number: 313c
- Briefs naming it (2): 313c, 339c
- Decisions entries: none

### `promise_defer`
- Origin (levers.json note or first brief naming it): none in note; first brief by number: 339c
- Briefs naming it (1): 339c
- Decisions entries: none

### `promise_fall`
- Origin (levers.json note or first brief naming it): none in note; first brief by number: 313c
- Briefs naming it (2): 313c, 344c
- Decisions entries: none

### `promise_k`
- Origin (levers.json note or first brief naming it): none in note; first brief by number: 339c
- Briefs naming it (2): 339c, 344c
- Decisions entries: none

### `promise_q`
- Origin (levers.json note or first brief naming it): none in note; first brief by number: 339c
- Briefs naming it (1): 339c
- Decisions entries: none

### `promise_regime`
- Origin (levers.json note or first brief naming it): 339c; first brief by number: 288c
- Briefs naming it (5): 288c, 339c, 350c, 356c, 359c
- Decisions entries: none

### `rate_control`
- Origin (levers.json note or first brief naming it): 249c, 364c, 399c; first brief by number: 392c
- Briefs naming it (3): 392c, 399c, 400c
- Decisions entries (oldest first):
  - 2026-12-13 line 218: briefs 392c, 399c
  - 2026-12-13 line 225: briefs 397c, 399c
  - 2026-12-14 line 200: briefs 399c
  - 2026-12-14 line 208: briefs 386c, 399c

### `repay_rate_pct`
- Origin (levers.json note or first brief naming it): 431c; first brief by number: none
- Briefs naming it (0): none
- Decisions entries: none

### `repay_share`
- Origin (levers.json note or first brief naming it): 431c; first brief by number: none
- Briefs naming it (0): none
- Decisions entries: none

### `reserve_unit_gdp`
- Origin (levers.json note or first brief naming it): 320c; first brief by number: 320c
- Briefs naming it (2): 320c, 344c
- Decisions entries: none

### `retired_share`
- Origin (levers.json note or first brief naming it): 443c; first brief by number: 443c
- Briefs naming it (1): 443c
- Decisions entries (oldest first):
  - 2026-12-19 line 49: briefs 443c; **cue**: retired, retired_share

### `retirement_order`
- Origin (levers.json note or first brief naming it): 276c; first brief by number: 266c
- Briefs naming it (3): 266c, 276c, 312c
- Decisions entries (oldest first):
  - 2026-12-02 line 1436: briefs 276c; **cue**: retirement_order
  - 2026-12-02 line 1440: briefs 266c, 276c; **cue**: retired, retirement_order, retirement_pace

### `retirement_pace`
- Origin (levers.json note or first brief naming it): 276c; first brief by number: 276c
- Briefs naming it (3): 276c, 277c, 344c
- Decisions entries (oldest first):
  - 2026-12-02 line 1440: briefs 266c, 276c; **cue**: retired, retirement_order, retirement_pace
  - 2026-12-02 line 1443: briefs 277c, 278c; **cue**: retirement, retirement_pace
  - 2026-12-02 line 1445: briefs 268c, 277c; **cue**: retired, retirement_pace

### `return_size_base`
- Origin (levers.json note or first brief naming it): none in note; first brief by number: none
- Briefs naming it (0): none
- Decisions entries: none

### `return_size_effect`
- Origin (levers.json note or first brief naming it): 401c, 413c; first brief by number: 401c
- Briefs naming it (1): 401c
- Decisions entries (oldest first):
  - 2026-12-15 line 149: briefs 413c; **cue**: instead of

### `return_size_floor`
- Origin (levers.json note or first brief naming it): none in note; first brief by number: none
- Briefs naming it (0): none
- Decisions entries: none

### `return_size_q`
- Origin (levers.json note or first brief naming it): none in note; first brief by number: none
- Briefs naming it (0): none
- Decisions entries: none

### `ringfence`
- Origin (levers.json note or first brief naming it): 426c, 431c; first brief by number: none
- Briefs naming it (0): none
- Decisions entries: none

### `ringfence_confidence`
- Origin (levers.json note or first brief naming it): 426c, 431c; first brief by number: none
- Briefs naming it (0): none
- Decisions entries: none

### `ringfence_horizon`
- Origin (levers.json note or first brief naming it): 426c, 431c; first brief by number: none
- Briefs naming it (0): none
- Decisions entries: none

### `sustain_gate`
- Origin (levers.json note or first brief naming it): 431c; first brief by number: 456c
- Briefs naming it (1): 456c
- Decisions entries: none

### `threshold_path`
- Origin (levers.json note or first brief naming it): none in note; first brief by number: 298c
- Briefs naming it (8): 298c, 299c, 303c, 317c, 319c, 385c, 386c, 424c
- Decisions entries (oldest first):
  - 2026-12-06 line 631: briefs 294c, 297g, 298c, 299c; **cue**: dropped
  - 2026-12-07 line 627: briefs 298c
  - 2026-12-12 line 343: briefs 268c, 288c, 298c, 317c, 319c; **cue**: replacement
  - 2026-12-15 line 127: briefs 424c

### `window_base`
- Origin (levers.json note or first brief naming it): none in note; first brief by number: 446c
- Briefs naming it (1): 446c
- Decisions entries (oldest first):
  - 2026-12-19 line 39: briefs 446c

### `window_deferral`
- Origin (levers.json note or first brief naming it): none in note; first brief by number: none
- Briefs naming it (0): none
- Decisions entries (oldest first):
  - 2026-12-19 line 39: briefs 446c

### `window_levy`
- Origin (levers.json note or first brief naming it): none in note; first brief by number: none
- Briefs naming it (0): none
- Decisions entries (oldest first):
  - 2026-12-19 line 39: briefs 446c

### `window_select`
- Origin (levers.json note or first brief naming it): none in note; first brief by number: none
- Briefs naming it (0): none
- Decisions entries (oldest first):
  - 2026-12-19 line 39: briefs 446c

### `window_stagger`
- Origin (levers.json note or first brief naming it): none in note; first brief by number: none
- Briefs naming it (0): none
- Decisions entries (oldest first):
  - 2026-12-19 line 39: briefs 446c

### `axes.tau_m`
- Origin (levers.json note or first brief naming it): none in note; first brief by number: 031s
- Briefs naming it (36): 031s, 045g, 049c, 055c, 073c, 083c, 086c, 087c, 090c, 124c, 152c, 191c, 194c, 221c, 223c, 241c, 246c, 247c, 248c, 249c, 260c, 265c, 284c, 286c, 288c, 293c, 294c, 295c, 319c, 352c, 392c, 397c, 400c, 412c, 434c, 444c
- Decisions entries (oldest first):
  - 2026-11-20 line 718: briefs none
  - 2026-12-06 line 654: briefs 284c, 285c, 293c
  - 2026-12-06 line 655: briefs 294c
  - 2026-12-07 line 504: briefs 286c
  - 2026-12-07 line 505: briefs 295c
  - 2026-12-07 line 506: briefs none
  - 2026-12-07 line 507: briefs none
  - 2026-12-07 line 508: briefs none; **cue**: replacement
  - 2026-12-07 line 541: briefs none
  - 2026-12-13 line 239: briefs 392c, 397c, 400c

### `axes.k_ln`
- Origin (levers.json note or first brief naming it): none in note; first brief by number: 045g
- Briefs naming it (23): 045g, 073c, 087c, 124c, 152c, 166c, 191c, 194c, 221c, 223c, 241c, 246c, 247c, 248c, 249c, 260c, 286c, 288c, 294c, 392c, 397c, 400c, 408c
- Decisions entries (oldest first):
  - 2026-12-07 line 504: briefs 286c
  - 2026-12-13 line 239: briefs 392c, 397c, 400c
  - 2026-12-14 line 199: briefs none

### `axes.tau_0`
- Origin (levers.json note or first brief naming it): none in note; first brief by number: 031s
- Briefs naming it (31): 031s, 045g, 049c, 073c, 087c, 090c, 124c, 191c, 194c, 221c, 223c, 241c, 246c, 247c, 248c, 249c, 260c, 265c, 283r, 284c, 285c, 286c, 288c, 293c, 294c, 298c, 397c, 400c, 411c, 434c, 440c
- Decisions entries (oldest first):
  - 2026-12-02 line 1453: briefs 268c, 281c, 283r, 284c, 285c, 288c, 289r, 290c; **cue**: retired
  - 2026-12-07 line 504: briefs 286c
  - 2026-12-17 line 100: briefs 415c, 430c, 432c, 434c

### `axes.threshold_ratio`
- Origin (levers.json note or first brief naming it): none in note; first brief by number: 260c
- Briefs naming it (1): 260c
- Decisions entries: none

### `threshold_path.path`
- Origin (levers.json note or first brief naming it): none in note; first brief by number: 004s
- Briefs naming it (251): 004s, 006c, 009c, 010s, 011g, 012r, 014g, 018s, 019s, 021s, 030c, 031s, 035g, 036r, 039g, 041r, 043r, 044c, 049c, 050c, 052c, 053c, 054c, 055c, 057c, 060c, 061s, 064s, 066c, 075c, 080r, 083c, 084c, 085c, 086c, 087c, 088c, 089c, 090c, 093r, 110c, 111c, 114c, 117c, 118c, 120c, 121c, 124c, 125c, 126c, 127c, 128c, 130c, 132c, 133c, 135c, 136c, 137c, 138c, 139c, 140c, 145r, 146r, 148c, 149c, 151c, 152c, 153c, 160c, 161c, 162c, 163c, 164c, 165c, 166c, 167c, 168c, 169c, 170c, 171c, 172c, 173c, 175r, 180c, 182c, 183c, 186c, 187c, 188g, 189c, 190c, 191c, 192c, 193c, 195c, 196c, 197c, 198c, 199c, 200c, 201c, 207c, 208c, 209c, 211c, 212c, 213c, 214c, 215c, 216c, 217c, 220c, 221c, 222c, 223c, 226r, 228c, 229c, 230c, 231c, 234c, 235c, 236r, 237c, 238c, 239c, 240c, 241c, 243c, 244c, 245c, 246c, 247c, 248c, 249c, 250c, 251c, 253c, 255c, 256c, 257c, 258c, 259c, 263c, 265c, 266c, 267c, 268c, 269c, 270c, 271c, 272c, 273c, 275c, 276c, 277c, 278c, 279c, 280c, 281c, 282c, 284c, 285c, 286c, 288c, 291c, 292c, 293c, 294c, 295c, 296c, 298c, 299c, 300c, 302c, 303c, 304c, 305c, 306c, 307c, 308c, 309c, 310c, 311c, 312c, 313c, 314c, 315c, 316c, 317c, 318c, 319c, 321c, 322r, 334c, 335c, 339c, 340c, 342c, 349c, 350c, 352c, 353c, 356c, 359c, 360c, 361c, 364c, 370c, 380c, 381c, 382c, 383c, 385c, 386c, 387c, 389c, 392c, 393w, 398c, 399c, 400c, 401c, 403c, 405c, 406w, 407c, 410c, 415c, 421c, 424c, 425c, 426c, 427c, 428c, 431c, 433c, 434c, 435c, 436c, 442c, 443c, 444c, 445c, 446c, 450c, 451c, 456c, 460r, 463c, 466c
- Decisions entries (oldest first):
  - 2026-11-15 line 780: briefs none
  - 2026-11-16 line 735: briefs none
  - 2026-11-16 line 736: briefs none; **cue**: retired
  - 2026-11-16 line 746: briefs none
  - 2026-11-16 line 762: briefs none
  - 2026-11-20 line 722: briefs 055c; **cue**: retired
  - 2026-11-20 line 723: briefs 083c, 089c; **cue**: retirement
  - 2026-11-30 line 1237: briefs none; **cue**: replace
  - 2026-12-01 line 1243: briefs 213c, 214c, 216c
  - 2026-12-01 line 1248: briefs 215c, 216c; **cue**: retired
  - 2026-12-01 line 1251: briefs 208c; **cue**: replaced
  - 2026-12-01 line 1267: briefs 216c
  - 2026-12-01 line 1271: briefs 214c, 216c, 221c
  - 2026-12-01 line 1304: briefs none; **cue**: replacement
  - 2026-12-02 line 1336: briefs none; **cue**: replace
  - 2026-12-02 line 1356: briefs 221c, 234c
  - 2026-12-02 line 1360: briefs 234c
  - 2026-12-02 line 1375: briefs 236r, 237c
  - 2026-12-02 line 1385: briefs none; **cue**: replacement
  - 2026-12-02 line 1392: briefs 240c; **cue**: replaced
  - 2026-12-02 line 1396: briefs 249c; **cue**: replacement
  - 2026-12-02 line 1399: briefs 237c, 239c, 241c, 242c, 244c, 245c, 246c, 247c, 248c, 249c; **cue**: retired
  - 2026-12-02 line 1401: briefs 217c, 241c, 245c, 246c, 247c, 248c, 249c, 250c; **cue**: retired
  - 2026-12-02 line 1426: briefs 256c, 258c, 259c, 262c, 263c, 265c, 267c, 479x; **cue**: retired
  - 2026-12-02 line 1433: briefs 275c
  - 2026-12-02 line 1446: briefs 268c, 278c; **cue**: replaced, retired
  - 2026-12-02 line 1448: briefs 278c, 279c, 280c
  - 2026-12-02 line 1450: briefs 281c, 283r, 284c, 285c, 286c, 287c, 288c, 289r; **cue**: replaced, retired
  - 2026-12-02 line 1451: briefs 268c, 274c, 277c, 279c, 280c; **cue**: replacement, retired
  - 2026-12-02 line 1452: briefs 268c, 287c, 288c; **cue**: replaced, retired, retires
  - 2026-12-02 line 1464: briefs 268c, 279c, 280c, 287c, 288c, 292c; **cue**: dropped, retired
  - 2026-12-06 line 497: briefs 302c
  - 2026-12-06 line 651: briefs 293c, 296c; **cue**: replacement, retirement
  - 2026-12-07 line 534: briefs 315c
  - 2026-12-07 line 555: briefs none
  - 2026-12-07 line 563: briefs 308c
  - 2026-12-07 line 573: briefs 268c; **cue**: replace, replaced
  - 2026-12-07 line 581: briefs 256c, 272c, 307c
  - 2026-12-07 line 585: briefs 304c; **cue**: replace
  - 2026-12-07 line 586: briefs 304c, 308c, 309c, 310c
  - 2026-12-07 line 601: briefs none; **cue**: retirement
  - 2026-12-07 line 611: briefs 296c, 300c
  - 2026-12-07 line 612: briefs none
  - 2026-12-07 line 613: briefs none; **cue**: replaced, retired
  - 2026-12-07 line 622: briefs none; **cue**: overrides, retirement
  - 2026-12-07 line 626: briefs 268c, 295c
  - 2026-12-07 line 627: briefs 298c
  - 2026-12-08 line 515: briefs 288c, 311c, 321c; **cue**: replace, replaced
  - 2026-12-08 line 521: briefs 146r, 308c, 314c
  - 2026-12-10 line 473: briefs 288c, 359c
  - 2026-12-11 line 431: briefs 359c, 362c, 366c
  - 2026-12-12 line 343: briefs 268c, 288c, 298c, 317c, 319c; **cue**: replacement
  - 2026-12-12 line 360: briefs none
  - 2026-12-12 line 361: briefs 364c
  - 2026-12-12 line 362: briefs none
  - 2026-12-12 line 368: briefs 380c; **cue**: retired
  - 2026-12-12 line 386: briefs 382c
  - 2026-12-12 line 397: briefs 288c, 359c, 361c, 366c, 373c
  - 2026-12-14 line 203: briefs 407c; **cue**: no longer
  - 2026-12-15 line 132: briefs 421c, 422r, 423c
  - 2026-12-15 line 135: briefs 408c; **cue**: replaced
  - 2026-12-16 line 119: briefs 419c, 421c, 425c, 426c
  - 2026-12-17 line 102: briefs 426c, 431c, 433c; **cue**: replacement, retired

### `threshold_path.index`
- Origin (levers.json note or first brief naming it): none in note; first brief by number: 002g
- Briefs naming it (70): 002g, 004s, 008g, 021s, 026g, 029s, 031s, 044c, 062s, 063s, 070c, 078c, 090c, 092c, 110c, 130c, 146r, 148c, 160c, 164c, 173c, 175r, 217c, 218r, 227c, 228c, 230c, 232c, 235c, 242c, 247c, 248c, 249c, 250c, 258c, 268c, 275c, 282c, 288c, 289r, 290c, 298c, 307c, 308c, 315c, 319c, 321c, 335c, 338c, 341c, 346c, 347c, 352c, 364c, 370c, 371r, 373c, 374c, 378c, 385c, 394c, 416r, 421c, 424c, 425c, 427c, 428c, 439r, 445c, 447r
- Decisions entries (oldest first):
  - 2026-12-02 line 1332: briefs 228c
  - 2026-12-02 line 1347: briefs 228c; **cue**: replacement
  - 2026-12-02 line 1373: briefs 235c
  - 2026-12-02 line 1382: briefs none
  - 2026-12-02 line 1395: briefs 236r, 237c, 244c, 246c, 247c, 248c; **cue**: override
  - 2026-12-07 line 581: briefs 256c, 272c, 307c
  - 2026-12-15 line 127: briefs 424c
  - 2026-12-15 line 128: briefs 419c, 421c
  - 2026-12-15 line 130: briefs 409c, 415c, 421c, 422r, 423c, 424c
  - 2026-12-15 line 132: briefs 421c, 422r, 423c
  - 2026-12-15 line 133: briefs 419c; **cue**: instead of, replaced
  - 2026-12-16 line 119: briefs 419c, 421c, 425c, 426c
  - 2026-12-19 line 44: briefs 416r, 436c

### `pack_mappings.x1_pointers`
- Origin (levers.json note or first brief naming it): none in note; first brief by number: 048c
- Briefs naming it (1): 048c
- Decisions entries: none

### `pack_mappings.x1_skipped`
- Origin (levers.json note or first brief naming it): none in note; first brief by number: 048c
- Briefs naming it (1): 048c
- Decisions entries: none

### `pack_mappings.parts`
- Origin (levers.json note or first brief naming it): none in note; first brief by number: 047c
- Briefs naming it (56): 047c, 048c, 052c, 053c, 055c, 084c, 086c, 131r, 136c, 145r, 146r, 153c, 154c, 176c, 178c, 183c, 184c, 190c, 191c, 198c, 200c, 230c, 231c, 232c, 244c, 260c, 288c, 291c, 292c, 296c, 321c, 324r, 335c, 340c, 341c, 381c, 385c, 386c, 389c, 390c, 391c, 392c, 397c, 398c, 399c, 400c, 404c, 415c, 416r, 418c, 426c, 428c, 435c, 436c, 437w, 442c
- Decisions entries (oldest first):
  - 2026-11-16 line 751: briefs none
  - 2026-11-27 line 680: briefs 178c
  - 2026-12-12 line 313: briefs 382c, 385c
  - 2026-12-12 line 335: briefs 364c, 386c
  - 2026-12-12 line 393: briefs 288c, 359c; **cue**: replacement, retired
  - 2026-12-13 line 218: briefs 392c, 399c

### `pack_mappings.parts_tol`
- Origin (levers.json note or first brief naming it): none in note; first brief by number: none
- Briefs naming it (0): none
- Decisions entries: none

### `pack_mappings.wealth_eta`
- Origin (levers.json note or first brief naming it): none in note; first brief by number: 209c
- Briefs naming it (1): 209c
- Decisions entries: none

### `pack_mappings.payer_taxes`
- Origin (levers.json note or first brief naming it): none in note; first brief by number: 053c
- Briefs naming it (5): 053c, 055c, 083c, 084c, 086c
- Decisions entries (oldest first):
  - 2026-11-20 line 724: briefs 055c, 084c, 085c, 086c, 087c, 088c, 089c

### `pack_mappings.groups`
- Origin (levers.json note or first brief naming it): none in note; first brief by number: 047c
- Briefs naming it (34): 047c, 048c, 067c, 084c, 085c, 086c, 087c, 088c, 091g, 092c, 102r, 121c, 124c, 129r, 151c, 152c, 178c, 186c, 193c, 196c, 197c, 212c, 303c, 322r, 335c, 337r, 342c, 345c, 352c, 360c, 416r, 431c, 447r, 455r
- Decisions entries (oldest first):
  - 2026-12-20 line 33: briefs 454r, 455r

### `pack_mappings.x2`
- Origin (levers.json note or first brief naming it): none in note; first brief by number: 048c
- Briefs naming it (3): 048c, 389c, 433c
- Decisions entries (oldest first):
  - 2026-12-16 line 119: briefs 419c, 421c, 425c, 426c
