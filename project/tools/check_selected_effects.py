#!/usr/bin/env python3
"""342c: read the selected-effects sheet, check it, and write the selection file the headline driver takes (--selected).

    python3 project/tools/check_selected_effects.py model-specs/selected-effects-point.md [--emit selected.json]

Checks: every effect lever of model/model_v3/levers.json (the effect_* sizes, not the four constants) has a row; a value is a number within the lever's swept range; each non-zero row has a mechanism, an evidence note and a confidence (high, medium, low);
two non-zero levers in one overlap group need a ruling (keep / split / distinct) naming both. Exit 0 when the sheet passes, 1 when not. An all-zero sheet passes (it is the reference)."""
import json
import re
import sys
from pathlib import Path

GROUPS = {'level': ['effect_level_pct', 'effect_productivity_pct', 'effect_efficiency_pct'], 'growth against level': ['effect_growth_pts', 'effect_level_pct', 'effect_productivity_pct', 'effect_efficiency_pct'],
          'taxable base': ['effect_base_pts', 'effect_inflow_pct'], 'fiscal saving': ['effect_spend_share', 'effect_debt_pct', 'effect_spend_elast']}
DEFAULTS = {'effect_spend_elast': 1.0}
SHORT = {'effect_level_pct': 'E1', 'effect_growth_pts': 'E2', 'effect_productivity_pct': 'E3', 'effect_efficiency_pct': 'E4', 'effect_base_pts': 'B1', 'effect_inflow_pct': 'M1', 'effect_shock_absorb': 'T1', 'effect_spend_share': 'S1', 'effect_debt_pct': 'S1d', 'effect_spend_elast': 'e', 'effect_erosion_pct': 'R1', 'effect_migration_pct': 'R2', 'effect_exit_pct': 'R3'}
CONSTANTS = {'effect_asset_pass', 'effect_capital_share', 'effect_ramp_years', 'effect_inflow_years', 'effect_erosion_ramp_years', 'effect_erosion_mean_years', 'effect_growth_start', 'effect_note', 'effect_erosion_household', 'effect_erosion_household_note', 'effect_exit_pct_note'}      # 564c: the switch is off or on, not a size


def table(text, header_start):
    lines = text.splitlines()
    i = next(k for k, ln in enumerate(lines) if ln.startswith(header_start))
    rows = []
    for ln in lines[i + 2:]:
        if not ln.startswith('|'):
            break
        rows.append([c.strip() for c in ln.strip().strip('|').split('|')])
    return [c.strip() for c in lines[i].strip().strip('|').split('|')], rows


def run(sheet, levers):
    text = Path(sheet).read_text(encoding='utf-8')
    hdr, rows = table(text, '| lever | key |')
    ix = {h: n for n, h in enumerate(hdr)}
    keys = [k for k in json.loads(Path(levers).read_text(encoding='utf-8')) if k.startswith('effect_') and k not in CONSTANTS]
    problems, sel, notes = [], {}, {}
    seen = {r[ix['key']] for r in rows}
    problems += [f'no row for {k}' for k in keys if k not in seen] + [f'row for an unknown key {k}' for k in seen if k not in keys]
    for r in rows:
        key = r[ix['key']]
        try:
            v = float(r[ix['selected value']])
        except ValueError:
            problems.append(f'{key}: the selected value "{r[ix["selected value"]]}" is not a number')
            continue
        lo, hi = [float(z) for z in re.findall(r'-?\d+(?:\.\d+)?', r[ix['range swept in 288c']])[:2]]
        if not lo <= v <= hi:
            problems.append(f'{key}: {v:g} is outside the range swept ({lo:g} to {hi:g})')
        if v != DEFAULTS.get(key, 0.0):
            for col in ('mechanism', 'evidence and note', 'confidence'):
                if not r[ix[col]]:
                    problems.append(f'{key}: non-zero but no {col}')
            if r[ix['confidence']] and r[ix['confidence']].lower() not in ('high', 'medium', 'low'):
                problems.append(f'{key}: confidence must be high, medium or low')
            sel[key] = v
            notes[key] = r[ix['evidence and note']]
    _, rl = table(text, '| pair | ruling |')
    rulings = [r for r in rl if r[0] and not r[0].startswith('(none')]
    done = set()
    for name, members in GROUPS.items():
        on = [k for k in members if k in sel]
        for a in range(len(on)):
            for b in range(a + 1, len(on)):
                x, y = SHORT[on[a]], SHORT[on[b]]
                if frozenset((x, y)) in done:
                    continue
                done.add(frozenset((x, y)))
                ok = any(re.search(rf'\b{re.escape(x)}\b', r[0]) and re.search(rf'\b{re.escape(y)}\b', r[0]) and re.match(r'(keep|split|distinct)\b', r[1].strip().lower()) for r in rulings)
                if not ok:
                    problems.append(f'overlap ({name}): {x} and {y} are both selected and no ruling (keep / split / distinct) names the pair')
    return problems, dict(label="the author's judgement, not a forecast", effects=sel, notes=notes, rulings=rulings)


def main(argv):
    sheet = argv[1]
    problems, out = run(sheet, 'model/model_v3/levers.json')
    for p in problems:
        print('PROBLEM', p)
    if '--emit' in argv and not problems:
        Path(argv[argv.index('--emit') + 1]).write_text(json.dumps(out, indent=1, sort_keys=True), encoding='utf-8')
    print('selected:', out['effects'] or 'nothing (the reference)')
    return 1 if problems else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv))
