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
from types import SimpleNamespace

from model_v3.core.asset_base import return_size_setting   # 420c: the settings moved with their hooks; re-exported for the callers
from model_v3.core.effects import paydown_setting
from model_v3.core import architecture as ar, asset_base as ab, effects as eff, flow_rule as fr, fund_design as fd, fund_gap as fg, fund_size as fz, levy as lv, replacement as rp

EXTRA = dict(n=0.0, o=0.0, cap=True)      # n: years of (D + Delta) in L*; n = 0 is the plain 3 A comparator. o: running cost, basis points of fund assets a year (219c). cap: the cap binds.
TOL = 1e-9
USES = ('replace', 'rebate', 'replace_safe')   # 336c: the lever `cap_release`; 361c: replace_safe
ORDER = ('couple', 'return_size', 'paydown', 'fund_size', 'fund_gap', 'fund_cap')   # 420c: the hooks' order, the model's: the first three open the year (levy, return, paydown), the last two release L above the cap (426c, 450c: the size rule or the gap rule sets the cap, then the cap releases); a new lever adds its line in `year_hooks` and here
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
    z = fz.setting(levers)                                                            # 426c: fund_size_rule, a third form of the cap: the ceiling is the target T less S (core/fund_size.py)
    q = fg.setting(levers)                                                            # 450c: fund_cap_gap, a fourth form: the ceiling is (1 + margin) F* less S (core/fund_gap.py)
    if (z or q) and (g != 'off' or c != 'off' or (z and q)):
        raise ValueError('fund_cap_gap, fund_size_rule, fund_cap and fund_cap_gdp are forms of one cap: set one of them')
    return dict(multiple=1.0, use=u, gap=q) if q else dict(multiple=1.0, use=u, size=z) if z else dict(multiple=float(g), use=u, gdp=True) if g != 'off' else None if c == 'off' else dict(multiple=float(c), use=u)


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


def less_setting(levers):
    """498c: the lever `l_target_less` ('off' or k > 0, in reserve units A): L* = max(L* - k A, 0). None when off, so a run and its record are as before."""
    k = levers.get('l_target_less', 'off')
    if k != 'off' and (isinstance(k, bool) or not isinstance(k, (int, float)) or not k > 0):
        raise ValueError(f'l_target_less is off or a number of reserve units above 0: {k!r}')
    return None if k == 'off' else float(k)


def check(cfg):
    """(design, n, o, cap) with the defaults filled in; ValueError outside the options."""
    cfg = dict(cfg or {})
    cfg.pop('feed', None)                                                             # 491c: a stepped walk's year, read by waterfall_fund
    cfg.pop('gov', None)                                                              # 304c: the government's part of the running cost is read by waterfall_fund
    cfg.pop('fund_cap', None)                                                         # 336c: cap_setting's dict (391c: and its GDP form), read by waterfall_fund
    cfg.pop('flow_cap', None)                                                         # 396c: flow_rule.setting's dict, read by waterfall_fund
    cfg.pop('l_bound', None)                                                          # 349c: bound_setting's value, read by waterfall_fund
    cfg.pop('l_less', None)                                                           # 498c: less_setting's k, read by waterfall_fund
    cfg.pop('return_size', None)                                                      # 401c: return_size_setting's dict, read by waterfall_fund
    cfg.pop('units', None)                                                            # 507c: the units ledger (core/units.py), read by waterfall_fund
    cfg.pop('s_return', None)                                                        # 495c: fund_switches.short_return's dict, read by waterfall_fund
    cfg.pop('return_shift', None)                                                    # 480c: scenarios.shift_setting's fraction, read by waterfall_fund
    cfg.pop('reserve_gdp', None)                                                      # 320c: unit_setting's share, read by waterfall_fund
    cfg.pop('couple', None)                                                          # 411c: the coupled levy's arrays, read by waterfall_fund
    cfg.pop('regime', None)                                                           # 339c: the promise regime (`regime`) is read by waterfall_fund
    cfg.pop('paydown', None)                                                          # 410c: paydown_setting's dict, read by waterfall_fund
    cfg.pop('arch', None)                                                             # 431c: architecture.setting's dict, read by waterfall_fund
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


def year_hooks(cpl, own_A, d, lb, rsz, pdn, fcap, r, ref, gdp, T, P):
    """420c: the lever hooks in ORDER, each `(t, y) -> dict` of what it changes in the year's state `y` (none for a lever that is off); `.at` is 'open' or 'release'."""
    return [h for h in (lv.couple_hook(cpl, own_A, d, lb, fd.reserve_unit, P), ab.hook(rsz, r, gdp, T, P), eff.paydown_hook(pdn, gdp, T, P), fz.hook(fcap, r, ref, gdp, T, P), fg.hook(fcap, r, gdp, T, P), rp.cap_hook(fcap, T, P)) if h]


def run_hooks(hooks, at, t, y):
    for h in hooks:
        if h.at == at:
            vars(y).update(h(t, y))


def waterfall_fund(rec, ref, r, gdp=None, cfg=None, hook=None, safe=None, safe_share=0.0, unfilled_after=90, led=None, swap56=False, A=None, S0=0.0, L0=0.0):
    """The waterfall fund, paths across (T, P). `rec` gross receipts into the fund (taxes and levy), `ref` gross refunds (positive), `r` the asset return (mixed with `safe` by `safe_share`),
    `gdp` (T, P) is kept for callers and no longer used (`o` is a share of assets, 219c); `A` a given reserve unit (T, P) in place of the option and `S0`, `L0` opening balances (both for tests and studies). Returns, per path and year: S, L, stock (closing), S_target, L_target, cap, A, the year's receipts net of the senior claims (`T_net`, 493c; less the cash put into S beyond the refunds S paid that year, 495c; not the top-up from L, 494c), the completed-plan D (`D_full`, only with a replacement hook), refunds due / paid / unpaid, L draws (refunds, S, replacement, planned), costs paid / unpaid,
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
    shift = (cfg or {}).get('return_shift')                                           # 480c: None (off) or a fraction added to the risky return, the fund's only
    sret, drawn = (cfg or {}).get('s_return'), np.asarray(r, float)                  # 495c: None (S earns the fund's return) or dict(rate, floor); `drawn`: before the shift
    if sret and safe_share > 0:
        raise ValueError('short_reserve_return sets S apart: it cannot run with safe_share above 0 (the whole fund\'s safe mix)')
    r = fd.mix_return(r if shift is None else np.asarray(r, float) + shift, safe, safe_share)
    ug = (cfg or {}).get('reserve_gdp')                                               # 320c: None (A from the receipts) or the percent of GDP A is tied to
    if ug is not None and (A is not None or gdp is None):
        raise ValueError('reserve_unit_gdp needs gdp and no given A')
    cpl = (cfg or {}).get('couple')                                                   # 411c, 412c: None, or the levy set year by year: dict(lines, topup, full, levy, scale, extra), the last three filled here
    own_A = cpl is not None and A is None and ug is None
    rec = rec if cpl is None else rec.copy()
    lb = (cfg or {}).get('l_bound')                                                   # 349c: None, 'a3' (l A from the mean refund) or g (l A at most g x GDP)
    lb = float(lb) if isinstance(lb, (int, float)) and not isinstance(lb, bool) else lb   # 351c B4: an int set directly in cfg counts as its float
    if isinstance(lb, float) and gdp is None:
        raise ValueError('an l_bound in multiples of GDP needs gdp')
    lk = (cfg or {}).get('l_less')                                                    # 498c: None (off) or k, the reserve units taken off L*
    rsz = (cfg or {}).get('return_size')                                              # 401c: None (off), dict(base, floor, q) or (413c) dict(base, growth, z, r0)
    if rsz and gdp is None:
        raise ValueError('return_size_effect needs gdp')
    pdn = (cfg or {}).get('paydown')                                                  # 410c: None (off) or dict(q, how, rate, stock)
    if pdn and gdp is None:
        raise ValueError('debt_paydown_share needs gdp')
    feed, A0 = (cfg or {}).get('feed'), A                                              # 491c: None, or the stepped walk's year; rec and ref then fill as the loop goes

    def targets(live):                                                                # A, l A and S*; `live`: from a series still filling, where A3 and s_b see no refund yet
        if A0 is not None:
            A = np.asarray(A0, float)
        elif ug is not None:
            A = ug / 100.0 * np.asarray(gdp, float)
        else:
            A = fd.rolling(np.maximum(ref, 0.0), int(d['w'])) if live and d['a'] == 'A3' else fd.reserve_unit(rec - ref, d, ref)
        lA = d['l'] * (fd.rolling(ref, int(d['w'])) if lb == 'a3' else A)
        lA = np.minimum(lA, lb * np.asarray(gdp, float)) if isinstance(lb, float) else lA
        st = d['s'] * A if d['s_b'] is None else d['s_b'] * fd.rolling(ref, fd.STRESS, 'max') if live else fd.stress_target(ref, d['s_b'])
        return A, lA, st
    A, lA, st = targets(False) if feed is None else (np.zeros((T, P)) for _ in range(3))
    hook = NoHook(P) if hook is None else hook
    z = lambda: np.zeros((T, P))
    rc = {k: z() for k in ('S', 'L', 'Lt', 'cap', 'due', 'paidS', 'paidL', 'unpaid', 'dL_refund', 'dL_S', 'dL_repl', 'dL_plan', 'dC_plan', 'carried_paid', 'cost_paid', 'cost_unpaid', 'cost_due', 'gov_grant', 'gov_claim', 'D', 'repl_paid', 'unmet', 'surplus', 'release', 'extra_used', 'L_above', 'T_net')}
    plan = getattr(hook, 'full_demand', None)                                          # 493c: a hook with a planned schedule; the completed-plan D is recorded beside D
    if plan:
        rc['D_full'] = z()
    Sr = z() if sret else None                                                        # 497c: the rate S earned each year, for revenue.py's M1c
    S, L, U, Uo = np.zeros(P) + S0, np.zeros(P) + L0, np.zeros(P), np.zeros(P)
    uc = (cfg or {}).get('units')                                                      # 507c: None (off) or a units.Units
    if uc is not None:
        L = L + uc.capital                                                            # the government's loan, paid into L as capital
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
    if fcap and fcap.get('gdp') and gdp is None:
        raise ValueError('fund_cap_gdp needs gdp')
    Uc, fl = 0.0, ({k: z() for k in ('flow_unmet', 'flow_carry', 'flow_room')} if flow else None)   # 396c: the refused part carried to next year's target; the year's records
    ax = ar.Waterfall(cfg['arch'], r, ref, gdp, o) if (cfg or {}).get('arch') else None   # 431c: None (off): ring-fence, gate, recovery rule
    y = SimpleNamespace(rec=rec, ref=ref, A=A, st=st, lA=lA, rc=rc, rs=rs, gdp=gdp, council=hook, o=o)                  # 420c: the year's state the hooks read and change
    hooks = year_hooks(cpl, own_A, d, lb, rsz, pdn, fcap, r, ref, gdp, T, P)
    pol = getattr(hook, 'policy', None)                                                  # 481c: the council's priority rule (None: off)
    hooks = hooks + [pol.release_hook()] if pol and pol.share else hooks
    for t in range(T):
        if uc is not None:
            uc.strike(t, L, r[t])                                                        # assessment day: before the walk's year
        if feed:
            feed(t, rec, ref)
            A[t], lA[t], st[t] = (x[t] for x in targets(True))
        if uc is not None:
            Uv = np.maximum(uc.settle(t), 0.0)                                           # 507c: the outside holders' claim on L
            L = L - uc.redeem(t, L)                                                       # redemptions after vesting, from L only
        free = (lambda x: x) if uc is None else (lambda x: x - Uv)
        y.S, y.L, y.earned, y.saved = S, L, r[t], 0.0
        run_hooks(hooks, 'open', t, y)                                                    # 411c/412c the levy, 401c/413c the return, 410c the paydown: the opening fund retires debt, the interest saved is cash of the year
        earned, saved = y.earned, y.saved
        es = earned if not sret else np.minimum(drawn[t], sret['rate']) if sret['floor'] else sret['rate']   # 495c: S's own return; what moves the fund's does not move it
        if sret: Sr[t] = es
        S, L = S * (1.0 + es), L * (1.0 + earned)                                         # the year's return revalues the opening balances: not cash, so a loss cannot make the year's cash negative
        S0t, L0t = S, L                                                                   # the running-cost base: assets at the start of the year, after the revaluation, before refunds
        GD = ax.interest(t, GD) if ax else GD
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
        tS = np.minimum(L if uc is None else np.maximum(L - np.maximum(Uv, uc.owed[t]), 0.0), need - dS)   # 507c: the S top-up takes neither the unrepaid loan nor what backs the units
        S, L = S + tS, L - tS
        Fl = fr.ceiling(flow, t, L, None if gdp is None else gdp[t], rc['L'][:t]) if flow else None                # 396c: the year's flow ceiling, known before the council observes
        if pol:
            hook.look(t, S, free(L), A[t], Snt, rec[t] - ref[t], r, gdp, o, (rc['dL_refund'][t - 1] > TOL) | (rc['unpaid'][t - 1] > TOL) if t else np.zeros(P, bool))
        if hasattr(hook, 'observe'):                                                      # 364c: the proactive council reads the year's cash, L and its own D before the replaced revenue is paid
            hook.observe(t, c, S, free(L)) if Fl is None else hook.observe(t, c, S, free(L), flow=Fl)
        K = None
        if ax:
            K = ax.floor(t, U + Uo, cost)
            ax.open_gate(t, hook, rec[t] - ref[t] - (cost - grant), S + L, rec[t] - ref[t], L)
        D, Delta = hook.demand(t)
        if plan:
            rc['D_full'][t] = plan(t)
        if ax:
            ax.judge(t, hook)
        Lt = np.maximum(lA[t], n * (D + Delta))
        if lk:
            Lt = np.maximum(Lt - lk * np.maximum(A[t], 0.0), 0.0)                       # 498c: the target moved to S

        refused = 0.0

        def replace():                                                                    # 5: the revenue of taxes already cut: cash, then L
            nonlocal c, L
            nonlocal refused
            tgt = D + Uc                                                                  # 396c: the carried refused part joins the target (not D: the council's record is unchanged)
            pay = np.minimum(c, tgt)
            c = c - pay
            room = L if K is None else np.maximum(L - K, 0.0)
            if uc is not None:
                room = np.maximum(room - Uv, 0.0)                                         # 507c: nor may it spend what backs the units
            want = np.minimum(room, tgt - pay)                                            # 431c: the ring-fence K is for refunds only
            if K is not None:
                ax.held(t, np.minimum(L, tgt - pay) - want)
            rL = want if Fl is None else np.minimum(want, Fl)                             # 396c: the flow ceiling limits what L pays
            refused = want - rL
            L = L - rL
            return pay, rL, tgt - pay - rL

        def refill():                                                                     # 6: L to its target from the residual
            nonlocal c, L
            dL = np.minimum(c, np.maximum(Lt - free(L), 0.0))
            L, c = L + dL, c - dL

        if swap56:
            refill(); pay, rL, unmet = replace()
        else:
            pay, rL, unmet = replace(); refill()
        C = Snt + Lt if uc is None else Snt + Uv + np.maximum(Lt, uc.owed[t])          # 507c: neither the units' backing nor the unrepaid loan is surplus
        sur = np.maximum(0.0, S + L + c - C) if cap_on else c
        if bk:
            sur = sur - np.minimum(sur if ax is None else ax.share * sur, GD)         # the surplus the cuts may use is what is left after the government's claim
        planned, extra = hook.after(t, c, S, L, sur, Snt, Lt)      # 7 is 208c's; the planned draw is cash, then L, recorded apart
        pp = np.minimum(c, planned)
        c = c - pp
        room = L if K is None else np.maximum(L - K, 0.0)
        if uc is not None:
            room = np.maximum(room - Uv, 0.0)
        pl = np.minimum(room, planned - pp)
        if K is not None:
            ax.held(t, np.minimum(L, planned - pp) - pl)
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
        rep = np.minimum(GD, (1.0 if ax is None else ax.share) * np.maximum((X if cap_on else np.maximum(S + L - C, 0.0)) - used, 0.0)) if bk else 0.0   # 339c: the claim is repaid from the surplus above S* + L* (cap true: what would be released; cap false: what L holds above the cap), ahead of release, never from the refund budget
        GD = GD - rep
        if not cap_on:
            L = np.maximum(L - used - rep, 0.0)
        vars(y).update(S=S, L=L, Snt=Snt, Lt=Lt, U=U, Uo=Uo, Dq=Dq, D=D, cost=cost, planned=planned)
        if uc is not None:
            back = Uv + np.maximum(uc.owed[t] - Lt, 0.0)                                 # 507c: the release hooks see only the L that is free
            y.L = L - back
        run_hooks(hooks, 'release', t, y)                                                 # 336c, 361c, 391c: L above the cap is released
        L = y.L if uc is None else y.L + back
        if ax:
            ax.close(t, hook, planned)
        live = A[t] > 0 if d['s_b'] is None else (Snt > 0) | (Lt > 0)                   # 351c B1: with s_b the S target does not depend on A, so a window of non-positive net receipts is still live
        sok, lok = live & (S >= Snt - TOL), live & (free(L) >= Lt - TOL)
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
        rc['T_net'][t] = rec[t] - ref[t] - np.maximum(dS - pS, 0.0) - rep                  # 493c-495c: receipts less refunds, the cash put into S beyond the refunds S paid, the backstop's repayment
        for k, v in (dict(gov_draw=gd, gov_debt=GD, gov_repaid=rep, claim_admitted=refc, deferred=Dq, claim_lost=lost).items() if rg else ()):
            rs[k][t] = v
    if feed:
        targets(False)                                                                # the whole series' refusal (A3 or s_b with no refund in it)
    out = {**rc, 'stock': rc['S'] + rc['L'], 'A': A, 'S_target': st, 'L_target': rc['Lt'], 'rr': r, 's_fill': s_fill, 'l_fill': l_fill, 'fill': both, 'unfilled': (both == 0) | (both > unfilled_after),
           'cap_violations': viol, 'design': d, 'n': n, 'o': o, 'cap_on': cap_on, **rs}
    out.update({'S_rate': Sr} if sret else {})                                       # 497c
    for h in hooks:
        out.update(h.out())
    if ax:
        out.update(ax.rec)                                                                # 431c: present only with a switch on
    if fl is not None:
        out.update(fl)                                                                    # 396c: the year's refused part, the balance carried, the ceiling (T, P); present only with the rule
    out.update({f'{k}_year': v for k, v in ev.items()}, **{f'{k}_n': v for k, v in evn.items()}, **{f'{k}_flag': v for k, v in evf.items()})
    if uc is not None:
        out.update(uc.result())
    return out


def waterfall_view(f):
    """The waterfall result under `fund()`'s keys for `revenue()`: here S is the whole stock (S + L) and `S_short` the short reserve (inside `waterfall_fund` S is the short reserve); R what leaves the fund for the budget (release and replacement; costs `o` do not count as relief),
    srr the short target, srr_fill the S fill year, fill the year both reserves fill, ring_year S below target, insolvent_year the first unpaid refund or cost, unmet_year the political failure."""
    first = np.where((f['refund_unpaid_year'] > 0) & ((f['cost_unpaid_year'] == 0) | (f['refund_unpaid_year'] < f['cost_unpaid_year'])), f['refund_unpaid_year'], f['cost_unpaid_year'])
    return {**f, 'S': f['stock'], 'S_short': f['S'], 'R': f['release'] + f['repl_paid'] + f.get('cap_cut', 0.0), 'srr': f['S_target'], 'srr_fill': f['s_fill'], 'ring_year': f['s_below_year'], 'insolvent_year': first,
            'unmet_year': f['political_year']}
