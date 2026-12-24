"""272c tables from `results.json` (no model run). Run from the repo root:  python -I results/272c-stall-detector/tables.py [DIR]
Writes under DIR: table_all.csv (one row per run), detectors.csv (one row per detector: false alarms in the none scenario, detection delay and miss rate in A1 to A4, fund failure, years to complete the six, reversals; means over the four growth-x cells at 200 paths),
tradeoff.csv (false-alarm share against fund failure, the efficient detectors flagged), stage2.csv (the references and the two best at 1,000 paths), tables.md."""
import sys, json, csv
import numpy as np

D = sys.argv[1] if len(sys.argv) > 1 else 'results/272c-stall-detector'
d = json.load(open(f'{D}/results.json'))
R, Z = d['results'], 1.959964
LAB = d['reinvestment']['labels']
mean = lambda v: float(np.mean(v)) if len(v) else None
rd = lambda v, n=3: None if v is None else round(v, n)


def wilson(p, n):
    den = 1 + Z * Z / n
    c = (p + Z * Z / (2 * n)) / den
    h = Z * np.sqrt(p * (1 - p) / n + Z * Z / (4 * n * n)) / den
    return round(c - h, 4), round(c + h, 4)


rows = []
for k, r in sorted(R.items()):
    m, q = r['measures'], r['measures']['detection']
    lo, hi = wilson(m['political_success'], r['paths'])
    rows.append(dict(case=r['case'], code=r['code'], growth=LAB[str(r['code'])], x=r['x'], scenario=r['adv'], paths=r['paths'], success=rd(m['political_success'], 4), success_lo=lo, success_hi=hi, fund_failure_pct=round(100 * m['fund_failure_share'], 2),
                     fired_share=rd(q['fired_share']), active_path_year_share=rd(q['active_path_year_share']), active_year100_share=rd(q['active_year100_share']),
                     already_on_at_start=rd(q.get('already_on_at_start_share')), missed_share=rd(q.get('missed_share')), missed_share_of_not_already_on=rd(q.get('missed_share_of_not_already_on')), delay_median_of_fresh=rd(q['delay_years_of_fresh'][1], 1) if q.get('delay_years_of_fresh') else None,
                     phi6_y30=rd(m['phi6_year_mean']['30']), phi6_y50=rd(m['phi6_year_mean']['50']), years_to_complete_six_med=rd(m['years_to_complete_six'][1], 1), six_complete_share=rd(m['six_complete_share']), reversals_per_path=rd(m['reversals_per_path_mean']),
                     held_share_paths=rd(m['rule_state']['held_share_paths']), forced_pause_share_paths=rd(m['rule_state']['forced_pause_share_paths']), L_zero_from_year30=rd(m['graceful']['share_L_zero_from_year30'])))
with open(f'{D}/table_all.csv', 'w', newline='') as fh:
    w = csv.DictWriter(fh, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
small = [r for r in rows if r['paths'] == d['paths_small']]
dets = []
for name in list(d['refs']) + list(d['detectors']):
    rs = [r for r in small if r['case'] == name]
    none = [r for r in rs if r['scenario'] == 'none']
    st = [r for r in rs if r['scenario'] != 'none']
    row = dict(detector=name, family=name.split('_')[0] if name[0] == 'D' and name != 'D0_S1G1' else ('256c S1G1' if name == 'D0_S1G1' else name),
               false_alarm_share_ever_fired=rd(mean([r['fired_share'] for r in none])), false_alarm_active_path_year_share=rd(mean([r['active_path_year_share'] for r in none])), fund_failure_pct_none=rd(mean([r['fund_failure_pct'] for r in none]), 2),
               fund_failure_pct_stall_mean=rd(mean([r['fund_failure_pct'] for r in st]), 2), success_none=rd(mean([r['success'] for r in none])), success_stall_mean=rd(mean([r['success'] for r in st])),
               years_to_complete_six_none=rd(mean([r['years_to_complete_six_med'] for r in none if r['years_to_complete_six_med'] is not None]), 1), phi6_y30_none=rd(mean([r['phi6_y30'] for r in none])), reversals_none=rd(mean([r['reversals_per_path'] for r in none])),
               L_zero_from_year30_stall_mean=rd(mean([r['L_zero_from_year30'] for r in st])))
    for a in ('A1', 'A2', 'A3', 'A4'):
        v = [r for r in st if r['scenario'] == a]
        row[f'{a}_fund_failure_pct'] = rd(mean([r['fund_failure_pct'] for r in v]), 2)
        row[f'{a}_missed_share'] = rd(mean([r['missed_share'] for r in v if r['missed_share'] is not None]))
        dl = [r['delay_median_of_fresh'] for r in v if r['delay_median_of_fresh'] is not None]
        row[f'{a}_delay_years_median'] = rd(mean(dl), 1) if dl else None
        row[f'{a}_already_on_share'] = rd(mean([r['already_on_at_start'] for r in v if r['already_on_at_start'] is not None]))
    dets.append(row)
with open(f'{D}/detectors.csv', 'w', newline='') as fh:
    w = csv.DictWriter(fh, fieldnames=list(dets[0])); w.writeheader(); w.writerows(dets)
cand = [r for r in dets if r['detector'] not in ('P0', 'G1')]
for r in cand:                                                                      # efficient: no other detector has both lower false alarms (active share) and lower fund failure
    r['efficient'] = not any(o is not r and o['false_alarm_active_path_year_share'] <= r['false_alarm_active_path_year_share'] and o['fund_failure_pct_stall_mean'] <= r['fund_failure_pct_stall_mean']
                             and (o['false_alarm_active_path_year_share'] < r['false_alarm_active_path_year_share'] or o['fund_failure_pct_stall_mean'] < r['fund_failure_pct_stall_mean']) for o in cand)
tr = sorted(cand, key=lambda r: (r['false_alarm_active_path_year_share'], r['fund_failure_pct_stall_mean']))
with open(f'{D}/tradeoff.csv', 'w', newline='') as fh:
    w = csv.writer(fh); w.writerow(['detector', 'false_alarm_share_ever_fired', 'false_alarm_active_path_year_share', 'fund_failure_pct_stall_mean', 'years_to_complete_six_none', 'efficient'])
    for r in tr:
        w.writerow([r['detector'], r['false_alarm_share_ever_fired'], r['false_alarm_active_path_year_share'], r['fund_failure_pct_stall_mean'], r['years_to_complete_six_none'], r['efficient']])
big = [r for r in rows if r['paths'] == d['paths_big']]
if big:
    with open(f'{D}/stage2.csv', 'w', newline='') as fh:
        w = csv.DictWriter(fh, fieldnames=list(big[0])); w.writeheader(); w.writerows(big)
L = ['# 272c stall-detector tables (generated by tables.py; do not edit)', '', f"Commit `{d['commit']}`; {d['paths_small']} paths (sweep) and {d['paths_big']} paths (stage 2: references and the two best, `{', '.join(d['best_two'])}`); seed {d['seed']}. Reinvestment: " + '; '.join(f"code {c} = {LAB[c]}, s = {v:.2f}%" for c, v in d['reinvestment']['s_pct'].items()) + '.', '',
     f"Checks: {json.dumps(d['checks'])}", '', 'Files: `detectors.csv` (one row per detector), `tradeoff.csv`, `table_all.csv`, `stage2.csv`.', '', '## Efficient detectors (no other has both a lower active share and lower fund failure)', '',
     '| detector | false alarm: ever fired | false alarm: share of path-years on | fund failure % (A1 to A4) | years to complete six (none) |', '|---|--:|--:|--:|--:|']
for r in tr:
    if r['efficient']:
        L.append(f"| {r['detector']} | {r['false_alarm_share_ever_fired']} | {r['false_alarm_active_path_year_share']} | {r['fund_failure_pct_stall_mean']} | {r['years_to_complete_six_none']} |")
open(f'{D}/tables.md', 'w').write('\n'.join(L) + '\n')
print(len(rows), 'rows', len(dets), 'detectors')
