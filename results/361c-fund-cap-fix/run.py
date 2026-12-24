"""361c S2: 350c's `replace` cells with the new release `replace_safe` (model-specs/fund-cap.md). Settings only: no new lever beyond 361c S1's `cap_release` value. The driver is 350c's (`results/350c-fund-middle-path/run.py`, loaded and run with its cells replaced), so every basis is 350c's:
the 268c council, household arm, `line_growth: cohort`, `line_anchor: external` (the GDP index plus 1.1% a, 2.1% b), the fixed threshold, `pace_carry` on, `promise_regime` backstop unlimited, tranche levy N by `--net`, `fund_cost: government` share 1 for 20 years, opening reserve 0.5% of year-1 GDP, 200 paths by seeds 20261118 to 20261120, 300 years.
Cells (26): A2 s 3 (the base) and A2 s 6 alone (no cap, the proposal); then `replace_safe`, `replace` (the 360c cliff) and `rebate` at c in {1, 2, 3, 5} x l_bound {off, 2}, all on A2 s 6 with the cap flag off.
Run from the repo root (Actions only):  NPY_DISABLE_CPU_FEATURES=X86_V4 python -I results/361c-fund-cap-fix/run.py --stage a --x 10 --net 1 --workers 4 --out out    (--smoke: 50 paths, one seed, 30 years, three cells)"""
import sys, importlib.util

_s = importlib.util.spec_from_file_location('fmp', 'results/350c-fund-middle-path/run.py')
m = importlib.util.module_from_spec(_s)
sys.modules['fmp'] = m
sys.argv = [sys.argv[0], *[a for a in sys.argv[1:] if a != '--cells'], '--cells', 'all']
_s.loader.exec_module(m)
A2 = lambda s, lb, fc, use: dict(a='A2', s=s, sb=None, lb=lb, cap='off', fc=fc, use=use)
FIX = [A2(3.0, 'off', None, None), A2(6.0, 'off', None, None)] + [A2(6.0, lb, c, u) for u in ('replace_safe', 'replace', 'rebate') for c in (1, 2, 3, 5) for lb in ('off', 2.0)]
m.CELLS = [FIX[1], A2(6.0, 'off', 2, 'replace'), A2(6.0, 'off', 2, 'replace_safe')] if m.ARGS.smoke else FIX
if __name__ == '__main__':
    m.main()
