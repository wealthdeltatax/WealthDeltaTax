"""554c: which switched setting moves the headline ranges. Each setting on alone (with what it needs) against all off, and left out (with what needs it) from all on.

  python -I results/554c-lien-as-ruled/attribution.py list                  the variant names, as JSON
  python -I results/554c-lien-as-ruled/attribution.py run NAME OUT.json     one variant: quick size, level1 and map; OUT holds its O1 (line M1), O2d (all payers) and O3 cells
  python -I results/554c-lien-as-ruled/attribution.py table DIR             every OUT.json in DIR, as markdown: the S_high figures the guru named, then every cell
"""
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).parents[2]
ON = dict(route_d_timing='reset', route_d_resets='soft5', death_waiver='any', settlement_floor='on', lien_refunds='on', lien_refunds_routes='on', estate_refund='on', refund_form='units',
          refund_start='low', refund_cap_shares='lower', lien_falls_pension='on', lien_rate_fund='on')
OFF = dict(route_d_timing='annual', route_d_resets='death', death_waiver='none', settlement_floor='off', lien_refunds='off', lien_refunds_routes='off', estate_refund='off', refund_form='today',
           refund_start='entry', refund_cap_shares='received', lien_falls_pension='off', lien_rate_fund='off')
NEEDS = dict(route_d_resets=['route_d_timing'], lien_refunds_routes=['lien_refunds'], refund_start=['refund_form'], refund_cap_shares=['refund_form'])


def variants():
    out = {'off': [], 'all': list(ON)}
    for k in ON:
        out[f'only-{k}'] = [*NEEDS.get(k, []), k]
        out[f'without-{k}'] = [x for x in ON if x != k and k not in NEEDS.get(x, [])]
    return out


def keep(oid, c):
    return (oid != 'O1' or c.get('line') == 'M1') and (oid != 'O2d' or c.get('by', {}).get('wealth_band') == 'overall')


def run(name, out):
    on = variants()[name]
    args = [a for k in ON for a in ('--lever', f'{k}={ON[k] if k in on else OFF[k]}')]
    call = "import sys; sys.path.insert(0, 'model'); from model_v3 import run; run.main(sys.argv[1:])"
    r = subprocess.run([sys.executable, '-I', '-c', call, '--size', 'quick', '--parts', 'level1,map', '--workers', '4', '--out', 'attr-out', *args], cwd=ROOT, capture_output=True, text=True)
    print(r.stdout[-3000:], r.stderr[-3000:])
    res = dict(name=name, on=on)
    if r.returncode:
        res['error'] = (r.stderr.strip().splitlines() or ['no output'])[-1]
    else:
        full = json.loads((ROOT / 'attr-out' / 'outputs.json').read_text())
        doc, res['failed'] = full['outputs'], full['run']['arm']['failed']   # a point that failed is out of every range
        res['cells'] = {f'{o} {c["schedule"]} {c["horizon"]}': [c.get('p10'), c.get('p90')] for o in ('O1', 'O2d', 'O3') for c in doc[o]['cells'] if keep(o, c)}
    Path(out).write_text(json.dumps(res))


def table(d):
    got = {j['name']: j for j in (json.loads(p.read_text()) for p in Path(d).rglob('*.json'))}
    fmt = lambda x: f'{x:.2f}' if isinstance(x, (int, float)) else str(x)
    named = [('O1 S_high long', 'net revenue'), ('O2d S_high long', 'burden with death'), ('O3 S_high single', 'lifetime rate')]
    print('## S_high, the top (p90) of each range\n\n| variant | ' + ' | '.join(f'{n} ({k})' for k, n in named) + ' |\n|---|' + '---|' * len(named))
    for n in variants():
        j = got.get(n)
        if j is None or 'error' in j:
            print(f'| {n} | ' + ('no result' if j is None else j['error'].replace('|', '/')) + ' |' * len(named))
        else:
            print(f'| {n} | ' + ' | '.join(fmt(j['cells'][k][1]) for k, _ in named) + ' |')
    print('\n## Every cell, p10 / p90\n\n| cell | ' + ' | '.join(got) + ' |\n|---|' + '---|' * len(got))
    for k in next(j for j in got.values() if 'cells' in j)['cells']:
        print(f'| {k} | ' + ' | '.join(' / '.join(map(fmt, j['cells'][k])) if 'cells' in j else 'error' for j in got.values()) + ' |')


if __name__ == '__main__':
    cmd, *a = sys.argv[1:]
    print(json.dumps(list(variants()))) if cmd == 'list' else run(*a) if cmd == 'run' else table(*a)
