"""400c: the rules the fresh seeds re-score, picked from the search-seed cells (design and refinement). Reads two committed csv files and writes data/fresh_rules.csv; runs no model.
Picked: the reference points (the unreactive baseline and the pace-only council at x 10, 20, 34, 50, 70), then, among the rules with a breach share at or under 5% in every one of the 14 cells and the six replaced within 60 years
(mean over a situation's cells of the median from launch, the worse situation), the 3 fastest and then farthest-point picks over (years, x, end, k_ln, tau_0, cap, path) until 36 rules."""
import csv, math

KEYS = ['council', 'x', 'end', 'k_ln', 'lag', 'path', 'tau_0', 'tau_m', 'family', 'cap', 'levels', 'bands', 'ewma', 'dwell', 'step', 'dead', 'rate_control']
D = 'results/400c-council-search/data/'
TOTAL, FASTEST = 36, 3


def norm(k, v):
    if k in ('council', 'path', 'family', 'bands', 'rate_control') or v == 'off':
        return v
    return f'{float(v):g}'


rules = {}
for name in ('design_cells.csv', 'refine_cells.csv'):
    with open(D + name, newline='') as fh:
        for row in csv.DictReader(fh):
            rules.setdefault(tuple(norm(k, row[k]) for k in KEYS), {})[(row['situation'], row['scenario'])] = row


def figures(cells):
    by = {s: [c for (sit, _), c in cells.items() if sit == s] for s in 'ab'}
    return (max(float(c['breach_pct']) for c in cells.values()), max(sum(float(c['six_median']) for c in v) / len(v) for v in by.values()))


def point(k, years):
    r = dict(zip(KEYS, k))
    cap = 6.0 if r['cap'] == 'off' else float(r['cap'])
    path = 0.0 if r['path'] == 'fixed' else 0.25 + 0.75 * (float(r['path'][4:]) - 20) / 180
    return (math.log(years / 10) / math.log(6), (float(r['x']) - 10) / 60, math.log(float(r['end']) / 75000) / math.log(8), math.log(float(r['k_ln']) / 0.5) / math.log(8), (float(r['tau_0']) - 0.04) / 0.08, (cap - 1) / 5, path)


def is_ref(k):
    r = dict(zip(KEYS, k))
    base = dict(end='150000', k_ln='1', lag='1', path='fixed', tau_0='0.04', cap='off', bands='10-30', ewma='1', levels='5', dwell='0', step='off', dead='0', rate_control='off', family='logistic_ln', tau_m='0.9')
    return r['x'] in ('10', '20', '34', '50', '70') and all(r[a] == b for a, b in base.items())


refs = sorted(k for k in rules if is_ref(k))
feasible = {}
for k, cells in rules.items():
    if len(cells) == 14 and k not in refs and k[0] == 'on':
        worst, years = figures(cells)
        if worst <= 5.0 and years <= 60.0:
            feasible[k] = years
picked = sorted(feasible, key=lambda k: (feasible[k], k))[:FASTEST]
pts = {k: point(k, y) for k, y in feasible.items()}
have = [point(k, figures(rules[k])[1]) for k in refs if k[0] == 'on' and figures(rules[k])[1] <= 60.0] + [pts[k] for k in picked]
while len(refs) + len(picked) < TOTAL and len(picked) < len(feasible):
    best = max((k for k in feasible if k not in picked), key=lambda k: (min(math.dist(pts[k], h) for h in have), k))
    picked.append(best)
    have.append(pts[best])
with open(D + 'fresh_rules.csv', 'w', newline='\n') as fh:
    w = csv.writer(fh, lineterminator='\n')
    w.writerow(KEYS)
    w.writerows(refs + picked)
print(f'{len(rules)} rules read, {len(feasible)} feasible, {len(refs)} reference points and {len(picked)} picked')
