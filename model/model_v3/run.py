"""run.py -- the run script (V3-12; architecture.md 6.5, acceptance.md 2).  python -I -c "import sys; sys.path.insert(0, 'model'); from model_v3 import run; run.main(['--out', DIR])"
--size smoke|quick|rough|full (full is the full-size run, 10,000 paths; `final` is its deprecated alias, 245c: it still runs and prints one line to stderr, and `--final`, the release flag, is a different thing and stays refused; no output file carries the size except `rough`; rough, 190c: 20 paths (a household number is a mean and P10 to P90 over the paths: read the spread, 221c), the central point, level1 and map only; for refinement, never acceptance; explicit --paths, --o1e-draws, --workers, --point override), --seed S, --arm legacy, --parts level1,map,tornado,o1e (default all; map required; a subset writes `run.parts` and is never final); --final is refused; --unit plan|point:P|o1e-point|o1e:S:A:B [--plan-file F] writes one partial file of a split run, --merge DIR merges them (183c; design in results/182c-split-run/design.md), and no flag runs all of them in one process: the unsplit run is plan, units, merge.  Named schedules by the manifest's rule; `scenario_range`: lowest p10 to highest p90, centre `no_central`.
221c part B (author, 2026-12-01): the household run carries market risk by default (arm option `paths`: per-path market returns for net financial and pension, loading 1; property, physical, saving, income and GDP growth fixed), so the fund pays refunds and S is drawn; `--fixed-gains` runs the comparator "no refunds" (fixed class gains, the run before 221c). The feasibility map that chooses the named schedules stays on fixed gains, so both settings run the same schedules.
Author rulings 2026-11-23: household arm first; O1e at the first point only, fund_return=market (the safe fund ignores the mean), range over draws `not_run_this_run` at 0 draws; markers `no_payer_at_launch`; OF1, CK1 pending. Sets NPY_DISABLE_CPU_FEATURES (numerics.py, imported first: one numerics path on every machine, 169c)."""
from __future__ import annotations
import argparse, copy, datetime, hashlib, json, os, subprocess, sys, time, types
from model_v3 import numerics, overrides as ov  # noqa: F401  numerics first, before numpy: one numerics path (169c)
from dataclasses import replace; from pathlib import Path
import numpy as np
import yaml
from model_v3.core import pack as pk, returns as rt, support as U
from model_v3.out import assemble as asm, split as sp, writer as wr
from model_v3.runner import out_sweeps as osw, runner as R, sweeps as S, flow_switches as fsw, fund_switches as fs
ROOT = Path(__file__).resolve().parents[2]
MANIFEST, INPUTS, LEVERS = ROOT / 'model-specs/outputs.yml', ROOT / 'data/input-register/inputs.json', ROOT / 'model/model_v3/levers.json'
HH_INPUTS, PACKS = ROOT / 'results/cell-baseline/inputs_used.json', ROOT / 'data/country-packs'   # the pack folder is found, never named (R11)
SEED, TNM = 20261118, 'reform_not_defined'   # TNM: O8 cell marker only (author, 2026-11-26): the reform-in-place comparator has no value here (no base share, or its target is not met); run.arm.targets keeps status target_not_met
SIZES = dict(smoke=(50, 20, 3, 1.0, 1), quick=(1000, 50, 0, 1e-2, 5), rough=(20, 20, 0, 1e-2, 1), full=(R.N1, R.N2P, R.N2, 1e-2, 5)); SIZE_ALIASES = {'final': 'full'}   # paths, tornado paths, O1e draws, break-even tolerance, grid points; 245c: `final` collided with `--final` (the release run), the old name stays an alias
POINTS = {'median_mid': ('median', 'mid'), 'max_mid': ('max', 'mid'), 'median_low': ('median', 'low'), 'min_mid': ('min', 'mid'), 'median_high': ('median', 'high')}   # saving, regime; the arm's grid points
NO_SIGN, NO_PAYER, NO_CENTRAL, NOT_RUN_RUN, NO_PAYER_IDS = 'no_sign_change_0_15',  'no_payer_at_launch', 'no_central', 'not_run_this_run', ('O2', 'O2b', 'O2c', 'O2d', 'OH1b', 'OH1c', 'OW3', 'O8')
PARTS, PART_OF = ('level1', 'map', 'tornado', 'o1e'), {'OT1': 'tornado', 'O1e': 'o1e'}   # 178c: map = OF1, CK1 (pending) and the named schedules every part reads; level1 = every other id
HELD = {'OW1': 'legacy_only'}   # household arm: a labelled marker, never a number (author, 2026-11-23; 121c, 135c)
PENDING = {'OF1': 'feasibility_rule_pending_140c_089c', 'CK1': 'feasibility_rule_pending_140c_089c'}
SW, SHARE, NOT_REACHED = ('OP8', 'OP9', 'OP10', 'OP11', 'OP12', 'OP13'), ('P7a', 'never', 'closed', 's_zero_after_refunds', 'met'), 'not_reached'   # 216c: the switched ids (median, P10, P90 over paths; a share line as OR1's P7a), the share lines, the marker of a year never reached
FORMS = {'p10_mean_p90': ('p10', 'mean', 'p90'), 'point_and_range': ('lo', 'point', 'hi')}
def ckey(c):
    return (c.get('schedule'), c['horizon'], c.get('line'), tuple(sorted(c['by'].items())))

def scenario_range(docs):
    """The range rule, in one place: per cell the lowest low and highest high over the points; the centre slot is NO_CENTRAL where the points differ. A null at any point stays null."""
    out = copy.deepcopy(docs[0])
    for oid, o in out.items():
        if o['summary'] not in FORMS:
            continue
        lo_f, c_f, hi_f = FORMS[o['summary']]
        at = [{ckey(c): c for c in d[oid]['cells']} for d in docs if oid in d]
        for c in o['cells']:
            cs = [a[ckey(c)] for a in at if ckey(c) in a]; asm.carry_counts(c, cs)   # (234c counts) an output not computed at a point (O1e) is not in its doc
            if any(x[f] is None for x in cs for f in (lo_f, c_f, hi_f)):
                c.update({lo_f: None, c_f: None, hi_f: None})
            elif len({(x[lo_f], x[c_f], x[hi_f]) for x in cs}) > 1:
                c.update({lo_f: min(x[lo_f] for x in cs), hi_f: max(x[hi_f] for x in cs), c_f: NO_CENTRAL})
    return out

def mark_no_payer(outs):
    for oid in NO_PAYER_IDS:
        for c in outs.get(oid, {}).get('cells', []):
            if (oid == 'O8' or c['by'].get('wealth_band') not in (None, 'overall')) and (any(c[f] is None for f in FORMS['p10_mean_p90']) or 'n_left_out' in c):   # a band with no payer under the schedule and what derives from it; O8: the target was not met
                m = TNM if oid == 'O8' else NO_PAYER; c.update(p10=m, mean=m, p90=m); [c.pop(k, None) for k in ('n_left_out', 'n_kept')]   # 234c: these cells keep their own rule (a band with no payer; O8 target not met): not the left-out count
def reduce(oid, form, line, v):   # per-path arrays -> what assemble expects (author, 2026-11-23): one value for `point`; for OR1 the share over paths, P10 and P90 across paths (P7a in pct)
    v = np.asarray(v, float) * (100 if line in SHARE else 1)
    if form == 'point':
        u = np.unique(v)
        if u.size != 1: raise ValueError(f'{oid}: a value-only output must be one value on every path, found {u.size}')
        return u
    if oid == 'OT1': return np.array([v[0], v[1:].min(), v[1:].max()])   # a tornado swing is written lo to hi (V6); the signed effects are in the tornado itself
    v = v[np.isfinite(v)]
    if not v.size:
        if oid in SW: return np.full(3, np.nan)   # a year no path reaches (OP8, OP9): `reached` below writes the marker; any other line is 0 on every path
        raise ValueError(f'{oid} {line}: no path has a value')
    return np.array([np.median(v) if oid in SW and line not in SHARE else v.mean(), *np.percentile(v, (10, 90))])

def reached(doc):
    """OP8 and OP9: a year line no path reaches is the stated marker, never a number (metrics.md P8)."""
    for oid in ('OP8', 'OP9'):
        for c in doc.get(oid, {}).get('cells', []):
            if c.get('line') == 'T' and all(c[f] is None for f in ('point', 'lo', 'hi')): c.update(point=NOT_REACHED, lo=NOT_REACHED, hi=NOT_REACHED)
    return doc

def run_point(ctx, inp, pt, named, man, n1, n2p, seed, w=1, parts=PARTS, paths=False):
    """(output docs, level 1 info, cap) of one grid point: level 1 and the tornado (OT1), assembled provisionally. O1e is its own unit (o1e_unit), merged by `merge`."""
    cp = ctx if pt is None else replace(ctx, arm=dict(arm='household', inputs=inp, saving=POINTS[pt][0], regime=POINTS[pt][1], **({'paths': True} if paths else {})))   # 221c: `paths` is the run's setting (market risk by default)
    st, cap = rt.streams(seed), {}
    with U.capping(cap):   # a comparator that cannot raise its target stays at the cap and is recorded (the first record, level 1's, stands): the point is labelled, never repaired
        smp, info = R.level1(cp, named, st['level1_paths'], n=n1, workers=w, cap=cap) if 'level1' in parts else ({}, dict(unfilled_paths=dict(S_central=0)))
        eps = st['tornado_crn'].standard_normal((cp.years, n2p)); ev = R.make_ev(cp, eps, heads=True)   # the tornado reads headlines only (151c)
        smp.update(osw.ot1(S.tornado(ev, named, {i: cp.reg[i] for i in cp.tier1}, R.reads(cp), workers=w, same=set() if fsw.reads_paths(cp.arm) else set(R.RET.values()))) if 'tornado' in parts else {})
    ents = asm.entries(man)
    smp.update({o: {k: reduce(o, ents[o]['summary'], k[3], v) for k, v in smp[o].items()} for o in smp if ents[o]['summary'] == 'point' or o in ('OR1', 'OT1') or o in SW})
    hold = HELD if pt else {}; [smp.pop(o, None) for o in hold]   # household arm: nothing is computed for a held id
    return reached(asm.assemble(man, smp, None, 'provisional', hold)[0]), info, cap

def parts_of(a):
    return tuple(x for x in PARTS if x in a.parts.split(','))

def setup(a):
    """What every unit shares: the sizes, the manifest, the context and the grid points."""
    a.size = SIZE_ALIASES.get(a.size, a.size); n1, n2p, n2, tol, npts = SIZES[a.size]   # a caller with its own namespace (the run-cost studies pass size='final') gets the same size
    man, (lv, over) = yaml.safe_load(MANIFEST.read_text(encoding='utf-8')), ov.load(LEVERS, getattr(a, 'lever', None))   # 302c: `--lever name=value` overrides a key for this run only
    tier1 = next(o for o in man['outputs'] if o['id'] == 'OT1')['by']['input']
    once = [e['id'] for e in asm.entries(man).values() if e.get('once_not_per_schedule')]
    ctx = R.context(pk.load_pack(next(d for d in sorted(PACKS.iterdir()) if (d / 'manifest.json').is_file())), pk.load_register(INPUTS), lv, tier1, list(asm.entries(man)), once)
    ctx = replace(ctx, fund=fs.setting(getattr(a, 'fund', 'off'), tuple(x for x in getattr(a, 'replacement', '').split(',') if x)), **({'sret': fs.short_return(lv, user=True)} if 'short_reserve_return' in over else {}))   # 216c: off unless --fund or --replacement says otherwise; 497c: a short return set for the run is refused where it cannot apply, not dropped
    pts = [None] if a.arm == 'legacy' else (a.point or list(POINTS)[:npts])   # the range merge has its own test
    return types.SimpleNamespace(man=man, lv=lv, ctx=ctx, inp=json.loads(HH_INPUTS.read_text(encoding='utf-8')), pts=pts, n1=a.paths or n1, n2p=n2p, n2=n2 if a.o1e_draws is None else a.o1e_draws, tol=tol, paths=not getattr(a, 'fixed_gains', False), over=over)

def arm_ctx(g, pt, market=False, paths=None):
    paths = g.paths if paths is None else paths
    return g.ctx if pt is None else replace(g.ctx, arm=dict(arm='household', inputs=g.inp, saving=POINTS[pt][0], regime=POINTS[pt][1], **({'fund_return': 'market'} if market else {}), **({'paths': True} if paths or g.ctx.fund else {})))   # 216c: a fund switch needs per-path market returns: under fixed class gains the household run has no refund to pay

def probe():
    """A fingerprint of the numpy exp, log and pow paths: equal in every shard of a run, or the partials were made on different numerics (169c)."""
    x = np.abs(np.random.default_rng(7).standard_normal(100000)) + 0.5
    return hashlib.sha256(b''.join(np.asarray(f(x), float).tobytes() for f in (np.exp, np.log, lambda v: v ** 1.7))).hexdigest()[:16]

def git_sha():
    try: return subprocess.run(['git', '-C', str(ROOT), 'rev-parse', 'HEAD'], capture_output=True, text=True, check=True).stdout.strip()
    except (OSError, subprocess.CalledProcessError): return 'unknown'

def common(g, a, named):
    """The header fields every partial of one run must carry equal (split.COMMON)."""
    return dict(size=a.size, seed=a.seed, arm=a.arm + ('' if g.paths or a.arm == 'legacy' else ':fixed_gains') + ('' if g.ctx.fund is None else ':fund=' + json.dumps(g.ctx.fund, sort_keys=True)), n1=g.n1, n2p=g.n2p, n2=g.n2, tol=g.tol, points=[p or 'legacy' for p in g.pts], schedules=list(named), batch=a.batch, git_sha=git_sha(),
                inputs={**{k: wr.sha256_file(f) for k, f in dict(manifest=MANIFEST, inputs=INPUTS, levers=LEVERS, hh_inputs=HH_INPUTS).items()}, 'pack': g.ctx.pack.sha256},
                numerics=dict(variable=os.environ.get('NPY_DISABLE_CPU_FEATURES'), numpy=np.__version__, python=sys.version.split()[0], probe=probe()), parts=list(parts_of(a)))

def parse_unit(t):
    k, *r = t.split(':')
    if k == 'point' and len(r) == 1 or k == 'plan' and not r or k == 'o1e-point' and not r: return sp.unit(k, point=r[0] if r else None)
    if k == 'o1e' and len(r) == 3 and r[1].isdigit() and r[2].isdigit(): return sp.unit(k, schedule=r[0], a=int(r[1]), b=int(r[2]))
    raise ValueError(f'--unit: plan, point:P, o1e-point or o1e:SCHEDULE:A:B, found {t!r}')

def waterfall_named(g, a):
    """216c review: with the waterfall the 75 percent closure test is no gate (specification section 11), so the schedule is the named grid point and nothing is chosen by a feasibility test."""
    gp = getattr(a, 'grid_point', None)
    if not gp: sys.exit('--fund waterfall needs --grid-point TAU_0,TAU_M,K_LN,RATIO: the feasibility rule does not choose the schedule under the waterfall (specification section 11); the sweep (217c) chooses the points')
    want = tuple(float(x) for x in gp.split(','))
    spec = next((s for s in S.grid(g.lv) if tuple(float(s[k]) for k in ('tau_0', 'tau_m', 'k_ln', 'ratio')) == want), None)
    if spec is None: sys.exit(f'--grid-point {gp} is not a point of the lever grid')
    return {s: dict(spec) for s in ('S_low', 'S_central', 'S_high')}

def plan_unit(g, a):
    """The feasibility map and the named schedules, once: every other unit reads `named` from this partial."""
    if g.ctx.fund and g.ctx.fund['mode'] == 'waterfall':
        named = waterfall_named(g, a)
        return sp.dumps(dict(header=sp.header('plan', sp.unit('plan'), common(g, a, named), a.workers), body=dict(named=sp.enc([[s, list(spec.items())] for s, spec in named.items()]))))
    c0, st = arm_ctx(g, g.pts[0], paths=False), rt.streams(a.seed)   # 221c: the map chooses the schedules on fixed gains in both settings
    eps = st['tornado_crn'].standard_normal((c0.years, g.n2p))
    fmap, _ = S.feasibility(S.map_ev(R.make_ev(c0, eps[:, :2], only=('sweeps',)), R.make_ev(c0, eps, only=('sweeps',)), g.n2p), S.grid(g.lv), workers=a.workers)   # 197c: 2 paths, repeated
    named = S.choose(fmap, g.man['feasibility'])
    if named is None: sys.exit('no feasible schedule point under the manifest rule: nothing is chosen in its place')
    return sp.dumps(dict(header=sp.header('plan', sp.unit('plan'), common(g, a, named), a.workers), body=dict(named=sp.enc([[s, list(spec.items())] for s, spec in named.items()]))))

def named_of(plan):
    """The named schedules of a decoded plan partial, in the order and with the keys in the order the plan chose them (JSON sorts the keys of a dict, not the items of a list)."""
    return {s: dict(kv) for s, kv in sp.dec(plan['body']['named'])}

def unit_head(g, a, plan_raw, u, draws=None):
    named = named_of(sp.loads(plan_raw))
    return named, sp.header(u['kind'], u, common(g, a, named), a.workers, sp.sha256(plan_raw), None if draws is None else sp.draws_sha(draws))

def point_unit(g, a, plan_raw, u):
    """Level 1 and the tornado of one grid point; a `ValueError` is recorded as the point's failure, as the unsplit run reports it."""
    named, h = unit_head(g, a, plan_raw, u)
    try: d, info, cap = run_point(g.ctx, g.inp, None if u['point'] == 'legacy' else u['point'], named, g.man, g.n1, g.n2p, a.seed, a.workers, parts_of(a), g.paths)
    except ValueError as exc: return sp.dumps(dict(header=h, body=dict(failed=str(exc)[:80], doc=None, info=None, cap={})))
    return sp.dumps(dict(header=h, body=dict(failed=None, doc=d, info=sp.enc(info), cap=sp.enc(cap))))

def o1e_unit(g, a, plan_raw, u):
    """O1e at the first point under the market fund: the point roots and end values (`o1e-point`) or a batch of draws of one schedule (`o1e`)."""
    draws = R.draw_theta(rt.streams(a.seed)['level2_draws'], g.ctx, g.ctx.tier1, g.n2) if g.n2 else {}   # all draws, then the slice: the Latin hypercube depends on n
    named, h = unit_head(g, a, plan_raw, u, draws)
    eps, cap, body = rt.streams(a.seed)['tornado_crn'].standard_normal((g.ctx.years, g.n2p)), {}, {}
    evm = R.make_ev(arm_ctx(g, g.pts[0], market=True), eps, m1=True)   # the roots read the short window of M1 only (195c)
    try:
        with U.capping(cap):
            if u['kind'] == 'o1e-point':
                roots = S.breakeven_return(evm, named, R.RET['mean'], tol=g.tol, workers=a.workers)
                body = dict(roots={s: sp.enc(r) for s, (r, _) in roots.items()}, ends={s: sp.enc([S._mean(evm(named[s], {R.RET['mean']: m})['M1']['short']) for m in (0.0, 15.0)]) for s, (r, _) in roots.items() if not np.isfinite(r)})   # no root: the end values show the sign
            else:
                body = dict(roots=sp.enc(S.breakeven_return(evm, {u['schedule']: named[u['schedule']]}, R.RET['mean'], draws=sp.slice_draws(draws, u['a'], u['b']), tol=g.tol, workers=a.workers, point=False)[u['schedule']][1]))
    except ValueError as exc: body = dict(error=str(exc)[:80])
    return sp.dumps(dict(header=h, body=dict(roots=None, error=None) | body | dict(cap=sp.enc(cap))))

def merge(files, g, a):
    """The merged output document from the partials `files` [(name, bytes)]: the unsplit run's last lines, over the partials. `check` and the header of this run must agree first."""
    got = sp.check(files); named = named_of(got['plan'])
    for f, v in common(g, a, named).items():
        if got['plan']['header'][f] != v: raise sp.SplitError(f"header field {f}: {got['plan']['header'][f]!r} in the partials, {v!r} in this invocation")
    parts, o1e = parts_of(a), [v for k, v in got.items() if k.startswith('o1e')]
    docs, failed, info, tg, ends = [], [], None, [], {}
    for pt in g.pts:
        b, cap = got['point:' + (pt or 'legacy')]['body'], sp.dec(got['point:' + (pt or 'legacy')]['body']['cap'])
        err = b['failed'] or (next((x['body']['error'] for x in o1e if x['body']['error']), None) if pt == g.pts[0] else None)   # a failure of O1e fails the first point, as in the unsplit run
        if err: failed.append(f'{pt}: {err[:80]}'); continue
        d = b['doc']
        if pt == g.pts[0] and 'o1e' in parts:
            r0 = sp.dec(got['o1e-point']['body']['roots']); ends = sp.dec(got['o1e-point']['body']['ends'])
            for x in o1e: [cap.setdefault(k, v) for k, v in sp.dec(x['body']['cap']).items()]   # the first record stands, in the order the unsplit run evaluates
            roots = {s: (r0[s], [r for k, x in got.items() if k.startswith(f'o1e:{s}:') for r in sp.dec(x['body']['roots'])]) for s in named}
            d = {**d, **asm.assemble(g.man, osw.o1e(roots) if g.n2 else {'O1e': {(s, 'single', (), None): np.full(3, r) for s, (r, _) in roots.items()}}, None, 'provisional', {})[0]}
        docs.append(d); info = info or sp.dec(b['info']); tg.append(dict(point=pt, status='target_not_met' if cap else 'met', shortfalls={k: dict(reached=v[0], target=v[1]) for k, v in cap.items()}))
        print(f'{pt or "legacy"}: {len(d)} outputs', flush=True)
    if not docs: sys.exit('every grid point failed: ' + '; '.join(failed))
    outs = scenario_range(docs) if len(docs) > 1 else docs[0]; mark_no_payer(outs); asm.mark_missing(outs, failed); n2, pts = g.n2, g.pts
    for c in outs.get('O1e', {}).get('cells', []): c.update(point=NO_SIGN if c['point'] is None else c['point'], **({} if n2 else dict(lo=NOT_RUN_RUN, hi=NOT_RUN_RUN)))   # no root in 0 to 15; no range over draws at 0 draws
    outs.update({o: {'summary': e['summary'], 'cells': [], 'not_run': NOT_RUN_RUN} for o, e in asm.entries(g.man).items() if ('map' if o in PENDING else PART_OF.get(o, 'level1')) not in parts})   # a part not run: its ids carry the marker, never a value (178c)
    outs.update({oid: {'summary': asm.entries(g.man)[oid]['summary'], 'cells': [], 'pending': lab} for oid, lab in PENDING.items()})
    label = dict(arm='legacy', legacy_consumption=g.ctx.centre['I-D14c'], central=False, note='legacy result, not a calibrated forecast') if a.arm == 'legacy' else \
        dict(arm='household', central=False, points=[x for x in pts if not any(f.startswith(f'{x}:') for f in failed)], failed=failed, targets=tg, met=f"{sum(t['status'] == 'met' for t in tg)} of {len(tg)} points met their target", note='range across all labelled scenario-grid points; no central value',
             level1_paths=dict(support=g.n1, others=1 if (R.one_path_ok(arm_ctx(g, pts[0]).arm) and not g.ctx.fund and not g.ctx.scen) else g.n1), o1e=dict(point=pts[0], fund_return='market', draws=n2, ends_0_15=ends, note='O1e at the first point only, fund_return=market (the safe fund ignores the generator mean)'), size=a.size)   # `workers` is no longer written: it is not a result (183c)
    label |= ({} if a.arm == 'legacy' else dict(gains='market paths: market-return risk only, refunds and fund draws on' if g.paths else 'fixed class gains: no refunds (comparator)'))   # 221c: a file says which setting made it
    label |= ({} if g.ctx.fund is None else dict(fund=fs.label(g.ctx, a.arm == 'household')))
    run = wr.run_block(g.man, MANIFEST, INPUTS, LEVERS, dict(status='provisional', run_date=a.run_date or datetime.date.today().isoformat(), model_version='model_v3', paths=g.n1, base_year=int(str(g.ctx.pack.base_year)[:4]),
                       pack_country=g.ctx.pack.country, pack_sha256=g.ctx.pack.sha256, seed=a.seed, level2_draws=n2, level2_paths=g.n2p, unfilled_paths=info['unfilled_paths']['S_central'], arm=label))
    run |= ({} if (sw := fs.switches(g.ctx)) is None else dict(switches=sw))   # 216c: written only when a switch is on, so a run with every switch off is byte for byte as before
    run |= ({} if parts == PARTS else dict(parts=list(parts))) | ({'size': 'rough'} if a.size == 'rough' else {}) | ({'overrides': g.over} if g.over else {})   # a default run writes neither: its file is unchanged; rough (190c) is for refinement, never acceptance
    path = wr.write_outputs(a.out, wr.document(outs, {}, run), MANIFEST, INPUTS)
    print(('ROUGH RUN: for refining the model by eye, not for acceptance; the file is refused as a final file. ' if a.size == 'rough' else '') + f'wrote {path}: {json.dumps({k: run[k] for k in ("status", "paths", "seed", "level2_draws", "unfilled_paths")})}; arm {label["arm"]}, points {label.get("points", "legacy")}, failed {len(failed)}' + asm.left_out(outs))

def main(argv=None):
    p = argparse.ArgumentParser()
    p.add_argument('--size', choices=(*SIZES, *SIZE_ALIASES), default='full'); p.add_argument('--paths', type=int); p.add_argument('--o1e-draws', type=int); p.add_argument('--workers', type=int, default=1)
    p.add_argument('--point', action='append', choices=list(POINTS)); p.add_argument('--seed', type=int, default=SEED); p.add_argument('--out', required=True); p.add_argument('--final', action='store_true')
    p.add_argument('--arm', choices=('household', 'legacy'), default='household'); p.add_argument('--parts'); p.add_argument('--fund', choices=fs.MODES, default='off'); p.add_argument('--grid-point', help='the schedule under --fund waterfall: TAU_0,TAU_M,K_LN,RATIO, a point of the lever grid (--point already names the household scenario point)'); p.add_argument('--replacement', default='', help='the replacement rule, on: the phase-two taxes\' receipts lines, comma separated (needs --fund waterfall)')
    p.add_argument('--fixed-gains', action='store_true', help='the comparator "no refunds": fixed class gains, no market paths (the household headline carries market risk by default, 221c)'); p.add_argument('--unit'); p.add_argument('--lever', action='append', metavar='NAME=VALUE', help='override a top-level key of levers.json for this run only (repeatable; the file records it in run.overrides and is never final)'); p.add_argument('--plan-file'); p.add_argument('--merge', metavar='DIR'); p.add_argument('--batch', type=int, default=25); p.add_argument('--run-date')
    a = p.parse_args(argv); print(f'--size {a.size} is deprecated: use --size {SIZE_ALIASES[a.size]} (--final is the release flag, still refused)', file=sys.stderr) if a.size in SIZE_ALIASES else None; a.parts = ('level1,map' if a.size == 'rough' else ','.join(PARTS)) if a.parts is None else a.parts; ps = a.parts.split(',')
    if set(ps) - set(PARTS) or 'map' not in ps: p.error(f'--parts: a comma list from {",".join(PARTS)} that includes map (every part reads its schedules), found {a.parts!r}')
    if a.final or (a.size == 'rough' and a.arm == 'legacy'): sys.exit('--final is refused: it waits for the every-test rule (brief 057 block 3)' if a.final else 'rough is for the household arm: the legacy arm reads the path draws and 20 paths is noise (190c)')
    if a.unit and a.merge: p.error('--unit and --merge are different runs')
    g = setup(a)
    if a.unit:
        try: u = parse_unit(a.unit)
        except ValueError as exc: p.error(str(exc))
        if (u['kind'] == 'plan') == bool(a.plan_file): p.error('--plan-file is the partial of the plan, and every unit but the plan needs it')
        t0 = time.time(); plan_raw = Path(a.plan_file).read_bytes() if a.plan_file else None
        raw = plan_unit(g, a) if u['kind'] == 'plan' else (point_unit if u['kind'] == 'point' else o1e_unit)(g, a, plan_raw, u)
        name = sp.uid(sp.loads(raw)['header']).replace(':', '_'); Path(a.out).mkdir(parents=True, exist_ok=True); (Path(a.out) / f'{name}.json').write_bytes(raw)
        cpu = next((l.split(':', 1)[1].strip() for l in open('/proc/cpuinfo') if l.startswith('model name')), 'unknown') if os.path.exists('/proc/cpuinfo') else 'unknown'
        (Path(a.out) / f'{name}.meta.json').write_text(json.dumps(dict(unit=name, seconds=round(time.time() - t0, 1), workers=a.workers, cpu=cpu, cores=os.cpu_count()), sort_keys=True) + '\n'); print(f'wrote {name}.json')
        return
    if a.merge:
        try: return merge([(f.name, f.read_bytes()) for f in sorted(Path(a.merge).glob('*.json')) if not f.name.endswith('.meta.json')], g, a)
        except sp.SplitError as exc: sys.exit(f'merge refused: {exc}')   # nothing is written, nothing repaired
    files = [('plan', plan_unit(g, a))]   # the unsplit run is the split run in one process: plan, the units in the canonical order, merge
    for k in sp.expected(sp.loads(files[0][1])['header'])[1:]:
        u = parse_unit(k); files.append((k, (point_unit if u['kind'] == 'point' else o1e_unit)(g, a, files[0][1], u)))
    merge(files, g, a)

if __name__ == '__main__':
    main()
