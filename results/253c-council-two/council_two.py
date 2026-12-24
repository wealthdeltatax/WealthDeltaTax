"""253c: a council that does more than cut the rate (pace governor, slope rule, pause level and target, release, and the 249c rate rule limited to a large surplus), at 50% and 85% of the yield reinvested.
A study driver; NO change under `model/`. Household arm, `median_mid`, the 217c schedule (tau_0 0.04, tau_m 0.9, k_ln 1, ratio 0.5), seed 20261118, 200 paths, n 3, p 0.75, o 20 bp, case E0.
DIRECTIONAL ONLY: one seed, 200 paths, stylised rules.

How the study reaches into the model without editing it (everything is put back after each run):
  * the reinvested share s (247c): `arm.household_inputs` adds s x y (y = 4.26115%, the 'mid' regime yield) to the real gain of net financial and pension, and `arm.build` keeps the fund's safe return at its
    217c value (receipts side only). Copied from results/247c-reinvest/run.py.
  * the council is a subclass of `core.replacement.Replacement` put in the model's place for the run (the 249c pattern). The hook sees, in `after(t, residual, S, L, surplus, St, Lt)`, the year's L (after step 6),
    the residual cash and the targets. All its rules decide the year's step from that information only (no future value is read). The step actually taken is the schedule's step times g (0 to 1), so a rule
    only slows or stops; it is never faster than x. L* (Lt) keeps the passive target (n x (D + the full next step)) so that L over L* means the same in every case; G3 changes n and p on purpose.
      G1  g = 1 when L/L* >= 1.5 and the projected L three years ahead stays above p L*, else 0; rises back by 0.25 a year. Projected L = L + 3 c - 6 d, c the residual cash after step 6 (the year's net
          flow into L when L is at its target; the flow is returns excluded and GDP growth excluded), d the pound cost of the full next step (the cuts' first-year draw d, then the replacement of each earlier
          step: 1 + 2 + 3 steps over the three years). Only slows and resumes.
      G2  slope: pause when L/L* has fallen for k years running and is below 1.5; resume when it has risen for k years running (k 2 and 3).
      G3  when the projected L is below 0.9 L* the council raises n 3 -> 5 (the reported Delta is inflated, since n is a scalar in the waterfall: 5 (D + Delta) = 3 (D + Delta'')) and p 0.75 -> 0.9;
          it lowers them back when L/L* reaches 1.5.
      G4  the surplus above 3 L* (L after the year's flows and the planned draw) is released as extra replacement (E1 of section 6, water-filled over the open taxes), paid through the planned draw
          (cash, then L). Alone and with G1.
      G5  G1 with the 249c rate rule limited to L/L* above 3: mu x 0.98 when L/L* > 3 for 3 years running; no rise; floor 0.25, cap 1.111. Needs L, which the waterfall computes after the receipts: the
          249c truncated replay (a run on the first Y rows gives L for years 1 to Y - 1).
  * the adverse scenarios (a driver override of `HouseholdHook._gn` and of the fund's return): A1 wealth growth zero in years 30 to 49 (every class gain and the fund's asset return 0), A2 a one-off 30% fall
    of every class value and of the fund's assets in year 40. The council reads only the current year's L, residual and targets, so it acts on the information up to that year.
Run from the repo root:  NPY_DISABLE_CPU_FEATURES=X86_V4 python -I results/253c-council-two/council_two.py --all [--workers 4] [--paths 200] [--out results/253c-council-two]"""
import sys, json, time, argparse, importlib.util, subprocess, os, pickle, multiprocessing as mp
sys.path.insert(0, 'model'); sys.argv, _argv = ['x', '--arm', 'household'], sys.argv
from model_v3 import numerics  # noqa: F401,E402  (before numpy: the numerics path)


def _load(name, path):
    s = importlib.util.spec_from_file_location(name, path); m = importlib.util.module_from_spec(s); sys.modules[name] = m; s.loader.exec_module(m); return m
sw = _load('sw', 'results/217c-screening/sweep.py')
s4 = _load('s4', 'results/217c-screening/sweep_series4.py')
from dataclasses import replace  # noqa: E402
import numpy as np  # noqa: E402
from model_v3.core import replacement as rp, revenue as rv, schedule as sched, fund_design as fd  # noqa: E402
from model_v3.runner import runner as R, fund_switches as fs, arm as ARM  # noqa: E402

TOL, T = 1e-9, 100
FLOOR, CAP = 0.25, 1.0 / 0.9                      # a multiplier above 1 / tau_m puts the top marginal rate above 100% of the gain (249c: I1 fails); the cap stays at 1.111
XS = (2, 3, 4, 5, 6, 8)
SS = (50, 85)
N_BASE = 3.0
CFG = dict(mu=None, council=None)
YEAR, ODD, HOOK, ADV = [0], [0], [None], [None]
DELTA = {}                                         # class -> extra real gain (fraction): the 247c reinvestment override
_hi, _build = ARM.household_inputs, ARM.build


# ---- the 247c override (copied from results/247c-reinvest/run.py) ---------------------------------------------------------------------------------------------------------------------------------------
def _household_inputs(ctx, base, inp, sav, regime='mid'):
    st, gain, growth = _hi(ctx, base, inp, sav, regime)
    return st, {k: v + DELTA.get(k, 0.0) for k, v in gain.items()}, growth


def _build_arm(arm, ctx, theta, base, g=None, gdp_g=None):
    ar = _build(arm, ctx, theta, base, g, gdp_g)
    if not DELTA:
        return ar
    keep = dict(DELTA)
    DELTA.clear()
    try:
        ar0 = _build(arm, ctx, theta, base, g, gdp_g)                # the same arm with no extra gain: its safe series is the 217c one
    finally:
        DELTA.update(keep)
    return replace(ar, safe=ar0.safe)


ARM.household_inputs, ARM.build = _household_inputs, _build_arm


def set_s(spct, ctx):
    y = float(ctx.arm['inputs']['yreg']['mid'])
    d = spct / 100.0 * y
    DELTA.clear()
    DELTA.update({k: d for k in ('net_financial', 'pension')} if d else {})


# ---- the council hook ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
class Council(rp.Replacement):
    row_by_row = True      # 491c: reads nothing of the walk's series (core/stepping.py)

    def __init__(self, b, gdp, spec=None):
        super().__init__(b, gdp, spec)
        Tn, P = self.gdp.shape
        self.cfg = CFG['council'] or {}
        if self.cfg.get('carry'):                                                              # 312c: the pace carry (core/replacement.py `_carried`); absent: the rule as it was
            self.spec['carry'] = True
        self.g_prev, self.prev_ratio = np.ones(P), np.full(P, np.nan)
        self.fall, self.rise, self.paused2, self.hard = np.zeros(P, int), np.zeros(P, int), np.zeros(P, bool), np.zeros(P, bool)
        self.G, self.HARD, self.FULL = np.ones((Tn, P)), np.zeros((Tn, P), bool), np.zeros((Tn, P))
        self.full = np.zeros(P)
        HOOK[0] = self

    def demand(self, t):
        base = self._base(t)
        el = self._open(self.phi)
        step = self._carried(np.minimum(1.0 - self.phi, self.spec['m'][:, None] * self.spec['x']) * el, base, el)     # 312c: the model's carry (off: the step as it was)
        self.seen = (base, step)
        self.d, self.delta = (self.phi * base).sum(axis=0), (step * base).sum(axis=0)
        self.full = self.delta.copy()
        self.FULL[t] = self.full
        delta = self.delta
        if 'g3' in self.cfg:
            ne = self.cfg['g3']['n']
            delta = np.where(self.hard, (ne / N_BASE) * (self.d + self.delta) - self.d, self.delta)       # n_eff (D + Delta) = N_BASE (D + Delta'')
        return self.d, delta

    def after(self, t, residual, S, L, surplus, St, Lt):
        cfg, s = self.cfg, self.spec
        base, step = self.seen
        ratio = np.where(Lt > TOL, L / np.where(Lt > TOL, Lt, 1.0), 0.0)
        Lproj = L + 3.0 * residual - 6.0 * self.full
        p0, extra0 = s['p'], s['extra']
        g = np.ones_like(ratio)
        if 'g1' in cfg:
            c = cfg['g1']
            good = ratio >= c['hi'] - 1e-12
            if c.get('proj', True):
                good = good & (Lproj > p0 * Lt)
            g = np.where(good, np.minimum(1.0, self.g_prev + c['rise']), 0.0)
            self.g_prev = g
        if 'g2' in cfg:
            k, hi = cfg['g2']['k'], cfg['g2']['hi']
            dn, up = ratio < self.prev_ratio - 1e-9, ratio > self.prev_ratio + 1e-9                         # a nan (first year) is neither
            self.fall, self.rise = np.where(dn, self.fall + 1, 0), np.where(up, self.rise + 1, 0)
            self.paused2 = np.where(self.paused2, ~(self.rise >= k), (self.fall >= k) & (ratio < hi) & self.started)
            self.prev_ratio = ratio
            g = g * (~self.paused2)
        self.G[t], self.HARD[t] = g, self.hard
        self.seen = (base, step * g[None, :])
        pest = (self.seen[1] * base).sum(axis=0)
        X = 0.0
        if 'release' in cfg:
            X = np.maximum(0.0, L + residual - pest - cfg['release'] * Lt) * self.started
            surplus, s['extra'] = pest + X, 'E1'
        if 'g3' in cfg:
            s['p'] = np.where(self.hard, cfg['g3']['p'], p0)
        try:
            planned, spent = super().after(t, residual, S, L, surplus, St, Lt)
        finally:
            s['p'], s['extra'] = p0, extra0
        if 'g3' in cfg:
            c = cfg['g3']
            self.hard = np.where(self.started & (Lproj < c['short'] * Lt), True, np.where(ratio >= c['long'], False, self.hard))
        if 'release' in cfg:
            return planned + spent, np.zeros_like(spent)                                                    # the release is paid through the planned draw: cash, then L
        return planned, spent


def _rate_function(orig):
    def rf(k, tau_0, tau_m, w_min, form='logistic'):
        base = orig(k, tau_0, tau_m, w_min, form)

        def f(W):
            v = np.asarray(base(W), float)
            if CFG['mu'] is None:
                return v
            n = v.shape[0] if v.ndim else 0
            P = CFG['mu'].shape[1]
            if n == 0 or n % P:
                ODD[0] += 1
                return v
            return v * np.repeat(CFG['mu'][YEAR[0] - 1], n // P)
        return f
    return rf


class patched:
    def __enter__(self):
        self.o = (rv.rp.Replacement, sched.rate_function, ARM.HouseholdHook.pre, ARM.HouseholdHook._gn, fd.mix_return)
        orig_pre, orig_gn, orig_mix = ARM.HouseholdHook.pre, ARM.HouseholdHook._gn, fd.mix_return

        def pre(hk, book, t, g):
            YEAR[0] = t
            return orig_pre(hk, book, t, g)

        def _gn(hk, g):
            gn, a, t = orig_gn(hk, g), ADV[0], YEAR[0]
            if a == 'A1' and 30 <= t <= 49:
                return {k: np.zeros_like(np.asarray(v, float)) for k, v in gn.items()}
            if a == 'A2' and t == 40:
                return {k: np.full_like(np.asarray(v, float), -0.30) for k, v in gn.items()}
            return gn

        def mix(r, safe=None, safe_share=0.0):
            r = np.array(orig_mix(r, safe, safe_share), float)
            if ADV[0] == 'A1':
                r[29:49] = 0.0
            elif ADV[0] == 'A2' and len(r) > 39:
                r[39] = (1.0 + r[39]) * 0.7 - 1.0
            return r
        rv.rp.Replacement, sched.rate_function, ARM.HouseholdHook.pre, ARM.HouseholdHook._gn, fd.mix_return = Council, _rate_function(sched.rate_function), pre, _gn, mix
        return self

    def __exit__(self, *a):
        rv.rp.Replacement, sched.rate_function, ARM.HouseholdHook.pre, ARM.HouseholdHook._gn, fd.mix_return = self.o


def core(ctx, th, gr, gd, x, rows=T, mu=None, council=None, adv=None, n=3, p=0.75, o=20.0, spec=None):
    """One run (the first `rows` years); mu (T, P) or None; council the hook's settings or None; adv None, 'A1' or 'A2'."""
    CFG['mu'], CFG['council'], ADV[0] = (None if mu is None else np.asarray(mu, float)[:rows]), council, adv
    r = {'I-D8o': x / 100.0, 'I-D8l': float(n), 'I-D8s': 0, 'I-D8q': p, 'I-D8m': o}
    try:
        with patched():
            return R.core_run(replace(ctx, fund=fs.setting('waterfall', sw.TAXES, r)), th, spec or sw.SPEC, gr[:rows], gd[:rows], full=True)
    finally:
        CFG['mu'], CFG['council'], ADV[0] = None, None, None


# ---- G5: the rate rule limited to L/L* above 3 (down only) -----------------------------------------------------------------------------------------------------------------------------------------
G5 = dict(a=2.0, d=0.02, k=3)


def step_mu(mu_prev, L, Lt, started, hi_run, d, k, a):
    hi = started & (L > (1.0 + a) * Lt + TOL)
    hi_run = np.where(hi, hi_run + 1, 0)
    return np.clip(np.where(hi_run >= k, mu_prev * (1.0 - d), mu_prev), FLOOR, CAP), hi_run


def run_rule_g5(ctx, th, gr, gd, x, council, adv=None, k0=4):
    P = gr.shape[1]
    MU, hi_run = np.ones((T, P)), np.zeros(P, int)
    for y in range(k0, T + 1):
        raw = core(ctx, th, gr, gd, x, rows=y, mu=MU, council=council, adv=adv)
        f = raw.r['fund']
        L, Lt, fill = np.asarray(f['L'])[y - 2], np.asarray(f['L_target'])[y - 2], np.asarray(f['fill'])
        MU[y - 1], hi_run = step_mu(MU[y - 2], L, Lt, (fill > 0) & (fill <= y - 1), hi_run, G5['d'], G5['k'], G5['a'])
    return core(ctx, th, gr, gd, x, rows=T, mu=MU, council=council, adv=adv), MU


def replay_mu(raw, MU):
    f = raw.r['fund']
    L, Lt, fill = np.asarray(f['L']), np.asarray(f['L_target']), np.asarray(f['fill'])
    out, hi_run = np.ones((T, L.shape[1])), np.zeros(L.shape[1], int)
    for t in range(1, T):
        out[t], hi_run = step_mu(out[t - 1], L[t - 1], Lt[t - 1], (fill > 0) & (fill <= t), hi_run, G5['d'], G5['k'], G5['a'])
    out[:3] = 1.0
    return int((np.abs(out[3:] - MU[3:]) > 0).sum())


# ---- the measures ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
DEC = tuple(range(10, 101, 10))
Q = lambda v: [float(z) for z in np.percentile(v, (10, 50, 90))] if len(v) else [None] * 3


def qs(a, ax=1):
    return np.percentile(a, (10, 50, 90), axis=ax)


def measures(raw, MU=None):
    r, f = raw.r, raw.r['fund']
    L, Lt, gdp = np.asarray(f['L']), np.asarray(f['L_target']), np.asarray(r['gdp'])
    rec = sw.per_path(r)
    ns, fail, nocommit, p3 = s4.size4(raw)
    ratio = np.where(Lt > TOL, L / np.where(Lt > TOL, Lt, 1.0), np.nan)
    zero = L <= TOL
    out = dict(political_success=float(1 - fail.mean()), fund_failure_share=float(rec['fund_fail'].mean()), p3_check_max_abs_diff=p3,
               fill=dict(p10_p50_p90=Q(rec['fill'][rec['fill'] > 0]), never_share=float((rec['fill'] == 0).mean())),
               L_zero_ever_share=float(zero.any(axis=0).mean()), L_zero_year100_share=float(zero[-1].mean()),
               L_over_Lstar_decades={str(t): [float(v) for v in np.nanpercentile(ratio[t - 1], (10, 50, 90))] for t in DEC}, L_zero_share_decades={str(t): float(zero[t - 1].mean()) for t in DEC},
               L_pct_gdp_decades={str(t): Q(100.0 * L[t - 1] / gdp[t - 1]) for t in DEC})
    for nme in s4.NAMES:
        out['P14_' + nme] = [float(z) for z in s4.summ4(ns[nme], fail, nme != 'first_unmet_year')]
    series = dict(L_over_Lstar=qs(np.nan_to_num(ratio, nan=0.0)), L_zero_share=zero.mean(axis=1), L_pct_gdp=qs(100.0 * L / gdp))
    if MU is not None:
        out['mu'] = dict(decades={str(t): Q(MU[t - 1]) for t in DEC}, end_median=float(np.median(MU[-1])), floor_ever=float((MU <= FLOOR + 1e-12).any(axis=0).mean()),
                         cap_ever=float((MU >= CAP - 1e-12).any(axis=0).mean()), floor_year100=float((MU[-1] <= FLOOR + 1e-12).mean()), min=float(MU.min()), max=float(MU.max()))
        series['mu'] = qs(MU)
    return out, series


def extra(raw, hk, MU=None):
    """Delivered replacement, deferrals, reversals, refunds and the state of the rule (the hook's records)."""
    r, f = raw.r, raw.r['fund']
    gdp, x = np.asarray(r['gdp']), hk.spec['x']
    six = hk.names[:6]
    phi6 = hk.phi_group(six)                                                       # (T, P) share of the six taxes' base replaced, year-end
    st = hk.start_year                                                             # first year of the schedule (the fill year; 0 never)
    t1 = np.arange(1, T + 1)[:, None]
    k = np.where(st[None, :] > 0, np.clip(t1 - st[None, :] + 1, 0, None), 0)
    sched_phi = np.minimum(1.0, x * k)                                             # the schedule: x a year from the same start year
    started = st > 0
    area_s, area_d = sched_phi.sum(axis=0), phi6.sum(axis=0)
    ok = area_s > 0
    full = phi6 >= 1.0 - 1e-9
    has = full.any(axis=0)
    tfull = np.where(has, full.argmax(axis=0) + 1, 0)
    ycomp = (tfull - st + 1)[has & started]
    FULL, PL, STARTED = hk.FULL, hk.PLANNED, hk.STARTED
    act = STARTED & (FULL > 1e-12)
    defer = act & (PL < FULL * (1.0 - 1e-9))
    size = np.where(defer, 1.0 - PL / np.where(FULL > 1e-12, FULL, 1.0), 0.0).sum(axis=0)
    made = PL > 1e-12
    rev = (made[:-1] & ~made[1:] & (FULL[1:] > 1e-12)).sum(axis=0)
    due, paid = np.asarray(f['due']), np.asarray(f['paidS']) + np.asarray(f['paidL']) + np.asarray(f['carried_paid'])
    out = dict(
        started_share=float(started.mean()),
        phi6_years={str(t): Q(phi6[t - 1]) for t in (10, 20, 30, 40, 50, 75, 100)}, sched_years={str(t): Q(sched_phi[t - 1]) for t in (10, 20, 30, 40, 50, 75, 100)},
        phi6_year_mean={str(t): float(phi6[t - 1].mean()) for t in (30, 50, 100)},
        area_ratio=Q(area_d[ok] / area_s[ok]), area_ratio_all_paths_mean=float(np.where(ok, area_d / np.where(ok, area_s, 1.0), 0.0).mean()),
        six_complete_share=float(has.mean()), years_to_complete_six=Q(ycomp), schedule_years_to_complete_six=float(np.ceil(1.0 / x - 1e-9)),
        deferral_years=Q(defer.sum(axis=0)), deferral_size_steps=Q(size), deferral_share_paths=float((defer.any(axis=0)).mean()),
        reversals_per_path_mean=float(rev.mean()), reversals_p90=float(np.percentile(rev, 90)), reversal_share_paths=float((rev > 0).mean()),
        refunds_due_pct_gdp_years=Q((100.0 * due / gdp).sum(axis=0)), refunds_paid_pct_gdp_years=Q((100.0 * paid / gdp).sum(axis=0)), refund_unpaid_years=Q(np.asarray(f['refund_unpaid_n'], float)))
    G, H, EX = hk.G, hk.HARD, hk.EXTRA
    out['rule'] = dict(g_below_one_ever=float(((G < 1 - 1e-9) & STARTED).any(axis=0).mean()), g_zero_ever=float(((G <= 1e-9) & STARTED).any(axis=0).mean()), g_zero_year100=float((G[-1] <= 1e-9).mean()),
                       hard_ever=float(H.any(axis=0).mean()), hard_year100=float(H[-1].mean()), release_ever=float((EX.sum(axis=0) > 1e-9).mean()),
                       release_pct_gdp_years=Q((100.0 * EX / gdp).sum(axis=0)), paused_year100=float(hk.PAUSED[-1].mean()))
    if MU is not None:
        out['rule']['mu_floor_ever'] = float((MU <= FLOOR + 1e-12).any(axis=0).mean())
    ser = dict(phi6=qs(phi6), sched=qs(sched_phi), g=qs(G))
    return out, ser


def boundary(xs, succ, line=0.75):
    xs, succ = list(xs), list(succ)
    if succ[0] < line:
        return f'<{xs[0]}'
    for i in range(1, len(xs)):
        if succ[i] < line:
            return round(xs[i - 1] + (succ[i - 1] - line) / (succ[i - 1] - succ[i]) * (xs[i] - xs[i - 1]), 2)
    return f'>{xs[-1]}'


# ---- the cases -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
G1C = dict(hi=1.5, rise=0.25, p=0.75, proj=True)
CASES = {'P0': {}, 'G1': dict(g1=G1C), 'G2k2': dict(g2=dict(k=2, hi=1.5)), 'G2k3': dict(g2=dict(k=3, hi=1.5)), 'G3': dict(g3=dict(n=5.0, p=0.9, short=0.9, long=1.5)),
         'G4': dict(release=3.0), 'G4G1': dict(g1=G1C, release=3.0), 'G5': dict(g1=G1C, rate=G5)}
G5_XS, G5_ADV_XS = (3, 5, 8), (5,)
CTX = None


def one(job):
    name, s, x, adv = job
    ctx, th, gr, gd = CTX
    set_s(s, ctx)
    cfg = dict(CASES[name])
    rate = cfg.pop('rate', None)
    t0, odd0, MU = time.time(), ODD[0], None
    a = None if adv == 'none' else adv
    if rate:
        raw, MU = run_rule_g5(ctx, th, gr, gd, x, cfg, a)
    else:
        raw = core(ctx, th, gr, gd, x, council=cfg, adv=a)
    hk = HOOK[0]
    m, ser = measures(raw, MU)
    e, es = extra(raw, hk, MU)
    m.update(e)
    m['seconds'], m['odd_rate_calls'] = round(time.time() - t0, 1), ODD[0] - odd0
    if rate:
        m['fixed_point_differences'] = replay_mu(raw, MU)
    return name, s, x, adv, m, {**ser, **es}


def jobs_all(xs, ss):
    J = []
    for s in ss:
        for name in CASES:
            for adv in ('none', 'A1', 'A2'):
                for x in xs:
                    if name == 'G5' and (x not in G5_XS or (adv != 'none' and x not in G5_ADV_XS)):
                        continue
                    J.append((name, s, x, adv))
    return sorted(J, key=lambda j: j[0] != 'G5')                                     # the slow ones first


def checks(ctx, th, gr, gd):
    """1: P0 at s 50 against the stored 247c point (per-path fields, then aggregates), and at s 0 against the stored 217c point at x 5; 2: a constant mu of 0.5 equals the halved schedule; 3: a truncated run's rows
    equal the full run's; 4: each rule set to never bind equals P0 (count of differing fields)."""
    out = {}
    eq = lambda a, b: int(not np.array_equal(a, b, equal_nan=True))
    set_s(50, ctx)
    old, pts = np.load('results/247c-reinvest/s50_paths.npz'), json.load(open('results/247c-reinvest/s50_points.json'))['points']
    d50, paths_bad, agg_bad, cmp = {}, {}, {}, 0
    for x in XS:
        kk = sw.key(dict(x=x, n=3, case=0, p=0.75, o=20.0))
        rec = sw.per_path(core(ctx, th, gr, gd, x, council={}).r)
        bad = {fl: int((old[f'{kk}/{fl}'] != v).reshape(len(v), -1).any(axis=1).sum()) for fl, v in rec.items() if eq(old[f'{kk}/{fl}'], v)}
        d50[f'x{x}'], cmp = len(bad), len(rec)
        paths_bad[f'x{x}'] = bad
        ag = sw.agg(rec)
        agg_bad[f'x{x}'] = [mm for mm in ag if json.dumps(ag[mm]) != json.dumps(pts[kk]['measures'][mm])]
    out['equality_247c_s50_fields_differing_by_x'], out['equality_247c_s50_fields_compared_per_x'] = d50, cmp
    out['equality_247c_s50_paths_differing_by_x_and_field'], out['equality_247c_s50_aggregate_measures_differing_by_x'] = paths_bad, agg_bad
    out['equality_247c_s85'] = 'no stored s = 85 point exists (the 247c grid has s of 0 to 100 in tens, saved for s <= 50 only); the s = 85 base is checked by the neutral-rule checks below'
    set_s(0, ctx)
    kk = sw.key(dict(x=5, n=3, case=0, p=0.75, o=20.0))
    pts217 = json.load(open('results/217c-screening/household_points.json'))['points']
    old217 = np.load('results/217c-screening/household_paths.npz')
    if kk in pts217:
        rec = sw.per_path(core(ctx, th, gr, gd, 5, council={}).r)
        out['equality_217c_s0_x5_fields_differing'] = {fl: int((old217[f'{kk}/{fl}'] != v).reshape(len(v), -1).any(axis=1).sum()) for fl, v in rec.items() if eq(old217[f'{kk}/{fl}'], v)}
    a = sw.per_path(core(ctx, th, gr, gd, 5, mu=np.full((T, gr.shape[1]), 0.5), council={}).r)
    b = sw.per_path(core(ctx, th, gr, gd, 5, council={}, spec=dict(sw.SPEC, tau_0=sw.SPEC['tau_0'] / 2, tau_m=sw.SPEC['tau_m'] / 2)).r)
    out['constant_mu_half_vs_halved_schedule_differences'], out['constant_mu_half_fields_compared'] = sum(eq(a[k], b[k]) for k in a), len(a)
    mu = np.clip(1.0 + 0.15 * np.sin(np.arange(T)[:, None] / 7.0 + np.arange(gr.shape[1])[None, :] / 13.0), FLOOR, CAP)
    full, part = core(ctx, th, gr, gd, 5, mu=mu, council={}).r, core(ctx, th, gr, gd, 5, rows=40, mu=mu, council={}).r
    out['truncated_rows_differences'] = sum(eq(np.asarray(full['fund'][k])[:39], np.asarray(part['fund'][k])[:39]) for k in ('S', 'L', 'Lt', 'due', 'paidS', 'paidL', 'unmet', 'D')) + eq(np.asarray(full['M1a'])[:39], np.asarray(part['M1a'])[:39])
    neutral = {'G1': dict(g1=dict(hi=0.0, rise=1.0, p=0.75, proj=False)), 'G2': dict(g2=dict(k=10 ** 6, hi=1.5)), 'G3': dict(g3=dict(n=5.0, p=0.9, short=-1e18, long=1.5)), 'G4': dict(release=1e18)}
    nd = {}
    for s in SS:
        set_s(s, ctx)
        base = sw.per_path(core(ctx, th, gr, gd, 5, council={}).r)
        for nm, c in neutral.items():
            rec = sw.per_path(core(ctx, th, gr, gd, 5, council=c).r)
            nd[f's{s}_{nm}'] = sum(eq(base[k], rec[k]) for k in base)
    out['neutral_rule_differences_vs_P0_at_x5'] = nd
    out['odd_rate_calls_total'] = ODD[0]
    return out


if __name__ == '__main__':
    ap = argparse.ArgumentParser(); ap.add_argument('--all', action='store_true'); ap.add_argument('--paths', type=int, default=200); ap.add_argument('--workers', type=int, default=1)
    ap.add_argument('--out', default='results/253c-council-two'); ap.add_argument('--cases', default=''); ap.add_argument('--xs', default=','.join(map(str, XS))); ap.add_argument('--s', default=','.join(map(str, SS)))
    ap.add_argument('--no-checks', action='store_true')
    a = ap.parse_args(_argv[1:])
    t0 = time.time()
    CTX = sw.setup('household', a.paths)
    xs, ss = [int(v) for v in a.xs.split(',')], [int(v) for v in a.s.split(',')]
    chk = {} if a.no_checks else checks(*CTX)
    print('checks', chk, f'{time.time() - t0:.0f} s', flush=True)
    jobs = [j for j in jobs_all(xs, ss) if not a.cases or j[0] in a.cases.split(',')]
    os.makedirs(f'{a.out}/partial', exist_ok=True)
    pf = lambda j: f'{a.out}/partial/{j[0]}_s{j[1]}_x{j[2]}_{j[3]}.pkl'
    todo = [j for j in jobs if not os.path.exists(pf(j))]

    def run_job(j):
        r = one(j)
        pickle.dump(r, open(pf(j) + '.tmp', 'wb')); os.replace(pf(j) + '.tmp', pf(j))
        print('done', *j, f'{time.time() - t0:.0f} s', flush=True)
        return r
    if a.workers > 1 and todo:
        with mp.get_context('fork').Pool(a.workers) as pool:
            list(pool.imap_unordered(run_job, todo, chunksize=1))
    else:
        [run_job(j) for j in todo]
    res = [pickle.load(open(pf(j), 'rb')) for j in jobs]
    results = {f'{n}/s{s}/x{x}/{adv}': dict(case=n, s=s, x=x, adv=adv, settings={k: v for k, v in CASES[n].items()}, measures=m) for n, s, x, adv, m, _ in res}
    np.savez_compressed(f'{a.out}/series.npz', **{f'{n}/s{s}/x{x}/{adv}/{k}': v.astype(np.float32) for n, s, x, adv, _, ser in res for k, v in ser.items()})
    bnd = {}
    for s in ss:
        for n in CASES:
            xx = [x for x in xs if f'{n}/s{s}/x{x}/none' in results]
            if len(xx) > 1:
                bnd[f'{n}/s{s}'] = boundary(xx, [results[f'{n}/s{s}/x{x}/none']['measures']['political_success'] for x in xx])
    json.dump(dict(commit=subprocess.run(['git', 'rev-parse', '--short', 'HEAD'], capture_output=True, text=True).stdout.strip(), paths=a.paths, seed=sw.SEED, schedule=sw.SPEC, xs=xs, ss=ss, floor=FLOOR, cap=CAP,
                   seconds=round(time.time() - t0, 1), checks=chk, boundary_x_at_75=bnd, results=results), open(f'{a.out}/results.json', 'w'), indent=1)
    print('boundary x at 75%:', bnd, f'{time.time() - t0:.0f} s')
