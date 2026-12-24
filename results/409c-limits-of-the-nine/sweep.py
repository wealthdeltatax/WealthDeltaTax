"""409c S3: the two-phase council against the single-phase council, on 400c's 14 cells (situations a and b x {no shock, crash A1 to A4, the 342c effects bracket up and adverse}, levy N1), scored by 400c's own driver (`results/400c-council-search/run.py`, loaded here, not copied).
A RULE is 400c's rule table (`DEFAULT`: the council on, lag 1, the reference schedule and threshold, no cap) with the pace x and three more keys: `p2_f` (off, or the share of the cap x that a positive level is held to in the second phase), `p2_year` (off, or the year the second phase starts)
and `p2_cover` (off, or the years of replaced revenue D the long reserve must cover for it to start: the lever of S2, `council_control` `phase2_*`). The rules:
  single-phase  x 20, 34, 50, 70                                   (p2 off: the council as it is)
  two-phase     x 34, 50, 70 (the fast phase) x p2_f 0.5, 0.25 x the switch: year 10, 20, 30, or cover 2, 3, 5 years      (36 rules)
Every rule is run on the search seed 20261118 and the two fresh seeds 20261125, 20261201 of 400c (the held-out shock paths: no rule was chosen on them), PATHS paths a cell, 300 years. Nothing is chosen here: every row is a scenario; `report.py` reads the held-out rows.
Usage (Actions only):  NPY_DISABLE_CPU_FEATURES=X86_V4 python -I results/409c-limits-of-the-nine/sweep.py --parts 4 --part 0 --workers 3 --out out     (--smoke: 50 paths, 30 years, two rules a part; --list: the plan, no model)"""
import sys, importlib.util

PATHS = 500


def load(argv):
    old = sys.argv
    sys.argv = argv
    try:
        s = importlib.util.spec_from_file_location('cs400', 'results/400c-council-search/run.py')
        m = importlib.util.module_from_spec(s)
        sys.modules['cs400'] = m
        s.loader.exec_module(m)
    finally:
        sys.argv = old
    return m


def rules(cs):
    d = cs.DEFAULT
    off = dict(p2_f='off', p2_year='off', p2_cover='off')
    out = [dict(d, x=float(x), **off) for x in (20, 34, 50, 70)]
    for x in (34, 50, 70):
        for f in (0.5, 0.25):
            for y in (10, 20, 30):
                out.append(dict(d, x=float(x), p2_f=f, p2_year=y, p2_cover='off'))
            for c in (2.0, 3.0, 5.0):
                out.append(dict(d, x=float(x), p2_f=f, p2_year='off', p2_cover=c))
    return out


def install(cs):
    cs.DEFAULT.update(p2_f='off', p2_year='off', p2_cover='off')                      # three more keys of the rule table (rule ids and the scores read DEFAULT's keys)
    orig = cs.control_of

    def control_of(r):
        c = orig(r)
        if c is not None and r['p2_f'] != 'off':
            c = dict(c, phase2_f=float(r['p2_f']), **({'phase2_year': int(r['p2_year'])} if r['p2_year'] != 'off' else {'phase2_cover': float(r['p2_cover'])}))
        return c
    cs.control_of = control_of
    cs.fresh_rules = lambda: rules(cs)
    cs.SEARCH_N = cs.FRESH_N = 50 if cs.SMOKE else PATHS


def main():
    args = sys.argv[1:]
    cs = load(['x', '--stage', 'fresh', '--rules', 'built-in'] + [a for a in args if a != '--list'] + (['--list'] if '--list' in args else []))
    install(cs)
    cs.main()


if __name__ == '__main__':
    main()
