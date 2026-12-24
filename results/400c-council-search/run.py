"""400c: search of the council rule parameters (results/400c-council-search/). READ-ONLY on the model: every cell is 288c's own `cell()` and `run_cell()` (results/292c-headline/run.py) with 385c's `path_features` as the reader, the schedule
levers set the way 397c sets them (results/397c-schedule-authority/run.py, imported), the proactive council put on the study hook the way 364c does, and the fund cap release of 391c. Design, cost and guard: results/400c-council-search/design.md.
No rule is chosen: every row is a scenario.

A RULE is a point of PARAMS (a table: `rate_control` is 399c's rate multiplier, set on the run's context as the lever file would set it). A rule is scored on 14 cells, situations a and b x {no shock, crash A1 to A4, the 342c effects bracket up and adverse}, levy N1.

Stages (Actions only: NPY_DISABLE_CPU_FEATURES=X86_V4 python -I results/400c-council-search/run.py --stage S --workers 3 --out out):
  identity  the driver's cells equal the direct construction array by array (1,000 paths), committed 364c and 391c numbers beside them; then the reference rule scored on all 14 cells at 300 paths with each cell's wall time (the cost)
  screen    one parameter at a time around the reference rule (the parameters beyond the core four)
  design    2^m scrambled Sobol rules over the core parameters and those named by --extra
  refine    CMA-ES (cma 4.6.0) from the best design rule of each of four scalarised objectives (--parts 4, one objective a part), --gens generations of 10 rules
  fresh     the rules of --rules (a csv of rules, as scores.csv writes them) re-scored on the fresh seeds 20261125 and 20261201 at 1,000 paths
--parts / --part split the rules; --list prints the plan and runs no model; --smoke is 50 paths, 30 years."""
import sys, os, csv, json, time, argparse, subprocess, tempfile, importlib.util, multiprocessing as mp
from dataclasses import replace

ap = argparse.ArgumentParser()
ap.add_argument('--stage', required=True, choices=('identity', 'screen', 'design', 'refine', 'fresh'))
ap.add_argument('--gens', type=int, default=0, help='refine: generations of 10 rules (required)')
ap.add_argument('--hours', type=float, default=4.5, help='refine: start no new generation after this')
ap.add_argument('--sobol-m', type=int, default=0, help='design: 2^m rules (required)')
ap.add_argument('--extra', default='', help='design: parameters beyond the core four, comma separated (those the screen keeps)')
ap.add_argument('--rules', default='', help='fresh: the csv of rules to re-score')
ap.add_argument('--parts', type=int, default=1)
ap.add_argument('--part', type=int, default=0)
ap.add_argument('--workers', type=int, default=1)
ap.add_argument('--out', default='out')
ap.add_argument('--smoke', action='store_true', help='50 paths, 30 years: a check of the driver, not the study')
ap.add_argument('--list', action='store_true', help='print the plan (rules, cells, weight) and stop; no model is run')
ARGS = ap.parse_args()
if ARGS.stage == 'design' and ARGS.sobol_m < 1:
    ap.error('--stage design needs --sobol-m (no default: it sets the size of the run)')
if ARGS.stage == 'refine' and (ARGS.gens < 1 or ARGS.parts != 4):
    ap.error('--stage refine needs --gens and --parts 4')
if ARGS.stage == 'fresh' and not ARGS.rules:
    ap.error('--stage fresh needs --rules')
sys.path.insert(0, 'model')
_argv = sys.argv
sys.argv = ['x', '--parts', '4', '--part', '0', '--workers', '1']          # 397c's driver parses its own arguments at import and loads 385c's and 288c's; its main() sits under __main__ and does not run
_s = importlib.util.spec_from_file_location('sa', 'results/397c-schedule-authority/run.py')
sa = importlib.util.module_from_spec(_s)
sys.modules['sa'] = sa
_s.loader.exec_module(sa)
sys.argv = _argv
tg, hr, np = sa.tg, sa.hr, sa.np
from model_v3.core import waterfall as wf
from model_v3.runner import fund_switches as FS

SMOKE = ARGS.smoke
if SMOKE:
    hr.H = 30
SEARCH_SEED, FRESH_SEEDS = 20261118, (20261125, 20261201)
SEARCH_N, FRESH_N, IDENT_N = (50, 50, 50) if SMOKE else (300, 1000, 1000)
tg.SEEDS3 = (SEARCH_SEED,)

# ---- the parameter table: a new instrument (399c) is a row here, a key of DEFAULT and a line of `cell_of` -------------------------------------------------------------------------------------------------------------------
# role core: always searched (the guru, 2026-12-13: x, the end threshold, k_ln, the council lag). role screen: searched only if the screen says it matters; `screen` holds the values tried around the reference.
PARAMS = [
    dict(name='x', role='core', kind='float', lo=10.0, hi=70.0, screen=(20.0, 50.0)),
    dict(name='end', role='core', kind='log', lo=75_000.0, hi=600_000.0, screen=(75_000.0, 300_000.0)),
    dict(name='k_ln', role='core', kind='log', lo=0.5, hi=4.0, screen=(0.5, 4.0)),
    dict(name='lag', role='core', kind='cat', vals=(0, 1, 3), screen=(0, 3)),
    dict(name='path', role='screen', kind='cat', vals=('fixed', 'desc20', 'desc50', 'desc100', 'desc200'), screen=('desc20', 'desc50', 'desc100', 'desc200', 'controlled')),      # controlled (386c): screen only, a cell costs its passes
    dict(name='tau_0', role='screen', kind='float', lo=0.04, hi=0.12, screen=(0.08, 0.12)),
    dict(name='tau_m', role='screen', kind='float', lo=0.5, hi=1.0, screen=(0.5, 1.0)),                                                  # the 249c cap; above 1 is a separate question (397c)
    dict(name='family', role='screen', kind='cat', vals=('logistic_ln', 'ramp', 'flat'), screen=('ramp', 'flat')),
    dict(name='cap', role='screen', kind='cat', vals=('off', 1.0, 2.0, 3.0, 5.0), screen=(1.0, 2.0, 3.0, 5.0)),                          # x GDP, release `replace` (391c)
    dict(name='levels', role='screen', kind='cat', vals=(3, 5, 9), screen=(3, 9)),
    dict(name='bands', role='screen', kind='cat', vals=('5-15', '10-30', '15-45'), screen=('5-15', '15-45')),
    dict(name='ewma', role='screen', kind='cat', vals=(1, 5), screen=(5,)),
    dict(name='dwell', role='screen', kind='cat', vals=(0, 5), screen=(5,)),
    dict(name='step', role='screen', kind='cat', vals=('off', 1), screen=(1,)),
    dict(name='dead', role='screen', kind='float', lo=0.0, hi=0.5, screen=(0.3,)),
    dict(name='rate_control', role='screen', kind='cat', vals=('off', 'cap', '1.5'), screen=('cap', '1.5')),            # 399c: the rate multiplier from 0.75 up to `cap` (levers.json's default, 1 / the top rate) or 1.5 (the menu of the 399c S1 note); bands 20-40, six steps
]
BY_NAME = {p['name']: p for p in PARAMS}
CORE = [p['name'] for p in PARAMS if p['role'] == 'core']
# the reference of the screen: run 8's schedule and threshold, 364c's base council at lag 1, x 34 (the guru: about 34 or more for the six in about 20 years on the plain schedule)
DEFAULT = dict(council='on', x=34.0, end=150_000.0, k_ln=1.0, lag=1, path='fixed', tau_0=0.04, tau_m=0.9, family='logistic_ln', cap='off', levels=5, bands='10-30', ewma=1, dwell=0, step='off', dead=0.0, rate_control='off')
THR_CONTROLLED = dict(path='controlled', w_start=4.0, w_low=0.5, steps=6, start=1.0, r_low=20.0, r_high=40.0, lag=0, ewma=1, dwell=0, up=True, max_passes=40)       # 386c's ladder
RATES = {'off': None, '1': dict(m_lo=1.0, m_hi=1.0), 'cap': dict(m_lo=1.0, m_hi='cap'), '1.5': dict(m_lo=1.0, m_hi=1.5)}       # 399c, ruled 2026-12-13: the multiplier only rises (the screen, run before the ruling, had 0.75); '1' (the multiplier fixed at 1) is for the identity only


def rule_id(r):
    return '|'.join(f'{k}={r[k]:.4g}' if isinstance(r[k], float) else f'{k}={r[k]}' for k in DEFAULT)


def control_of(r):
    if r['council'] == 'off':
        return None
    lo, hi = (float(v) for v in r['bands'].split('-'))
    return dict(levels=int(r['levels']), r_low=lo, r_high=hi, k=3, lag=int(r['lag']), ewma=int(r['ewma']), dead=float(r['dead']), step=None if r['step'] == 'off' else int(r['step']), dwell=int(r['dwell']))


def effects_bracket():
    """The 342c bracket, read from its two sheets through their checker (no value is copied here)."""
    out = {}
    for name in ('up', 'adverse'):
        with tempfile.TemporaryDirectory() as d:
            f = os.path.join(d, 'selected.json')
            subprocess.run([sys.executable, '-I', 'project/tools/check_selected_effects.py', f'model-specs/selected-effects-{name}.md', '--emit', f], check=True)
            out[name] = dict(json.load(open(f, encoding='utf-8'))['effects'])
    return out


EFFECTS = effects_bracket()
SCEN = [('none', 'none', {}), ('A1', 'A1', {}), ('A2', 'A2', {}), ('A3', 'A3', {}), ('A4', 'A4', {}), ('up', 'none', EFFECTS['up']), ('adverse', 'none', EFFECTS['adverse'])]
SCEN_BY = {s[0]: s for s in SCEN}
CELLS = [(sit, s[0]) for sit in hr.SITS for s in SCEN]

# ---- the study hook: 364c's control on the class the run builds (as results/364c-proactive-council/run.py) -------------------------------------------------------------------------------------------------------------------------
CTL = [None]
_orig_repl = FS.repl
FS.repl = lambda ctx: {**_orig_repl(ctx), **({'council': dict(CTL[0])} if CTL[0] is not None else {})}


def with_control(base):
    class ProCouncil(base):
        def demand(self, t):
            if self.ctl is None:
                return super().demand(t)
            self._reinstate(t, self._base(t))
            x0 = self.spec['x']
            self.spec['x'] = x0 * np.maximum(self.ctl.f, 0.0)
            try:
                return super().demand(t)
            finally:
                self.spec['x'] = x0
    return ProCouncil


hr.ct.Council = with_control(hr.ct.Council)
hr.cs.st.Stall = with_control(hr.cs.st.Stall)

# 288c's run_cell passes no rate control: it is put on the context of the core run (399c's field `rate`, which `runner.context` fills from the lever file); this wraps 397c's wrapper of the same function
RATE = [None]
_core1 = hr.cs.ct.core


def _core_rate(ctx, *a, **k):
    return _core1(ctx if RATE[0] is None else replace(ctx, rate=dict(RATE[0])), *a, **k)


hr.cs.ct.core = _core_rate


def thr_of(path, end):
    if path == 'fixed':
        return None
    if path == 'controlled':
        return dict(THR_CONTROLLED)
    return dict(path='descending', w_start=10e6 / end, years=int(path[4:]), shape='log_linear')          # 385c: the descent starts at GBP 10m whatever the end


def cell_of(r, sit, scen):
    """The rule's cell in one scenario; sets the schedule (397c's `set_sched`) as a side effect."""
    if r['rate_control'] != 'off' and r['path'].startswith('desc'):
        raise ValueError('rate_control with a descending threshold: runner._controlled walks a fixed threshold, so the descent would be dropped')
    _, adv, eff = SCEN_BY[scen]
    q = sa.shape('rule', r['family'], tau_0=float(r['tau_0']), tau_m=float(r['tau_m']), k_ln=float(r['k_ln']), end=float(r['end']), level=0.2 if r['family'] == 'flat' else None)
    sa.set_sched(q)
    c = hr.cell(sit, x=float(r['x']), levy='N1', end=float(r['end']), thr=thr_of(r['path'], float(r['end'])), adv=adv, eff=dict(eff))
    if r['cap'] != 'off':
        c = dict(c, fcap=wf.cap_setting(dict(fund_cap_gdp=float(r['cap']), cap_release='replace')))
    return c


def run_built(c, ctl, seed, n, rate=None):
    if ctl is None and (rate is not None or (c['thr'] is not None and c['thr'].get('path') == 'controlled')):
        ctl = dict(watch=True)                                   # 386c, 399c: the threshold and rate controls read the runway; a watching control leaves the pace as it is
    CTL[0], RATE[0] = ctl, rate
    try:
        raw, hk, ctx0, th2, _ = hr.run_cell(c, seed, 0, n)
        if ctl is not None and (hk.ctl is None or type(hk).__name__ != 'ProCouncil'):
            raise RuntimeError(f'the run built {type(hk).__mro__[:4]}, not the study hook with the control')
        if c['thr'] is not None and c['thr'].get('path') == 'controlled' and raw.thr is None:
            raise RuntimeError('the controlled threshold did not run')
        if rate is not None and (raw.thr is None or 'rate_k' not in raw.thr):
            raise RuntimeError('the rate control did not run')
        return raw, hk, ctx0, th2
    finally:
        CTL[0], RATE[0] = None, None


def censored(t, start=None):
    """Median over all paths; a path that never finishes counts as horizon + 1 (right-censored, never dropped). `start`: count from the first replacement year."""
    t = np.asarray(t, float)
    if start is None:
        return float(np.median(np.where(np.isfinite(t) & (t > 0), t, hr.H + 1)))
    s = np.asarray(start, float)
    return float(np.median(np.where(np.isfinite(t) & (t > 0) & (s > 0), t - s + 1, hr.H + 1)))


def metrics(c, raw, hk, ctx0, th2):
    walk = raw.thr
    if walk is not None and 'k' not in walk:                     # the rate control alone leaves a record without threshold levels, which 288c's `extract` cannot read: the threshold was fixed
        object.__setattr__(raw, 'thr', None)
    ex = hr.extract(c, raw, hk, ctx0, th2, full=False)
    object.__setattr__(raw, 'thr', walk)
    f = tg.path_features(raw, hk, ex)
    names = list(hk.names)
    six = np.asarray(hk.phi_group(names[:6]), float)
    T = six.shape[0]
    m1a = np.asarray(raw.r['M1a'], float)
    res = hk.council_result(10) if hk.ctl is not None else None
    return dict(breach_pct=100.0 * float((f['nb'] > 0).mean()), sev20_pct=100.0 * float(((f['nb'] > 0) & (f['maxgap'] >= 20.0)).mean()), persist100_pct=100.0 * float((f['nb'] >= 100).mean()),
                run5_pct=100.0 * float((f['minrw50'] < 5.0).mean()), maxgap_p90=float(np.percentile(f['maxgap'], 90)), six_median=censored(f['six']), six_from_start_median=censored(f['six'], f['start']),
                six_never_pct=100.0 * float(np.isnan(f['six']).mean()), six_share_y100_pct=100.0 * float(six[min(99, T - 1)].mean()), nine_median=censored(f['nine']),
                changes_mean=float(np.mean(res['changes'])) if res else 0.0, dir_changes_mean=float(np.mean(res['direction_changes'])) if res else 0.0,
                take_vol_pp=float(np.std(np.diff(m1a, axis=0), axis=0).mean()), nine_never_pct=100.0 * float(np.isnan(f['nine']).mean()), payers_y100_pct=100.0 * float(np.nanmean(f['payer100'])), payers_y30_pct=100.0 * float(np.nanmean(f['payer30'])), L100_pct_gdp_median=float(np.median(f['L100'])),
                passes=int(walk['passes']) if walk else 1, unsettled_pct=100.0 * float(walk['unsettled'].mean()) if walk else 0.0)


def job(item):
    rid, r, sit, scen, seed, n = item
    t0 = time.time()
    try:
        c = cell_of(r, sit, scen)
        raw, hk, ctx0, th2 = run_built(c, control_of(r), seed, n, RATES[r['rate_control']])
        m = metrics(c, raw, hk, ctx0, th2)
    except Exception as e:                                       # a cell the model cannot build is written with its reason: the rule then has no score (dominated, not dropped)
        import traceback
        print('FAILED', rid, sit, scen, repr(e)[:300], flush=True)
        traceback.print_exc()
        return dict(rule=rid, situation=sit, scenario=scen, seed=seed, paths=n, status='failed', why=repr(e)[:200], **r)
    print('done', rid, sit, scen, seed, f'{time.time() - t0:.1f} s', flush=True)
    return dict(rule=rid, situation=sit, scenario=scen, seed=seed, paths=n, status='ok', why='', wall_s=round(time.time() - t0, 1), **r, **m)


# the score of a rule: the mean over its cells and the worst cell (the larger value, except the retired share where worse is smaller)
SCORED = ('breach_pct', 'sev20_pct', 'persist100_pct', 'run5_pct', 'maxgap_p90', 'six_median', 'six_from_start_median', 'six_never_pct', 'six_share_y100_pct', 'nine_median', 'changes_mean', 'dir_changes_mean', 'take_vol_pp', 'nine_never_pct', 'payers_y100_pct', 'payers_y30_pct')
LOWER_IS_WORSE = ('six_share_y100_pct', 'payers_y100_pct', 'payers_y30_pct')


def scores(rows):
    out = []
    for key in dict.fromkeys((r['rule'], r['seed']) for r in rows):
        cs_ = [r for r in rows if (r['rule'], r['seed']) == key]
        bad = [r for r in cs_ if r['status'] != 'ok']
        row = dict(rule=key[0], seed=key[1], cells=len(cs_), failed_cells=len(bad), **{k: cs_[0][k] for k in DEFAULT})
        if not bad and len(cs_) == len(CELLS):
            for k in SCORED:
                v = [r[k] for r in cs_]
                row[f'{k}_mean'], row[f'{k}_worst'] = float(np.mean(v)), float(min(v) if k in LOWER_IS_WORSE else max(v))
            for sit in hr.SITS:                                  # the guru's line: breach under 5% with the six in about 20 years, in a and in b
                base = next(r for r in cs_ if r['situation'] == sit and r['scenario'] == 'none')
                row.update({f'breach_{sit}': base['breach_pct'], f'six_from_start_{sit}': base['six_from_start_median']})
        out.append(row)
    return out


def screen_rules():
    rules = [dict(DEFAULT), dict(DEFAULT, council='off')]        # the reference and the unreactive baseline at the same x
    for p in PARAMS:
        rules += [dict(DEFAULT, **{p['name']: v}) for v in p['screen'] if v != DEFAULT[p['name']]]
    return rules


def design_rules():
    from scipy.stats import qmc
    names = CORE + [n for n in ARGS.extra.split(',') if n]
    u = qmc.Sobol(d=len(names), scramble=True, seed=SEARCH_SEED).random_base2(ARGS.sobol_m)
    rules = []
    for row in u:
        r = dict(DEFAULT)
        for n, v in zip(names, row):
            p = BY_NAME[n]
            if p['kind'] == 'cat':
                r[n] = p['vals'][min(int(v * len(p['vals'])), len(p['vals']) - 1)]
            elif p['kind'] == 'log':
                r[n] = float(p['lo'] * (p['hi'] / p['lo']) ** v)
            else:
                r[n] = float(p['lo'] + (p['hi'] - p['lo']) * v)
        if r['rate_control'] != 'off' and r['path'].startswith('desc'):
            r['path'] = 'fixed'                                  # the model walks a fixed threshold under the rate control (cell_of refuses the pair)
        rules.append(r)
    refs = [dict(DEFAULT, x=x, council=c) for x in (10.0, 20.0, 34.0, 50.0, 70.0) for c in ('off', 'on')]          # the unreactive baseline and the pace-only council, on the same plot
    return refs + rules


def fresh_rules():
    parse = lambda k, v: v if k in ('cap', 'step') and v == 'off' else float(v) if k in ('cap', 'step') else type(DEFAULT[k])(v)
    with open(ARGS.rules, newline='') as fh:
        return [{k: parse(k, row[k]) for k in DEFAULT} for row in csv.DictReader(fh)]


def paths_of(seed):
    return SEARCH_N if seed == SEARCH_SEED else FRESH_N


def plan():
    """[(rule_id, rule, seed, paths)] of this part; a rule's cells stay in one part."""
    rules = screen_rules() if ARGS.stage == 'screen' else design_rules() if ARGS.stage == 'design' else fresh_rules()
    seeds = (SEARCH_SEED,) + FRESH_SEEDS if ARGS.stage == 'fresh' else (SEARCH_SEED,)           # fresh: the search seed again beside the two fresh ones, so both fronts carry the same measures
    allr = list({rule_id(r): r for r in rules}.items())
    weight = lambda r: 14.0 if r['path'] == 'controlled' or r['rate_control'] != 'off' else 1.0          # 386c: a fixed-point cell takes about 14 passes
    load, mine = [0.0] * ARGS.parts, [[] for _ in range(ARGS.parts)]
    for rid, r in sorted(allr, key=lambda t: (-weight(t[1]), t[0])):
        i = min(range(ARGS.parts), key=lambda j: (load[j], j))
        mine[i].append((rid, r))
        load[i] += weight(r) * len(CELLS) * sum(paths_of(sd) for sd in seeds) / 1000.0
    return mine, load, seeds, len(allr)


def wcsv(path, rows):
    keys = list(dict.fromkeys(k for r in rows for k in r))
    with open(path, 'w', newline='\n') as fh:
        w = csv.DictWriter(fh, fieldnames=keys)
        w.writeheader()
        w.writerows({k: (f'{v:.6g}' if isinstance(v, float) else v) for k, v in r.items()} for r in rows)


def pool(jobs):
    if ARGS.workers <= 1:
        return [job(j) for j in jobs]
    with mp.get_context('fork').Pool(ARGS.workers, maxtasksperchild=1) as p:
        return list(p.imap_unordered(job, jobs, chunksize=1))


# ---- identity -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------


def snapshot(built):
    raw = built[0]
    out = {k: np.array(v) for k, v in hr.cs.sw.per_path(raw.r).items()}
    out['M1a'] = np.array(raw.r['M1a'])
    for k in ('L', 'unmet'):
        out[f'fund_{k}'] = np.array(raw.r['fund'][k])
    return out


def direct(ctl, **kw):
    """The cell built with no schedule written and none of this driver's `cell_of`: the construction of the study that first ran it."""
    sa.SCHED.clear()
    sa.MU[0] = 1.0
    return run_built(hr.cell('a', x=10.0, levy='N1', **kw), ctl, SEARCH_SEED, IDENT_N)


def committed(path, **where):
    with open(path, newline='') as fh:
        return next(r for r in csv.DictReader(fh) if all(r[k] == v for k, v in where.items()))


def identity():
    base = dict(DEFAULT, x=10.0)
    pace = control_of(base)
    cap5 = wf.cap_setting(dict(fund_cap_gdp=5.0, cap_release='replace'))
    cases = [('unreactive_equals_run_8_cell', dict(base, council='off'), None, {}),
             ('pace_rule_equals_364c_cell', base, pace, {}),
             ('descending_threshold_equals_direct_cell', dict(base, council='off', path='desc200'), None, dict(thr=hr.descent(200))),
             ('cap_rule_equals_391c_cell', dict(base, cap=5.0), pace, dict(fcap=cap5)),
             ('rate_fixed_at_1_equals_pace_cell', dict(base, rate_control='1'), pace, {})]
    out, beside = {}, {}
    for name, r, ctl, kw in cases:
        a = snapshot(direct(ctl, **kw))
        built = run_built(cell_of(r, 'a', 'none'), control_of(r), SEARCH_SEED, IDENT_N, RATES[r['rate_control']])
        b = snapshot(built)
        out[name] = sorted(a) == sorted(b) and all(np.array_equal(a[k], b[k], equal_nan=True) for k in a)
        m = metrics(cell_of(r, 'a', 'none'), *built)
        beside[name] = {k: m[k] for k in ('breach_pct', 'L100_pct_gdp_median', 'six_median')}
        print('identity', name, out[name], json.dumps(beside[name], sort_keys=True), flush=True)
        del a, b, built
    # committed numbers beside, not a pass or fail: both runs are older than 389c's pack rebase, so a difference is expected there and only there
    if not SMOKE:
        p = committed('results/364c-proactive-council/cells_grid.csv', sit='a', x='10', levy='N1', setting='base_lag1')
        f = committed('results/391c-fund-cap-council/data/cells_a_x10.csv', control='proactive', cap_x_gdp='5')
        beside['committed_364c'] = dict(breach_pct=p['fail_pct'], L100_pct_gdp_median=p['L100_p50'], six_median=p['six_p50'])
        beside['committed_391c_cap5'] = dict(breach_pct=f['ever_breach_pct'], L100_pct_gdp_median=f['L_y100_p50'])
        print('committed', json.dumps({k: v for k, v in beside.items() if k.startswith('committed')}, sort_keys=True), flush=True)
    return out, beside


# ---- refinement (the guru's ruling: CMA-ES, as the design's non-dominated set had fewer than 10 points) -------------------------------------------------------------------------------------------------------------------
# (name, the cells a situation is read from, breach limit %). a and b are never pooled: each figure is taken per situation and the worse situation counts.
OBJECTIVES = [('noshock_no_breach', 'none', 0.5), ('noshock_breach_under_5', 'none', 4.9), ('mean_breach_under_20', 'mean', 20.0), ('worst_cell_breach_under_5', 'worst', 5.0)]
BANDS_V, LAG_V = ('5-15', '10-30', '15-45'), (0, 1, 3)
DIMS = 8


def decode(u):
    """A point of [0,1]^8 as a rule, inside the approved ranges; everything else is the reference."""
    u = [min(max(float(v), 0.0), 1.0) for v in u]
    cap = 1.0 + 5.0 * u[4]
    return dict(DEFAULT, x=round(10.0 + 60.0 * u[0], 1), end=float(round(75_000.0 * 8.0 ** u[1], -2)), k_ln=round(0.5 * 8.0 ** u[2], 3), tau_0=round(0.04 + 0.08 * u[3], 4),
                cap='off' if cap > 5.0 else round(cap, 2), path='fixed' if u[5] < 0.25 else f'desc{int(round(20 + (u[5] - 0.25) / 0.75 * 180))}',
                lag=LAG_V[min(int(u[6] * 3), 2)], bands=BANDS_V[min(int(u[7] * 3), 2)])


def encode(r):
    n = None if r['path'] == 'fixed' else int(r['path'][4:])
    return [(float(r['x']) - 10) / 60, np.log(float(r['end']) / 75_000) / np.log(8), np.log(float(r['k_ln']) / 0.5) / np.log(8), (float(r['tau_0']) - 0.04) / 0.08,
            0.95 if r['cap'] == 'off' else (float(r['cap']) - 1) / 5, 0.12 if n is None else 0.25 + 0.75 * (n - 20) / 180, (LAG_V.index(int(r['lag'])) + 0.5) / 3, (BANDS_V.index(r['bands']) + 0.5) / 3]


def objective(cells, kind, limit):
    """Lower is better: years to replace six, plus severity, plus 2 years a point of breach over the limit (the worse of a and b). A rule with a failed cell is last."""
    if any(c['status'] != 'ok' for c in cells):
        return 1e4
    B, Y, S = [], [], []
    for sit in hr.SITS:
        cs_ = [c for c in cells if c['situation'] == sit and (kind != 'none' or c['scenario'] == 'none')]
        agg = max if kind == 'worst' else (lambda v: sum(v) / len(v))
        for out, key in ((B, 'breach_pct'), (Y, 'six_median'), (S, 'sev20_pct')):
            out.append(agg([float(c[key]) for c in cs_]))
    tie = sum(float(c['six_median']) for c in cells) / len(cells)
    return max(Y) + 0.5 * max(S) + 2.0 * max(0.0, max(B) - limit) + 0.05 * max(B) + 0.01 * tie


def start_point(kind, limit):
    with open('results/400c-council-search/data/design_cells.csv', newline='') as fh:
        by = {}
        for row in csv.DictReader(fh):
            by.setdefault(tuple(row[k] for k in DEFAULT), []).append(row)
    best = min((k for k, v in by.items() if k[0] == 'on' and len(v) == len(CELLS) and k[list(DEFAULT).index('rate_control')] == 'off'), key=lambda k: (objective(by[k], kind, limit), k))
    r = dict(zip(DEFAULT, best))
    return r, objective(by[best], kind, limit)


def refine():
    import cma
    name, kind, limit = OBJECTIVES[ARGS.part]
    start, f0 = start_point(kind, limit)
    print(f'refine {name}: starts from {start} with objective {f0:.2f}', flush=True)
    es = cma.CMAEvolutionStrategy(np.clip(encode(start), 0.02, 0.98), 0.2, dict(bounds=[0, 1], seed=SEARCH_SEED + ARGS.part, popsize=4 if SMOKE else 10, verbose=-9))
    cells = CELLS[:1] + CELLS[7:8] if SMOKE else CELLS
    seen, rows, history, t0 = {}, [], [], time.time()
    for gen in range(ARGS.gens):
        if time.time() - t0 > ARGS.hours * 3600:
            break
        X = es.ask()
        rules = [decode(u) for u in X]
        new = {rule_id(r): r for r in rules if rule_id(r) not in seen}
        got = pool([(rid, r, s, sc, SEARCH_SEED, SEARCH_N) for rid, r in new.items() for s, sc in cells])
        rows += got
        for rid in new:
            seen[rid] = objective([g for g in got if g['rule'] == rid], kind, limit)
        f = [seen[rule_id(r)] for r in rules]
        es.tell(X, f)
        history.append(dict(generation=gen, best=min(f), best_so_far=min(seen.values()), best_rule=min(seen, key=seen.get)))
        print('generation', gen, json.dumps(history[-1]), flush=True)
        wcsv(f'{ARGS.out}/cells.csv', rows)                       # a lost job keeps what it has read
    return rows, dict(stage='refine', part=ARGS.part, objective=name, start=start, start_value=f0, history=history)


def main():
    t0 = time.time()
    os.makedirs(ARGS.out, exist_ok=True)
    if ARGS.stage == 'identity':
        if ARGS.list:
            print(json.dumps(dict(identity_cells=10, paths=IDENT_N, reference_cells=len(CELLS), paths_reference=SEARCH_N, controlled_cells=1, rate_cells=1)))
            return
        ident, beside = identity()
        jobs = [(rule_id(DEFAULT), DEFAULT, s, sc, SEARCH_SEED, SEARCH_N) for s, sc in (CELLS[:1] if SMOKE else CELLS)]
        ctrl = dict(DEFAULT, path='controlled')
        jobs.append((rule_id(ctrl), ctrl, 'a', 'none', SEARCH_SEED, SEARCH_N))
        rated = dict(DEFAULT, rate_control='cap')
        jobs.append((rule_id(rated), rated, 'a', 'none', SEARCH_SEED, SEARCH_N))
        rows = pool(jobs)
        meta = dict(stage='identity', identity=ident, beside=beside)
    elif ARGS.stage == 'refine':
        if ARGS.list:
            print(json.dumps(dict(stage='refine', objectives=OBJECTIVES, parts=4, generations=ARGS.gens, rules_per_generation=10, cells_per_rule=len(CELLS))))
            return
        rows, meta = refine()
        ident = None
    else:
        mine, load, seeds, total = plan()
        if ARGS.list:
            print(json.dumps(dict(stage=ARGS.stage, rules=total, cells_per_rule=len(CELLS), seeds=list(seeds), paths=[paths_of(sd) for sd in seeds], parts=ARGS.parts, part_rules=[len(m) for m in mine], part_weights=[round(v, 1) for v in load]), indent=1))
            return
        us = mine[ARGS.part][:2] if SMOKE else mine[ARGS.part]
        jobs = [(rid, r, s, sc, sd, paths_of(sd)) for rid, r in us for sd in seeds for s, sc in CELLS]
        print(f'400c {ARGS.stage} part {ARGS.part} of {ARGS.parts}: {len(us)} rules, {len(jobs)} cells, seeds {seeds}, horizon {hr.H}, workers {ARGS.workers}', flush=True)
        rows = pool(jobs)
        ident, meta = None, dict(stage=ARGS.stage, part=ARGS.part, parts=ARGS.parts)
    order = {(s, sc): i for i, (s, sc) in enumerate(CELLS)}
    rows.sort(key=lambda r: (r['rule'], r['seed'], order[(r['situation'], r['scenario'])]))
    wcsv(f'{ARGS.out}/cells.csv', rows)
    sc_ = scores(rows)
    wcsv(f'{ARGS.out}/scores.csv', sc_)
    failed = [dict(rule=r['rule'], situation=r['situation'], scenario=r['scenario'], why=r['why']) for r in rows if r['status'] != 'ok']
    meta.update(smoke=SMOKE, horizon=hr.H, failed=failed, wall_s=round(time.time() - t0, 1), effects=EFFECTS)
    json.dump(meta, open(f'{ARGS.out}/meta.json', 'w'), indent=1, sort_keys=True)
    f1 = lambda v: f'{v:.1f}' if isinstance(v, float) else ''
    md = [f'# 400c {ARGS.stage}: {len(rows)} cells, wall {meta["wall_s"]} s', '']
    if ident is not None:
        md += ['| identity | holds |', '|---|---|'] + [f'| {k} | {v} |' for k, v in ident.items()] + ['', '| situation | scenario | path | wall s | breach % | sev20 % | six med (from start) |', '|---|---|---|---|---|---|---|']
        md += [f"| {r['situation']} | {r['scenario']} | {r['path']} | {r.get('wall_s', '')} | {f1(r.get('breach_pct'))} | {f1(r.get('sev20_pct'))} | {f1(r.get('six_from_start_median'))} |" for r in rows]
    else:
        md += ['| rule | seed | failed cells | breach worst % | sev20 worst % | six from start worst | breach a | breach b |', '|---|---|---|---|---|---|---|---|']
        md += [f"| {r['rule']} | {r['seed']} | {r['failed_cells']} | {f1(r.get('breach_pct_worst'))} | {f1(r.get('sev20_pct_worst'))} | {f1(r.get('six_from_start_median_worst'))} | {f1(r.get('breach_a'))} | {f1(r.get('breach_b'))} |" for r in sc_]
    open(f'{ARGS.out}/tables.md', 'w').write('\n'.join(md) + '\n')
    print('\n'.join(md), flush=True)
    if failed or (ident is not None and not all(ident.values())):
        sys.exit(1)


if __name__ == '__main__':
    main()
