"""229c: why p and n move no outcome in the 217c screen. Fresh runs through `core_run` (no model change) with the yearly records kept, then paired per-path comparisons.
Points: arm (legacy, household) x x in (2, 5) x case (E0, E1); p 0.5 against 1.0 at n 3; n 0 against 3 at p 0.75; o 20; one schedule, `median_mid`, 200 paths, seed 20261118 (the 217c driver's own setup, imported).
Run from the repo root:  NPY_DISABLE_CPU_FEATURES=X86_V4 python -I results/229c-p-trace/trace.py"""
import sys, json, importlib.util
sys.path.insert(0, 'model'); sys.argv = ['x', '--arm', 'legacy']
spec = importlib.util.spec_from_file_location('sw', 'results/217c-screening/sweep.py'); sw = importlib.util.module_from_spec(spec); spec.loader.exec_module(sw)
from dataclasses import replace
import numpy as np
from model_v3.runner import runner as R, fund_switches as fs

TOL = 1e-9


def run(ctx, th, gr, gd, x, case, n, p, o=20.0):
    rows = {'I-D8o': x / 100.0, 'I-D8l': float(n), 'I-D8s': case, 'I-D8q': p, 'I-D8m': o}
    return R.core_run(replace(ctx, fund=fs.setting('waterfall', sw.TAXES, rows)), th, sw.SPEC, gr, gd, full=True).r


def first(flag):
    """(P,) first 1-based year a (T, P) flag is true, 0 never."""
    return np.where(flag.any(axis=0), flag.argmax(axis=0) + 1, 0)


def rec(r):
    f, rp = r['fund'], r['repl']
    paused = rp['paused'] & rp['started']                       # a pause only counts once the fill is over
    unmet = np.asarray(f['unmet']) > TOL
    L, Lt, A = np.asarray(f['L']), np.asarray(f['Lt']), np.asarray(f['A'])
    started = np.asarray(rp['started'])
    below = started & (L < Lt - TOL)                            # years after the fill with L under its target
    return dict(paused_years=paused.sum(0), first_pause=first(paused), fail=unmet.any(0), first_unmet=first(unmet), unmet_years=unmet.sum(0), unmet_bn=np.asarray(f['unmet']).sum(0),
                n_binds_years=(Lt > 3.0 * A * (1 + 1e-9) + 1e-12).sum(0), Lt_sum=Lt.sum(0), L_sum=L.sum(0), fill=np.asarray(f['fill']), phi_six_end=np.asarray(rp['phi_six'])[-1], phi_six_50=np.asarray(rp['phi_six'])[49],
                T_six_50=np.asarray(rp['T'][('six', 0.5)]), planned_bn=np.asarray(rp['planned']).sum(0), below_years=below.sum(0), refund_unpaid_bn=np.asarray(f['unpaid']).sum(0), start_year=np.asarray(rp['start_year']))


def pair(a, b):
    """Per-path comparison of two records (the same seed and paths)."""
    ch = lambda k: float((a[k] != b[k]).mean())
    return dict(paused_years_differs=ch('paused_years'), first_pause_differs=ch('first_pause'), failure_differs=ch('fail'), first_unmet_differs=ch('first_unmet'), unmet_years_differs=ch('unmet_years'),
                unmet_bn_differs=float((np.abs(a['unmet_bn'] - b['unmet_bn']) > 1e-6).mean()),
                paused_changes_but_failure_not=float(((a['paused_years'] != b['paused_years']) & (a['fail'] == b['fail'])).mean()), failure_changes=float((a['fail'] != b['fail']).mean()),
                n_binds_years_differs=ch('n_binds_years'), Lt_differs=float((np.abs(a['Lt_sum'] - b['Lt_sum']) > 1e-6).mean()), fill_differs=ch('fill'), phi_six_end_differs=float((np.abs(a['phi_six_end'] - b['phi_six_end']) > 1e-9).mean()),
                T_six_50_differs=ch('T_six_50'), first_unmet_shift_mean=float((b['first_unmet'] - a['first_unmet'])[(a['first_unmet'] > 0) & (b['first_unmet'] > 0)].mean()) if ((a['first_unmet'] > 0) & (b['first_unmet'] > 0)).any() else None,
                first_pause_shift_mean=float((b['first_pause'] - a['first_pause'])[(a['first_pause'] > 0) & (b['first_pause'] > 0)].mean()) if ((a['first_pause'] > 0) & (b['first_pause'] > 0)).any() else None,
                first_pause_before_unmet_mean=float((a['first_unmet'] - a['first_pause'])[(a['first_unmet'] > 0) & (a['first_pause'] > 0)].mean()) if ((a['first_unmet'] > 0) & (a['first_pause'] > 0)).any() else None, mean_paused_a=float(a['paused_years'].mean()), mean_paused_b=float(b['paused_years'].mean()), fail_a=float(a['fail'].mean()), fail_b=float(b['fail'].mean()))


if __name__ == '__main__':
    out = {}
    for arm in ('legacy', 'household'):
        ctx, th, gr, gd = sw.setup(arm, 200)
        for x in (2, 5):
            for case in (0, 1):
                R_ = {(n, p): rec(run(ctx, th, gr, gd, x, case, n, p)) for n, p in ((3, 0.5), (3, 0.75), (3, 1.0), (0, 0.75), (1, 0.75))}
                k = f'{arm} x{x} E{case}'
                out[k] = dict(p_0_5_vs_1_0=pair(R_[3, 0.5], R_[3, 1.0]), n_0_vs_3=pair(R_[0, 0.75], R_[3, 0.75]), n_1_vs_3=pair(R_[1, 0.75], R_[3, 0.75]),
                              candidates={f'p={p}': dict(below_years_mean=float(R_[3, p]['below_years'].mean()), refund_unpaid_bn_mean=float(R_[3, p]['refund_unpaid_bn'].mean()), unmet_bn_mean=float(R_[3, p]['unmet_bn'].mean()), paused_years_mean=float(R_[3, p]['paused_years'].mean()),
                                                         phi_six_50_mean=float(R_[3, p]['phi_six_50'].mean()), phi_six_end_mean=float(R_[3, p]['phi_six_end'].mean()), planned_bn_mean=float(R_[3, p]['planned_bn'].mean()),
                                                         first_pause_median=float(np.median(R_[3, p]['first_pause'][R_[3, p]['first_pause'] > 0])) if (R_[3, p]['first_pause'] > 0).any() else None,
                                                         first_unmet_median=float(np.median(R_[3, p]['first_unmet'][R_[3, p]['first_unmet'] > 0])) if (R_[3, p]['first_unmet'] > 0).any() else None) for p in (0.5, 1.0)},
                              n_candidates={f'n={n}': dict(below_years_mean=float(R_[n, 0.75]['below_years'].mean()), n_binds_years_mean=float(R_[n, 0.75]['n_binds_years'].mean()), fill_median=float(np.median(R_[n, 0.75]['fill'])),
                                                           paused_years_mean=float(R_[n, 0.75]['paused_years'].mean())) for n in (0, 1, 3)})
    json.dump(out, open('results/229c-p-trace/trace.json', 'w'), indent=1)
    for k, v in out.items():
        p, n = v['p_0_5_vs_1_0'], v['n_0_vs_3']
        print(f"{k}: p: paused differs {p['paused_years_differs']:.2f}, failure differs {p['failure_differs']:.3f}, first unmet differs {p['first_unmet_differs']:.2f}, unmet_bn differs {p['unmet_bn_differs']:.2f} | n: binds differs {n['n_binds_years_differs']:.2f}, Lt {n['Lt_differs']:.2f}, paused {n['paused_years_differs']:.2f}, fail {n['failure_differs']:.3f}, fill {n['fill_differs']:.2f}")
