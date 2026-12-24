"""274c: O7 and OD1 before and after `declaration_runs` takes the run's consumption, verification hazard and Route C share. COMPARISON ONLY: nothing under `model/` changes here.
For each named schedule of the final runs (194c, unchanged by 243c: S_low tau_m 0.5 k_ln 0.5 ratio 1.0; S_central 0.7, 1, 1.0; S_high 0.9, 2, 0.25; tau_0 0.04) the same growth paths go through
  old     `U.declaration_runs` at its defaults: the bare Route C line (c 0, no hazard), what O7 and OD1 computed up to run 5; the legacy arm keeps it (author's ruling 1, 2026-12-05)
  c_lam   HEADLINE, the household arm's O7 and OD1 (ruling 2): an all-Route-C line (share 100%) with c I-D14c and hazard I-D14a; the runner's wiring in out_support.per_path gives exactly this
  new     the whole-holding view, in this file only (ruling 2): the same c and hazard with the Route C share I-D13c (8%), Route A the rest
  cd      the same with the Route C share at C and D together, 25% (the other reading of the share, 267c report section 1); not an output
O7 is [1, mean lower edge, mean upper edge] of the tolerant zone (tolerance 2 points) on the manifest's eight alphas; OD1 is [mean, P10, P90] of M7c and M7d at each of them: out_support's own `_tri`, ALPHA and `U.tolerant_zone`.
Paths: the 217c screening paths (seed 20261118), the first G + 1 years; not the final run's own streams, so the old column is near run 5's cells, not equal to them (`old_run5` holds run 5's cells).
Run from the repo root:  NPY_DISABLE_CPU_FEATURES=X86_V4 python -I results/267c-tolerant-zone/compare_274c.py [--paths 10000] [--out results/267c-tolerant-zone]"""
import sys, json, time, argparse, importlib.util, subprocess, os
sys.path.insert(0, 'model')
ap = argparse.ArgumentParser()
ap.add_argument('--paths', type=int, default=10000)
ap.add_argument('--out', default='results/267c-tolerant-zone')
A = ap.parse_args()
_argv, sys.argv = sys.argv, ['x', '--arm', 'household']
s = importlib.util.spec_from_file_location('sw', 'results/217c-screening/sweep.py')
sw = importlib.util.module_from_spec(s)
sys.modules['sw'] = sw
s.loader.exec_module(sw)
sys.argv = _argv
import numpy as np
from model_v3.core import schedule as sc, support as U
from model_v3.runner import out_support as OS, runner as R

NAMED = {'S_low': dict(tau_0=0.04, tau_m=0.5, k_ln=0.5, ratio=1.0), 'S_central': dict(tau_0=0.04, tau_m=0.7, k_ln=1.0, ratio=1.0), 'S_high': dict(tau_0=0.04, tau_m=0.9, k_ln=2.0, ratio=0.25)}
AL = [a for _, a in OS.ALPHA]
COLS = ('old', 'old_run5', 'c_lam', 'new', 'cd')
NAME = dict(old='old', old_run5='old, run 5', c_lam='headline (c, hazard, share 100%)', new='whole 8% (I-D13c share)', cd='share 25% (C and D)')
RUN5 = 'results/181c-final-run/2026-12-03-run5/outputs.json'


def curve(rate, g, V0, **kw):
    c1, lost = U.declaration_curve(U.declaration_runs(rate, g, V0, AL, **kw), AL)
    lo, hi = U.tolerant_zone(AL, c1)
    return dict(O7=[1.0, float(np.mean(lo)), float(np.mean(hi))], M7c={k: OS._tri(c1[i]).tolist() for i, (k, _) in enumerate(OS.ALPHA)}, M7d={k: OS._tri(lost[i]).tolist() for i, (k, _) in enumerate(OS.ALPHA)})


def run5():
    d = json.load(open(RUN5))['outputs']
    cells = {c['schedule']: c for c in d['O7']['cells']}
    od = {(c['schedule'], c['line'], c['by']['alpha_grid']): [c['point'], c['lo'], c['hi']] for c in d['OD1']['cells']}
    return {s: dict(O7=[1.0, cells[s]['lo'], cells[s]['hi']], M7c={k: od[s, 'M7c', k] for k, _ in OS.ALPHA}, M7d={k: od[s, 'M7d', k] for k, _ in OS.ALPHA}) for s in NAMED}


def main():
    t0 = time.time()
    ctx, th, gr, gd = sw.setup('household', A.paths)
    reg = lambda i: float(ctx.reg[i].central)
    V0, c, lam, q = reg('I-D14h'), th['I-D14c'] / 100, th['I-D14a'] / 100, reg('I-D13c') / 100
    print('setup', f'{time.time() - t0:.0f} s', 'paths', gr.shape, 'V0', V0, 'c', c, 'lam', lam, 'q', q, flush=True)
    out = {}
    for name, spec in NAMED.items():
        b = R.shaped(ctx, th, spec['ratio'])
        rate = sc.rate_function(spec['k_ln'], spec['tau_0'], spec['tau_m'], b.w_min, 'logistic_ln')
        g = gr[:b.G + 1]
        out[name] = dict(spec=spec, w_min=float(b.w_min), G=int(b.G), old=curve(rate, g, V0), new=curve(rate, g, V0, consumption=c, lam_C=lam, v0_share_C=q),
                         c_lam=curve(rate, g, V0, consumption=c, lam_C=lam), cd=curve(rate, g, V0, consumption=c, lam_C=lam, v0_share_C=0.25))
        print(name, 'old', [round(x, 3) for x in out[name]['old']['O7']], 'new', [round(x, 3) for x in out[name]['new']['O7']], flush=True)
    for s in out:
        out[s]['old_run5'] = run5()[s]
    os.makedirs(A.out, exist_ok=True)
    commit = subprocess.run(['git', 'rev-parse', '--short', 'HEAD'], capture_output=True, text=True).stdout.strip()
    json.dump(dict(brief='274c', commit=commit, paths=int(gr.shape[1]), seed=sw.SEED, V0=V0, consumption=c, lam_C=lam, route_c_share=q, alphas=AL, seconds=round(time.time() - t0, 1), schedules=out),
              open(os.path.join(A.out, '274c-comparison.json'), 'w'), indent=1)
    f = lambda v: f'{v[0]:.2f} ({v[1]:.1f} to {v[2]:.1f})'
    md = [f'# 274c: O7 and OD1 before and after the run settings (driver `compare_274c.py`, commit {commit}, {gr.shape[1]} paths, seed {sw.SEED})', '',
          f'old = bare Route C line (c 0, no hazard; the legacy arm); **headline = c {c:g} (I-D14c) and hazard {lam:g} (I-D14a) on an all-Route-C line (what the household arm\'s O7 and OD1 now compute)**; whole 8% = the same with Route C share {q:g} (I-D13c), Route A the rest (not an output); share 25% = C and D together (not an output); V0 {V0:g}. `old_run5` is run 5\'s own cell (10,000 paths of the run\'s streams).', '']
    for s, r in out.items():
        md += [f'## {s} (tau_m {r["spec"]["tau_m"]}, k_ln {r["spec"]["k_ln"]}, ratio {r["spec"]["ratio"]}; w_min {r["w_min"]:.3g})', '', '| O7 | lower edge | upper edge |', '|---|---|---|']
        md += [f'| {NAME[k]} | {r[k]["O7"][1]:.3f} | {r[k]["O7"][2]:.3f} |' for k in COLS]
        for line in ('M7c', 'M7d'):
            md += ['', f'OD1 {line}: mean (P10 to P90), points', '', '| alpha | old | old run 5 | headline | whole 8% | share 25% |', '|---|---|---|---|---|---|']
            md += [f'| {a:g} | ' + ' | '.join(f(r[k][line][kk]) for k in COLS) + ' |' for kk, a in OS.ALPHA]
        md.append('')
    open(os.path.join(A.out, '274c-comparison.md'), 'w').write('\n'.join(md))
    print('done', f'{time.time() - t0:.0f} s', flush=True)


if __name__ == '__main__':
    main()
