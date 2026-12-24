"""304c: tables of the government funding the fund's running cost. Run from the repo root: python -I results/304c-fund-cost-government/tables.py DIR
Reads run.py's output in DIR (runs.jsonl, meta.json); writes tables.md. Shares are of paths (n paths a case); money is pounds billions, real, median over paths."""
import sys, json

D = sys.argv[1]
M = json.load(open(f'{D}/meta.json'))
R = [json.loads(l) for l in open(f'{D}/runs.jsonl')]
n = M['paths']
pct = lambda k, row: f"{100 * row[k] / row['n']:.1f}"
fmt = lambda v, d=1: 'n/a' if v is None else f'{v:.{d}f}'
LV = {'constant': 'constant levy 2.82%', 'K0.00': 'tranche levy, K = 0'}
rules = list(M['rules'])
lab = {'own': 'own (today)', 'none': 'grant 0 (claim all)', 'g50_Y10': 'g 0.5, Y 10', 'g50_Y20': 'g 0.5, Y 20', 'g100_Y10': 'g 1, Y 10', 'g100_Y20': 'g 1, Y 20'}
md = ['# 304c: government funds the fund\'s running cost', '',
      f"Study run: brief 304c, commit `{M['commit']}`, 268c council, scenario none, seed {M['seed']}, {n} paths a case. Pace: constant levy x {M['levies']['constant']['a']} (a) and {M['levies']['constant']['b']} (b); tranche K = 0 x {M['levies']['K0.00']['a']} and {M['levies']['K0.00']['b']} (301c's early-check points). "
      "Rules: `own` the fund pays its running cost; `government` the grant g of the cost for Y years, then 0, and a claim on government's receipts for what cash and L cannot meet. g 0 and Y 0 are one rule (grant 0), shown as `grant 0`; "
      "the same as gov_cooperates false.", '']
md += ['## Fund failure, old and new definition (percent of paths)', '', 'Old: a refund or the running cost unpaid. New: a refund unpaid (the running cost is never unpaid under `government`).', '',
       '| levy | situation | rule | old definition | new definition | of which cost unpaid | political failure |', '|---|---|---|---:|---:|---:|---:|']
for r in R:
    md.append(f"| {LV[r['levy']]} | {r['sit']} | {lab[r['rule']]} | {pct('fail_old', r)} | {pct('fail_refund', r)} | {pct('fail_cost', r)} | {pct('political', r)} |")
md += ['', '## The claim', '', '| levy | situation | rule | paths with a claim (%) | first claim year (median) | years of claim (median) | most years of claim |', '|---|---|---|---:|---:|---:|---:|']
for r in R:
    if r['rule'] != 'own':
        md.append(f"| {LV[r['levy']]} | {r['sit']} | {lab[r['rule']]} | {pct('claim_paths', r)} | {fmt(r['claim_first_year_median'], 0)} | {fmt(r['claim_years_median'], 0)} | {r['claim_years_max']} |")
md += ['', '## Reliance on government by decade (grant plus claim; median over paths)', '',
       'Support as a share of the running cost, and as a share of the year\'s net WDT take (decade sums), the share of the support that is the claim, and the paths with a claim in the decade.', '']
for lv in LV:
    for sit in ('a', 'b'):
        for ru in rules:
            if ru == 'own':
                continue
            row = next(r for r in R if (r['levy'], r['sit'], r['rule']) == (lv, sit, ru))
            md += [f"**{LV[lv]}, situation {sit}, {lab[ru]}**", '', '| years | cost £bn | grant £bn | claim £bn | net WDT take £bn | support / cost % | support / take % | claim / support % | paths with a claim |', '|---|---:|---:|---:|---:|---:|---:|---:|---:|']
            for d in row['decades']:
                md.append(f"| {d['years']} | {fmt(d['cost_bn'], 2)} | {fmt(d['grant_bn'], 2)} | {fmt(d['claim_bn'], 2)} | {fmt(d['take_bn'], 1)} | {fmt(None if d['support_share_of_cost'] is None else 100 * d['support_share_of_cost'])} | "
                          f"{fmt(None if d['support_share_of_take'] is None else 100 * d['support_share_of_take'], 2)} | {fmt(None if d['claim_share_of_support'] is None else 100 * d['claim_share_of_support'])} | {d['paths_with_claim']} |")
            md.append('')
md += ['## Checks', '', '| levy | situation | rule | largest unpaid running cost (£bn) | largest gap of grant + claim + fund-paid against the cost (£bn) |', '|---|---|---|---:|---:|']
for r in R:
    md.append(f"| {LV[r['levy']]} | {r['sit']} | {lab[r['rule']]} | {r['checks']['max_cost_unpaid']:.3e} | {r['checks']['max_identity_gap']:.3e} |")
md += ['', 'Limits: the grant and the claim are recorded and not netted from M1; a claim is made only for the part of the year\'s cost cash and L cannot meet; the study does not test refunds backed by government (out of scope).']
open(f'{D}/tables.md', 'w').write('\n'.join(md) + '\n')
print('\n'.join(md))
