"""353c S1: reproduce-first diagnostics from the 345c triage (items 1 to 3), no model change. Each item runs the stated command on main and writes what it printed to out/tables.md.
  1. F1 and CK1 on a constant path with the current 10 phases: `model/studies/f1-household/f1_household.py check` (reproduction checks) and `f1 --points median_mid` (its constant-path block: the first year the relief falls below M1d, 13 in 140c with 6 phases).
  2. Account residual and I1 under `gdp_paths` with market paths: `model/studies/household-arm-run/run_grid.py --paths 200 --points min_mid,median_high --no-legacy --market-paths --gdp-paths indep` (148c: residual 3.5e-4 at min_mid, I1 raised at median_high).
  4. The household arm's neutrality to added zero-wealth adults in decile 1: `results/227c-population/driver.py --paths 200` (227c: the L backstop draw moved by up to 14%), compared with the stored `results/227c-population/results.json`.
  5. The 0.16 pp gap in decade 1 between decomposed and realised wealth growth: `results/235c-rate-trace/trace.py` rerun and compared with the stored `growth_by_decade.csv` (235c: 1.41% decomposed, 1.573% realised).
  3. O1e on the household arm: the short-window M1 at generator means 0, 5, 10 and 15 percent (`RET['mean']`, the root's bracket), schedule S_central of the 194c named file, median_mid under the market fund, the size `quick` (50 tornado paths).
Run (Actions only): NPY_DISABLE_CPU_FEATURES=X86_V4 python -I results/353c-triage-diagnostics/run.py --out out [--smoke]"""
import argparse, csv, subprocess, sys, time, types, json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ap = argparse.ArgumentParser()
ap.add_argument('--out', default='out')
ap.add_argument('--smoke', action='store_true')
ap.add_argument('--items', default='1,2,3,4,5')
A = ap.parse_args()
OUT = Path(A.out)
OUT.mkdir(parents=True, exist_ok=True)
md = ['# 353c S1: triage diagnostics, reproduced on main', '']


def sh(title, cmd):
    for d in ('f1check', 'f1', 'ck1', 'grid', 'pop', 'trace'):
        (OUT / d).mkdir(exist_ok=True)
    t0 = time.time()
    p = subprocess.run([sys.executable, '-I', *cmd], cwd=ROOT, capture_output=True, text=True)
    md.extend([f'## {title}', '', f"Command: `python -I {' '.join(cmd)}`; exit code {p.returncode}; {time.time() - t0:.0f} s.", '', '```', *((p.stdout or '').strip().splitlines()[-12:]), *((p.stderr or '').strip().splitlines()[-12:]), '```', ''])
    return p.returncode


def table(path, cols=None, maxrows=60):
    rows = list(csv.DictReader(open(path)))
    cols = cols or list(rows[0])
    md.extend(['| ' + ' | '.join(cols) + ' |', '|' + '---|' * len(cols)] + ['| ' + ' | '.join(r[c] for c in cols) + ' |' for r in rows[:maxrows]] + [''])


items = A.items.split(',')
if '1' in items:
    n = '10' if A.smoke else '20'
    sh('Item 1a: F1 and CK1 reproduction checks', ['model/studies/f1-household/f1_household.py', 'check', '--out', str(OUT / 'f1check')])
    rc = sh('Item 1b: F1 constant-path block, point median_mid, 10 phases', ['model/studies/f1-household/f1_household.py', 'f1', '--points', 'median_mid', '--n', n, '--out', str(OUT / 'f1')])
    for f in sorted((OUT / 'f1').glob('*constant_path.csv')):
        md.extend([f'`{f.name}` (140c, 6 phases, first year relief below M1d: 13 in every row)', ''])
        table(f)
    sh('Item 1c: CK1 (fixed sinusoidal path by amplitude), point median_mid', ['model/studies/f1-household/f1_household.py', 'ck1', '--points', 'median_mid', '--out', str(OUT / 'ck1')])
    for f in sorted((OUT / 'ck1').glob('ck1*.csv')):
        md.extend([f'`{f.name}`', ''])
        table(f, maxrows=20)
if '2' in items:
    sh('Item 2: account residual and I1, gdp_paths indep with market paths', ['model/studies/household-arm-run/run_grid.py', '--paths', '20' if A.smoke else '200', '--points', 'min_mid,median_high', '--no-legacy', '--market-paths',
                                                                         '--gdp-paths', 'indep', '--out', str(OUT / 'grid')])
    for f in sorted((OUT / 'grid').glob('checks*.csv')):
        md.extend([f'`{f.name}`', ''])
        table(f, maxrows=80)
if '3' in items:
    sys.path.insert(0, str(ROOT / 'model'))
    from model_v3 import numerics  # noqa: F401
    import numpy as np
    from model_v3 import run
    from model_v3.core import returns as rt
    from model_v3.runner import runner as R, sweeps as S
    named = json.loads((ROOT / 'results/194c-evidence/named-quick.json').read_text())['named']['S_central']
    g = run.setup(types.SimpleNamespace(size='smoke' if A.smoke else 'quick', paths=None, o1e_draws=1, arm='household', point=['median_mid']))
    eps = rt.streams(20261118)['tornado_crn'].standard_normal((R.T, g.n2p))
    ev = R.make_ev(run.arm_ctx(g, g.pts[0], market=True), eps, m1=True)
    md.extend(['## Item 3: O1e, short-window M1 against the generator mean (household arm, market fund, median_mid, S_central)', '', f"mean register id `{R.RET['mean']}`; paths {g.n2p}", '', '| mean % | M1 short |', '|---:|---:|'])
    vals = []
    for m in (0.0, 5.0, 10.0, 15.0):
        v = float(S._mean(ev(named, {R.RET['mean']: m})['M1']['short']))
        vals.append(v)
        md.append(f'| {m:g} | {v:.4f} |')
    md.extend(['', f'constant in the mean: {bool(np.ptp(vals) < 1e-9)}', ''])
if '4' in items:
    sh('Item 4: population driver (zero-wealth adults added to decile 1), 200 paths', ['results/227c-population/driver.py', '--paths', '20' if A.smoke else '200', '--out', str(OUT / 'pop')])
    new = json.loads((OUT / 'pop/results.json').read_text())['results']
    old = json.loads((ROOT / 'results/227c-population/results.json').read_text())['results']
    md.extend(['L backstop draw (mean, GBP bn) and the largest change against base, now and as stored by 227c', '', '| arm | case | draw now | draw stored | change vs base now | change vs base stored | largest aggregate change now (measure) | stored |', '|---|---|---:|---:|---:|---:|---|---|'])
    for arm in ('legacy', 'household'):
        b, bo = new[arm]['base']['measures']['l_backstop_draw_mean'], old[arm]['base']['measures']['l_backstop_draw_mean']
        for c in new[arm]:
            if not (c.startswith('zero_wealth') or c.startswith('control')):
                continue
            d, do = new[arm][c]['measures']['l_backstop_draw_mean'], old[arm].get(c, {}).get('measures', {}).get('l_backstop_draw_mean')
            m, mo = new[arm][c]['max_change_aggregate'], old[arm].get(c, {}).get('max_change_aggregate', {})
            md.append(f"| {arm} | {c} | {d:.3f} | {'-' if do is None else f'{do:.3f}'} | {100 * (d / b - 1):+.1f}% | {'-' if do is None else f'{100 * (do / bo - 1):+.1f}%'} | {m['value']:.3g} ({m['measure']}) | {mo.get('value', float('nan')):.3g} ({mo.get('measure', '-')}) |")
    md.append('')
if '5' in items:
    sh('Item 5: rate trace rerun (235c), 200 paths', ['results/235c-rate-trace/trace.py', '--out', str(OUT / 'trace'), '--paths', '20' if A.smoke else '200'])
    for f in ('growth_by_decade.csv', 'rate_decomposition.csv'):
        md.extend([f'`{f}` now (decade 1 and the aggregate rows)', ''])
        table(OUT / 'trace' / f, maxrows=12)
        md.extend([f'`{f}` stored (235c)', ''])
        table(ROOT / 'results/235c-rate-trace' / f, maxrows=12)
    md.append(f"growth_by_decade.csv identical to the stored file: {(OUT / 'trace/growth_by_decade.csv').read_text() == (ROOT / 'results/235c-rate-trace/growth_by_decade.csv').read_text()}\n")
(OUT / 'tables.md').write_text('\n'.join(md) + '\n')
print('\n'.join(md))
