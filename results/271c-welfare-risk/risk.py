"""271c: price the state's risk in the taxpayer welfare comparison (follow-up to 259c). Nothing under `model/`; `results/259c-welfare-check/wfr.py` is imported and used unchanged (its simulate, solve, theta, ce, draw, m2_proxy, cases).
259c ranks the systems at equal EXPECTED revenue (receipts valued at a safe 1%), which values the state's risk at nothing. Here the state's risk has an explicit price, two ways.
(a) A price of risk theta, the share of the market price of the asset's risk (0 = 259c's `rf1`; 1 = the market price, 259c's `q`). The receipts are valued on the paths rescaled to the mean (1 + m) - theta (m - rf) (a risk-neutral drift at theta = 1),
    and each system's rate is solved so that the value of its receipts equals the same pound target as at theta = 0 (rho times the discounted expected untaxed wealth on the real paths): a riskier receipts stream needs a higher rate to deliver the same
    value. The taxpayer's welfare stays on the real paths (CEW, gamma 2, certainty-equivalent wealth over 30 years against no tax). In this one-asset model every receipt is a function of the same market return, so all its risk is systematic and
    theta is the share of the market price charged to it. `convention 'scaled'` re-derives the 259c `q` figures (the target is built on the rescaled paths as well) to check the code at theta = 1.
(b) A buffer: the state holds a reserve B_p that covers the cumulative shortfall of receipts against their expected path in a share p of paths over the 30 years (B_p = the p-quantile over paths of the largest cumulative shortfall, per unit W0). Carrying it
    costs the fund's running cost o (I-D8m: 5, 20, 55 bp of assets a year; 20 central), over the whole horizon, B held from year 0; the cost is turned into bp of untaxed certainty-equivalent terminal wealth, in the unit of CEW:
    1e4 x B x o x sum_t d^t x (1 + rf)^N / CE(no tax). Total cost = CEW - buffer cost (both in bp, negative = worse for the taxpayer). The buffer is sized on the full sample, so the interval of the total carries the sampling of CEW only.
Systems: the ten of 259c (the six: flat symmetric WDT, progressive WDT, income tax (no offset and carry-forward), CGT (full deferral, 3% and 10%), stock tax, consumption tax). Revenue levels: 1, 2 and 3 times the model's own (0.476% of wealth a year).
Run from the repo root:  NPY_DISABLE_CPU_FEATURES=X86_V4 python -I results/271c-welfare-risk/risk.py [--paths 20000] [--boot 200] [--out results/271c-welfare-risk] [--smoke]"""
import sys, json, time, argparse, importlib.util
import numpy as np

ap = argparse.ArgumentParser()
ap.add_argument('--paths', type=int, default=20000)
ap.add_argument('--boot', type=int, default=200)
ap.add_argument('--out', default='results/271c-welfare-risk')
ap.add_argument('--smoke', action='store_true')
A = ap.parse_args()
sp = importlib.util.spec_from_file_location('wfr', 'results/259c-welfare-check/wfr.py')
wfr = importlib.util.module_from_spec(sp)
sys.modules['wfr'] = wfr
sp.loader.exec_module(wfr)
N, RF, SIGMA = wfr.N, wfr.RF, wfr.SIGMA
THETAS = [round(0.1 * i, 1) for i in range(11)]
HEAD = (0.0, 0.2, 0.5, 1.0)                                      # the four priced cases: none, low (Green Book 1% against about 4.7%), central (the middle), the market price
RHOMULT = (1, 2, 3)
P_BUF = (0.95, 0.99)
O_BP = (5.0, 20.0, 55.0)
WMIN = 1.0 / 3.0
SYS = wfr.SYSTEMS
KIND = {'flat': ('flat', {}), 'flat_env': ('flat', dict(envelope=True)), 'prog': ('prog', dict(wmin=WMIN)), 'inc0': ('inc0', {}), 'incCF': ('incCF', {}), 'cgt0': ('cgt', dict(phi=0.0)), 'cgt3': ('cgt', dict(phi=0.03)),
        'cgt10': ('cgt', dict(phi=0.10)), 'stock': ('stock', {}), 'cons': ('cons', {})}


def receipts(R, system, par, **kw):
    """Net receipts per path and year, (P, N) per unit W0 = 1 (negative = refund), and terminal wealth. The same loop as wfr.simulate with the annual receipts kept; checked against it."""
    P, n = R.shape
    W = np.ones(P)
    slack, carry, basis = np.zeros(P), np.zeros(P), W.copy()
    T_all = np.zeros((P, n))
    env, phi, wmin = kw.get('envelope', False), kw.get('phi', 1.0), kw.get('wmin')
    for t in range(n):
        Wg = W * R[:, t]
        G = Wg - W
        if system == 'flat':
            T = par * G
            if env:
                T = np.where(T < 0.0, -np.minimum(-T, np.maximum(slack, 0.0)), T)
                slack = slack + T
        elif system == 'prog':
            T = np.minimum(par * wfr.tau_ln(W / (wmin * (1.0 + wfr.IOTA[0]) ** t)), 0.999) * G
        elif system == 'inc0':
            T = par * np.maximum(G, 0.0)
        elif system == 'incCF':
            loss, use = np.maximum(-G, 0.0), np.minimum(carry, np.maximum(G, 0.0))
            T = par * (np.maximum(G, 0.0) - use)
            carry = carry + loss - use
        elif system == 'stock':
            T = par * W
        elif system == 'cgt':
            ph = phi if t < n - 1 else 1.0
            T = par * ph * np.maximum(Wg - basis, 0.0)
            basis = (1.0 - ph) * basis + ph * (Wg - T)
        elif system == 'cons':
            T = 0.0 * W
        T_all[:, t] = T
        W = Wg - T
    if system == 'cons':
        T_all[:, -1] = par * W
        W = (1.0 - par) * W
    return T_all, W


def rescale(R, m, theta, rf=RF):
    """The paths valued at the price of risk theta: scaled to the mean (1 + m) - theta (m - rf); theta 0 leaves them, theta 1 is the risk-neutral drift 1 + rf."""
    return R * (((1.0 + m) - theta * (m - rf)) / R.mean())


def one(R, m, rho, theta, conv='fixed', rf=RF):
    """Rates solved at the price of risk theta, terminal wealth on the real paths, and the receipts path of each system."""
    Rv = rescale(R, m, theta, rf) if theta > 0 else R
    tgt = wfr.theta(Rv if conv == 'scaled' else R, rho, 1.0, rf)
    out = {}
    for s in SYS:
        kind, kw = KIND[s]
        x = wfr.solve(Rv, kind, tgt, wfr.HI['cgt' if kind == 'cgt' else kind], 1.0, **(dict(rf=rf) | kw))
        out[s] = dict(rate=x)
        if np.isfinite(x):
            T, W = receipts(R, kind, x, **kw)
            out[s]['W'], out[s]['T'] = W, T
    return out, tgt


def buffers(T, d):
    """B_p per unit W0: the p-quantile over paths of the largest cumulative shortfall of receipts against their expected path."""
    cum = np.cumsum(T.mean(axis=0) - T, axis=1)
    big = np.maximum(cum.max(axis=1), 0.0)
    return {p: float(np.quantile(big, p)) for p in P_BUF}


def main():
    t0 = time.time()
    wfr.HIST = wfr.jst_capital_tr()
    dec, avg = wfr.m2_proxy()
    rho_model = avg / 100.0
    cs = wfr.cases(rho_model)
    P = 1500 if A.smoke else A.paths
    d = 1.0 / (1.0 + RF)
    ann = sum(d ** t for t in range(1, N + 1))
    # limit check: receipts() equals wfr.simulate (terminal wealth and PV) for every system
    Rc = wfr.draw('ln', 0.04, SIGMA, 2000, np.random.default_rng(5))
    chk = 0.0
    for s in SYS:
        kind, kw = KIND[s]
        x = 0.1 if kind not in ('stock', 'prog', 'cgt') else {'stock': 0.002, 'prog': 0.3, 'cgt': 0.2}[kind]
        T, W = receipts(Rc, kind, x, **kw)
        W2, pv2 = wfr.simulate(Rc, kind, x, 1.0, **(dict(wmin=WMIN) if kind == 'prog' else {}) | ({'envelope': True} if kw.get('envelope') else {}) | ({'phi': kw['phi']} if 'phi' in kw else {}))
        pv = (T * d ** np.arange(1, N + 1)).sum(axis=1)
        chk = max(chk, float(np.abs(W - W2).max()), float(np.abs(pv - pv2).max()))
    print('receipts() against wfr.simulate: max abs diff', chk, flush=True)
    runs = []
    for ci, (cn, m) in enumerate(cs.items()):
        R = wfr.draw('ln', m, SIGMA, P, np.random.default_rng(100 + ci))
        cen = {g: wfr.ce(wfr.simulate(R, 'none', 0.0)[0], g) for g in wfr.GAMMAS}
        for k in RHOMULT:
            rho = k * rho_model
            for th in THETAS:
                t1 = time.time()
                out, tgt = one(R, m, rho, th)
                row = dict(case=cn, m=m, rho=rho, mult=k, theta=th, target=tgt, systems={})
                head = th in HEAD
                Wn = wfr.simulate(R, 'none', 0.0)[0]
                rng = np.random.default_rng(1)
                idx = [rng.integers(0, P, P) for _ in range(A.boot)] if head and A.boot else []
                bn = [wfr.ce(Wn[i], 2.0) for i in idx]
                for s, o in out.items():
                    if 'W' not in o:
                        row['systems'][s] = dict(rate=None)
                        continue
                    W, T = o['W'], o['T']
                    c2 = wfr.ce(W, 2.0) / cen[2.0] - 1.0
                    bf = buffers(T, d)
                    bcost = {f'p{int(p * 100)}_o{int(ob)}': 1e4 * bf[p] * ob / 1e4 * ann * (1 + RF) ** N / cen[2.0] for p in P_BUF for ob in O_BP}
                    pvs = (T * d ** np.arange(1, N + 1)).sum(axis=1)
                    row['systems'][s] = dict(rate=float(o['rate']), cew=float(c2), cew_g1=float(wfr.ce(W, 1.0) / cen[1.0] - 1.0), cew_g4=float(wfr.ce(W, 4.0) / cen[4.0] - 1.0), buffer=bf, buffer_cost_bp=bcost,
                                             cv=float(pvs.std() / pvs.mean()), share_negative=float((pvs < 0).mean()), tot=dict((k2, 1e4 * c2 - v) for k2, v in bcost.items()))
                    if head and idx:
                        row['systems'][s]['_boot'] = [wfr.ce(W[i], 2.0) / b - 1.0 for i, b in zip(idx, bn)]
                ref = row['systems']['flat'].get('_boot')
                for s, v in row['systems'].items():
                    if '_boot' in v:
                        bt = np.array(v.pop('_boot'))
                        ci = lambda x: [float(np.percentile(x, 2.5)), float(np.percentile(x, 97.5))]
                        v['cew_ci'] = ci(bt)
                        v['gap_flat_ci'] = ci(bt - np.array(ref)) if ref is not None else None
                for s, v in row['systems'].items():
                    v.pop('_boot', None)
                runs.append(row)
                print(f'{cn} x{k} theta {th}: flat {row["systems"]["flat"].get("cew")}, {time.time() - t1:.1f} s', flush=True)
        if A.smoke:
            break
    # the check against 259c: convention 'scaled' at theta 1, g11, 1x: flat WDT -2,800 bp, progressive -3,059, income -1,586, CGT deferral -2,110, stock -1,402, consumption -1,413 (259c report, the model level, 20,000 paths)
    cmp259 = {}
    if not A.smoke:
        R = wfr.draw('ln', cs['g11'], SIGMA, P, np.random.default_rng(101))
        out, _ = one(R, cs['g11'], rho_model, 1.0, conv='scaled')
        cen = wfr.ce(wfr.simulate(R, 'none', 0.0)[0], 2.0)
        cmp259 = {s: 1e4 * (wfr.ce(o['W'], 2.0) / cen - 1.0) for s, o in out.items() if 'W' in o}
        print('259c q check (g11, 1x, bp):', {k: round(v) for k, v in cmp259.items()}, flush=True)
    import os, subprocess
    os.makedirs(A.out, exist_ok=True)
    commit = subprocess.run(['git', 'rev-parse', '--short', 'HEAD'], capture_output=True, text=True).stdout.strip()
    json.dump(dict(commit=commit, paths=P, boot=A.boot, rho_model=rho_model, return_levels=cs, thetas=THETAS, head=list(HEAD), p_buffer=list(P_BUF), o_bp=list(O_BP), receipts_check_max_abs_diff=chk, check_259c_q=cmp259,
                   seconds=round(time.time() - t0, 1), runs=runs), open(os.path.join(A.out, 'results.json'), 'w'))
    print('done', len(runs), 'cells', f'{time.time() - t0:.0f} s', flush=True)


if __name__ == '__main__':
    main()
