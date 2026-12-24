"""429c S1: the stored WFR cells re-derived without the earlier code, and two consistency tests. numpy only; nothing is imported from wfr.py, risk.py or ext.py.
(a) Cells: case g11, the model's revenue level, gamma 2. The system rules are written out again here (closed forms where one exists), the rates found by a secant search, and the CEW compared with the stored results.json of 259c, 271c and 281c.
(b) CGT basis: the earlier rule sets the basis after a partial realisation to (1 - phi) B + phi (Wg - T). Cash reinvestment (the tax paid out of the sale) gives (1 - phi) B + phi Wg - T. Both are computed.
(c) Adding up: at the market price (returns with mean 1 + rf) a self-financing holding satisfies value(state's receipts) + value(taxpayer's terminal wealth) = W0. One measure for all systems must satisfy it; a measure per system need not.
Run from the repo root:  NPY_DISABLE_CPU_FEATURES=X86_V4 python -I results/429c-welfare-fair/check.py [--out results/429c-welfare-fair]"""
import sys, json, argparse, subprocess
import numpy as np

N, RF, SD, P = 30, 0.01, 0.0822, 20000
DISC = (1.0 + RF) ** -np.arange(1, N + 1)
RHO = 0.004755691587924957                       # the model's level (259c report: 0.476% of wealth a year); checked against results.json below
MEAN = 0.0157039 + 0.011 + RHO                   # g11


def paths(seed=101):
    v = np.log1p((SD / (1 + MEAN)) ** 2)
    z = np.random.default_rng(seed).standard_normal((P, N))
    return np.exp(np.log1p(MEAN) - v / 2 + z * np.sqrt(v))


def rescale(R, price):
    return R * ((1 + MEAN - price * (MEAN - RF)) / R.mean())


def taxed(R, system, rate, phi=0.0, cash_basis=False):
    """(receipts (P, N), terminal wealth) per unit of opening wealth."""
    T = np.zeros_like(R)
    if system == 'flat':                                        # closed form: every return contracted by (1 - rate)
        W = np.cumprod(1 + (1 - rate) * (R - 1), axis=1)
        start = np.concatenate([np.ones((len(R), 1)), W[:, :-1]], axis=1)
        return rate * start * (R - 1), W[:, -1]
    if system == 'stock':                                       # closed form: W_t = W_{t-1} (R_t - rate)
        W = np.cumprod(R - rate, axis=1)
        return rate * np.concatenate([np.ones((len(R), 1)), W[:, :-1]], axis=1), W[:, -1]
    if system == 'cons':
        W = np.cumprod(R, axis=1)[:, -1]
        T[:, -1] = rate * W
        return T, (1 - rate) * W
    W, B, losses = np.ones(len(R)), np.ones(len(R)), np.zeros(len(R))
    for t in range(N):
        before = W * R[:, t]
        if system == 'incCF':                                   # the taxable amount is this year's gain less losses not yet used
            net = before - W - losses
            T[:, t], losses = rate * np.maximum(net, 0), np.maximum(-net, 0)
        else:                                                   # 'cgt' (all sold in year N) and 'uplift' (the last year like any other, the rest forgiven)
            share = 1.0 if (system == 'cgt' and t == N - 1) else phi
            T[:, t] = rate * np.maximum(share * before - share * B, 0)
            B = (1 - share) * B + (share * before - T[:, t] if cash_basis else share * (before - T[:, t]))
        W = before - T[:, t]
    return T, W


def solve(R, system, target, **kw):
    f = lambda x: (taxed(R, system, x, **kw)[0] @ DISC).mean() - target
    a, b = 0.0, {'stock': 0.02}.get(system, 0.2)
    fa, fb = f(a), f(b)
    for _ in range(60):
        if abs(fb) < 1e-13 or fb == fa:
            break
        a, b, fa = b, b - fb * (b - a) / (fb - fa), fb
        fb = f(b)
    return b


def cew_bp(R, W):
    base = np.cumprod(R, axis=1)[:, -1]
    return 1e4 * (np.mean(1 / base) / np.mean(1 / W) - 1)       # gamma 2: CE = 1 / E[1 / W]


def cell(R, system, price=0.0, **kw):
    start = np.concatenate([np.ones((len(R), 1)), np.cumprod(R, axis=1)[:, :-1]], axis=1)
    target = RHO * (start.mean(axis=0) @ DISC)                  # the revenue target is valued on the real paths at every price
    x = solve(rescale(R, price) if price else R, system, target, **kw)
    return x, cew_bp(R, taxed(R, system, x, **kw)[1])


def main():
    ap = argparse.ArgumentParser(); ap.add_argument('--out', default='results/429c-welfare-fair'); a = ap.parse_args()
    J = lambda p: json.load(open(p))
    j259, j271, j281 = J('results/259c-welfare-check/results.json'), J('results/271c-welfare-risk/results.json'), J('results/281c-welfare-extension/results.json')
    assert abs(j259['m2_proxy_pct_mean'] / 100 - RHO) < 1e-15 and abs(j259['return_levels']['g11'] - MEAN) < 1e-15
    R = paths()
    c259 = j259['headline']['ln/g11/model/rf1']
    c271 = next(r for r in j271['runs'] if r['case'] == 'g11' and r['mult'] == 1 and r['theta'] == 0.5)['systems']
    c281 = next(c for c in j281['cells'] if c['case'] == 'g11' and c['mult'] == 1)
    ratio = {s: v['ret']['ratio'] for s, v in c281['beta'].items()}
    spec = dict(flat=('flat', {}), incCF=('incCF', {}), cgt0=('cgt', dict(phi=0.0)), cgt3=('cgt', dict(phi=0.03)), up3=('uplift', dict(phi=0.03)), stock=('stock', {}), cons=('cons', {}))
    rows = []

    def add(label, system, price, stored_rate, stored_bp):
        kind, kw = spec[system]
        x, c = cell(R, kind, price, **kw)
        rows.append(dict(source=label, system=system, price=price, stored_rate=stored_rate, rate=x, stored_bp=stored_bp, bp=c, diff_bp=c - stored_bp))

    for s in ('flat', 'incCF', 'cgt0', 'cgt3', 'stock', 'cons'):
        add('259c, theta 0', s, 0.0, c259['rates'][s], 1e4 * c259['gamma']['2.0'][s]['cew'])
    add('281c, theta 0', 'up3', 0.0, c281['one_price']['systems']['up3']['0.0']['rate'], c281['one_price']['systems']['up3']['0.0']['cew_bp'])
    for s in ('flat', 'incCF', 'cgt0', 'stock', 'cons'):
        add('271c, one price 0.5', s, 0.5, c271[s]['rate'], 1e4 * c271[s]['cew'])
    for s in ('incCF', 'stock', 'cons'):
        e = c281['per_system_ret']['systems'][s]['0.5']
        add('281c, per-system 0.5', s, 0.5 * ratio[s], e['rate'], e['cew_bp'])
    up0 = float(np.abs(taxed(R, 'uplift', 0.99, phi=0.0)[0]).max())
    basis = []
    for s in ('cgt3', 'cgt10', 'up3', 'up10'):
        kw = dict(phi=0.03 if s.endswith('3') else 0.10)
        kind = 'cgt' if s.startswith('cgt') else 'uplift'
        for price in (0.0, 0.5):
            (x0, c0), (x1, c1) = cell(R, kind, price, **kw), cell(R, kind, price, cash_basis=True, **kw)
            basis.append(dict(system=s, price=price, rate_earlier=x0, rate_cash=x1, bp_earlier=c0, bp_cash=c1, change_bp=c1 - c0))
    Q = rescale(R, 1.0)
    adding = []
    for s in ('flat', 'incCF', 'cgt0', 'stock', 'cons'):
        kind, kw = spec[s]
        x = solve(R, kind, RHO * (np.concatenate([np.ones((P, 1)), np.cumprod(R, axis=1)[:, :-1]], axis=1).mean(axis=0) @ DISC), **kw)
        row = dict(system=s, ratio=ratio[s])
        for name, m in (('one_measure', Q), ('per_system_measure', rescale(R, ratio[s]))):
            T, W = taxed(m, kind, x, **kw)
            row[name] = float((T @ DISC).mean() + DISC[-1] * W.mean())
        adding.append(row)
    commit = subprocess.run(['git', 'rev-parse', '--short', 'HEAD'], capture_output=True, text=True).stdout.strip()
    json.dump(dict(commit=commit, cells=rows, uplift_phi0_max_receipt=up0, basis=basis, adding_up=adding), open(f'{a.out}/checks.json', 'w'), indent=1)
    md = [f'# 429c S1 checks (commit {commit}; g11, the model level, gamma 2, 20,000 paths, seed 101)\n', '## Stored cells against the re-derivation\n', '| stored cell | system | price | stored rate | re-derived rate | stored CEW bp | re-derived | difference bp |', '|---|---|---|---|---|---|---|---|']
    md += [f"| {r['source']} | {r['system']} | {r['price']:.3f} | {r['stored_rate']:.8f} | {r['rate']:.8f} | {r['stored_bp']:.4f} | {r['bp']:.4f} | {r['diff_bp']:.1e} |" for r in rows]
    pct = lambda x: f'{100 * x:.2f}%' + (' (above 99%: out of reach in 281c)' if x > 0.99 else '')
    md += [f'\nCGT with the death uplift and nothing realised: largest receipt at a 99% rate {up0:.1e} (raises nothing).\n', '## CGT basis after a partial realisation: earlier rule against cash reinvestment\n', '| system | theta | rate, earlier | rate, cash | CEW bp, earlier | CEW bp, cash | change bp |', '|---|---|---|---|---|---|---|']
    md += [f"| {r['system']} | {r['price']:g} | {pct(r['rate_earlier'])} | {pct(r['rate_cash'])} | {r['bp_earlier']:.1f} | {r['bp_cash']:.1f} | {r['change_bp']:+.1f} |" for r in basis]
    md += ["\n## Adding up at the market price: value of receipts plus value of terminal wealth (must be 1)\n", '| system | beta ratio (281c) | one measure for all | a measure per system (281c) |', '|---|---|---|---|']
    md += [f"| {r['system']} | {r['ratio']:.3f} | {r['one_measure']:.4f} | {r['per_system_measure']:.4f} |" for r in adding]
    open(f'{a.out}/checks.md', 'w').write('\n'.join(md) + '\n')
    print('\n'.join(md))
    if max(abs(r['diff_bp']) for r in rows) > 1e-2:
        sys.exit('a stored cell differs by more than 1e-6 (0.01 bp)')


if __name__ == '__main__':
    main()
