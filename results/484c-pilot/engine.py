"""484c: the council design's shared cell engine, used by 484c, 485c and 486c (results/484c-pilot, 485c-scenarios, 486c-policies). ANALYSIS ONLY: nothing under `model/` changes.
Run 10's driver (results/415c-run10/run.py) is imported and run unchanged, as run 11's was; a cell is a run 10 job (arm, situation, pace x, seed, paths, control) plus the design's levers, set on the run's context by a wrapper round the council core.
With no design lever set the wrapper passes the context through, so such a cell is run 11's. Every record is read after the walk (core/record.py) and changes no number.
Output (a job of a matrix writes only its own cells): rows.csv (one row a cell-seed), series.csv (one row a cell-seed and report year), manifest.json (type, kind, unit and meaning of every column), meta.json."""
import argparse
import csv
import importlib.util
import json
import multiprocessing as mp
import resource
import sys
import time
from dataclasses import replace
from pathlib import Path

HERE = Path(__file__).parent
SEEDS = (20261118, 20261125, 20261201)
MEAN = 4.74                                                                         # I-D1a, checked by run 10's driver in every job
BASE_CTL = dict(levels=5, r_low=10.0, r_high=30.0, k=3, lag=1, ewma=1, dead=0.0, step=None, dwell=0)      # 364c's base_lag1: today's council (run 10, run 11)
X_REF = 30.0                                                                        # the reference pace of the baseline council (run 11's; a reading of 485c)
NPH = 30                                                                            # death-calendar phases (author, 2026-12-21)
YEARS = (1, 5, 10, 15, 20, 25, 30, 40, 50, 60, 70, 80, 90, 100, 125, 150, 175, 200, 225, 250, 275, 300)
WINDOWS = {'W0': None, 'W1': ('short', 'stagger'), 'W2': ('even', 'stagger'), 'W3': ('long', 'stagger'), 'W4': ('long', 'sync'), 'W5': ('n2', 'sync')}     # design.md 3.1
FUND_ARGS = ()

# the columns this engine adds: name: (type, kind, unit, meaning). The key columns are typed too (brief 484c, from 461c).
KEYS = {
    'cell': ('str', 'key', '-', 'cell id'), 'group': ('str', 'key', '-', 'cell kind'), 'sit': ('str', 'key', '-', 'situation a or b'), 'x': ('float64', 'key', '% a tax a year', 'pace cap of a retirement step'),
    'seed': ('int64', 'key', '-', 'seed'), 'paths': ('int32', 'key', 'paths', 'paths'), 'horizon': ('int32', 'key', 'years', 'years'), 'R': ('float64', 'key', '%', 'fund mean return, always written'),
    'nph': ('int32', 'key', 'phases', 'death-calendar phases, always written'), 'lag': ('int32', 'key', 'years', 'council lag'), 'window': ('str', 'key', '-', 'window mix W0 to W5'), 'res_block': ('float64', 'key', 'years', 'resampled history mean block; 0 off'),
    'stress': ('str', 'key', '-', 'named stress or off'), 'policy': ('str', 'key', '-', 'none (pace only), fast or light'), 'rate_floor': ('float64', 'key', 'x', 'rate floor; 0 no policy'),
    'target': ('str', 'key', '-', 'T0, T1 or T2'), 'target_m': ('float64', 'key', 'years', 'T1 m; 0 else'), 'target_k': ('float64', 'key', 'x', 'T2 k; 0 else'), 'rate': ('bool', 'key', '-', 'rate control on'),
    'levy_topup': ('bool', 'key', '-', 'levy top-up on'), 'release': ('float64', 'key', 'share', 'release share above target'), 'calendar': ('bool', 'key', '-', 'threshold calendar on'),
    'r_low': ('float64', 'key', 'years', 'calendar: hurry at or under this runway; 0 off'), 'r_high': ('float64', 'key', 'years', 'calendar: hold at or over this runway; 0 off'),
    'slow': ('int32', 'key', 'years', 'calendar years moved when holding'), 'fast': ('int32', 'key', 'years', 'calendar years moved when hurrying'),
    'council_r_low': ('float64', 'key', 'years', 'council runway band, low end (strain under it)'), 'council_r_high': ('float64', 'key', 'years', 'council runway band, high end'),
}
OWN = {
    'seconds': ('float64', 'cost', 's', 'wall seconds of the cell-seed'), 'block_seconds': ('float64', 'cost', 's', 'of which the block-share extraction'), 'passes': ('int32', 'cost', '-', 'walk passes'),
    'peak_rss_gb': ('float64', 'cost', 'GB', 'peak resident memory of the job\'s process'),
    'unsettled_paths': ('int32', 'cost', 'paths', 'paths whose council levels still moved at the last pass'),
    **{f'retired_year_p{q}': ('float64', 'completion', 'year', f'P{q} of the year all nine are retired; 9999 over the horizon') for q in (10, 50, 90, 99)},
    **{f'shortfall_peak_p{q}': ('float64', 'shortfall', '% GDP', f'P{q} over paths of the peak replacement shortfall') for q in (50, 90, 99)},
    **{f'{t}_complete_cum_y{y}': ('float64', 'completion', '% of paths', f'{t} taxes complete by year {y}') for t in ('six', 'nine') for y in (100, 200, 300)},
    **{f'fund_pct_gdp_p{q}_y{y}': ('float64', 'fund', '% GDP', f'P{q} of the fund at year {y}') for q in (10, 50, 90) for y in (100, 300)},
    'net_tax_pct_gdp_y91_100': ('float64', 'receipts', '% GDP', 'mean wealth tax net of refunds, years 91 to 100'), 'levy_pct_gdp_y91_100': ('float64', 'receipts', '% GDP', 'mean levy receipts, years 91 to 100'),
    'thr_end_year_p50': ('float64', 'path', 'year', 'first year the threshold is at its end value, median path; 9999 never'), 'z_p50_y100': ('float64', 'signal', 'x', 'funding level at year 100, median (policy with target; else 1)'),
}
SERIES_OWN = {'six_complete_cum': ('float64', 'path', '% of paths', 'six complete by year'), 'nine_complete_cum': ('float64', 'path', '% of paths', 'nine complete by year'),
              **{f'block_share_p{q}': ('float64', 'path', 'share', 'the beneficiary block share') for q in (10, 50, 90)}, **{f'shortfall_pct_gdp_p{q}': ('float64', 'shortfall', '% GDP', 'replacement shortfall') for q in (50, 90, 99)},
              **{f'fund_pct_gdp_p{q}': ('float64', 'fund', '% GDP', 'the fund') for q in (10, 50, 90)}}


def cell(name, group='cell', sit='a', x=X_REF, lag=1, ret=None, window='W0', res=None, stress=None, policy=None, target=None, rate=False, levy_topup=None, release=0, calendar=None, arm='S', nph=NPH, seeds=SEEDS[:1], n=1000, block=True, band=None):
    """One cell. `policy`: dict(policy=, rate_floor=, x_max=) or None; `target`: dict(form=, m=, k=) or None; `calendar`: dict(r_low, r_high, slow, fast[, w_start, years, shape]) or None; `levy_topup`: a dict (signal etc.) or None; arm 'U' is unreactive."""
    return dict(cell=name, group=group, sit=sit, x=float(x), lag=lag, ret=ret, window=window, res=res, stress=stress, policy=policy, target=target, rate=rate, levy_topup=levy_topup, release=release, calendar=calendar, arm=arm, nph=nph,
                seeds=list(seeds), n=n, block=block, band=band)


def design_levers(c):
    """The lever values the cell sets, over the lever file (only what differs from off)."""
    lv = {}
    if c['window'] != 'W0':
        mix, stagger = WINDOWS[c['window']]
        lv.update(assessment_window=mix, window_base='overlay', window_stagger=stagger, window_deferral=0, window_levy=0)
    if c['res']:
        lv['path_resampling'] = c['res']
    if c['stress']:
        lv['stress_scenario'] = c['stress']
    if c['policy']:
        lv['council_policy'] = dict(c['policy'])
    if c['target']:
        lv['council_target'] = dict(c['target'])
    if c['release']:
        lv['fund_release'] = c['release']
    if c['rate']:
        lv['rate_control'] = {'max_passes': 40}
    if c['levy_topup'] is not None:
        lv.update(corporate_levy='tranche', levy_top_up=dict(c['levy_topup']))
    if c['calendar']:
        lv['threshold_path'] = dict(path='controlled', w_start=67.0, years=30, shape='log_linear', max_passes=60, **{k: v for k, v in c['calendar'].items()})
    return lv


def jobs_of(cells):
    return [dict(c, seed=s) for c in cells for s in c['seeds']]


def load_run10(out, paths=0, horizon=0):
    saved = sys.argv
    sys.argv = ['x', '--dry', '--out', str(Path(out) / '_unused')] + (['--paths', str(paths)] if paths else []) + (['--horizon', str(horizon)] if horizon else [])
    try:
        spec = importlib.util.spec_from_file_location('run10', 'results/415c-run10/run.py')
        R = importlib.util.module_from_spec(spec)
        sys.modules['run10'] = R
        spec.loader.exec_module(R)
    finally:
        sys.argv = saved
    return R


ENV = {}


def setup(out, paths=0, horizon=0):
    R = load_run10(out, paths, horizon)
    import numpy as np
    from model_v3.core import levy as lvm, record, threshold as ths, window as wn, scenarios as scn
    from model_v3.runner import fund_switches as fsw
    levers = json.load(open('model/model_v3/levers.json'))
    NOW = dict(lv=None, ctx=None)
    core = R.hl.cs.ct.core

    def core_design(ctx, *a, **k):
        lv = NOW['lv']
        if lv:
            full = scn.expand({**levers, **lv}, MEAN)
            kw = {}
            if full.get('assessment_window', 'off') != 'off':
                kw['window'] = wn.setting(full)
            if scn.setting(full):
                kw['scen'] = scn.setting(full)
            if 'rate_control' in lv:
                kw['rate'] = ths.rate_setting(full)
            if 'council_policy' in lv:
                kw['order'] = {**(ctx.order or {}), 'policy': fsw.order(full)['policy']}
            if 'levy_top_up' in lv:
                kw['levy'] = {**ctx.levy, 'topup': lvm.top_up(full, 'tranche')}
            if 'threshold_path' in lv:
                kw['thr'] = ths.setting(full)
            ctx = replace(ctx, **kw)
        NOW['ctx'] = ctx
        return core(ctx, *a, **k)
    R.hl.cs.ct.core = core_design
    rc = R.hl.run_cell
    got = {}

    def run_cell(*a, **k):
        out_ = rc(*a, **k)
        got.update(c=a[0], raw=out_[0], hk=out_[1], ctx0=out_[2], th2=out_[3])
        return out_
    R.hl.run_cell = run_cell
    ENV.update(R=R, np=np, NOW=NOW, got=got, record=record, ths=ths, out=Path(out), paths=paths)
    return R


def pct(np, v, q):
    return float(np.percentile(v, q, method='lower'))


def work(item):
    i, c = item
    R, np, NOW, got = ENV['R'], ENV['np'], ENV['NOW'], ENV['got']
    sw = R.SW
    base_phase = sw.N_PHASE
    try:
        t0 = time.time()
        lv = design_levers(c)
        ctl = None if c['arm'] == 'U' else dict(BASE_CTL, lag=c['lag'])
        if ctl is not None and c.get('band'):                                      # 486c: the council's own runway band (r_low, r_high)
            ctl.update(r_low=float(c['band'][0]), r_high=float(c['band'][1]))
        if ctl is not None:
            if c['stress'] and c['stress'].startswith('X5'):
                ctl['lag'] = 3
            if c['policy'] or c['calendar'] or c['rate']:
                lv['council_control'] = dict(ctl)
            elif lv.get('stress_scenario', '').startswith('X5'):
                lv['council_control'] = dict(ctl)
        ret = c['ret']
        if c['stress'] and c['stress'].startswith('X5'):
            ret = 3.5
        job = R.job(c['arm'], c['sit'], c['x'], c['seed'], n=c['n'], ctl=ctl, R=ret)
        if c['policy'] and c['policy'].get('x_max'):
            job['x'] = 100.0 * c['policy']['x_max']
        NOW['lv'] = lv
        got.clear()
        sw.N_PHASE = int(c['nph'])
        row10, arrays = R.run_job(job)
        raw, hk, ctx = got['raw'], got['hk'], NOW['ctx']
        cols, series, cel = ENV['record'].read(raw.r, raw.thr, ctx.thr, ctx.levy)
        r, f = raw.r, raw.r['fund']
        gdp = np.asarray(r['gdp'], float)
        T, P = gdp.shape
        yrs = [y for y in YEARS if y <= T]
        short = 100.0 * np.asarray(f['unmet'], float) / gdp
        fund = 100.0 * np.asarray(f['stock'], float) / gdp
        t69 = {t: np.asarray(arrays[t], float) for t in ('six', 'nine')}             # completion year a path, run 10's arrays (0, inf or past the horizon: never)
        done = {t: np.where(np.isfinite(v) & (v > 0) & (v <= T), v, 9999.0) for t, v in t69.items()}
        cum = {t: np.array([100.0 * (v <= y).mean() for y in range(1, T + 1)]) for t, v in done.items()}
        tb = time.time()
        bloc = None
        if c['block']:
            held = raw.thr                                                          # extract() reads raw.thr['k'] and the cell's `thr`: the rate control alone walks no threshold level
            object.__setattr__(raw, 'thr', held if held and 'k' in held else None)
            try:
                bloc = np.asarray(R.hl.extract(dict(got['c'], thr=ctx.thr), raw, hk, got['ctx0'], got['th2'], full=False)['series']['bloc'], float)
            finally:
                object.__setattr__(raw, 'thr', held)
        block_seconds = time.time() - tb
        year = np.asarray(cols['retired_year'], float)
        year = np.where(year > 0, year, 9999.0)
        thr = np.asarray(series['threshold_multiple_p50'])
        at_end = np.nonzero(thr <= 1.0 + 1e-9)[0]
        pol = (raw.r.get('repl') or {}).get('policy')
        z = float(np.median(np.asarray(pol['z'])[99])) if pol is not None and T >= 100 else 1.0
        cal = c['calendar'] or {}
        tg = c['target'] or {}
        row = dict(cell=c['cell'], group=c['group'], sit=c['sit'], x=job['x'], seed=c['seed'], paths=P, horizon=T, R=MEAN if ret is None else ret, nph=c['nph'], lag=0 if ctl is None else ctl['lag'], window=c.get('window_label', c['window']),
                   res_block=c['res'] or 0, stress=c['stress'] or 'off', policy=(c['policy'] or {}).get('policy', 'none'), rate_floor=(c['policy'] or {}).get('rate_floor', 0.75 if c['policy'] else 0), target=tg.get('form', 'T0'),
                   target_m=tg.get('m', 10) if tg.get('form') == 'T1' else 0, target_k=tg.get('k', 1.0) if tg.get('form') == 'T2' else 0, rate=bool(c['rate']), levy_topup=c['levy_topup'] is not None, release=c['release'],
                   calendar=bool(cal), r_low=cal.get('r_low', 0), r_high=cal.get('r_high', 0), slow=cal.get('slow', 0), fast=cal.get('fast', 0),
                   council_r_low=0 if ctl is None else ctl['r_low'], council_r_high=0 if ctl is None else ctl['r_high'])
        row.update(cel)
        for n, v in cols.items():
            if n.split('_')[-1] in ('changes', 'size', 'reversals'):
                row[n] = float(np.mean(v))
        row.update({f'retired_year_p{q}': pct(np, year, q) for q in (10, 50, 90, 99)})
        row.update({f'shortfall_peak_p{q}': float(np.percentile(cols['shortfall_peak_pct_gdp'], q)) for q in (50, 90, 99)})
        row.update({f'{t}_complete_cum_y{y}': float(cum[t][y - 1]) for t in cum for y in (100, 200, 300) if y <= T})
        row.update({f'fund_pct_gdp_p{q}_y{y}': float(np.percentile(fund[y - 1], q)) for q in (10, 50, 90) for y in (100, 300) if y <= T})
        if T >= 100:
            row.update(net_tax_pct_gdp_y91_100=float(np.mean(np.asarray(r['M1a'], float)[90:100])), levy_pct_gdp_y91_100=float(np.mean(np.asarray(r['M1b'], float)[90:100])))
        row.update(thr_end_year_p50=float(at_end[0] + 1) if at_end.size else 9999.0, z_p50_y100=z, passes=(raw.thr or {}).get('passes', 1), unsettled_paths=int(np.sum((raw.thr or {}).get('unsettled', 0))),
                   block_seconds=round(block_seconds, 1), peak_rss_gb=round(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1048576, 2), seconds=round(time.time() - t0, 1))
        ser = []
        for y in yrs:
            s = dict(cell=c['cell'], seed=c['seed'], year=y, six_complete_cum=float(cum['six'][y - 1]), nine_complete_cum=float(cum['nine'][y - 1]))
            s.update({k: float(v[y - 1]) for k, v in series.items()})
            s.update({f'shortfall_pct_gdp_p{q}': float(np.percentile(short[y - 1], q)) for q in (50, 90, 99)})
            s.update({f'fund_pct_gdp_p{q}': float(np.percentile(fund[y - 1], q)) for q in (10, 50, 90)})
            if bloc is not None:
                s.update({f'block_share_p{q}': float(np.percentile(bloc[y - 1], q)) for q in (10, 50, 90)})
            ser.append(s)
        return i, row, ser, None
    except Exception as e:
        import traceback
        return i, None, [], f'{c["cell"]} seed {c["seed"]}: {type(e).__name__}: {e}\n{traceback.format_exc()[-2000:]}'
    finally:
        NOW['lv'] = None
        sw.N_PHASE = base_phase


def num(v):
    return format(v, '.6g') if isinstance(v, float) else v


def write_csv(p, rows, first):
    cols = sorted({k for r in rows for k in r}, key=lambda k: (first.index(k) if k in first else len(first), k))
    with open(p, 'w', newline='') as fh:
        w = csv.DictWriter(fh, fieldnames=cols)
        w.writeheader()
        w.writerows([{k: num(v) for k, v in r.items()} for r in rows])


def args_parser():
    ap = argparse.ArgumentParser()
    ap.add_argument('--plan', action='store_true')
    ap.add_argument('--group', type=int, default=0, help='this job of the matrix, 0-based')
    ap.add_argument('--groups', type=int, default=1)
    ap.add_argument('--workers', type=int, default=1)
    ap.add_argument('--paths', type=int, default=0, help='override the paths (smoke only)')
    ap.add_argument('--horizon', type=int, default=0, help='override the horizon (smoke only)')
    ap.add_argument('--only', default='', help='comma separated cell ids (smoke only)')
    ap.add_argument('--fresh', action='store_true', help='a new process for every job, also with one worker (memory)')
    ap.add_argument('--out', default='out')
    return ap


def main(brief, cells, a, sec_per_job=None):
    """Run group `a.group` of `a.groups` of the cells' jobs (dealt in turn, so every group holds every kind). `--plan` prints the counts and the hours at `sec_per_job` seconds (a function of a job) and runs nothing."""
    if a.only:
        cells = [c for c in cells if c['cell'] in a.only.split(',')]
    jobs = jobs_of(cells)
    if a.plan:
        h = sum(sec_per_job(j) for j in jobs) / 3600.0 if sec_per_job else None
        print(json.dumps(dict(brief=brief, cells=len(cells), jobs=len(jobs), groups=a.groups, jobs_per_group=round(len(jobs) / a.groups, 1), runner_hours=None if h is None else round(h / a.workers, 1),
                              core_hours=None if h is None else round(h, 1)), indent=1))
        return
    mine = [(i, j) for i, j in enumerate(jobs) if i % a.groups == a.group]
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    R = setup(a.out, a.paths, a.horizon)
    (out / 'frag').mkdir(exist_ok=True)
    print(f'{brief}: group {a.group} of {a.groups}: {len(mine)} of {len(jobs)} jobs, workers {a.workers}, horizon {R.H}', flush=True)
    t0 = time.time()
    rows, ser, bad = [], [], []
    pool = mp.get_context('fork').Pool(a.workers, maxtasksperchild=1) if a.workers > 1 or a.fresh else None
    for i, row, s, err in (pool.imap_unordered(work, mine, chunksize=1) if pool else map(work, mine)):
        if err:
            bad.append(err)
            print('FAILED', err, flush=True)
            continue
        rows.append(row)
        ser += s
        print(f'done {len(rows)}/{len(mine)} {row["cell"]} seed {row["seed"]} {row["seconds"]} s passes {row["passes"]} unsettled {row["unsettled_paths"]}', flush=True)
    rows.sort(key=lambda r: (r['cell'], r['seed']))
    ser.sort(key=lambda r: (r['cell'], r['seed'], r['year']))
    tag = f'-g{a.group:02d}'
    write_csv(out / f'rows{tag}.csv', rows, list(KEYS))
    write_csv(out / f'series{tag}.csv', ser, ['cell', 'seed', 'year'])
    for n in ('rows', 'series'):                                                    # the workflow prints fixed names
        (out / f'{n}.csv').write_text((out / f'{n}{tag}.csv').read_text())
    rec = ENV['record']
    manifest = dict(rows={**KEYS, **OWN, **{k: v for k, v in rec.CELL.items() if k != 'paths'}, **{k: ('float64',) + tuple(v[1:3]) + ('mean over paths: ' + v[3],) for k, v in rec.COLUMNS.items() if v[1] == 'action'}},
                    series={**SERIES_OWN, **{f'{k}_p{q}': v for k, v in rec.SERIES.items() for q in rec.PERCENTILES}})
    missing = sorted({k for r in rows for k in r} - set(manifest['rows']))
    json.dump(manifest, open(out / 'manifest.json', 'w'), indent=1)
    meta = dict(brief=brief, group=a.group, groups=a.groups, jobs=len(mine), failed=len(bad), untyped_columns=missing, wall_s=round(time.time() - t0), smoke=bool(a.paths or a.horizon or a.only))
    json.dump(meta, open(out / 'meta.json', 'w'), indent=1)
    print(json.dumps(meta), flush=True)
    if bad or missing:
        sys.exit(1)
