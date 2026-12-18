"""Brief 288c S1: every key of `levers.json` is named in the lever register (`model-specs/lever-register.md`), or is documentation, or is a stated alias, or is a known gap that the test lists so it cannot grow unseen.

A lever the register does not name has no row in the hand-picked point and no entry in `levers.csv`, so the headline run could miss it. Rules, in order:
- `schema`, `note`, `pack_mappings` and every key ending `_note` are documentation, not levers;
- a key the register names (as a substring: backticks or a table cell) passes;
- an ALIASES key passes when the register holds its phrase (the register's own words for it, e.g. `horizon`);
- the `effect_*` keys pass when the register has its Effects section (section 3 names each effect by its code, E1 to S1d, not by the key);
- a KNOWN_GAPS key is named nowhere; the test fails if one becomes named (delete it from the set) and if a new key is named nowhere (name it in the register, or add an alias, or a gap with its reason).
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
LEVERS = json.loads((ROOT / 'model' / 'model_v3' / 'levers.json').read_text())
REGISTER = (ROOT / 'model-specs' / 'lever-register.md').read_text(encoding='utf-8')
DOC = {'schema', 'note', 'pack_mappings'}
ALIASES = {'horizon_years': 'horizon', 'corporate_levy': 'corporate levy', 'threshold_path': 'threshold path', 'fund_cost': 'fund cost'}
KNOWN_GAPS = {'retired_share': '443c: the register row is the guru\'s (S1 ruling G10 and the brief); delete this entry when it is written'}                  # key: reason. `incidence_scope` was the one gap when this test was written (354c); the guru's row for it is on main, so the set is empty


def named(key):
    low = REGISTER.lower()
    if key in REGISTER:
        return True
    if key in ALIASES:
        return ALIASES[key].lower() in low
    if key.startswith('effect_'):
        return '## 3. effects' in low
    return False


def test_every_lever_key_is_named_or_listed():
    keys = [k for k in LEVERS if k not in DOC and not k.endswith('_note')]
    unnamed = sorted(k for k in keys if not named(k) and k not in KNOWN_GAPS)
    assert not unnamed, f'levers.json keys the register does not name: {unnamed}'


def test_known_gaps_are_real_and_alias_phrases_exist():
    still = [k for k in KNOWN_GAPS if named(k)]
    assert not still, f'named now, remove from KNOWN_GAPS: {still}'
    assert all(k in LEVERS for k in KNOWN_GAPS), 'a KNOWN_GAPS key is not in levers.json any more'
    gone = [k for k, ph in ALIASES.items() if ph.lower() not in REGISTER.lower() or k not in LEVERS]
    assert not gone, f'alias phrase missing from the register or key gone from levers.json: {gone}'
