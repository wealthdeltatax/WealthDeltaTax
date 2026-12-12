"""382c S1/S2: archetypes, leading indicators and proposed tiers from the features csv.
Reads data/features_*.csv (written by run.py); writes tables/*.csv and report.md. No model run.
Every rule below is a proposal read off the data; none is a chosen threshold."""
import sys
from pathlib import Path
import numpy as np
import pandas as pd

H = Path(__file__).parent
T = H / 'tables'
HORIZON, EARLY, HOLE = 300, 100, 100
ARCH = ['never breach', 'early collapse', 'breach and recover', 'late slow drain', 'long persistent hole']
SIGS = ['rw30', 'rw20', 'rw10', 'rw5', 'lr50', 'lr25', 'cov90', 'cov50']
SEV = [(0, 5, 'S0: under 5%'), (5, 10, 'S1: 5 to 10%'), (10, 20, 'S2: 10 to 20%'), (20, 1e9, 'S3: 20% or more')]
PER = [(1, 10, 'P1: 1 to 9 years'), (10, 50, 'P2: 10 to 49'), (50, 100, 'P3: 50 to 99'), (100, 1e9, 'P4: 100 or more')]
RUN = [(30, 1e9, 'R0: 30 or more'), (20, 30, 'R1: 20 to 30'), (10, 20, 'R2: 10 to 20'), (5, 10, 'R3: 5 to 10'), (0, 5, 'R4: under 5')]


def classify(d):
    a = pd.Series('late slow drain', index=d.index)
    a[d.spell >= HOLE] = 'long persistent hole'
    a[d.fin10 == 0] = 'breach and recover'
    a[d.fb.between(1, EARLY)] = 'early collapse'
    a[d.nb == 0] = 'never breach'
    return a


def q(s, p):
    return float(np.percentile(s, p)) if len(s) else float('nan')


def archetypes(d):
    rows = []
    for k in ARCH:
        g = d[d.arch == k]
        r = {'archetype': k, 'paths': len(g), 'share_pct': 100 * len(g) / len(d)}
        if len(g):
            for c, n in [('L10', 'L_falls_10pct'), ('fb', 'first_breach'), ('Lpk_year', 'L_peak_year')]:
                r[n + '_median'] = q(g[c][g[c] > 0], 50)
            for t in (30, 20, 10, 5):
                f = g[f'rw{t}_50']
                r[f'rw{t}_median'] = q(f[f > 0], 50)
                r[f'rw{t}_share_pct'] = 100 * (f > 0).mean()
            if k != 'never breach':
                r['gap_at_first_breach_median'] = q(g.gapfb, 50)
                r['maxgap_median'] = q(g.maxgap, 50)
                r['maxgap_p90'] = q(g.maxgap, 90)
                r['spell_median'] = q(g.spell, 50)
                r['spell_p90'] = q(g.spell, 90)
        rows.append(r)
    return pd.DataFrame(rows)


def indicators(d):
    never, grp = d[d.nb == 0], d[d.arch.isin(['late slow drain', 'long persistent hole'])]
    grp = grp[grp.fb > EARLY]
    rows = []
    for s in SIGS:
        for yr in ('50', '1'):
            c = f'{s}_{yr}'
            f = grp[c]
            ok = grp[(f > 0) & (f < grp.fb)]
            lead = ok.fb - ok[c]
            fa = never[c] > 0
            rows.append({'signal': s, 'read_from_year': int(yr), 'group_paths': len(grp), 'fires_before_breach': len(ok),
                         'fires_pct': 100 * len(ok) / len(grp), 'lead_p10': q(lead, 10), 'lead_median': q(lead, 50), 'lead_p90': q(lead, 90),
                         'never_paths': len(never), 'false_alarm_paths': int(fa.sum()), 'false_alarm_pct': 100 * fa.mean()})
    return pd.DataFrame(rows)


def tier(v, bands):
    for lo, hi, n in bands:
        if lo <= v < hi:
            return n
    return None


def tiers(d, name, col, bands, pool):
    rows = []
    for lo, hi, n in bands:
        g = pool[(pool[col] >= lo) & (pool[col] < hi)]
        rows.append({'axis': name, 'tier': n, 'paths': len(g), 'share_of_all_pct': 100 * len(g) / len(d),
                     'old_fund_flag_1e-9_pct': 100 * (g.fb9 > 0).mean() if len(g) else float('nan'),
                     'old_never_finishes_pct': 100 * (g.nine == 0).mean() if len(g) else float('nan'),
                     'old_never_finishes_six_pct': 100 * (g.six == 0).mean() if len(g) else float('nan')})
    return rows


def definitions(d):
    br = d[d.nb > 0]
    rows = tiers(d, 'severity: maximum gap, % of GDP', 'maxgap', SEV, br)
    rows += tiers(d, 'persistence: years in breach', 'nb', PER, br)
    rows += tiers(d, 'runway: lowest runway reached from year 50', 'minrw50', RUN, d)
    return pd.DataFrame(rows)


def old_markers(d):
    rows = []
    for k in ARCH:
        g = d[d.arch == k]
        rows.append({'archetype': k, 'paths': len(g), 'fund_flag_1e-9_pct': 100 * (g.fb9 > 0).mean() if len(g) else 0.0,
                     'breach_1e-4_pct': 100 * (g.nb > 0).mean() if len(g) else 0.0,
                     'never_finishes_pct': 100 * (g.nine == 0).mean() if len(g) else 0.0,
                     'never_finishes_six_pct': 100 * (g.six == 0).mean() if len(g) else 0.0})
    return pd.DataFrame(rows)


def grid():
    rows = []
    for s in 'ab':
        f = H / 'data' / f'features_grid_{s}.csv'
        if not f.exists():
            continue
        g = pd.read_csv(f)
        g['arch'] = classify(g)
        for (x, lv), h in g.groupby(['x', 'levy']):
            r = {'situation': s, 'x': x, 'levy': lv, 'paths': len(h)}
            r.update({k.replace(' ', '_') + '_pct': 100 * (h.arch == k).mean() for k in ARCH})
            r['maxgap_median_of_breaching'] = q(h.maxgap[h.nb > 0], 50)
            rows.append(r)
    return pd.DataFrame(rows)


def md(df, fmt='{:.1f}'):
    c = list(df.columns)
    out = ['| ' + ' | '.join(c) + ' |', '|' + '---|' * len(c)]
    for _, r in df.iterrows():
        out.append('| ' + ' | '.join(fmt.format(v) if isinstance(v, float) else str(v) for v in r) + ' |')
    return '\n'.join(out)


def main():
    T.mkdir(exist_ok=True)
    parts = {}
    for s in 'ab':
        d = pd.read_csv(H / 'data' / f'features_point_{s}.csv')
        d['arch'] = classify(d)
        assert d.arch.notna().all() and abs(d.arch.value_counts(normalize=True).sum() - 1) < 1e-12 and len(d) == 10000
        for n, df in [('archetypes', archetypes(d)), ('indicators', indicators(d)), ('definitions', definitions(d)), ('old_markers', old_markers(d))]:
            df.to_csv(T / f'{n}_{s}.csv', index=False, float_format='%.4g')
            parts[(n, s)] = df
    g = grid()
    g.to_csv(T / 'grid_archetype_shares.csv', index=False, float_format='%.4g')
    parts[('grid', '')] = g
    write_report(parts)


def write_report(p):
    L = ['# What a failure looks like, defined from run 8 (brief 382c, S1 and S2)', '',
         'Point of run 8: x 10, levy N1, seed 20261118, 10,000 paths, horizon 300 years. Situation a = baseline; b = the second situation of 288c. '
         'Breach = unmet replaced revenue above 0.01% of GDP in a year (288c materiality tier). Tables: `tables/*.csv`; rules: `analyse.py`. '
         'Every threshold below is a **proposal with its evidence**; none is chosen.', '',
         '## Archetype rules (exclusive, in this order)', '',
         '1. never breach: no breach year. 2. early collapse: first breach in year 100 or earlier. 3. breach and recover: breaches, none in the last 10 years. '
         '4. long persistent hole: still in breach at the end, longest spell 100 years or more. 5. late slow drain: still in breach at the end, first breach after year 100, spell under 100 years.', '',
         'Archetypes 4 and 5 share one mechanism (L drains over about 130 years, then cash falls short and stays short); they differ only in how long the spell lasted before the horizon ended, so the split is a horizon effect, not a different path type. '
         'The 300-year horizon censors every spell that starts late.', '']
    L += ['## Findings (point of run 8; figures from the tables below)', '',
          '- Situation a: 84.1% never breach, 15.9% breach. Of the breaching paths almost all (1,432 of 1,586) breach after year 100 and are still in breach at year 300; only 3 breach by year 100 and 151 recover. Situation b: 99.1% never breach, 0.8% breach and recover (spell median 2 years), 6 paths end in breach, none collapse early.',
          '- The typical path to a breach is one slow drain: L peaks around year 100 to 120 and is 10% below its peak by year 13 to 16, the runway drops under 30 about 36 years before the first breach, under 20 about 23, under 10 about 10 and under 5 about 4 (median, situation a).',
          '- Runway under 30, 20, 10 and 5 years, read from year 50, fires before the breach on all 1,432 late-breach paths; the false-alarm shares among never-breach paths are 2.9%, 1.0%, 0.2% and 0.1%. L against its target fires only 1 to 2 years ahead, and cash against cost fires on every path, so neither is a usable warning as defined.',
          '- The old flags do not grade a breach: the fund flag at 1e-9 catches every breach path and 0.8% of never-breach paths in a, so it is a near copy of the breach; the "never finishes" marker mixes the two (it is 12% of 1 to 9 year breaches, 49% of 10 to 49 year ones and 95% to 100% of those of 50 years or more).',
          '- Runway tier R4 (under 5 years) includes paths where L has reached 0 (runway 0); it is the breach in another unit, not an earlier warning.', '']
    for s, t in (('a', 'Situation a'), ('b', 'Situation b')):
        L += [f'## {t}: archetypes (S1, part 1)', '', 'Years are model years; medians over the paths in the group that reach the event. `rw` = runway = L at the start of the year over the structural gap (D minus cash paid), read from year 50. Shares sum to 100%.', '',
              md(p[('archetypes', s)]), '']
    for s, t in (('a', 'Situation a'), ('b', 'Situation b')):
        L += [f'## {t}: leading indicators for the late-drain and long-hole paths (S1, part 2)', '',
              'Group = paths still in breach at the end with first breach after year 100. Lead = first breach year minus the year the signal first fires. A false alarm is a never-breach path where the signal fires at all. '
              '`rw` = runway under 30/20/10/5 years; `lr` = L under 50% or 25% of its target; `cov` = cash under 90% or 50% of the cost D. Read from year 50 or from year 1.', '',
              md(p[('indicators', s)]), '']
    L += ['The cover signals (`cov`) fire on every path from the first years, because cash covers under 90% of D everywhere: they carry no information as defined and are reported only to show that. '
          'The `lr` signals fire about one or two years before the breach, so they are not leading. The runway signals lead by years to decades.', '']
    for s, t in (('a', 'Situation a'), ('b', 'Situation b')):
        L += [f'## {t}: proposed definitions and what the old markers say (S2)', '',
              'Three axes, each a short set of tiers. Cut points are proposals (round numbers near the spread of the breaching paths). Old markers: the fund flag at 1e-9 and "never finishes" (all lines done, or the first six) are listed per tier as shares of the paths in the tier. '
              'Political failure is not recorded in the features and is not compared.', '', md(p[('definitions', s)]), '',
              f'Old markers by archetype ({t}):', '', md(p[('old_markers', s)]), '']
    if len(p[('grid', '')]):
        L += ['## Grid (22 cells, first 1,000 paths each): archetype shares', '', md(p[('grid', '')]), '']
    L += ['## Limits', '', '- 300-year horizon: late breaches have censored spells; the "long hole" and "late drain" split moves with the horizon.',
          '- The grid cells use 1,000 paths; a share of 1% there is 10 paths.',
          '- The old fund flag (1e-9) and the breach (0.01% of GDP) differ in the paths they catch; see the old-markers tables.',
          '- No model setting and no baseline was changed. No definition is applied to a pass-or-fail test (370c).']
    (H / 'report.md').write_text('\n'.join(L) + '\n')


if __name__ == '__main__':
    sys.exit(main())
