# 427c item 4: the switches run 10 reads

Tree: `origin/main` at c2eafec7 plus this branch (no default changed). Defaults are the readers' (`runner/switches.py`, `core/*.py`) and `model/model_v3/levers.json`. "Run 9 BASE" is what `results/292c-headline/run.py` `BASE` and `arms9` set for a cell (run 9, 392c); the run 10 setting of each is 415c's choice, so that column stays open until the grid is approved. 428c and 434c have not merged: add their rows when they do (rerun this table before the S3 report).

| switch (lever key) | default | what run 9's BASE sets | added by | what a run 10 cell means |
|---|---|---|---|---|
| `pension_gain_lien` | `on` | not set in run 9 (the lever did not exist; run 9 cells are lien off) | 425c; on by default since 433c | on: the pension-gain lien is charged and accrued; off reproduces run 9 |
| `lien_netting` | `net` | not set | 433c (a council decision) | net: the lien is netted from the pension, so the assessment reads the net pension; `gross` is an upper bound on receipts |
| `threshold_path.index` | `gdp_pc` | not set (gdp_pc) | 424c | W_min moves with GDP per head; `asset` and `none` are the labelled alternatives, neither chosen |
| `fund_size_rule` | `off` | not set | 426c | off: no hook registered, every number as before. On needs `commit_basis` (no default), `fund_size_confidence`, `fund_size_horizon`, `commit_share`; 426c's S3 found breach at least 19.5% under every basis, so it is a diagnosis, not a candidate |
| `commit_basis` | `off` (required with the rule on: `full`, `incremental`, `as_built`) | not set | 426c | only read with `fund_size_rule` on |
| `ringfence` (+ `ringfence_confidence`, `ringfence_horizon`) | `off` (1-in-20, 1 year when on) | not set | 431c | on: a floor K on L that replacement and planned draws cannot take and refunds can |
| backstop recovery `repay_share`, `repay_rate_pct` | `off` (share 1, no interest when on); needs `promise_regime` backstop | not set | 431c | the surplus above S* + L* repays the backstop claim |
| replacement gate `sustain_gate` (+ `gate_commitment`, `gate_retention`, `gate_return_pct`, `gate_tolerance`, `gate_years`) | `off` (step, 0.25, 4.74, 1.00, 5 when on) | not set | 431c | on: a replacement step opens only inside the sustainable envelope |
| two-phase control `council_control.phase2_f` (+ `phase2_year` or `phase2_cover`) | `None` (off) | not set (the council runs as in 364c; `arms9` has the proactive base control, lag 1) | 409c | off: one pace rule throughout; on: a positive f is capped from the phase-two year or cover |
| `council_control` | `off` | the council is the run's own (`cs.COUNCIL`, k 3, levels 5, r 10 to 30, lag 0) in the headline; arms set `BASE_CTL` at lag 0 or 1 | 364c | off: the unreactive rule |
| `return_size_effect` (+ `return_size_base`, `_floor`, `_q`, `fund_base_gdp`) | `off` | not set | 401c; the share form 413c | off: the fund earns the household-wealth return at any size |
| `promise_regime` | `rule` | `BACKSTOP` | 339c | the headline cell runs the backstop promise |
| `line_anchor` | `arm` | `external` | 341c | the external anchor |
| `line_growth` | `persons` | `cohort` | 341c | cohort lines |
| `incidence_scope` | `six` | `nine` | 354c | the nine's incidence |
| `retirement_order` | `parallel` | the council's driver sets `ascending` | 276c (as the test names it) | (the register line 31 still says one at a time; 344c) |
| `pace_carry` | `off` | `carry=True` | 312c | accepted and ignored under `parallel` (brief-suggestions, 344c) |
| `fund_cap`, `cap_release` | `off`, `replace` | `fcap=None` in the BASE; `fund_cap_gdp` arms set it | 336c, 361c (and 391c's GDP form) | the fund cap is one cap: `fund_cap`, `fund_cap_gdp` and `fund_size_rule` are exclusive |

Rows still to be confirmed against 415c's grid: whether any cell sets `ringfence`, `sustain_gate`, `repay_*` or the two-phase control (all four are off by default and byte-neutral when off).
