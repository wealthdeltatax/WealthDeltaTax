"""
waterfall.py -- the fund waterfall, the L backstop and the failure events (model v3, brief 213c, `model-specs/swf-redesign.md` sections 3, 4 and the year of 6)
================================================================================================================================================================
Layer L1 (numpy and fund_design only); `revenue.revenue(waterfall=...)` calls it. Off by default: the 207c capped fund (`design=`) and `fund()` stay reachable.
Flows are billions of pounds, real, arrays (T, P). RECEIPTS AND REFUNDS ARE GROSS AND SEPARATE: refunds are paid first, before the year's tax arrives.

S-ONLY ACCOUNTING. S is the first-line refund reserve and is paid out only as refunds (author, 2026-11-30). L is the second line: it pays refunds S cannot (a dated flag, not a failure),
tops S up when revenue is short, and meets the replacement of cut taxes. A draw from L is recorded apart by purpose: for refunds, for S, for replacement, for the planned cut.

The year, steps 1 to 6 as the specification orders them (step 7, the cut, is 208c's: a hook, a no-op by default):
1 pay refunds due (this year's and any carried): S, then L; the rest is unpaid, a FUND FAILURE, carried.   2 receive receipts; the carried refund is paid from them first. The year's return revalues the opening S and L before step 1.
3 pay the running cost (cash, then L; S is for refunds only; `o` basis points of the fund's assets, below); unpaid is a fund failure, carried; with `gov` (304c, `fund_cost: government`) the government pays its share first (the grant) and claims what cash and L cannot meet, a transfer and not a failure.   4 restore S to S* (S above S* goes to the residual), from cash, then L.
5 replace D_t, the revenue of taxes already cut: cash, then L; what L cannot meet is a POLITICAL FAILURE (not fund debt).   6 refill L to L* = max(l A, n (D_t + Delta_t)).
After 6: the surplus is S + L + cash above the cap C = S* + L* (flag `cap`, default true): released, the cash that leaves the fund. With `cap` false it stays in L above target and is reported.
With `fund_cap` (336c, model-specs/fund-cap.md; off by default), L above a multiple of L* at the end of the year is released: to faster cuts (the hook's `cap_cut`) or back to the payers (`rebate`).
`swap56` runs 6 before 5 (the guru's placement is 5 before 6, Proposed); it is for the report only.
One cash simplification, labelled: the year is annual, receipts arrive after refunds, and there is no intra-year timing; the return on the opening S and L accrues before the year's refunds are paid
(a refund is paid from the balance as revalued) and is never cash, so non-cash value changes are not available to pay anything beyond the balances themselves. The running cost is `o / 10000` times S + L at the start of the year, after the year's return has revalued them and before refunds are paid (219c; the guru's placement, Proposed: the 218r note says average assets, but the closing balance depends on the cost). An empty fund has no new cost; a cost carried unpaid is not charged again. `o` is zero by default, so nothing changes until a caller passes it. Fund units and the council adjusting A are not modelled.
"""

from __future__ import annotations

import numpy as np

from model_v3.core import asset_base as ab, flow_rule as fr, fund_design as fd

EXTRA = dict(n=0.0, o=0.0, cap=True)      # n: years of (D + Delta) in L*; n = 0 is the plain 3 A comparator. o: running cost, basis points of fund assets a year (219c). cap: the cap binds.
TOL = 1e-9
USES = ('replace', 'rebate', 'replace_safe')   # 336c: the lever `cap_release`; 361c: replace_safe
EVENTS = ('s_zero_after_refunds', 'l_backstop', 'l_tops_s', 's_below', 'l_below', 'refund_unpaid', 'cost_unpaid', 'political', 'gov_claim')


class NoHook:
    """208c's interface, a no-op: `demand(t)` -> (D_t, Delta_t) (revenue already replaced a year, cost of the next planned step); `after(t, residual, S, L, surplus, St, Lt)` -> (planned, extra) cut draws,
    given the year's targets S* and L* (the fill rule and the pause read them)."""
    def __init__(self, P):
        self.z = np.zeros(P)

    def demand(self, t):
        return self.z, self.z

    def after(self, t, residual, S, L, surplus, St, Lt):
        return self.z, self.z

    def cap_cut(self, t, X, council_ok=False):                                        # 351c B2: no hook, no replacement to fund: all of the released cap is rebated
        return self.z, X

    def reversal(self, t):                                                            # 391c: no council, no reversal
        return np.zeros(self.z.shape, bool)

    def floor(self, t):
        return self.z

    def safe_room(self, t, L):                                                        # 361c: no replacement, no D to cover: no limit
        return np.full_like(self.z, np.inf)


def cap_setting(levers):
    """336c: the levers `fund_cap` ('off' or a multiple of L*, from 1) and `cap_release`; None when off, so a run and its record are as before.
    391c: the lever `fund_cap_gdp` ('off' or a multiple g > 0 of GDP): L above g x GDP at the end of the year is released the same way (`gdp` True in the dict). Only one of the two forms may be on."""
    c, u, g = levers.get('fund_cap', 'off'), levers.get('cap_release', 'replace'), levers.get('fund_cap_gdp', 'off')
    if u not in USES or (c != 'off' and (isinstance(c, bool) or not isinstance(c, (int, float)) or not c >= 1)):
        raise ValueError(f'fund_cap is off or a number from 1, cap_release one of {USES}: {c!r}, {u!r}')
    if g != 'off' and (isinstance(g, bool) or not isinstance(g, (int, float)) or not g > 0):
        raise ValueError(f'fund_cap_gdp is off or a multiple of GDP above 0: {g!r}')
    if g != 'off' and c != 'off':
        raise ValueError('fund_cap and fund_cap_gdp are two forms of one cap: set one of them')
    return dict(multiple=float(g), use=u, gdp=True) if g != 'off' else None if c == 'off' else dict(multiple=float(c), use=u)


def unit_setting(levers):
    """320c: the lever `reserve_unit_gdp` ('off' or a share g > 0 of GDP, percent): A = g / 100 x GDP, not the receipts' A. None when off, so a run and its record are as before."""
    g = levers.get('reserve_unit_gdp', 'off')
    if g != 'off' and (isinstance(g, bool) or not isinstance(g, (int, float)) or not g > 0):
        raise ValueError(f'reserve_unit_gdp is off or a percent of GDP above 0: {g!r}')
    return None if g == 'off' else float(g)


def bound_setting(levers):
    """349c: the lever `l_bound` ('off', 'a3' or a multiple g > 0 of GDP): the l A part of L* taken from A3 (the mean refund), or capped at g x GDP. None when off, so a run and its record are as before."""
    b = levers.get('l_bound', 'off')
    if b == 'a3':
        return b
    if b != 'off' and (isinstance(b, bool) or not isinstance(b, (int, float)) or not b > 0):
        raise ValueError(f"l_bound is off, a3 or a multiple of GDP above 0: {b!r}")
    return None if b == 'off' else float(b)


def return_size_setting(levers):
    """401c: the lever `return_size_effect` ('off', 'on' or 'share'). on: `return_size_base` M (a multiple of GDP above 0), `return_size_floor` r_floor (a real return) and `return_size_q` (above 0): the year's return is r_floor + (r - r_floor) / (1 + (K / (M GDP))^q) on the opening fund K = S + L. 413c share: core/asset_base.py. None when off, so a run and its record are as before."""
    if (e := levers.get('return_size_effect', 'off')) not in ('off', 'on', 'share'):
        raise ValueError(f'return_size_effect is off, on or share: {e!r}')
    if e != 'on':
        return None if e == 'off' else ab.setting(levers)
    m, f, q = (levers.get(k) for k in ('return_size_base', 'return_size_floor', 'return_size_q'))
    if any(isinstance(v, bool) or not isinstance(v, (int, float)) for v in (m, f, q)) or not (m > 0 and q > 0):
        raise ValueError(f'return_size_effect on needs return_size_base and return_size_q above 0 and a number return_size_floor: {m!r}, {f!r}, {q!r}')
    return dict(base=float(m), floor=float(f), q=float(q))


def paydown_setting(levers):
    """410c: the levers `debt_paydown_share` q (0, off, to 0.5) and `debt_paydown_fund` (model-specs/effects.md). None when q is 0: the constants are then not read."""
    q = levers.get('debt_paydown_share', 0)
    if q == 0 and not isinstance(q, bool):
        return None
    how, i, b = levers.get('debt_paydown_fund', 'moved'), levers.get('debt_real_rate_pct'), levers.get('debt_stock_gdp_pct')
    num = lambda v: isinstance(v, (int, float)) and not isinstance(v, bool)
    if not (num(q) and 0 < q <= 0.5 and how in ('moved', 'held') and num(i) and i >= 0 and num(b) and b > 0):
        raise ValueError(f'debt_paydown_share lies in [0, 0.5], debt_paydown_fund is moved or held, debt_real_rate_pct at least 0, debt_stock_gdp_pct above 0: {q!r} {how!r} {i!r} {b!r}')
    return dict(q=float(q), how=how, rate=float(i), stock=float(b))


def check(cfg):
    """(design, n, o, cap) with the defaults filled in; ValueError outside the options."""
    cfg = dict(cfg or {})
    cfg.pop('gov', None)                                                              # 304c: the government's part of the running cost is read by waterfall_fund
    cfg.pop('fund_cap', None)                                                         # 336c: cap_setting's dict (391c: and its GDP form), read by waterfall_fund
    cfg.pop('flow_cap', None)                                                         # 396c: flow_rule.setting's dict, read by waterfall_fund
    cfg.pop('l_bound', None)                                                          # 349c: bound_setting's value, read by waterfall_fund
    cfg.pop('return_size', None)                                                      # 401c: return_size_setting's dict, read by waterfall_fund
    cfg.pop('reserve_gdp', None)                                                      # 320c: unit_setting's share, read by waterfall_fund
    cfg.pop('couple', None)                                                          # 411c: the coupled levy's arrays, read by waterfall_fund
    cfg.pop('regime', None)                                                           # 339c: the promise regime (`regime`) is read by waterfall_fund
    cfg.pop('paydown', None)                                                          # 410c: paydown_setting's dict, read by waterfall_fund
    x = {k: cfg.pop(k, v) for k, v in EXTRA.items()}
    if x['n'] < 0 or x['o'] < 0:
        raise ValueError(f'waterfall n and o must not be negative: {x}')
    return fd.check(cfg), float(x['n']), float(x['o']), bool(x['cap'])


def regime(levers):
    """339c: the lever `promise_regime`. None for `rule` (default: today's rule, nothing changes). `backstop`: the government pays a refund the fund cannot (after S, then L) up to `promise_ceiling` (b, % of GDP a year, a number above 0 or "unlimited"), a claim on the fund repaid from the
    surplus above S* + L*. `capped`: the year's refund claim is paid up to q (`promise_q`) times the year's levy receipts (`promise_cap_form` levy) or the share q of it (share, q at most 1); the rest is deferred (`promise_defer` true) or lost (false)."""
    m = levers.get('promise_regime', 'rule')
    b, q, form, defer = levers.get('promise_ceiling', 'unlimited'), levers.get('promise_q', 1.0), levers.get('promise_cap_form', 'levy'), levers.get('promise_defer', True)
    num = lambda v: isinstance(v, (int, float)) and not isinstance(v, bool)
    if m not in ('rule', 'backstop', 'capped') or (m == 'backstop' and not (b == 'unlimited' or (num(b) and b > 0))) or (m == 'capped' and not (num(q) and q > 0 and form in ('levy', 'share') and isinstance(defer, bool) and not (form == 'share' and q > 1))):
        raise ValueError(f'promise_regime is rule, backstop or capped; promise_ceiling a number above 0 or "unlimited"; promise_q above 0 (at most 1 for the share form); promise_cap_form levy or share; promise_defer true or false: {m!r} {b!r} {q!r} {form!r} {defer!r}')
    return None if m == 'rule' else dict(mode=m, ceil=None if b == 'unlimited' else float(b)) if m == 'backstop' else dict(mode=m, q=float(q), form=form, defer=defer)


def attach(kw, rg):
    """339c: the `fund_switches.kw` arguments with the regime handed to the waterfall; `kw` itself when the regime is off."""
    if rg is None:
        return kw
    if 'waterfall' not in kw:
        raise ValueError('promise_regime backstop or capped needs the waterfall fund (--fund waterfall)')
    return {**kw, 'waterfall': {**kw['waterfall'], 'regime': rg}}


def waterfall_fund(rec, ref, r, gdp=None, cfg=None, hook=None, safe=None, safe_share=0.0, unfilled_after=90, led=None, swap56=False, A=None, S0=0.0, L0=0.0):
    """The waterfall fund, paths across (T, P). `rec` gross receipts into the fund (taxes and levy), `ref` gross refunds (positive), `r` the asset return (mixed with `safe` by `safe_share`),
    `gdp` (T, P) is kept for callers and no longer used (`o` is a share of assets, 219c); `A` a given reserve unit (T, P) in place of the option and `S0`, `L0` opening balances (both for tests and studies). Returns, per path and year: S, L, stock (closing), S_target, L_target, cap, A, refunds due / paid / unpaid, L draws (refunds, S, replacement, planned), costs paid / unpaid,
    replacement due / paid / unmet, surplus, release, extra_used, L_above (L over target, `cap` false), and the first year of each event (`*_year`, 0 none), its count of years (`*_n`) and its yearly flags (`*_flag`, (T, P)),
    and the fill years of S (`s_fill`), L (`l_fill`) and both (`fill`; 1-based, 0 never)."""
    if led is not None:
        raise ValueError('a ledger was passed: the waterfall holds no fund units and pays refunds in cash; the household run keeps its refunds as their own series (run["refund"]), so revenue.py passes led=None (214c)')
    d, n, o, cap_on = check(cfg)
    gov = (cfg or {}).get('gov')                                                      # 304c: None (fund_cost own: the fund pays its cost) or dict(share, years, floor, cooperates)
    flow = (cfg or {}).get('flow_cap')                                                # 396c: None (off) or flow_rule.setting's dict
    fcap = (cfg or {}).get('fund_cap')                                                # 336c: None (off) or dict(multiple, use)
    rec, ref = np.asarray(rec, float), np.asarray(ref, float)
    if rec.shape != ref.shape:
        raise ValueError('gross receipts and gross refunds must have one shape (T, P)')
    T, P = rec.shape
    ref = np.maximum(ref, 0.0)
    r = fd.mix_return(r, safe, safe_share)
    ug = (cfg or {}).get('reserve_gdp')                                               # 320c: None (A from the receipts) or the percent of GDP A is tied to
    if ug is not None and (A is not None or gdp is None):
        raise ValueError('reserve_unit_gdp needs gdp and no given A')
    cpl = (cfg or {}).get('couple')                                                   # 411c, 412c: None, or the levy set year by year: dict(lines, topup, full, levy, scale, extra), the last three filled here
    own_A = cpl is not None and A is None and ug is None
    rec = rec if cpl is None else rec.copy()
    A = (ug / 100.0 * np.asarray(gdp, float) if ug is not None else fd.reserve_unit(rec - ref, d, ref)) if A is None else np.asarray(A, float)
    lb = (cfg or {}).get('l_bound')                                                   # 349c: None, 'a3' (l A from the mean refund) or g (l A at most g x GDP)
    lb = float(lb) if isinstance(lb, (int, float)) and not isinstance(lb, bool) else lb   # 351c B4: an int set directly in cfg counts as its float
    if isinstance(lb, float) and gdp is None:
        raise ValueError('an l_bound in multiples of GDP needs gdp')
    rsz = (cfg or {}).get('return_size')                                              # 401c: None (off), dict(base, floor, q) or (413c) dict(base, growth, z, r0)
    if rsz and gdp is None:
        raise ValueError('return_size_effect needs gdp')
    pdn = (cfg or {}).get('paydown')                                                  # 410c: None (off) or dict(q, how, rate, stock)
    if pdn and gdp is None:
        raise ValueError('debt_paydown_share needs gdp')
    lA = d['l'] * (fd.rolling(ref, int(d['w'])) if lb == 'a3' else A)
    lA = np.minimum(lA, lb * np.asarray(gdp, float)) if isinstance(lb, float) else lA
    st = d['s'] * A if d['s_b'] is None else fd.stress_target(ref, d['s_b'])
    hook = NoHook(P) if hook is None else hook
    z = lambda: np.zeros((T, P))
    rc = {k: z() for k in ('S', 'L', 'Lt', 'cap', 'due', 'paidS', 'paidL', 'unpaid', 'dL_refund', 'dL_S', 'dL_repl', 'dL_plan', 'dC_plan', 'carried_paid', 'cost_paid', 'cost_unpaid', 'cost_due', 'gov_grant', 'gov_claim', 'D', 'repl_paid', 'unmet', 'surplus', 'release', 'extra_used', 'L_above')}
    S, L, U, Uo = np.zeros(P) + S0, np.zeros(P) + L0, np.zeros(P), np.zeros(P)
    rg = (cfg or {}).get('regime')                                                    # 339c: None (rule), or dict(mode backstop | capped, ...) with the year's levy receipts `levy` (T, P) added by revenue.revenue
    bk, cp = bool(rg) and rg['mode'] == 'backstop', bool(rg) and rg['mode'] == 'capped'
    if bk and rg['ceil'] is not None and gdp is None:
        raise ValueError('a backstop ceiling is a share of GDP: gdp must be given')
    rs = {k: z() for k in ('gov_draw', 'gov_debt', 'gov_repaid', 'claim_admitted', 'deferred', 'claim_lost')} if rg else {}   # 339c records, only with a regime
    Dq, GD = np.zeros(P), np.zeros(P)                                                 # the deferred refund claims, the government's claim on the fund (the backstop's draw not yet repaid)
    ev = {k: np.zeros(P, int) for k in EVENTS}
    evn = {k: np.zeros(P, int) for k in EVENTS}
    evf = {k: np.zeros((T, P), bool) for k in EVENTS}
    s_fill, l_fill, both = (np.zeros(P, int) for _ in range(3))
    viol = np.zeros(P, int)
    cuts, back = (z(), z()) if fcap else (None, None)
    if fcap and fcap.get('gdp') and gdp is None:
        raise ValueError('fund_cap_gdp needs gdp')
    Uc, fl = 0.0, ({k: z() for k in ('flow_unmet', 'flow_carry', 'flow_room')} if flow else None)   # 396c: the refused part carried to next year's target; the year's records
    skipped = z() if fcap and fcap.get('gdp') else None                               # 391c: the release a council reversal withheld (pounds, per year)
    pd = {k: z() for k in ('debt_retired', 'interest_saved')} if pdn else {}          # 410c records, only with the lever on
    re = z() if rsz else None
    share = z() if rsz and 'z' in rsz else None                                      # 413c: the fund over the external asset base
    for t in range(T):
        if cpl is not None:                                                               # 411c: the year's levy, scaled by the share retired in the years before; A, S* and l A follow the receipts
            cpl['scale'][t] = hook.retired(cpl['lines']) if cpl['lines'] else 1.0
            cpl['levy'][t] = cpl['scale'][t] * cpl['full'][t]
            if cpl.get('topup') is not None:                                              # 412c: on last year's shortfall (not raised, unpaid, or borrowed), percent of GDP
                short = np.zeros(P) if t == 0 else 100.0 * (rc['unmet'][t - 1] + rc['unpaid'][t - 1] + (rs['gov_draw'][t - 1] if rs else 0.0)) / np.asarray(gdp, float)[t - 1]
                cpl['extra'][t] = cpl['scale'][t] * cpl['topup'].year(t, short)
                cpl['levy'][t] += cpl['extra'][t] / 100.0 * np.asarray(gdp, float)[t]
            rec[t] = rec[t] + cpl['levy'][t]
            if own_A and d['a'] != 'A3':
                A[t] = fd.reserve_unit((rec - ref)[:t + 1], d, ref[:t + 1])[-1]
                st[t] = d['s'] * A[t] if d['s_b'] is None else st[t]
                if lb != 'a3':
                    lA[t] = d['l'] * A[t] if not isinstance(lb, float) else np.minimum(d['l'] * A[t], lb * np.asarray(gdp, float)[t])
        if share is not None:                                                             # 413c: the mean falls with the opening fund's share of the asset base
            re[t], share[t] = ab.step(rsz, r[t], S + L, np.asarray(gdp, float)[0], t)
        elif rsz:                                                                         # 401c: the return falls with the opening fund against M x GDP (smooth, no step); `r` keeps the drawn return, `re` the one earned
            re[t] = rsz['floor'] + (r[t] - rsz['floor']) / (1.0 + (np.maximum(S + L, 0.0) / (rsz['base'] * np.asarray(gdp, float)[t])) ** rsz['q'])
        earned, saved = re[t] if rsz else r[t], 0.0
        if pdn:                                                                           # 410c: the opening reserves retire debt; the interest saved is cash of the year. `moved`: the retired share earns no return
            K = np.maximum(S + L, 0.0)
            Pd = np.minimum(pdn['q'] * K, pdn['stock'] / 100.0 * np.asarray(gdp, float)[t])
            saved = pdn['rate'] / 100.0 * Pd
            if pdn['how'] == 'moved':
                earned = earned * (1.0 - Pd / np.where(K > TOL, K, 1.0))
            pd['debt_retired'][t], pd['interest_saved'][t] = Pd, saved
        S, L = S * (1.0 + earned), L * (1.0 + earned)                                     # the year's return revalues the opening balances: not cash, so a loss cannot make the year's cash negative
        S0t, L0t = S, L                                                                   # the running-cost base: assets at the start of the year, after the revaluation, before refunds
        refc, lost, gd = ref[t], np.zeros(P), np.zeros(P)                                 # 339c capped: the part of the year's claim (and of the deferred) payable this year
        if cp:
            avail = ref[t] + Dq
            refc = np.minimum(avail, rg['q'] * rg['levy'][t]) if rg['form'] == 'levy' else rg['q'] * ref[t] + Dq
            Dq, lost = (avail - refc, lost) if rg['defer'] else (np.zeros(P), avail - refc)
        due = refc + U                                                                    # 1: refunds, gross and first; S, then L
        pS = np.minimum(np.maximum(S, 0.0), due)
        pL = np.minimum(L, due - pS)
        S, L, U1 = S - pS, L - pL, due - pS - pL                                          # U1: unpaid after S and L, the fund failure
        if bk:                                                                            # 339c backstop: the government pays what S and L cannot, up to its ceiling; a claim on the fund
            gd = U1 if rg['ceil'] is None else np.minimum(U1, rg['ceil'] / 100.0 * gdp[t])
            U1, GD = U1 - gd, GD + gd
        s1 = S                                                                            # S after step 1: empty here is the L backstop at work, a flag and not a failure
        c = rec[t] + saved                                                                # 2: gross receipts (taxes and levy), and 410c's interest saved; a carried refund is paid from them first
        pU = np.minimum(c, U1)
        c, U = c - pU, U1 - pU
        cost = o / 10000.0 * (S0t + L0t)                                                  # 3: operating costs: the government's grant first (304c; none under `own`), the rest cash, then L (S is for refunds only)
        grant = 0.0 if gov is None or not gov['cooperates'] else (gov['share'] if t < gov['years'] else gov['floor']) * cost
        dueo = cost - grant + Uo
        po = np.minimum(c, dueo)
        c, qL = c - po, np.minimum(L, dueo - po)
        L, Uo = L - qL, dueo - po - qL
        claim = np.zeros(P) if gov is None else Uo                                        # 304c: what cash and L cannot meet is claimed from government's receipts: a transfer, not a failure
        Uo = Uo - claim
        Snt = st[t]                                                                       # 4: restore S: the part above S* to the residual, the part below from cash, then L
        ex = np.maximum(S - Snt, 0.0)
        S, c = S - ex, c + ex
        need = np.maximum(Snt - S, 0.0)
        dS = np.minimum(c, need)
        S, c = S + dS, c - dS
        tS = np.minimum(L, need - dS)
        S, L = S + tS, L - tS
        Fl = fr.ceiling(flow, t, L, None if gdp is None else gdp[t], rc['L'][:t]) if flow else None                # 396c: the year's flow ceiling, known before the council observes
        if hasattr(hook, 'observe'):                                                      # 364c: the proactive council reads the year's cash, L and its own D before the replaced revenue is paid
            hook.observe(t, c, S, L) if Fl is None else hook.observe(t, c, S, L, flow=Fl)
        D, Delta = hook.demand(t)
        Lt = np.maximum(lA[t], n * (D + Delta))

        refused = 0.0

        def replace():                                                                    # 5: the revenue of taxes already cut: cash, then L
            nonlocal c, L
            nonlocal refused
            tgt = D + Uc                                                                  # 396c: the carried refused part joins the target (not D: the council's record is unchanged)
            pay = np.minimum(c, tgt)
            c = c - pay
            want = np.minimum(L, tgt - pay)
            rL = want if Fl is None else np.minimum(want, Fl)                             # 396c: the flow ceiling limits what L pays
            refused = want - rL
            L = L - rL
            return pay, rL, tgt - pay - rL

        def refill():                                                                     # 6: L to its target from the residual
            nonlocal c, L
            dL = np.minimum(c, np.maximum(Lt - L, 0.0))
            L, c = L + dL, c - dL

        if swap56:
            refill(); pay, rL, unmet = replace()
        else:
            pay, rL, unmet = replace(); refill()
        C = Snt + Lt
        sur = np.maximum(0.0, S + L + c - C) if cap_on else c
        if bk:
            sur = sur - np.minimum(sur, GD)                                           # the surplus the cuts may use is what is left after the government's claim
        planned, extra = hook.after(t, c, S, L, sur, Snt, Lt)      # 7 is 208c's; the planned draw is cash, then L, recorded apart
        pp = np.minimum(c, planned)
        c = c - pp
        pl = np.minimum(L, planned - pp)
        if Fl is not None:                                                                # 396c: the planned draw takes what room the replacement left; the refused part is carried
            pl = np.minimum(pl, np.maximum(Fl - rL, 0.0))
            Uc = refused + (np.minimum(L, planned - pp) - pl)
            fl['flow_unmet'][t], fl['flow_carry'][t], fl['flow_room'][t] = Uc, Uc, Fl
        L = L - pl
        if cap_on:
            X = np.maximum(0.0, S + L + c - C)
            fc = np.minimum(c, X)
            L, c = np.maximum(L - (X - fc), 0.0), c - fc
            L, held = L + c, np.zeros(P)
        else:
            X, held = np.zeros(P), c
            L = L + c
        c = np.zeros(P)
        used = np.minimum(extra, X if cap_on else held)
        rep = np.minimum(GD, np.maximum((X if cap_on else np.maximum(S + L - C, 0.0)) - used, 0.0)) if bk else 0.0   # 339c: the claim is repaid from the surplus above S* + L* (cap true: what would be released; cap false: what L holds above the cap), ahead of release, never from the refund budget
        GD = GD - rep
        if not cap_on:
            L = np.maximum(L - used - rep, 0.0)
        if fcap:                                                                          # 336c: L above multiple x L* is released; S at target, nothing still owed, and the 313c cover floor wins
            ceil = fcap['multiple'] * (np.asarray(gdp, float)[t] if fcap.get('gdp') else Lt)             # 336c: c x L*; 391c: g x GDP of the year
            X_c = np.where((A[t] > 0) & (Lt > 0) & (S >= Snt - TOL), np.maximum(L - ceil, 0.0), 0.0)
            X_c = np.minimum(X_c, np.maximum(S + L - hook.floor(t) - U - Uo - Dq, 0.0))                 # 339c: and the refund claims the capped promise has deferred (Dq)
            if fcap['use'] == 'replace_safe':                                              # 361c: and L keeps n times the D the release will add (the hook's `safe_room`)
                X_c = np.minimum(X_c, hook.safe_room(t, L))
            if skipped is not None:                                                       # 391c: in a council reversal year the reversal wins: the release is skipped (L keeps it)
                rv = hook.reversal(t) & (X_c > TOL)
                skipped[t], X_c = np.where(rv, X_c, 0.0), np.where(rv, 0.0, X_c)
            cuts[t], back[t] = (hook.cap_cut(t, X_c, council_ok=True) if fcap.get('gdp') else hook.cap_cut(t, X_c)) if fcap['use'] != 'rebate' else (0.0, X_c)
            L = L - cuts[t] - back[t]
        live = A[t] > 0 if d['s_b'] is None else (Snt > 0) | (Lt > 0)                   # 351c B1: with s_b the S target does not depend on A, so a window of non-positive net receipts is still live
        sok, lok = live & (S >= Snt - TOL), live & (L >= Lt - TOL)
        s_fill = np.where((s_fill == 0) & sok, t + 1, s_fill)
        l_fill = np.where((l_fill == 0) & lok, t + 1, l_fill)
        both = np.where((both == 0) & sok & lok, t + 1, both)
        flags = dict(s_zero_after_refunds=(s1 <= TOL) & (due > TOL), l_backstop=pL > TOL, l_tops_s=tS > TOL, s_below=live & (S < Snt - TOL), l_below=live & (L < Lt - TOL),
                     refund_unpaid=U1 > TOL, cost_unpaid=Uo > TOL, political=unmet > TOL, gov_claim=claim > TOL)
        for k, m in flags.items():
            ev[k] = np.where((ev[k] == 0) & m, t + 1, ev[k])
            evn[k] += m
            evf[k][t] = m
        viol += cap_on & (S + L > C + TOL)
        for k, v in dict(S=S, L=L, Lt=Lt, cap=C, due=due, paidS=pS, paidL=pL, unpaid=U1, carried_paid=pU, dL_refund=pL, dL_S=tS, dL_repl=rL, dL_plan=pl, dC_plan=pp, cost_paid=po + qL, cost_unpaid=Uo, cost_due=cost, gov_grant=grant, gov_claim=claim, D=D, repl_paid=pay + rL, unmet=unmet,
                         surplus=X + held, release=X - (rep if cap_on else 0.0), extra_used=used, L_above=np.maximum(L - Lt, 0.0)).items():
            rc[k][t] = v
        for k, v in (dict(gov_draw=gd, gov_debt=GD, gov_repaid=rep, claim_admitted=refc, deferred=Dq, claim_lost=lost).items() if rg else ()):
            rs[k][t] = v
    out = {**rc, 'stock': rc['S'] + rc['L'], 'A': A, 'S_target': st, 'L_target': rc['Lt'], 'rr': re if rsz else r, 's_fill': s_fill, 'l_fill': l_fill, 'fill': both, 'unfilled': (both == 0) | (both > unfilled_after),
           'cap_violations': viol, 'design': d, 'n': n, 'o': o, 'cap_on': cap_on, **rs}
    if fcap:
        moved = cuts + back > TOL
        out.update(cap_cut=cuts, rebate=back, cap_bound_year=np.where(moved.any(axis=0), moved.argmax(axis=0) + 1, 0))
        if skipped is not None:
            out['cap_skipped'] = skipped                                                  # 391c: pounds a reversal withheld, (T, P); present only with the GDP form
    out.update(pd)
    if share is not None:
        out['fund_share'] = share
    if fl is not None:
        out.update(fl)                                                                    # 396c: the year's refused part, the balance carried, the ceiling (T, P); present only with the rule
    out.update({f'{k}_year': v for k, v in ev.items()}, **{f'{k}_n': v for k, v in evn.items()}, **{f'{k}_flag': v for k, v in evf.items()})
    return out


def waterfall_view(f):
    """The waterfall result under `fund()`'s keys for `revenue()`: here S is the whole stock (S + L) and `S_short` the short reserve (inside `waterfall_fund` S is the short reserve); R what leaves the fund for the budget (release and replacement; costs `o` do not count as relief),
    srr the short target, srr_fill the S fill year, fill the year both reserves fill, ring_year S below target, insolvent_year the first unpaid refund or cost, unmet_year the political failure."""
    first = np.where((f['refund_unpaid_year'] > 0) & ((f['cost_unpaid_year'] == 0) | (f['refund_unpaid_year'] < f['cost_unpaid_year'])), f['refund_unpaid_year'], f['cost_unpaid_year'])
    return {**f, 'S': f['stock'], 'S_short': f['S'], 'R': f['release'] + f['repl_paid'] + f.get('cap_cut', 0.0), 'srr': f['S_target'], 'srr_fill': f['s_fill'], 'ring_year': f['s_below_year'], 'insolvent_year': first,
            'unmet_year': f['political_year']}
