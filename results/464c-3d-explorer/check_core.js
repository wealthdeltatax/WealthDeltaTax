// 464c test helper: runs the explorer core on a data file and prints facts the pytest compares with the export. node check_core.js data.json
const core = require('./explorer_core.js'), D = JSON.parse(require('fs').readFileSync(process.argv[2], 'utf8'));
const out = {};
for (const arm of D.arms.map(a => a.name)) {
  let st = core.defaultState(D, arm);
  const pts = core.points(D, st), rows = core.tableRows(D, st), F = core.fieldsOf(D, arm);
  const sw = core.swap(st, 'x', 'z'), pts2 = core.points(D, sw);
  // a filter: first lever with values
  const lev = F.find(f => f.src === 'lever'), flt = core.defaultState(D, arm); flt.filters[lev.key] = String(lev.values[0]);
  out[arm] = {
    n: pts.length, ids: pts.map(p => p.id), tableIds: rows.map(r => r.id),
    pointVsTable: pts.every((p, i) => rows[i].id === p.id && ['x', 'y', 'z'].every(a => { const v = rows[i].vals[st.axes[a]]; return v && v.mean === p.raw[a]; })),
    swapIds: pts2.map(p => p.id), swapRaw: pts2.map(p => [p.raw.x, p.raw.y, p.raw.z]), rawBefore: pts.map(p => [p.raw.x, p.raw.y, p.raw.z]),
    swapPosOk: pts.every((p, i) => p.pos[0] === pts2[i].pos[2] && p.pos[2] === pts2[i].pos[0] && p.pos[1] === pts2[i].pos[1]),
    swapAxes: [sw.axes.x, sw.axes.z, st.axes.x, st.axes.z], swapScale: [sw.scale.x, sw.scale.z, st.scale.x, st.scale.z],
    filtered: core.selected(D, flt).length, filterAll: core.selected(D, st).length, filterKey: lev.key,
    fields: F.map(f => f.key), remaining: core.remainingValues(D, flt, lev.key).length, ticks: core.niceTicks(0.5, 100, 'log'),
    axisLo: Object.fromEntries('xyz'.split('').map(a => [a, Math.min(...pts.map(p => p.pos['xyz'.indexOf(a)]))])),
    axisHi: Object.fromEntries('xyz'.split('').map(a => [a, Math.max(...pts.map(p => p.pos['xyz'.indexOf(a)]))])),
  };
}
console.log(JSON.stringify(out));
