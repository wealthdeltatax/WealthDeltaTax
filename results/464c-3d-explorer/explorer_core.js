// 464c: the pure logic of the 3D explorer (no DOM). The page and the tests (node) share it.
// D = {levers:[{name,label,unit,kind}], outcomes:[{name,label,headline}], arms:[{name,label}], cells:[{id,arm,lv:{},seeds:[],o:{col:[per seed]}}]}
// A point is one computed cell: its value on an outcome is the mean of its seeds; every seed is kept for the table and the readout.
'use strict';
const mean = v => v.reduce((a, b) => a + b, 0) / v.length;

function fieldsOf(D, arm) {
  // Axis candidates are data-driven: every lever with two or more values in the arm, then every outcome column of the export.
  const cs = D.cells.filter(c => c.arm === arm), out = [];
  for (const l of D.levers) {
    const vs = [...new Set(cs.map(c => c.lv[l.name]))].filter(v => v !== '' && v !== null);
    if (vs.length < 2) continue;
    const num = l.kind === 'ordered';
    vs.sort((a, b) => num ? a - b : String(a).localeCompare(String(b)));
    out.push({key: l.name, label: l.label, unit: l.unit, type: num ? 'num' : 'cat', src: 'lever', values: vs});
  }
  for (const o of D.outcomes.filter(o => cs.length && cs.every(c => o.name in c.o))) out.push({key: o.name, label: o.label, unit: o.unit || '', type: 'num', src: 'outcome', headline: !!o.headline, mark: o.mark || ''});
  return out;
}

function value(cell, f) { return f.src === 'lever' ? cell.lv[f.key] : mean(cell.o[f.key]); }

function selected(D, st) {
  return D.cells.filter(c => c.arm === st.arm && Object.entries(st.filters).every(([k, v]) => v === null || v === '' || String(c.lv[k]) === String(v)));
}

function extent(D, st, f) {
  // The scale is fixed by the whole arm, so a filter never rescales an axis.
  const vs = D.cells.filter(c => c.arm === st.arm).map(c => value(c, f));
  return f.type === 'cat' ? {n: f.values.length} : {lo: Math.min(...vs), hi: Math.max(...vs)};
}

const sl = (v, lt) => Math.sign(v) * Math.log10(1 + Math.abs(v) / lt);
function linthresh(lo, hi) { const m = Math.max(Math.abs(lo), Math.abs(hi)); return m > 0 ? m / 1000 > 1e-3 ? Math.pow(10, Math.floor(Math.log10(m / 1000))) : 1e-3 : 1; }

function scaler(f, ex, mode) {
  // Returns t(v) in [0,1]. Modes: lin, log (positive data only), symlog (linear near zero, log above; labelled on the axis).
  if (f.type === 'cat') return v => ex.n < 2 ? .5 : f.values.indexOf(v) / (ex.n - 1);
  const m = mode === 'log' && ex.lo > 0 ? 'log' : mode === 'symlog' ? 'symlog' : 'lin';
  const lt = 1;                                                    // symlog threshold: values under 1 (percent, count) stay linear
  const g = m === 'log' ? Math.log10 : m === 'symlog' ? (v => sl(v, lt)) : (v => v);
  const a = g(ex.lo), b = g(ex.hi);
  return Object.assign(v => b === a ? .5 : (g(v) - a) / (b - a), {mode: m});
}

function niceTicks(lo, hi, mode) {
  if (hi === lo) return [lo];
  if (mode === 'log' || mode === 'symlog') {
    const t = [];
    if (lo <= 0) t.push(0);
    for (let e = Math.floor(Math.log10(Math.max(lo, 1e-9))); e <= Math.ceil(Math.log10(hi)); e++) for (const m of [1, 2, 5]) { const v = m * Math.pow(10, e); if (v >= lo && v <= hi && v > 0 && (mode === 'log' || v >= 1)) t.push(v); }
    return t.length > 7 ? t.filter((v, i) => i % 2 === 0) : t;
  }
  const raw = (hi - lo) / 4, p = Math.pow(10, Math.floor(Math.log10(raw))), s = [1, 2, 2.5, 5, 10].find(k => k * p >= raw) * p, t = [];
  for (let v = Math.ceil(lo / s - 1e-9) * s; v <= hi + 1e-9; v += s) t.push(+v.toPrecision(12));
  return t;
}

function defaultState(D, armName) {
  // Opens on set A of the S1 design (pace, fund return, breach in any year); a starting view, not a ranking.
  const arm = armName || D.arms[0].name, F = fieldsOf(D, arm), has = k => F.some(f => f.key === k);
  const pick = (k, alt) => has(k) ? k : alt;
  const [f0, f1, f2] = F.filter(f => f.src === 'lever').concat(F.filter(f => f.src === 'outcome')).map(f => f.key);
  const open = D.opening || {axes: {x: pick('pace_x', f0), y: pick('fund_return', f1), z: pick('breach_any_year_pct', f2), c: has('sit') ? 'sit' : f0}, filters: {}};
  return {
    arm, filters: Object.assign({}, open.filters),
    axes: Object.assign({}, open.axes),
    scale: {x: open.axes.x === 'pace_x' ? 'log' : 'lin', y: 'lin', z: 'lin', c: 'lin'},
    az: -55, el: 27, slice: {x: null, y: null, hold: null, at: ''}, pick: null,
  };
}

function project(u, v, w, azDeg, elDeg) {
  const AZ = azDeg * Math.PI / 180, EL = elDeg * Math.PI / 180;
  u -= .5; v -= .5; w -= .5;
  const x = u * Math.cos(AZ) - v * Math.sin(AZ), d = u * Math.sin(AZ) + v * Math.cos(AZ);
  return {x, y: w * Math.cos(EL) + d * Math.sin(EL), depth: d};
}

function fieldByKey(D, st, k) { return fieldsOf(D, st.arm).find(f => f.key === k); }

function points(D, st) {
  // One entry per selected cell: raw values on x, y, z, colour and the normalised position. Swapping axes changes pos only.
  const f = {}; for (const a of 'xyzc') f[a] = fieldByKey(D, st, st.axes[a]);
  const s = {}; for (const a of 'xyz') s[a] = scaler(f[a], extent(D, st, f[a]), st.scale[a]);
  return selected(D, st).map(c => {
    const raw = {}; for (const a of 'xyzc') raw[a] = value(c, f[a]);
    return {id: c.id, sit: c.lv.sit, raw, pos: [s.x(raw.x), s.y(raw.y), s.z(raw.z)]};
  });
}

function tableRows(D, st) {
  // One row per selected cell, with each seed's value and the mean, for the four plotted fields.
  const keys = [...new Set('xyzc'.split('').map(a => st.axes[a]))];
  return selected(D, st).map(c => ({
    id: c.id, lv: c.lv,
    vals: Object.fromEntries(keys.map(k => { const f = fieldByKey(D, st, k); return [k, f.src === 'lever' ? {seeds: [c.lv[k]], mean: c.lv[k]} : {seeds: c.o[k], mean: mean(c.o[k])}]; })),
  }));
}

function swap(st, a, b) {
  const s = JSON.parse(JSON.stringify(st));
  [s.axes[a], s.axes[b]] = [s.axes[b], s.axes[a]]; [s.scale[a], s.scale[b]] = [s.scale[b], s.scale[a]];
  return s;
}

function remainingValues(D, st, lever) {
  // The explorer pattern: a selector offers only values that some cell passing the other selectors carries.
  const others = Object.assign({}, st.filters); delete others[lever];
  return [...new Set(selected(D, Object.assign({}, st, {filters: others})).map(c => c.lv[lever]))];
}

if (typeof module !== 'undefined') module.exports = {mean, fieldsOf, value, selected, extent, scaler, niceTicks, defaultState, project, points, tableRows, swap, remainingValues, fieldByKey};
