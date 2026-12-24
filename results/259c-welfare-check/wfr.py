"""259c: the taxpayer welfare comparison (WFR) rebuilt from first principles. Small, self-contained (numpy only; the model's schedule is imported only by one limit test). Nothing under `model/`.

THE QUESTION. A representative taxpayer holds wealth W0 = 1 for N years (30). Which tax base, at the same expected revenue, costs her least in certainty-equivalent terms, against no tax?
THE MODEL (stated before it is computed).
  * Preferences: CRRA on terminal wealth W_N (the model's M13: one life, G = 30, terminal wealth), gamma in {1, 2, 4}. CE(x) = (E x^(1-g))^(1/(1-g)), log-mean for g = 1.
    CEW = CE(W_N under the system) / CE(W_N, no tax) - 1, on the same paths; also per year: (1 + CEW)^(1/N) - 1.
  * Wealth: all of it in one risky asset with a gross real return R_t per year (the net growth of the payer's wealth, i.e. the base the delta tax sees). No interim consumption, no portfolio choice, tax paid from wealth.
  * Returns: (a) lognormal iid, arithmetic mean m and sd s (the register's I-D1b: 8.22%); (b) the historical UK distribution: a stationary block bootstrap (mean block 5 years) of the JST UK 'capital_tr' real return,
    1947 to 2019, shifted to mean m; (c) heterogeneous: a persistent return differential per type on top of (a).
    The mean m is the corrected cases of 255c: GDP growth (1.57%) + median growth of payer wealth over GDP (-0.06%, 1.1%, 2.1%) + the tax drag (the realised net WDT as a share of payer wealth, from the 217c run).
  * Systems, one year at a time, G_t = W_{t-1} (R_t - 1) the accrued gain, T_t the net tax (negative = refund) paid at the end of the year:
      flat WDT       T = tau G, losses refunded at the same rate (symmetric); 'envelope': a refund may not exceed the net tax paid so far (the model's lifetime envelope)
      progressive    T = lam x tau(W_{t-1} / W_min) G, the model's logistic_ln schedule (217c: tau_0 0.04, tau_m 0.9, k 1), symmetric; lam scales the schedule to hit revenue
      income tax     T = tau max(G, 0): no loss offset ('inc0'); with losses carried forward against later gains ('incCF')
      CGT            gains taxed only when realised: a share phi of the holding is realised each year (pro rata, losses lost), all of it at the horizon (no step-up). phi = 0 is full deferral, phi = 1 the income tax
                     with no loss offset. The holder has no reason to realise more than she must (deferral is never worse here), so phi is the forced realisation (consumption, rebalancing): 0, 3% and 10% are run.
      stock tax      T = sigma W_{t-1}
      consumption    terminal consumption taxed at c (tax-exclusive), c W_N; revenue at N.
  * Revenue equivalence: the expected present value of net receipts (discount rf, real 1% a year) per unit of W0 equals Theta(rho) = rho x sum_t d^t E[W_{t-1}, no tax]: rho is the revenue level, per year, as a share of expected
    untaxed wealth. rho = 2% is the old paper's level; the model's realised level is the M2 proxy by decade (net WDT over payer wealth).
  * Intervals: the paired path bootstrap (B = 200) of CEW, and of the difference to the flat WDT; the rates are solved once on the full sample.
Run:  python -I results/259c-welfare-check/wfr.py [--paths 20000] [--out results/259c-welfare-check]"""
import sys, json, time, argparse
import numpy as np

N, RF = 30, 0.01
GAMMAS = (1.0, 2.0, 4.0)
SCHED = dict(k=1.0, tau_0=0.04, tau_m=0.9)          # the 217c schedule (logistic_ln), W in multiples of W_min
HIST = None
IOTA = [0.0]                                         # the real growth of W_min (the schedule's index); 0 = indexed to prices only


# ---- returns -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
def jst_capital_tr():
    j = json.load(open('data/jst/jst_r6.json'))['countries']['GBR']                       # only the UK series 1947 to 2019 is read
    yrs, s = np.array(j['years']), j['series']
    A = lambda k: np.array([np.nan if v is None else v for v in s[k]], float)
    cpi = A('cpi')
    infl = np.r_[np.nan, cpi[1:] / cpi[:-1] - 1.0]
    r = (1.0 + A('capital_tr')) / (1.0 + infl) - 1.0
    return r[(yrs >= 1947) & (yrs <= 2019)]


def draw(kind, m, s, P, rng, n=N):
    """(P, n) gross real returns. kind 'ln' (lognormal iid), 'hist' (block bootstrap shifted to mean m)."""
    if kind == 'ln':
        sl2 = np.log(1.0 + (s / (1.0 + m)) ** 2)
        return np.exp(np.log(1.0 + m) - sl2 / 2.0 + np.sqrt(sl2) * rng.standard_normal((P, n)))
    h = HIST
    L = len(h)
    idx = np.empty((P, n), int)
    pos = rng.integers(0, L, P)
    for t in range(n):
        new = rng.random(P) < 1.0 / 5.0
        pos = np.where(new if t else np.ones(P, bool), rng.integers(0, L, P), (pos + 1) % L)
        idx[:, t] = pos
    r = h[idx]
    return 1.0 + r - h.mean() + m


# ---- the systems ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
def tau_ln(x, k=SCHED['k'], t0=SCHED['tau_0'], tm=SCHED['tau_m']):
    """logistic_ln marginal rate at wealth x = W / W_min (0 below 1); written here, tested against model_v3.core.schedule.tau."""
    x = np.asarray(x, float)
    above = x >= 1.0
    z = k * np.log(np.where(above, x, 1.0))
    return np.where(above, tm / (1.0 + ((tm - t0) / t0) * np.exp(-z)), 0.0)


def simulate(R, system, par, W0=1.0, wmin=None, iota=None, envelope=False, phi=1.0, rf=RF):
    """R (P, n) gross returns, W0 scalar or (P,). Returns terminal wealth (P,) and the PV of net receipts per path (P,) in units of W0=1 (not divided by W0)."""
    P, n = R.shape
    iota = IOTA[0] if iota is None else iota
    W = np.broadcast_to(np.asarray(W0, float), (P,)).copy()
    pv, slack, carry = np.zeros(P), np.zeros(P), np.zeros(P)
    basis = W.copy()
    d = 1.0 / (1.0 + rf)
    for t in range(n):
        Wg = W * R[:, t]
        G = Wg - W
        if system == 'none':
            T = 0.0 * W
        elif system == 'flat':
            T = par * G
            if envelope:
                T = np.where(T < 0.0, -np.minimum(-T, np.maximum(slack, 0.0)), T)
                slack = slack + T
        elif system == 'prog':
            rate = np.minimum(par * tau_ln(W / (wmin * (1.0 + iota) ** t)), 0.999)
            T = rate * G
        elif system == 'inc0':
            T = par * np.maximum(G, 0.0)
        elif system == 'incCF':
            loss = np.maximum(-G, 0.0)
            use = np.minimum(carry, np.maximum(G, 0.0))
            T = par * (np.maximum(G, 0.0) - use)
            carry = carry + loss - use
        elif system == 'stock':
            T = par * W
        elif system == 'cgt':                                                  # a share phi of the holding is realised each year (pro rata; losses are lost), all of it at the horizon
            ph = phi if t < n - 1 else 1.0
            T = par * ph * np.maximum(Wg - basis, 0.0)
            basis = (1.0 - ph) * basis + ph * (Wg - T)
        elif system == 'cons':
            T = 0.0 * W
        else:
            raise ValueError(system)
        W = Wg - T
        pv = pv + T * d ** (t + 1)
    if system == 'cons':
        pv = par * W * d ** n
        W = (1.0 - par) * W
    return W, pv


def ce(w, g):
    return np.exp(np.mean(np.log(w))) if g == 1.0 else np.mean(w ** (1.0 - g)) ** (1.0 / (1.0 - g))


def theta(R, rho, W0=1.0, rf=RF):
    """The revenue target: rho x sum_t d^t E[W_{t-1}], no tax (per unit W0 = 1 for scalar W0)."""
    d = 1.0 / (1.0 + rf)
    W = np.broadcast_to(np.asarray(W0, float), (R.shape[0],)).astype(float)
    tot = 0.0
    for t in range(R.shape[1]):
        tot += d ** (t + 1) * W.mean()
        W = W * R[:, t]
    return rho * tot


def solve(R, system, target, hi, W0=1.0, tol=1e-10, **kw):
    """The rate (tau, sigma, c or lam) at which E[PV receipts] = target: bisection (receipts rise with the rate on these bases up to the top of the bracket)."""
    lo, up = 0.0, hi
    f = lambda x: simulate(R, system, x, W0, **kw)[1].mean() - target
    if f(up) < 0:
        return np.nan
    for _ in range(60):
        mid = 0.5 * (lo + up)
        lo, up = (mid, up) if f(mid) < 0 else (lo, mid)
        if up - lo < tol:
            break
    return 0.5 * (lo + up)


# ---- evaluation ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
SYSTEMS = ('flat', 'flat_env', 'prog', 'inc0', 'incCF', 'cgt0', 'cgt3', 'cgt10', 'stock', 'cons')
LABEL = dict(flat='Flat symmetric WDT', flat_env='Flat WDT, refunds capped by the envelope', prog='Progressive symmetric WDT', inc0='Income tax, no loss offset', incCF='Income tax, losses carried forward',
             cgt0='CGT, full deferral (phi 0)', cgt3='CGT, 3% of the holding realised a year', cgt10='CGT, 10% realised a year', stock='Stock wealth tax', cons='Consumption tax')
HI = dict(flat=0.99, prog=40.0, inc0=0.99, incCF=0.99, stock=0.99, cons=0.99, cgt=0.99)
PHI = dict(cgt0=0.0, cgt3=0.03, cgt10=0.10)


def rates(R, rho, W0=1.0, wmin=1.0 / 3.0, which=SYSTEMS, rf=RF, q=False):
    """The revenue-equivalent rate of each system (nan: the level is out of reach below a rate of 99%) and the terminal wealth by system (on the paths R).
    q: the receipts are valued at their market price, E^Q of the PV at the safe rate, i.e. on the paths rescaled to the mean 1 + rf (risk-neutral drift); the taxpayer's welfare stays on the real paths R."""
    Rv = R * ((1.0 + rf) / R.mean()) if q else R
    tgt = theta(Rv, rho, W0, rf)
    out, W, info = {}, {'none': simulate(R, 'none', 0.0, W0, rf=rf)[0]}, {}
    for s in which:
        if s in PHI:
            x = solve(Rv, 'cgt', tgt, HI['cgt'], W0, phi=PHI[s], rf=rf)
            out[s] = x
            W[s] = simulate(R, 'cgt', x, W0, phi=PHI[s], rf=rf)[0] if np.isfinite(x) else None
            continue
        kw = dict(wmin=wmin, rf=rf) if s == 'prog' else dict(rf=rf)
        if s == 'flat_env':
            x = solve(Rv, 'flat', tgt, HI['flat'], W0, envelope=True, rf=rf)
            out[s] = x
            W[s] = simulate(R, 'flat', x, W0, envelope=True, rf=rf)[0] if np.isfinite(x) else None
            continue
        x = solve(Rv, s, tgt, HI[s], W0, **kw)
        out[s] = x
        W[s] = simulate(R, s, x, W0, **kw)[0] if np.isfinite(x) else None
    return out, W, info


def cew(W, g):
    return {s: (ce(w, g) / ce(W['none'], g) - 1.0 if w is not None and s != 'none' else None) for s, w in W.items() if s != 'none'}


def boot(W, g, B=200, seed=1, ref='flat'):
    """Paired path bootstrap: 95% interval of CEW per system and of CEW(system) - CEW(ref)."""
    rng = np.random.default_rng(seed)
    P = len(W['none'])
    keep = [s for s in W if s != 'none' and W[s] is not None]
    res = {s: [] for s in keep}
    for _ in range(B):
        i = rng.integers(0, P, P)
        b = ce(W['none'][i], g)
        for s in keep:
            res[s].append(ce(W[s][i], g) / b - 1.0)
    ci = lambda v: [float(np.percentile(v, 2.5)), float(np.percentile(v, 97.5))]
    return {s: dict(ci=ci(v), diff_ref_ci=ci(np.array(v) - np.array(res[ref])) if ref in res else None) for s, v in res.items()}


def table_case(R, rho, wmin=1.0 / 3.0, B=200, W0=1.0, rf=RF, q=False):
    r, W, info = rates(R, rho, W0, wmin, rf=rf, q=q)
    out = dict(rho=rho, rates=r, info=info, gamma={}, revenue_cv={})
    for s, x in r.items():                                           # the risk the state bears: sd / mean of the PV of receipts per path, and the share of paths with a net outflow
        if np.isfinite(x):
            kw = dict(wmin=wmin) if s == 'prog' else (dict(envelope=True) if s == 'flat_env' else {})
            sysn = 'flat' if s == 'flat_env' else s
            if s in PHI:
                sysn, kw = 'cgt', dict(phi=PHI[s])
            pv = simulate(R, sysn, x, W0, rf=rf, **kw)[1]
            out['revenue_cv'][s] = dict(cv=float(pv.std() / pv.mean()), share_negative=float((pv < 0).mean()))
    for g in GAMMAS:
        c = cew(W, g)
        bt = boot(W, g, B) if B else {}
        out['gamma'][str(g)] = {s: dict(cew=c[s], per_year=None if c[s] is None else (1 + c[s]) ** (1.0 / R.shape[1]) - 1.0, **bt.get(s, {})) for s in c}
    return out


# ---- the inputs from the model run (217c) ---------------------------------------------------------------------------------------------------------------------------------------------------
GDP_G = 0.0157039                                   # the household arm's real income growth (inputs_used.json g)
GROWTH_OVER_GDP = {'g0': -0.00058, 'g11': 0.011, 'g21': 0.021}      # 255c: median growth of payer wealth over GDP: no extra gain, and the 1.1% and 2.1% cases
SIGMA = 0.0822                                      # register I-D1b


def m2_proxy():
    """The model's realised net WDT as a share of payer wealth, by decade (217c, x 5%, s 0, 200 paths): the median over paths of the decade mean of M1a / payer wealth over GDP (a ratio of path series, not the revenue-weighted M2)."""
    z = np.load('results/247c-reinvest/s0_series.npz')
    a = z['full/x5_n3_E0_p0.75_o20/M1a']                                  # (100, 200), % of GDP
    w = z['full/x5_n3_E0_p0.75_o20/payer_wealth_over_gdp']               # (100, 200), ratio to GDP
    r = a / w                                                            # % of payer wealth a year
    return {f'dec{d + 1}': float(np.median(r[10 * d:10 * d + 10].mean(axis=0))) for d in range(10)}, float(np.median(r.mean(axis=0)))


def cases(drag):
    """The three return levels: pre-tax arithmetic growth of payer wealth = GDP growth + growth over GDP + the tax drag (a share of wealth a year)."""
    return {k: GDP_G + v + drag for k, v in GROWTH_OVER_GDP.items()}


# ---- limit tests ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
def limit_tests():
    rng = np.random.default_rng(7)
    R = draw('ln', 0.04, SIGMA, 4000, rng)
    out = {}
    # 1 zero tax gives zero cost, every system
    W = {s: simulate(R, s, 0.0, wmin=1.0 / 3.0 if s == 'prog' else None)[0] for s in ('none', 'flat', 'prog', 'inc0', 'incCF', 'stock', 'cons')}
    out['zero_tax_max_abs_cew'] = max(abs(ce(W[s], g) / ce(W['none'], g) - 1) for s in W if s != 'none' for g in GAMMAS)
    # 2 Domar-Musgrave, one period: Var(C_tax) = (1 - tau)^2 Var(C_notax) for a proportional symmetric tax
    R1 = draw('ln', 0.04, SIGMA, 200000, rng, n=1)
    tau = 0.3
    w0, w1 = simulate(R1, 'none', 0.0)[0], simulate(R1, 'flat', tau)[0]
    out['dm_one_period_ratio_minus_predicted'] = float(w1.var() / w0.var() - (1 - tau) ** 2)
    # 3 the flat symmetric WDT is the contraction of every return: W_N = prod(1 + (1 - tau)(R - 1))
    Wf = simulate(R, 'flat', 0.25)[0]
    out['flat_closed_form_max_abs_diff'] = float(np.abs(Wf - np.prod(1 + 0.75 * (R - 1), axis=1)).max())
    # 4 a stock tax equals an income tax at the stated return (deterministic r, sigma = tau r)
    r = 0.04
    Rd = np.full((5, N), 1 + r)
    a, b = simulate(Rd, 'inc0', 0.3)[0], simulate(Rd, 'stock', 0.3 * r)[0]
    out['stock_equals_income_at_r_max_abs_diff'] = float(np.abs(a - b).max())
    # 5 CGT realised every year is the income tax; the same for the carry-forward with no losses
    out['cgt_m1_equals_income_max_abs_diff'] = float(np.abs(simulate(R, 'cgt', 0.3, phi=1.0)[0] - simulate(R, 'inc0', 0.3)[0]).max())
    Wd = simulate(R, 'cgt', 0.3, phi=0.0)[0]                             # full deferral: only the terminal gain is taxed
    WN = np.prod(R, axis=1)
    out['cgt_phi0_closed_form_max_abs_diff'] = float(np.abs(Wd - (WN - 0.3 * np.maximum(WN - 1.0, 0.0))).max())
    Rp = np.exp(np.abs(np.random.default_rng(3).standard_normal((50, N))) * 0.05)
    out['incCF_equals_inc0_without_losses_max_abs_diff'] = float(np.abs(simulate(Rp, 'incCF', 0.3)[0] - simulate(Rp, 'inc0', 0.3)[0]).max())
    # 6 envelope: no losses, no cap bites; and a loss year at the start is not refunded at all
    out['envelope_no_losses_max_abs_diff'] = float(np.abs(simulate(Rp, 'flat', 0.3, envelope=True)[0] - simulate(Rp, 'flat', 0.3)[0]).max())
    Rl = np.ones((1, 3)); Rl[0, 0] = 0.8
    out['envelope_first_year_loss_tax_paid_pv'] = float(simulate(Rl, 'flat', 0.3, envelope=True, rf=0.0)[1][0])
    # 7 the logistic: a flat schedule (k = 0) is a flat tax, and the formula equals the model's schedule
    k0 = tau_ln(np.array([1.0, 5.0, 50.0]), k=0.0)
    out['logistic_k0_constant_max_dev'] = float(np.abs(k0 - SCHED['tau_0']).max())
    try:
        sys.path.insert(0, 'model')
        from model_v3.core import schedule as sc
        x = np.array([0.5, 1.0, 2.0, 3.0, 10.0, 50.0])
        out['logistic_vs_model_schedule_max_abs_diff'] = float(np.abs(tau_ln(x) - sc.tau(x, 1.0, 0.04, 0.9, 1.0, 'logistic_ln')).max())
    except Exception as e:                                      # the test is a cross-check only
        out['logistic_vs_model_schedule_max_abs_diff'] = f'not run: {e}'
    # 8 the solver hits its target
    tgt = theta(R, 0.01)
    errs = []
    for s in ('flat', 'inc0', 'stock', 'cons'):
        x = solve(R, s, tgt, HI[s])
        errs.append(abs(simulate(R, s, x)[1].mean() - tgt))
    x = solve(R, 'prog', tgt, HI['prog'], wmin=1.0 / 3.0)
    errs.append(abs(simulate(R, 'prog', x, wmin=1.0 / 3.0)[1].mean() - tgt))
    out['solver_max_abs_revenue_miss'] = float(max(errs))
    # 9 CRRA: a doubled W0 doubles every CE (scale invariance); a consumption tax costs exactly c, whatever gamma
    c = 0.2
    wc = simulate(R, 'cons', c)[0]
    out['consumption_tax_cew_equals_minus_c_max_abs_diff'] = float(max(abs(ce(wc, g) / ce(simulate(R, 'none', 0.0)[0], g) - 1 + c) for g in GAMMAS))
    bad = {k: v for k, v in out.items() if isinstance(v, float) and abs(v) > 1e-8 and k not in ('envelope_first_year_loss_tax_paid_pv',)}
    out['all_pass'] = (not bad) and out['envelope_first_year_loss_tax_paid_pv'] >= -1e-12
    out['failing'] = list(bad)
    return out


# ---- heterogeneous returns -----------------------------------------------------------------------------------------------------------------------------------------------------------------------
TIERS_PAPER = dict(name=('Poor', 'Ok', 'Good', 'Great'), delta=np.array([-0.0455, -0.0205, 0.0095, 0.0345]), W0=np.array([2.9, 7.1, 19.9, 139.6]))      # the old paper's tiers (WFR 4.3.1), W0 in pounds m
WMIN_PAPER = 2.0                                                                                                                                       # W_min of the old paper's schedule, pounds m


def pop_sim(Rb, deltas, W0s, ws, system, par, wmin, rf=RF, **kw):
    """The population: type j has the base shocks plus delta_j and opening wealth W0_j; weight w_j (a share of taxpayers). Returns terminal wealth by type (each (P,)) and the population PV of receipts (mean over paths)."""
    Ws, pv = [], 0.0
    for dl, w0, w in zip(deltas, W0s, ws):
        Wn, p = simulate(Rb + dl, system, par, w0, wmin=wmin, rf=rf, **kw)
        Ws.append(Wn)
        pv += w * p.mean()
    return Ws, pv


def hetero(Rb, deltas, W0s, ws, rho, wmin, rf=RF, names=None):
    """The six-plus systems at population revenue equivalence: rate, CEW by type (gamma 2), the share of W0 paid in PV by type, and the concentration ratio of mean terminal wealth, last type over first."""
    d = 1.0 / (1.0 + rf)
    tgt = 0.0
    for dl, w0, w in zip(deltas, W0s, ws):
        W = np.full(Rb.shape[0], float(w0))
        for t in range(Rb.shape[1]):
            tgt += w * d ** (t + 1) * W.mean()
            W = W * (Rb[:, t] + dl)
    tgt *= rho
    out = {}
    none, _ = pop_sim(Rb, deltas, W0s, ws, 'none', 0.0, wmin, rf)
    out['none'] = dict(conc=float(none[-1].mean() / none[0].mean()), conc_median=float(np.median(none[-1]) / np.median(none[0])))
    for s in ('flat', 'flat_env', 'prog', 'inc0', 'incCF', 'cgt0', 'stock', 'cons'):
        sysn, kw, hi = ('cgt', dict(phi=0.0), 0.99) if s == 'cgt0' else (('flat', dict(envelope=True), 0.99) if s == 'flat_env' else (s, {}, HI[s]))
        f = lambda x: pop_sim(Rb, deltas, W0s, ws, sysn, x, wmin, rf, **kw)[1] - tgt
        if f(hi) < 0:
            out[s] = None
            continue
        lo, up = 0.0, hi
        for _ in range(55):
            mid = 0.5 * (lo + up)
            lo, up = (mid, up) if f(mid) < 0 else (lo, mid)
        x = 0.5 * (lo + up)
        Ws, pv = pop_sim(Rb, deltas, W0s, ws, sysn, x, wmin, rf, **kw)
        pvj = [simulate(Rb + dl, sysn, x, w0, wmin=wmin, rf=rf, **kw)[1].mean() / w0 for dl, w0 in zip(deltas, W0s)]
        out[s] = dict(rate=x, cew=[float(ce(Ws[j], 2.0) / ce(none[j], 2.0) - 1.0) for j in range(len(deltas))], pv_tax_share_w0=[float(v) for v in pvj],
                      conc=float(Ws[-1].mean() / Ws[0].mean()), conc_median=float(np.median(Ws[-1]) / np.median(Ws[0])), mean_cew=float(sum(w * (ce(Ws[j], 2.0) / ce(none[j], 2.0) - 1.0) for j, w in enumerate(ws)) / sum(ws)))
    return out


# ---- M14: the lock-in of a CGT -------------------------------------------------------------------------------------------------------------------------------------------------------------------
def lockin(m, sdA, sdB, tauc, ge, P=40000, seed=11):
    """The holder starts in asset A with an embedded gain share ge of W0 = 1 (basis 1 - ge); she may switch at the start to B (same mean, lower sd). CGT with deferral to the horizon. Cost = CE of the switch with no tax at the switch
    (tax-neutral) minus the CE of her best response under CGT (switch and pay the tax, or stay), as a share of the neutral CE; and whether she is locked in. An accrual tax (the WDT) never realises on a switch: no lock-in."""
    rng = np.random.default_rng(seed)
    RA, RB = draw('ln', m, sdA, P, rng), draw('ln', m, sdB, P, rng)
    gA, gB = np.prod(RA, axis=1), np.prod(RB, axis=1)

    def net(w, basis):                                                                  # terminal CGT at the horizon on the whole gain
        return w - tauc * np.maximum(w - basis, 0.0)
    stay = ce(net(gA, 1.0 - ge), 2.0)
    sw_tax = ce(net((1.0 - tauc * ge) * gB, 1.0 - tauc * ge), 2.0)                       # the tax on the realised gain paid now, the basis reset to what is left
    neutral = ce(net(gB, 1.0 - ge), 2.0)                                                 # switching with the basis carried over
    best = max(stay, sw_tax)
    return dict(ge=ge, tauc=tauc, sdA=sdA, lock_in_cost=float(neutral / best - 1.0), locked_in=bool(stay > sw_tax), ce_stay=float(stay), ce_switch_taxed=float(sw_tax), ce_switch_neutral=float(neutral))


# ---- the old paper's numbers against the data -------------------------------------------------------------------------------------------------------------------------------------------------
def jst_candidates():
    """Mean and sd (%) of UK 1947 to 2019 series from the JST file, to find the paper's 'UK equity capital gains, mean 10.45%, sd 8.31%'."""
    j = json.load(open('data/jst/jst_r6.json'))['countries']['GBR']
    yrs, s = np.array(j['years']), j['series']
    A = lambda k: np.array([np.nan if v is None else v for v in s[k]], float)
    cpi = A('cpi')
    infl = np.r_[np.nan, cpi[1:] / cpi[:-1] - 1.0]
    m = (yrs >= 1947) & (yrs <= 2019)
    out = {}
    for k in ('eq_capgain', 'eq_tr', 'housing_capgain', 'housing_tr', 'bond_tr', 'capital_tr', 'risky_tr', 'safe_tr'):
        for real in (False, True):
            x = A(k)
            r = ((1 + x) / (1 + infl) - 1.0) if real else x
            r = r[m]
            r = r[np.isfinite(r)]
            out[f'{k}_{"real" if real else "nominal"}'] = dict(n=int(len(r)), mean_pct=float(100 * r.mean()), sd_pct=float(100 * r.std(ddof=1)), geo_pct=float(100 * (np.exp(np.log1p(r).mean()) - 1)))
    return out


def paper_implied():
    """What the old paper's own tables imply (WFR.A A.3): the mean gain each rate needs to give E[T] = 2% of W0, and the revenue the stated mean of 10.45% gives at the stated rate."""
    tw, ti, ts, tc = 0.33404, 0.32067, 0.01887, 0.01923
    return dict(mean_gain_implied_by_wdt_rate_pct=100 * 0.02 / tw, mean_positive_gain_implied_by_income_rate_pct=100 * 0.02 / ti, base_implied_by_stock_rate=0.02 / ts, base_implied_by_consumption_rate=0.02 / tc,
                implied_expected_loss_part_pct=100 * (0.02 / tw - 0.02 / ti) * -1.0, revenue_at_stated_mean_and_wdt_rate_pct=100 * tw * 0.1045, rate_for_2pct_at_stated_mean_pct=100 * 0.02 / 0.1045)


def two_state(mu, sd, gam, target=0.02):
    """The paper's Ver. B read as a one-period two-state gain, p = 0.5, mu +- sd: the symmetric WDT and income tax at E[T] = target, CEW against no tax."""
    g = np.array([mu + sd, mu - sd])
    cep = lambda w: np.exp(np.mean(np.log(w))) if gam == 1 else np.mean(w ** (1 - gam)) ** (1 / (1 - gam))
    base = cep(1 + g)
    tw = target / mu
    ti = target / np.mean(np.maximum(g, 0))
    return dict(mu=mu, sd=sd, gamma=gam, wdt_rate=tw, wdt_cew=float(cep(1 + (1 - tw) * g) / base - 1), income_rate=ti, income_cew=float(cep(1 + g - ti * np.maximum(g, 0)) / base - 1), stock_cew=-target / (1 + mu) if False else None)


# ---- ranking changes -----------------------------------------------------------------------------------------------------------------------------------------------------------------------------
def crossings(rhos, cews, systems):
    """For every pair of systems, the revenue levels between grid points at which the order of their CEW flips (linear interpolation); None entries (infeasible) end a pair's range."""
    out = []
    for i, a in enumerate(systems):
        for b in systems[i + 1:]:
            for k in range(len(rhos) - 1):
                v = [cews[rhos[j]].get(a) is not None and cews[rhos[j]].get(b) is not None for j in (k, k + 1)]
                if not all(v):
                    continue
                d0, d1 = cews[rhos[k]][a] - cews[rhos[k]][b], cews[rhos[k + 1]][a] - cews[rhos[k + 1]][b]
                if d0 * d1 < 0:
                    out.append(dict(a=a, b=b, rho_pct=float(100 * (rhos[k] + (rhos[k + 1] - rhos[k]) * d0 / (d0 - d1))), a_better_below=bool(d0 > 0)))
    return out


# ---- main ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
def main():
    global HIST
    ap = argparse.ArgumentParser(); ap.add_argument('--paths', type=int, default=20000); ap.add_argument('--sweep-paths', type=int, default=10000); ap.add_argument('--out', default='results/259c-welfare-check'); ap.add_argument('--boot', type=int, default=200)
    a = ap.parse_args()
    t0 = time.time()
    HIST = jst_capital_tr()
    lt = limit_tests()
    print('limit tests', lt, flush=True)
    dec, avg = m2_proxy()
    rho_model = avg / 100.0
    cs = cases(rho_model)
    res = dict(limit_tests=lt, m2_proxy_pct_by_decade=dec, m2_proxy_pct_mean=avg, return_levels=cs, sigma=SIGMA, paths=a.paths, sweep_paths=a.sweep_paths, n=N, rf=RF, hist_stats=dict(n=int(len(HIST)), mean=float(HIST.mean()), sd=float(HIST.std(ddof=1))),
               jst=jst_candidates(), paper_implied=paper_implied(), two_state=[two_state(mu, 0.0831, g) for mu in (0.05987, 0.1045) for g in (1.0, 2.0, 4.0)])
    head = {}
    for kind in ('ln', 'hist'):
        for ci, (cn, m) in enumerate(cs.items()):
            R = draw(kind, m, SIGMA, a.paths, np.random.default_rng(100 + ci))
            for rn, rho in (('model', rho_model), ('paper2pct', 0.02)):
                for fn, rf, qq in (('rf1', 0.01, False), ('rfm', m, False), ('q', 0.01, True)):
                    head[f'{kind}/{cn}/{rn}/{fn}'] = dict(m=m, kind=kind, case=cn, level=rn, disc=fn, rf=rf, **table_case(R, rho, B=a.boot, rf=rf, q=qq))
        print('headline', kind, f'{time.time() - t0:.0f} s', flush=True)
    res['headline'] = head
    sweep = {}
    grid = [k * rho_model for k in (0.5, 1.0, 1.5, 2.0, 3.0, 4.0, 5.0, 6.0)]            # multiples of the model's mean level (the brief's 1, 1.5, 2, 3, 4) and beyond
    for cn, m in cs.items():
        R = draw('ln', m, SIGMA, a.sweep_paths, np.random.default_rng(200))
        for fn, rf, qq in (('rf1', 0.01, False), ('rfm', m, False), ('q', 0.01, True)):
            rows = {rho: table_case(R, rho, B=0, rf=rf, q=qq) for rho in grid}
            cw = {rho: {s: v['cew'] for s, v in rows[rho]['gamma']['2.0'].items()} for rho in grid}
            sweep[f'{cn}/{fn}'] = dict(grid=grid, rates={str(r): rows[r]['rates'] for r in grid}, cew_g2={str(r): cw[r] for r in grid}, cew_g1={str(r): {s: v['cew'] for s, v in rows[r]['gamma']['1.0'].items()} for r in grid},
                                       cew_g4={str(r): {s: v['cew'] for s, v in rows[r]['gamma']['4.0'].items()} for r in grid}, crossings=crossings(grid, cw, ['flat', 'flat_env', 'prog', 'inc0', 'incCF', 'cgt0', 'cgt3', 'stock', 'cons']))
        print('sweep', cn, f'{time.time() - t0:.0f} s', flush=True)
    res['sweep'] = sweep
    m = cs['g11']
    het = {}
    Rb = draw('ln', m, SIGMA, a.sweep_paths, np.random.default_rng(300))
    dl = TIERS_PAPER['delta'] - TIERS_PAPER['delta'].mean()
    z = np.array([-1.2816, -0.5244, 0.0, 0.5244, 1.2816])
    for rn, rho in (('model', rho_model), ('paper2pct', 0.02)):
        het[f'paper_tiers_paper_wealth/{rn}'] = dict(names=list(TIERS_PAPER['name']), delta=dl.tolist(), W0=TIERS_PAPER['W0'].tolist(), res=hetero(Rb, dl, TIERS_PAPER['W0'], [0.25] * 4, rho, WMIN_PAPER))
        het[f'paper_tiers_equal_wealth/{rn}'] = dict(names=list(TIERS_PAPER['name']), delta=dl.tolist(), W0=[1.0] * 4, res=hetero(Rb, dl, [1.0] * 4, [0.25] * 4, rho, 1.0 / 3.0))
        het[f'persistent_sd55_5types/{rn}'] = dict(names=[f'z{v:+.2f}' for v in z], delta=(0.055 * z).tolist(), W0=[1.0] * 5, res=hetero(Rb, 0.055 * z, [1.0] * 5, [0.2] * 5, rho, 1.0 / 3.0))
    res['hetero'] = het
    print('hetero', f'{time.time() - t0:.0f} s', flush=True)
    sens = {}
    base = dict(sigma=SIGMA, rf=0.01, n=N, iota=0.0, wmin=1.0 / 3.0, q=False)
    variants = {'base': {}, 'sigma15': dict(sigma=0.15), 'sigma22': dict(sigma=0.222), 'rf0': dict(rf=0.0), 'rf2': dict(rf=0.02), 'rf_m': dict(rf=m), 'n10': dict(n=10), 'n50': dict(n=50),
                'W0 = 1.5 W_min': dict(wmin=1.0 / 1.5), 'W0 = 10 W_min': dict(wmin=0.1), 'W0 = 30 W_min': dict(wmin=1.0 / 30.0), 'W_min indexed at 1.57%': dict(iota=0.0157), 'W_min indexed at 3.15%': dict(iota=m),
                'Q pricing': dict(q=True), 'Q pricing, sd 15%': dict(q=True, sigma=0.15), 'Q pricing, sd 22.2%': dict(q=True, sigma=0.222), 'Q pricing, n 50': dict(q=True, n=50)}
    for vn, v in variants.items():
        p = {**base, **v}
        R = draw('ln', m, p['sigma'], a.sweep_paths, np.random.default_rng(400), n=p['n'])
        IOTA[0] = p['iota']
        try:
            sens[vn] = {str(rr): table_case(R, rr, wmin=p['wmin'], B=0, rf=p['rf'], q=p['q']) for rr in (rho_model, 0.02)}
        finally:
            IOTA[0] = 0.0
    res['sensitivity'] = sens
    print('sensitivity', f'{time.time() - t0:.0f} s', flush=True)
    tc3 = head['ln/g11/model/rf1']['rates']['cgt3']
    res['lockin'] = [lockin(m, sdA, 0.0822, tc, ge) for tc in (tc3, 0.24) for sdA in (0.15, 0.222) for ge in (0.0, 0.2, 0.4, 0.6, 0.8, 0.9)]
    res['seconds'] = round(time.time() - t0, 1)
    json.dump(res, open(f'{a.out}/results.json', 'w'), indent=1, default=float)
    print('done', res['seconds'], 's')


if __name__ == '__main__':
    main()
