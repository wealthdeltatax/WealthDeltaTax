"""488c: Run 4 of the council design, the confirmation (design.md 6.2 R4; brief 488c): three policies on 37 scenarios at three seeds of 1,000 paths, with the short reserve at a flat 1.46% real (495c). ANALYSIS ONLY.
Policies (author 2026-12-23): Fast with T2; Fast with T2, council runway band 40 to 80; Light-75 with T2. The cells are 486c's (its `policy_cell`, loaded); the block share is on.
The 37 scenarios (design.md names a count of 36, not the list: this brief's reading, from the screen results/485c-scenarios/ranked.csv) are `SCENARIOS` below.
  NPY_DISABLE_CPU_FEATURES=X86_V4 python -I results/488c-confirmation/run.py --groups 48 --group K --workers 1 --fresh --out out      (--plan: counts and hours; --paths, --horizon, --only: smoke)"""
import importlib.util
import sys
from dataclasses import replace
from pathlib import Path

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE.parent / '484c-pilot'))
sys.path.insert(0, str(HERE))
import engine as E
import measures as M

spec = importlib.util.spec_from_file_location('p486', HERE.parent / '486c-policies' / 'run.py')
P = importlib.util.module_from_spec(spec)
spec.loader.exec_module(P)

POLICIES = {'fast-T2': ('fast', (10, 30)), 'fast-T2-band40-80': ('fast', (40, 80)), 'light75-T2': ('light75', (10, 30))}
SHORT = 1.46


def scen(sit, window='W0', ret=None, lag=1, stress=None, res=None):
    return dict(sit=sit, window=window, ret=ret, lag=lag, stress=stress, res=res)


def scenarios():
    s = {}
    for sit in 'ab':                                                                # 2 central, 4 at the low and high return
        s[f'W0-{sit}-r4.74-l1'] = scen(sit)
        s[f'W0-{sit}-r3.5-l3'] = scen(sit, ret=3.5, lag=3)
        s[f'W0-{sit}-r5.5-l1'] = scen(sit, ret=5.5)
    for w in ('W1', 'W2', 'W3', 'W4', 'W5'):                                        # 5: the worst grid cells of a
        s[f'{w}-a-r3.5-l3'] = scen('a', w, 3.5, 3)
    for w in ('W2', 'W3', 'W4'):                                                    # 3: the worst cells of b (ranks 10 to 12)
        s[f'{w}-b-r3.5-l3'] = scen('b', w, 3.5, 3)
    for b in (3, 10):                                                               # 12: resampled history
        for sit in 'ab':
            for r in (3.5, 4.74, 5.5):
                s[f'res{b}-{sit}-r{r:g}'] = scen(sit, ret=None if r == E.MEAN else r, res=b)
    for sit in 'ab':                                                                # stresses: X2 to X5 in a and b, X1 in a
        s[f'X2-y30-{sit}'] = scen(sit, stress='X2-y30')
        s[f'X3-{sit}'] = scen(sit, stress='X3')
        s[f'X4-1929-y30-{sit}'] = scen(sit, stress='X4-1929-y30')
        s[f'X5-y30-{sit}'] = scen(sit, ret=3.5, lag=3, stress='X5-y30')
    for name in ('X1-1929-y5', 'X1-1929-y30', 'X1-2007-y30'):
        s[f'{name}-a'] = scen('a', stress=name)
    return s


SCENARIOS = scenarios()
assert len(SCENARIOS) == 37, len(SCENARIOS)                                        # one over design.md's 36 (guru, brief 488c, 2026-12-24)


def cells():
    out = []
    for name, (cls, band) in POLICIES.items():
        for sn, k in SCENARIOS.items():
            P.SCEN[sn] = (k['sit'], k['window'], k['ret'], k['lag'], k['stress'])
            c = P.policy_cell(cls, 'T2', sn, seeds=E.SEEDS, band=band)
            label = c.get('window_label')
            if k['stress'] and k['stress'].startswith('X4'):                        # X4 and X5 set their window through the stress (485c)
                label, c['window'] = 'W5', 'W0'
            elif k['stress'] and k['stress'].startswith('X5'):
                label, c['window'] = 'W4', 'W0'
            c.update(cell=f'{name}|{sn}', group='core', res=k['res'], block=True, **({'window_label': label} if label else {}))
            out.append(c)
    return out


E.KEYS['short_return'] = ('str', 'key', '-', 'short reserve return lever, % real')
E.OWN['stepped'] = ('str', 'cost', '-', 'the council stepping record of the walk (raw.thr[stepping])')
SETUP, WORK = E.setup, E.work


def setup(*a, **k):
    R = SETUP(*a, **k)
    from model_v3.runner import fund_switches as fsw
    inner = R.hl.cs.ct.core

    def core(ctx, *x, **y):
        return inner(replace(ctx, sret=fsw.short_return({'short_reserve_return': SHORT})), *x, **y)
    R.hl.cs.ct.core = core
    return R


def measures(row, ser):
    from model_v3.runner import runner as rn
    np, got = E.ENV['np'], E.ENV['got']
    raw, ctx = got['raw'], E.ENV['NOW']['ctx']
    base = raw.base
    free = rn.env_of(ctx, got['th2']).arm(base).make().free(raw.g)                  # the untaxed path: the household arm's hook with T = 0 (a stress on class gains, X3, is not on it)
    fl = dict(raw.fl, labels=[str(base.labels[i % len(base.labels)]) for i in range(len(raw.fl['band']))])
    years = [s['year'] for s in ser]
    got_row, got_ser = M.read(raw.r, raw.run, fl, raw.g, np.asarray(free, float), base.wealth, base.weights, ctx.gdp0, SHORT, years)
    row.update(got_row)
    for s in ser:
        s.update(got_ser[s['year']])


def meta(name):
    """(type, kind, unit, meaning) of a column of measures.py, from its name."""
    unit = 'bn' if name.endswith('_bn') or '_bn_' in name else '%' if ('pct' in name or 'share' in name or 'eff_rate' in name) else 'years' if 'years' in name else '-'
    if unit == '%' and 'pct_gdp' in name:
        unit = '% GDP'
    if name.startswith(('M1a', 'M1b', 'M1c', 'M1d', 'M1_', 's_gap')):
        unit = '% GDP'
    if name.startswith('top'):
        unit = 'share'
    return ('float64', 'measure', unit, f'488c measures.py: {name}')


WRITE = E.write_csv


def write_csv(path, rows, first):
    series = path.name.startswith('series')
    for r in rows:
        for k in r:
            if series:
                if k not in ('cell', 'seed', 'year') and k not in E.SERIES_OWN:
                    E.SERIES_OWN[k] = meta(k)
            elif k not in E.KEYS and k not in E.OWN and k not in E.ENV['record'].CELL and k.rsplit('_', 1)[0] not in E.ENV['record'].COLUMNS and k not in E.ENV['record'].COLUMNS:
                E.OWN[k] = meta(k)
    WRITE(path, rows, first)


E.write_csv = write_csv


def work(item):
    i, row, ser, err = WORK(item)
    if row is not None:
        try:
            raw = E.ENV['got']['raw']
            row.update(short_return=str(SHORT), stepped=str((raw.thr or {}).get('stepping')))
            measures(row, ser)
            import resource
            row['peak_rss_gb'] = round(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1048576, 2)
        except Exception as e:
            import traceback
            return i, None, [], f'{item[1]["cell"]} seed {item[1]["seed"]} measures: {type(e).__name__}: {e}\n{traceback.format_exc()[-2000:]}'
    return i, row, ser, err


E.setup, E.work = setup, work


def sec(j):
    return 220.0                                                                    # 491c: a stepped cell 145 to 160 s; the block share and these measures on top (a guess the smoke replaces)


if __name__ == '__main__':
    M.selftest()
    E.main('488c', cells(), E.args_parser().parse_args(), sec)
