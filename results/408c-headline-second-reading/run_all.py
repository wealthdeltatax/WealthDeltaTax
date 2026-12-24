"""Run the five questions of 408c over the stored run 9 files and write `tables/*.csv` and `tables.md`.

    python -I results/408c-headline-second-reading/run_all.py DIR/results-out/headline-results-1000

No model run. The inputs are checked against INPUTS.sha256 first (common.py). The checks at the end tie this reading to run 9's own report (results/292c-headline/run9-report.md);
a failed check exits 1 and prints the numbers.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from common import BRIEF, COMMIT, HERE, RUN_ID, Run9  # noqa: E402
import q1_council, q2_schedule, q3_fund, q4_six, q5_misses  # noqa: E402

SECTIONS = [('Q1. The council\'s remaining slowness, and when failure starts', q1_council), ('Q2. Why the schedule moved breach so much', q2_schedule),
            ('Q3. The fund\'s return against the take', q3_fund), ('Q4. The six near 22 to 25 years', q4_six), ('Q5. The predictions that missed', q5_misses)]


def checks(run, built) -> list[str]:
    """Each returns a failure message or nothing. The expected values are run 9's report's (392c), read from its text."""
    bad = []
    t = {tb.name: tb for _, tbs in built for tb in tbs}
    c = t['q1_council_cells'].df
    pick = lambda sit, x, col: float(c[(c.sit == sit) & (c.x == x)][col].iloc[0])
    for sit, x, want in (('a', 10, 0.73), ('b', 20, 0.53)):                       # run9-report: "highest a 0.73 (x 10), b 0.53 (x 20)"
        got = pick(sit, x, 'breach %')
        if abs(got - want) > 0.005:
            bad.append(f'council lag 1 breach {sit} x {x}: {got:.3f}, report {want}')
    o = t['q5_order3'].df
    if int(o['full order N1>N2>N3>constant'].sum()) != 4 or int(o['N1>N2>N3'].sum()) != 13:   # report: full order in 4 of 14, N1>N2>N3 in 13 of 14
        bad.append(f"levy order: full {int(o['full order N1>N2>N3>constant'].sum())} of 14, N1>N2>N3 {int(o['N1>N2>N3'].sum())} of 14; report 4 and 13")
    if not t['q5_lag'].df['weak order'].all():
        bad.append('lag order not weak in every cell; report: weak in 14 of 14')
    f = t['q4_floors'].df.set_index('x')
    for x in (5, 10, 20, 50, 100):                                                # 100 / x an integer: carry on equals off, and both the step floor
        if not (f.loc[x, 'carry-on floor (re-played)'] == f.loc[x, 'step floor 6 ceil(100/x)'] == f.loc[x, 'carry-off, re-played']):
            bad.append(f'floor at x {x}: carry on {f.loc[x, "carry-on floor (re-played)"]}, step {f.loc[x, "step floor 6 ceil(100/x)"]}')
    if (f['carry-on floor (re-played)'] > f['step floor 6 ceil(100/x)']).any():
        bad.append('a carry-on floor above the step floor')
    worst, late = q3_fund.identity_gap(run)
    if worst > 1e-2 or late > 5e-4:                                               # measured 7.5e-3 (year 20, x 70) and 1.5e-4 from year 100
        bad.append(f'the fund stock identity gap {worst:.2e} (all years), {late:.2e} (year 100 on)')
    a = t['q1_council_cells'].df
    if not ((a['sit'].isin(['a', 'b'])).all() and len(a) == 14):
        bad.append('the council table is not 14 cells')
    return bad


def main() -> int:
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    run = Run9(sys.argv[1], sys.argv[2])
    out = HERE / 'tables'
    out.mkdir(exist_ok=True)
    built = [(title, mod.build(run)) for title, mod in SECTIONS]
    md = [f'# Tables: a second reading of run 9 (brief 408c)', '',
          f'Every table is made by `run_all.py` from the stored files of run {RUN_ID} (brief {BRIEF}, commit {COMMIT}) joined with the six rows of its rerun (run 49251464422, commit 0bfdb0ad; 456 rows), checked against `INPUTS.sha256`; the source of each is under it. '
          'Nothing here is a new model run. Situations a and b are never pooled.', '']
    for title, tbs in built:
        md += [f'## {title}', '']
        for tb in tbs:
            tb.write_csv(out)
            md += [tb.md(), '']
    (HERE / 'tables.md').write_text('\n'.join(md))
    tpl = HERE / 'report_template.md'
    if tpl.exists():                                                              # the report's tables are the tables above, inserted at {{name}}; its prose is written by hand
        import re
        by = {tb.name: tb for _, tbs in built for tb in tbs}
        def fill(m):
            if m.group(1) not in by:
                sys.exit(f'report_template.md names a table that does not exist: {m.group(1)}')
            return by[m.group(1)].md()
        (HERE / 'report.md').write_text(re.sub(r'\{\{(\w+)\}\}', fill, tpl.read_text()))
    bad = checks(run, built)
    if bad:
        print('CHECKS FAILED:\n  ' + '\n  '.join(bad))
        return 1
    print(f'tables written ({sum(len(t) for _, t in built)}); checks passed')
    return 0


if __name__ == '__main__':
    sys.exit(main())
