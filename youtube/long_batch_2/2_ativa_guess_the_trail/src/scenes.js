const TH = TL.theme, TR = TH.tr, clipN = { n: 0 };
const f1 = v => (Math.round(v * 10) / 10).toString();
// ---- backgrounds: contour lines, dark or on paper
const contourBg = (parent, col, bg, w = 2, op = 1) => { const s = svg('svg', { width: 1920, height: 1080, class: 'full' }, parent); svg('rect', { width: 1920, height: 1080, fill: bg }, s); svg('path', { d: TH.contour, fill: 'none', stroke: col, 'stroke-width': w, opacity: op }, s); return s; };
window.BG = el => { contourBg(el, '#1d4530', '#143322', 2.5); return () => {}; };
const paper = root => { const r = h('div', 'full paper', null, root); contourBg(r, '#e4dbc5', '#f3eee1', 2.5); return r; };
function bar(root, rn, title, n) { h('div', 'bar', `<span><span class=rn>ROUND ${rn}</span><b>${title}</b></span><span>Trail <b>${n}</b> of 12</span>`, root); }
// little drawings: water (flat ripple) and mountain path (zigzag)
const WAVE = c => `<svg viewBox="0 0 130 60" fill="none" stroke="${c}" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"><path d="M6 22q15-14 30 0t30 0t30 0t28 0"/><path d="M6 44q15-14 30 0t30 0t30 0t28 0" opacity=".5"/></svg>`;
const ZIG = c => `<svg viewBox="0 0 130 60" fill="none" stroke="${c}" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"><path d="M6 54L38 12L58 36L84 6L124 54"/></svg>`;

// ---- profile chart. o: x0,x1 (0 and full length), yT,yB (vmax and vmin), base (bottom of the fill), colours
function chart(root, code, o) {
  const p = TR[code].p, L = TR[code].len, n = p.length - 1, X = km => lerp(o.x0, o.x1, km / L), Y = m => lerp(o.yB, o.yT, (m - o.vmin) / (o.vmax - o.vmin));
  const s = svg('svg', { width: 1920, height: 1080, class: 'full' }, root), grid = svg('g', {}, s);
  (o.ticks || []).forEach(m => { svg('line', { x1: o.x0, x2: o.x1, y1: Y(m), y2: Y(m), stroke: o.grid, 'stroke-width': 1.5 }, grid); svg('text', { x: o.x0 - 16, y: Y(m) + 10, 'text-anchor': 'end', class: 'axis' }, grid).textContent = fmt(m) + ' m'; });
  if (o.sea) svg('line', { x1: o.x0 - 14, x2: o.x1 + 14, y1: Y(0), y2: Y(0), stroke: '#7fd0e6', 'stroke-width': 6, 'stroke-linecap': 'round' }, s);
  const fill = svg('path', { fill: o.fill, stroke: 'none' }, s), kms = svg('g', {}, s);
  (o.kms || []).forEach(k => { svg('text', { x: X(k), y: o.kmy, 'text-anchor': k === 0 ? 'start' : k / L > .96 ? 'end' : 'middle', class: 'axis', style: o.kmc ? 'fill:' + o.kmc : '' }, kms).textContent = k === 0 ? 'start' : k + ' km'; if (k) svg('line', { x1: X(k), x2: X(k), y1: o.kmy - 40, y2: o.kmy - 28, stroke: o.kmc || o.grid, 'stroke-width': 3 }, kms); });
  const line = svg('path', { fill: 'none', stroke: o.stroke, 'stroke-width': o.lw || 8, 'stroke-linejoin': 'round', 'stroke-linecap': 'round' }, s), over = svg('g', {}, s);
  const pt = k => { const q = clamp(k) * n, i = Math.min(n - 1, Math.floor(q)), f = q - i; return [lerp(o.x0, o.x1, clamp(k)), Y(lerp(p[i], p[i + 1], f))]; };
  let last = -1, c0 = null;
  const draw = k => { k = clamp(k); if (Math.abs(k - last) < 1e-5) return; last = k; let d = ''; const m = Math.floor(k * n); for (let i = 0; i <= m; i++) d += (i ? 'L' : 'M') + f1(lerp(o.x0, o.x1, i / n)) + ' ' + f1(Y(p[i])); const e = pt(k); d += (m || d ? 'L' : 'M') + f1(e[0]) + ' ' + f1(e[1]);
    A(line, { d, opacity: k > 0 ? 1 : 0 }); A(fill, { d: d + `L${f1(e[0])} ${o.base}L${o.x0} ${o.base}Z`, opacity: k > 0 ? 1 : 0 }); };
  return { s, X, Y, pt, draw, redraw(k, tag) { if (tag !== c0) { c0 = tag; last = -1; } draw(k); }, over, grid, kms, line, fill, L };
}
// the clock: a dot walks the trail for five seconds, the number above it counts down
function walker(c, o) {
  const g = svg('g', {}, c.over), r = svg('circle', { r: 17, fill: o.dot, stroke: o.ring, 'stroke-width': 6 }, g), b = svg('circle', { r: 36, fill: o.dot }, g), tx = svg('text', { class: 'count', fill: o.ring }, g);
  return (t, q) => { const on = t >= q[0] - .25 && t < q[1] ? 1 : 0; S(g, { opacity: on }); if (!on) return; const k = lerp(40 / (c.X(c.L) - c.X(0)), 1, clamp((t - q[0]) / (q[1] - q[0]))), [x, y] = c.pt(k), up = o.up || 66; A(r, { cx: x, cy: y }); A(b, { cx: x, cy: y - up }); A(tx, { x, y: y - up + 14 }); T(tx, String(Math.max(1, Math.ceil(q[1] - t - 1e-6) > 5 ? 5 : Math.ceil(q[1] - t - 1e-6)))); };
}
// direct annotations on the profile, each one tied to the words that mention it
function notes(c, list, sc, col) {
  const its = list.map(a => {
    const g = svg('g', {}, c.over), at = () => sc.cues[a.cue][0] + (a.off || 0), tx = (x, y, s, an) => { const e = svg('text', { x, y, 'text-anchor': an || 'middle', class: 'ann' }, g); e.textContent = s; return e; }, ln = (x1, y1, x2, y2, w = 4) => svg('line', { x1, y1, x2, y2, stroke: col, 'stroke-width': w, 'stroke-linecap': 'round' }, g);
    if (a.k === 'span') { const y = c.Y(a.y) + 40, x1 = c.X(a.a) + 4, x2 = c.X(a.b) - 4; ln(x1, y, x2, y); ln(x1, y - 12, x1, y + 12); ln(x2, y - 12, x2, y + 12); tx((x1 + x2) / 2, y + 48, a.t); }
    if (a.k === 'seg') { const n = 40; let d = ''; for (let i = 0; i <= n; i++) { const q = c.pt(lerp(a.a, a.b, i / n) / c.L); d += (i ? 'L' : 'M') + f1(q[0]) + ' ' + f1(q[1]); } svg('path', { d, fill: 'none', stroke: '#f5f2ea', 'stroke-width': 10, 'stroke-linecap': 'round', 'stroke-linejoin': 'round' }, g); }
    if (a.k === 'pt') { const q = c.pt(a.a / c.L); if (!a.nodot) svg('circle', { cx: q[0], cy: q[1], r: 13, fill: col }, g); tx(q[0] + a.dx, q[1] + a.dy, a.t, a.an); }
    if (a.k === 'drop') { const x = c.X(a.a) + 60, y0 = c.Y(a.y0), y1 = c.Y(a.y1) - 14; ln(c.X(0) + 30, y0, x + 14, y0, 2); ln(x, y0, x, y1); ln(x, y1, x - 12, y1 - 16); ln(x, y1, x + 12, y1 - 16); tx(x + 34, (y0 + y1) / 2 + 12, a.t, 'start'); }
    if (a.k === 'rise' || a.k === 'fall') { const x = c.X(a.km), yb = c.Y(a.k === 'rise' ? a.y0 : a.y1), yt = c.Y(a.k === 'rise' ? a.y1 : a.y0); ln(x, yb, x, yt); const e = a.k === 'rise' ? yt : yb, q = a.k === 'rise' ? 16 : -16; ln(x, e, x - 12, e + q); ln(x, e, x + 12, e + q); a.k === 'rise' ? tx(c.X(0) + 12, yt - 14, a.t, 'start') : tx(x + 20, yt - 14, a.t); }
    if (a.k === 'level') { const x1 = c.X(0), x2 = c.X(c.L), y = c.Y(a.y); svg('line', { x1, x2, y1: y, y2: y, stroke: col, 'stroke-width': 4, 'stroke-dasharray': '4 14', 'stroke-linecap': 'round' }, g); [[x1, c.pt(0)[1]], [x2, c.pt(1)[1]]].forEach(q => svg('circle', { cx: q[0], cy: q[1], r: 13, fill: col }, g)); tx((x1 + x2) / 2, y - 54, a.t); }
    return [g, at];
  });
  return (t, fade = 0) => its.forEach(([g, at]) => S(g, { opacity: P(t, at(), .45) * (1 - fade) }));
}
// island map: x,y,w in px. hi = code of the trail; also = other codes
const TOWN = { funchal: ['Funchal', 0, -14, 'middle'], portomoniz: ['Porto Moniz', 26, 0, 'start'], machico: ['Machico', 14, -14, 'start'] };
function island(root, o) {
  const k = o.w / 1000, s = svg('svg', { class: 'abs', width: o.w, height: o.w * .482, style: `left:${o.x}px;top:${o.y}px;overflow:visible` }, root), g = svg('g', { transform: `scale(${k})` }, s), ns = { 'vector-effect': 'non-scaling-stroke', fill: 'none', 'stroke-linejoin': 'round', 'stroke-linecap': 'round' };
  svg('path', { d: TH.isl, fill: o.land, stroke: o.coast, 'stroke-width': 2.5, 'vector-effect': 'non-scaling-stroke', 'stroke-linejoin': 'round' }, g);
  svg('path', { ...ns, d: Object.values(TH.net).join(''), stroke: o.faint, 'stroke-width': o.fw || 2.5 }, g);
  if (o.towns !== 0) Object.keys(TOWN).forEach(n => { const [x, y] = TH.pts[n], [nm, dx, dy, an] = o.fun && n === 'funchal' ? ['Funchal', 14, 10, 'start'] : TOWN[n]; svg('circle', { cx: x * k, cy: y * k, r: 5, fill: o.town }, s); svg('text', { x: x * k + dx, y: y * k + dy, 'text-anchor': an, class: 'town', fill: o.town }, s).textContent = nm; });
  const mk = (code, col, w) => { const c2 = o.case ? svg('path', { ...ns, d: TR[code] ? TR[code].line : TH.net[code], stroke: o.case, 'stroke-width': w + 5 }, g) : null, e = svg('path', { ...ns, d: TR[code] ? TR[code].line : TH.net[code], stroke: col, 'stroke-width': w }, g); return [c2, e]; };
  const al = (o.also || []).map(c => mk(c, o.alsoc, 5)), hi = o.hi ? mk(o.hi, o.hic, o.hw || 8) : null; let rg = null, cx = 0, cy = 0;
  if (o.hi) { const b = TR[o.hi].bb; cx = (b[0] + b[2]) / 2 * k; cy = (b[1] + b[3]) / 2 * k; rg = svg('circle', { cx, cy, r: 30, fill: 'none', stroke: o.hic, 'stroke-width': 5 }, s); }
  // t0 = moment the line starts to draw; ring closes in on the trail, then stays
  return { s, g, cx: o.x + cx, cy: o.y + cy, k, draw(t, t0) { const q = P(t, t0, 1.1, E.io), b = o.hi ? TR[o.hi].bb : 0, R = o.hi ? Math.max(24, Math.hypot(b[2] - b[0], b[3] - b[1]) / 2 * k + 16) : 0; if (hi) hi.forEach(e => e && S(e, { opacity: P(t, t0, .3) })); if (rg) { A(rg, { r: lerp(o.w * .3, R, P(t, t0, .9)) }); S(rg, { opacity: P(t, t0, .4) }); } al.forEach(a => a.forEach(e => e && S(e, { opacity: P(t, t0 + (o.alsoAt || 0), .5) }))); } };
}
// a round lens that shows the shape of the path itself
function lens(root, code, o) {
  const id = 'ln' + (++clipN.n), r = o.r, s = svg('svg', { class: 'abs', width: 2 * r + 20, height: 2 * r + 20, style: `left:${o.x - r - 10}px;top:${o.y - r - 10}px;overflow:visible` }, root), df = svg('defs', {}, s), cp = svg('clipPath', { id }, df); svg('circle', { cx: r + 10, cy: r + 10, r }, cp);
  const b = TR[code].bb, z = Math.min(16, 1.36 * r / Math.max(b[2] - b[0], b[3] - b[1], 1)), g0 = svg('g', { 'clip-path': `url(#${id})` }, s); svg('circle', { cx: r + 10, cy: r + 10, r, fill: o.sea }, g0);
  const g = svg('g', { transform: `translate(${r + 10 - z * (b[0] + b[2]) / 2} ${r + 10 - z * (b[1] + b[3]) / 2}) scale(${z})` }, g0), ns = { 'vector-effect': 'non-scaling-stroke', 'stroke-linejoin': 'round', 'stroke-linecap': 'round' };
  svg('path', { d: TH.isl, fill: o.land, stroke: o.coast, 'stroke-width': 3, ...ns }, g); svg('path', { d: Object.values(TH.net).join(''), fill: 'none', stroke: o.faint, 'stroke-width': 4, ...ns }, g);
  if (o.case) svg('path', { d: TR[code].line, fill: 'none', stroke: o.case, 'stroke-width': 15, ...ns }, g); svg('path', { d: TR[code].line, fill: 'none', stroke: o.hic, 'stroke-width': 8, ...ns }, g);
  svg('circle', { cx: r + 10, cy: r + 10, r, fill: 'none', stroke: o.ringc, 'stroke-width': 7 }, s);
  return s;
}
const figs = (root, a, css) => { const e = h('div', 'figs', a.map(([b, s]) => `<div><b>${b}</b><span>${s}</span></div>`).join(''), root); S(e, css); return e; };
const DARK = { land: '#2b6343', coast: '#4f8a68', faint: '#417856', town: '#f5f2ea', hic: '#ffd229', case: '#143322' };
const PAPER = { land: '#cfdcc3', coast: '#8fa888', faint: '#a9bda0', town: '#17301f', hic: '#1f4d32', case: '#ffd229', alsoc: '#1e7f9c' };
const EXPL = 'Profile: EU-DEM elevation model';
const CARD = 'Figures: Visit Madeira. The profile (EU-DEM model) can differ from them by up to 90 m';

// =============================== scenes
TPL.hook = (root, sc) => {
  const c = sc.cues, d = sc.data, L = 3.5, x0 = 150, x1 = 1770, yT = 150, yB = 800, X = km => lerp(x0, x1, km / L), Y = m => lerp(yB, yT, (m - 250) / 1200);
  const mk = (code, col, fill) => chart(root, code, { x0, x1: X(TR[code].len), yT, yB, vmin: 250, vmax: 1450, base: 1080, stroke: col, fill, lw: 11 });
  const A1 = mk('PR 6.2', '#7fd0e6', '#1f4d32'), B1 = mk('PR 21', '#f5f2ea', '#0f2819');
  const wat = svg('path', { fill: 'none', stroke: '#e9fbff', 'stroke-width': 5, 'stroke-dasharray': '4 46', 'stroke-linecap': 'round' }, A1.over), n = TR['PR 6.2'].p.length - 1; let dd = ''; TR['PR 6.2'].p.forEach((m, i) => dd += (i ? 'L' : 'M') + f1(A1.pt(i / n)[0]) + ' ' + f1(A1.pt(i / n)[1])); A(wat, { d: dd });
  const la = h('div', 'abs d', 'follows running water', root), lb = h('div', 'abs d', `falls ${d.fall} m`, root); S(la, { left: '150px', top: '96px', 'font-size': '52px', 'font-weight': 800, color: '#7fd0e6' }); S(lb, { left: '1080px', top: '500px', 'font-size': '64px', 'font-weight': 800 });
  const w = h('div', 'full', null, root), ti = h('div', 'big d', 'Guess the trail', w), su = h('div', 'big', 'from nothing but its line', w); S(ti, { top: '190px', 'font-size': '200px' }); S(su, { top: '430px', 'font-size': '60px', 'font-weight': 600, color: '#a9c0ae' });
  const sk = svg('svg', { class: 'full', width: 1920, height: 1080 }, w), tot = TH.order.reduce((a, k) => a + TR[k].len + 1.1, -1.1); let x = 110; const pxk = 1700 / tot; const mini = TH.order.map((k, j) => { const t = TR[k], wd = t.len * pxk; let q = `M${f1(x)} 1080`; t.p.forEach((m, i) => q += `L${f1(x + wd * i / (t.p.length - 1))} ${f1(1080 - 20 - m * .19)}`); q += `L${f1(x + wd)} 1080Z`; const e = svg('path', { d: q, fill: j % 2 ? '#2b6343' : '#37764f', stroke: '#ffd229', 'stroke-width': 4, 'stroke-linejoin': 'round' }, sk); x += wd + 1.1 * pxk; return e; });
  const src = h('div', 'src', `PR 6.2, ${d.alen} km, and PR 21, ${d.blen} km, on the same scale. Lengths and heights: Visit Madeira`, root);
  return t => {
    const out = P(t, c.c[0] + 1.0, .6, E.io); A1.draw(P(t, 0, c.a[1] + .1, E.out)); A(wat, { d: A1.line.getAttribute('d') || dd }); S(wat, { opacity: P(t, .8, .6) * (1 - out), 'stroke-dashoffset': (Math.floor(t * 15) * 5).toString() });
    B1.draw(P(t, c.b[0] - .1, 2.6, E.io)); S(A1.s, { opacity: 1 - out }); S(B1.s, { opacity: 1 - out }); S(src, { opacity: P(t, c.b[0] + .3, .4) * (1 - out) });
    S(la, { opacity: P(t, c.a[0] + .5, .4) * (1 - out) }); S(lb, { opacity: P(t, c.b[0] + 1.0, .4) * (1 - out) });
    S(w, { opacity: t > c.c[0] + 1 ? 1 : 0 }); mini.forEach((e, j) => { const k = P(t, c.c[0] + 1.3 + j * .11, .5); S(e, { opacity: k, y: 150 * (1 - k) }); }); rise(ti, t, c.c[0] + 1.5); rise(su, t, c.d[0] - .1);
  };
};

TPL.read = (root, sc) => {
  // a hillside cut into height bands: the channel runs along one band, the path zigzags across all of them
  const c = sc.cues, s = svg('svg', { class: 'full', width: 1920, height: 1080 }, root), G = svg('g', {}, s), B = [], N = 8;
  const mid0 = 'hm' + (++clipN.n), cp0 = svg('clipPath', { id: mid0 }, svg('defs', {}, s)), SIL = 'M40 1000L150 905L262 762L350 692L432 560L500 474L560 352L612 288L650 350L700 402L745 368L802 452L850 560L920 652L980 800L1060 1000Z'; svg('path', { d: SIL }, cp0); const GC = svg('g', { 'clip-path': `url(#${mid0})` }, G);
  for (let i = N - 1; i >= 0; i--) { const y = 240 + (N - 1 - i) * 100, d = `M40 1010V${y + 26}Q560 ${y - 46} 1080 ${y + 26}V1010Z`; B.unshift(svg('path', { d, fill: ['#1c4a30', '#215437', '#275f3f', '#2d6a47', '#34754f', '#3b8058', '#458b62', '#50966c'][i], stroke: '#1a432c', 'stroke-width': 3 }, GC)); }
  const lv = 'M288 741Q600 694 955 741', ver = 'M400 985L560 925L390 855L570 790L430 690L610 610L490 530L620 462L556 405L612 312';
  const l0 = svg('path', { d: lv, fill: 'none', stroke: '#143322', 'stroke-width': 28, 'stroke-linecap': 'round' }, G), l1 = svg('path', { d: lv, fill: 'none', stroke: '#7fd0e6', 'stroke-width': 16, 'stroke-linecap': 'round', pathLength: 100, 'stroke-dasharray': '100 100' }, G), l2 = svg('path', { d: lv, fill: 'none', stroke: '#fff', 'stroke-width': 4, 'stroke-dasharray': '5 40', 'stroke-linecap': 'round' }, G);
  const id = 'vm' + (++clipN.n), mk = svg('mask', { id }, svg('defs', {}, s)), mp = svg('path', { d: ver, fill: 'none', stroke: '#fff', 'stroke-width': 30, pathLength: 100, 'stroke-dasharray': '100 100' }, mk), v1 = svg('path', { d: ver, fill: 'none', stroke: '#ffd229', 'stroke-width': 9, 'stroke-dasharray': '20 16', 'stroke-linecap': 'round', 'stroke-linejoin': 'round', mask: `url(#${id})` }, G);
  const t1 = h('div', 'abs d', '', root), t2 = h('div', 'abs d', '', root); t1.innerHTML = `<div style="display:flex;align-items:center;gap:26px;font-size:92px;font-weight:900;color:#7fd0e6">levada</div><div style="font:600 42px/1.3 Inter;letter-spacing:0;margin-top:6px">a water channel, with a path beside it</div>`; t2.innerHTML = `<div style="font-size:92px;font-weight:900;color:#ffd229">vereda</div><div style="font:600 42px/1.3 Inter;letter-spacing:0;margin-top:6px">a mountain path</div>`;
  S(t1, { left: '1080px', top: '120px' }); S(t2, { left: '1080px', top: '560px' });
  const mini = (y, code, col, vmin, vmax) => chart(root, code, { x0: 1080, x1: 1080 + 680, yT: y, yB: y + 110, vmin, vmax, base: y + 130, stroke: col, fill: '#0f2819aa', lw: 8 }), m1 = mini(326, 'PR 6.2', '#7fd0e6', 1000, 1600), m2 = mini(766, 'PR 1', '#ffd229', 1450, 1850);
  const wt = svg('path', { fill: 'none', stroke: '#fff', 'stroke-width': 4, 'stroke-dasharray': '4 46', 'stroke-linecap': 'round' }, m1.over); { let q = ''; for (let i = 0; i <= 80; i++) { const e = m1.pt(i / 80); q += (i ? 'L' : 'M') + f1(e[0]) + ' ' + f1(e[1]); } A(wt, { d: q }); }
  // second half: how to read the axes
  const W = h('div', 'full', null, root), o21 = { x0: 430, x1: 1479, yT: 170, yB: 760, vmin: 200, vmax: 1100, base: 800, ticks: [400, 600, 800, 1000], kms: [0, 1, 2, 3], kmy: 856, grid: '#2f6044', stroke: '#ffd229', fill: '#0f2819cc', lw: 10 }, cc = chart(W, 'PR 21', o21);
  const ar = svg('g', { stroke: '#f5f2ea', 'stroke-width': 7, 'stroke-linecap': 'round', fill: 'none' }, cc.over), hx = svg('path', { d: 'M430 896H1475M1475 896l-22 -15M1475 896l-22 15', pathLength: 100, 'stroke-dasharray': '100 100' }, ar), vx = svg('path', { d: 'M240 800V190M240 190l-15 22M240 190l15 22' }, ar);
  const dx = h('div', 'abs d', 'distance', W), dy = h('div', 'abs d', 'height', W); S(dx, { left: '836px', top: '912px', 'font-size': '56px', 'font-weight': 800 }); S(dy, { left: '170px', top: '110px', 'font-size': '56px', 'font-weight': 800 });
  const ex = h('div', 'abs d', 'Heights stretched <span>1</span> times', W); S(ex, { left: '900px', top: '150px', 'font-size': '60px', 'font-weight': 800, color: '#7fd0e6' }); const exn = ex.querySelector('span');
  const ru = h('div', 'full', null, root); const r1 = h('div', 'abs d', '<div style="font-size:260px;font-weight:900;color:#ffd229;line-height:1.2">5 s</div><div style="font:600 48px Inter;letter-spacing:0;margin-top:8px">for each trail</div>', ru), r2 = h('div', 'abs d', '<div style="font-size:260px;font-weight:900;color:#ffd229;line-height:1.2">1 point</div><div style="font:600 48px Inter;letter-spacing:0;margin-top:8px">for each right answer</div>', ru); S(r1, { left: '240px', top: '350px' }); S(r2, { left: '860px', top: '350px' });
  const p21 = TR['PR 21'].p, n21 = p21.length - 1;
  return t => {
    const o1 = P(t, c.axes[0] - .45, .4), o2 = P(t, c.rule[0] - .35, .35); B.forEach((e, i) => { const k = P(t, .05 + i * .07, .5); S(e, { opacity: k, y: 40 * (1 - k) }); }); S(s, { opacity: 1 - o1 });
    const kl = P(t, c.lev[0] + .5, 1.6, E.io); S(l0, { opacity: P(t, c.lev[0] + .4, .4) }); A(l1, { 'stroke-dashoffset': 100 * (1 - kl) }); S(l1, { opacity: kl > 0 ? 1 : 0 }); S(l2, { opacity: P(t, c.lev[0] + 1.8, .4) }); A(l2, { 'stroke-dashoffset': t < c.axes[0] ? Math.floor(t * 15) * 4 : 0 }); S(wt, { opacity: P(t, c.flat[0] + 2.1, .4) }); A(wt, { 'stroke-dashoffset': t < c.axes[0] ? Math.floor(t * 15) * 5 : 0 });
    rise(t1, t, c.lev[0]); S(m1.s, { opacity: 1 - o1 }); m1.draw(P(t, c.flat[0], 2.2, E.io)); const kv = P(t, c.ver[0] + .3, 2.6, E.io); A(mp, { 'stroke-dashoffset': 100 * (1 - kv) }); S(v1, { opacity: kv > 0 ? 1 : 0 }); rise(t2, t, c.ver[0]); S(m2.s, { opacity: 1 - o1 }); m2.draw(P(t, c.ver[0] + .9, 2.4, E.io));
    if (o1 > 0) { S(t1, { opacity: 1 - o1 }); S(t2, { opacity: 1 - o1 }); }
    S(W, { opacity: o1 * (1 - o2) }); const e = P(t, c.ex[0] + .2, 1.6, E.io), sy = 1 + e; // 590 px for 900 m against 1049 px for 3.2 km = stretched twice; starts at true scale
    o21.yT = 760 - 295 * sy; cc.redraw(P(t, c.axes[0] - .1, 1.9, E.io), sy); [cc.line, cc.fill, cc.grid].forEach(g => { S(g, { opacity: 1 }); }); S(cc.grid, { opacity: P(t, c.ex[0] + 1.7, .4) });
    A(hx, { 'stroke-dashoffset': 100 * (1 - P(t, c.axes[0], .9, E.io)) }); S(dx, { opacity: P(t, c.axes[0] + .5, .4) }); const km = (c.axes[0] + c.axes[1]) / 2; S(vx, { opacity: P(t, km, .4) }); S(dy, { opacity: P(t, km, .4) }); S(ex, { opacity: P(t, c.ex[0], .4) }); T(ex, sy < 1.05 ? 'True to life' : `Heights stretched ${sy > 1.99 ? 2 : sy.toFixed(1)} times`); 
    S(ru, { opacity: o2 }); rise(r1, t, c.rule[0] - .1); rise(r2, t, c.rule[0] + 1.9);
  };
};

TPL.round1 = (root, sc) => {
  const c = sc.cues, a = h('div', 'big d', 'Round 1', root), b = h('div', 'big d', '<span style="color:#7fd0e6">Levada</span> or <span style="color:#ffd229">vereda</span>?', root); S(a, { top: '210px', 'font-size': '60px', color: '#a9c0ae' }); S(b, { top: '290px', 'font-size': '170px' });
  const s = svg('svg', { class: 'full', width: 1920, height: 1080 }, root); let w = 'M160 760'; for (let i = 0; i < 9; i++) w += `q19 -22 38 0t38 0`; const p1 = svg('path', { d: w, fill: 'none', stroke: '#7fd0e6', 'stroke-width': 13, 'stroke-linecap': 'round', pathLength: 100, 'stroke-dasharray': '100 100' }, s), p2 = svg('path', { d: 'M1076 830L1210 640L1300 740L1430 590L1520 700L1590 650L1760 830', fill: 'none', stroke: '#ffd229', 'stroke-width': 13, 'stroke-linecap': 'round', 'stroke-linejoin': 'round', pathLength: 100, 'stroke-dasharray': '100 100' }, s);
  const l1 = h('div', 'abs', 'water channel', root), l2 = h('div', 'abs', 'mountain path', root); S(l1, { left: '160px', width: '684px', 'text-align': 'center', top: '870px', 'font-size': '46px', 'font-weight': 600 }); S(l2, { left: '1076px', width: '684px', 'text-align': 'center', top: '870px', 'font-size': '46px', 'font-weight': 600 });
  return t => { rise(a, t, .05); rise(b, t, .2); const k1 = P(t, c.t[0] + .8, 1.2, E.io), k2 = P(t, c.s[0] + .6, 1.2, E.io); A(p1, { 'stroke-dashoffset': 100 * (1 - k1) }); S(p1, { opacity: k1 ? 1 : 0 }); A(p2, { 'stroke-dashoffset': 100 * (1 - k2) }); S(p2, { opacity: k2 ? 1 : 0 }); rise(l1, t, c.s[0], 16); rise(l2, t, c.s[0] + .9, 16); };
};

TPL.lv = (root, sc) => {
  const d = sc.data, c = sc.cues, tr = TR[d.code]; const ch = chart(root, d.code, { x0: 160, x1: 1840 - 0, yT: 190, yB: 620, vmin: d.vmin, vmax: d.vmax, base: 1080, ticks: d.ticks, kms: d.kms, kmy: 686, kmc: '#a9c0ae', grid: '#2f6044', stroke: '#ffd229', fill: '#0f2819', lw: 9 });
  bar(root, 1, 'Levada or vereda?', d.n); const nt = notes(ch, d.ann, sc, '#7fd0e6'), wk = walker(ch, { dot: '#f5f2ea', ring: '#143322' });
  const mk = (x, k, ic) => { const e = h('div', 'pill d', ic + `<span>${k}</span>`, root); S(e, { left: x + 'px' }); return e; }, p1 = mk(330, 'Levada', WAVE('#1e7f9c')), p2 = mk(990, 'Vereda', ZIG('#1f4d32')), ok = d.lev ? p1 : p2, no = d.lev ? p2 : p1;
  const nm = h('div', 'nm d', `<span class=code>${tr.code}</span>${tr.name}`, root), ro = h('div', 'route', d.route, root), fg = figs(root, d.fig, { left: '190px', top: '852px' }), n = h('div', 'note', d.note, root); S(nm, { left: '190px', top: '636px', 'font-size': tr.name.length > 24 ? '60px' : '70px' }); S(ro, { left: '192px', top: '722px' }); S(n, { left: '190px', top: '958px', width: '960px', 'font-size': d.note.length > 70 ? '0' : '38px' });
  S(n, { 'font-size': '34px', 'line-height': 1.25, top: '912px' }); S(fg, { top: '780px' }); [...fg.children].forEach(e => S(e, { 'padding-right': '34px' }));
  const mp = h('div', 'full', null, root), is = island(mp, { x: 1180, y: 672, w: 620, hw: 5, ...DARK, hi: d.code, towns: 1 }), src = h('div', 'src', `${d.ex} · ${EXPL}`, root), s2 = CARD; S(src, { left: '190px' });
  return t => {
    const r = c.timer[1], q = c.stats[0] - .55, go = P(t, q, .4, E.io); ch.draw(P(t, c.draw[0] - .15, Math.max(2.6, (c.a1 ? c.a1[0] : 3) - c.draw[0] + 1.2), E.io)); nt(t, 0); wk(t, c.timer); S(ch.kms, { opacity: P(t, .2, .4) * (1 - go) });
    [p1, p2].forEach((e, i) => { const k = P(t, c.ask[0] - .1 + i * .35, .45); S(e, { opacity: k * (1 - go), y: 40 * (1 - k), scale: e === ok ? 1 + .05 * P(t, r, .35, E.back) : 1 }); }); C(ok, 'ok', t >= r); C(no, 'no', t >= r);
    rise(nm, t, q + .3, 24); rise(ro, t, q + .45, 20); [...fg.children].forEach((e, i) => rise(e, t, c.stats[0] + .25 + i * .3, 18)); S(mp, { opacity: P(t, q + .3, .5) }); is.draw(t, q + .6); rise(n, t, c.note[0], 16); T(src, t < q + .2 ? `${d.ex} · ${EXPL}` : s2); S(src, { opacity: t < q ? P(t, .6, .4) * (1 - P(t, q - .3, .3)) : P(t, q + .2, .4) });
  };
};

function post(root, opts, ok) {
  const s = svg('svg', { class: 'full', width: 1920, height: 1080 }, root); svg('rect', { x: 1520, y: 172, width: 30, height: 908, rx: 6, fill: '#8a6b45' }, s); svg('path', { d: 'M1520 180l15 -22l15 22z', fill: '#8a6b45' }, s); svg('rect', { x: 1540, y: 172, width: 10, height: 908, fill: '#6f5434' }, s);
  const el = opts.map((o, i) => { const e = h('div', 'sign', `<svg width=640 height=158 style="position:absolute;overflow:visible"><path d="M8 0H586L652 79L586 158H8Q0 158 0 150V8Q0 0 8 0Z"/></svg><div class=key>${'ABC'[i]}</div><div class=tx><b>${o.name}</b><span>${o.frm} → ${o.to}</span></div>`, root); S(e, { left: '1228px', top: 212 + i * 192 + 'px' }); return { e, o, ok: o.code === ok, sp: e.querySelector('.tx span'), b: e.querySelector('.tx b') }; });
  el.forEach(q => { if (q.o.name.length > 26) S(q.b, { 'font-size': '37px' }); if ((q.o.frm + q.o.to).length > 29) S(q.sp, { 'font-size': '26px' }); }); return { s, el };
}
TPL.round2 = (root, sc) => {
  const c = sc.cues, r = paper(root), a = h('div', 'abs d', 'Round 2', r), b = h('div', 'abs d', 'Which trail<br>is it?', r); S(a, { left: '140px', top: '270px', 'font-size': '60px', 'font-weight': 900, color: '#2b6343' }); S(b, { left: '136px', top: '350px', 'font-size': '180px', 'font-weight': 900, 'line-height': 1.02 });
  const po = post(r, [{ name: 'This one?', frm: 'start', to: 'finish' }, { name: 'This one?', frm: 'start', to: 'finish' }, { name: 'Or this one?', frm: 'start', to: 'finish' }], null);
  return t => { rise(a, t, .05); rise(b, t, .2); S(po.s, { opacity: P(t, c.t[1] - .4, .4) }); po.el.forEach((q, i) => { const k = P(t, c.s[0] + i * .35, .5, E.back); S(q.e, { opacity: clamp(k * 2), x: 160 * (1 - k), rot: 5 * (1 - k) }); C(q.e, 'ok', i === 1 && t > c.s[1] - .75); }); };
};
TPL.name3 = (root, sc) => {
  const d = sc.data, c = sc.cues, R = paper(root); bar(R, 2, 'Which trail is it?', d.n);
  const ch = chart(R, d.code, { x0: 190, x1: 1190, yT: 170, yB: 610, vmin: d.vmin, vmax: d.vmax, base: 612, ticks: d.ticks, kms: d.kms, kmy: 662, grid: '#d8cdb4', stroke: '#1f4d32', fill: '#cfdcc3', lw: 8 }), nt = notes(ch, d.ann, sc, '#1e7f9c'), wk = walker(ch, { dot: '#ffd229', ring: '#143322' });
  const cl = d.clues.map(([b, s, q, off], i) => { const e = h('div', 'abs', `<div class=d style="font-size:66px;font-weight:900;line-height:1;color:#1f4d32">${b}</div><div style="font-size:36px;font-weight:600;color:#5d6f60;margin-top:12px">${s}</div>`, R); S(e, { left: 190 + i * 520 + 'px', top: '760px', 'white-space': 'nowrap' }); return [e, () => c[q][0] + (off || (i ? .2 : .9))]; });
  const po = post(R, d.opts, d.code), mp = h('div', 'full', null, R), is = island(mp, { x: 1240, y: 424, w: 600, hw: 5, fun: 1, ...PAPER, hi: d.code, also: d.also, alsoAt: .8 });
  const le = lens(mp, d.code, { x: 1400, y: 868, r: 132, ...PAPER, sea: '#f3eee1', ringc: '#1f4d32' }), lk = svg('svg', { class: 'full', width: 1920, height: 1080 }, mp), bb = TR[d.code].bb, RR = Math.max(24, Math.hypot(bb[2] - bb[0], bb[3] - bb[1]) / 2 * .6 + 16), an = Math.atan2(868 - is.cy, 1400 - is.cx), ll = svg('line', { x1: is.cx + RR * Math.cos(an), y1: is.cy + RR * Math.sin(an), x2: 1400 - 135 * Math.cos(an), y2: 868 - 135 * Math.sin(an), stroke: '#1f4d32', 'stroke-width': 4 }, lk);
  const fg = figs(R, d.fig, { left: '190px', top: '744px' }), n = h('div', 'note', d.note, R); S(n, { left: '190px', top: '888px', width: '980px' }); [...fg.children].forEach(e => S(e, { 'padding-right': '52px' }));
  const src = h('div', 'src', '', R); S(src, { left: '190px' });
  return t => {
    const r = c.timer[1], q = c.note[0] - .5, go = P(t, q, .45, E.io); ch.draw(P(t, c.draw[0] - .15, Math.max(2.8, c.draw[1] - c.draw[0] + .3), E.io)); nt(t, 0); wk(t, c.timer);
    cl.forEach(([e, f]) => { const k = P(t, f(), .5); S(e, { opacity: k * (1 - go), y: 26 * (1 - k) }); }); S(po.s, { opacity: P(t, c.ask[0] - .7, .4) * (1 - go) });
    po.el.forEach((o, i) => { const k = P(t, c.ask[0] - .3 + i * .3, .5, E.back), m = P(t, r, .35, E.back), top = 212 + i * 192; C(o.e, 'ok', o.ok && t >= r); C(o.e, 'no', !o.ok && t >= r); T(o.sp, !o.ok && t >= r + .5 ? o.o.fig : `${o.o.frm} → ${o.o.to}`);
      S(o.e, { opacity: clamp(k * 2) * (o.ok ? 1 : 1 - go), x: 160 * (1 - k) - (o.ok ? 14 * m * (1 - go) : -120 * go), y: o.ok ? lerp(0, 212 - top, go) : 0 }); });
    [...fg.children].forEach((e, i) => rise(e, t, c.note[0] + i * .2, 18)); rise(n, t, c.note[0] + .9, 16); S(mp, { opacity: P(t, q + .4, .5) }); is.draw(t, q + .6); const kl = P(t, q + 1.5, .55, E.back); S(le, { opacity: clamp(kl * 2), scale: .6 + .4 * kl }); S(ll, { opacity: P(t, q + 1.6, .3) });
    T(src, t < q + .1 ? `${d.ex} · ${EXPL}` : (d.star || CARD)); S(src, { opacity: t < q ? P(t, .6, .4) * (1 - P(t, q - .3, .3)) : P(t, q + .2, .4) });
  };
};

// round 3: the island is the scene
const SEA = root => { const s = svg('svg', { class: 'full', width: 1920, height: 1080 }, root); svg('rect', { width: 1920, height: 1080, fill: '#0f2f33' }, s); let d = ''; for (let j = 0; j < 14; j++) for (let i = 0; i < 9; i++) { const x = 40 + i * 230 + (j % 2) * 110, y = 40 + j * 78; d += `M${x} ${y}q14 -11 28 0t28 0`; } svg('path', { d, fill: 'none', stroke: '#194247', 'stroke-width': 4, 'stroke-linecap': 'round' }, s); return s; };
const ISO = { land: '#2f6b48', coast: '#7fb394', faint: '#4a8a66' };
function big(root, x, y, w) {
  const s = svg('svg', { class: 'full', width: 1920, height: 1080 }, root), g = svg('g', {}, s), ns = { 'vector-effect': 'non-scaling-stroke', 'stroke-linejoin': 'round', 'stroke-linecap': 'round' };
  svg('path', { d: TH.isl, fill: ISO.land, stroke: ISO.coast, 'stroke-width': 4, ...ns }, g); const net = svg('path', { d: Object.values(TH.net).join(''), fill: 'none', stroke: ISO.faint, 'stroke-width': 3, ...ns }, g); const k0 = w / 1000;
  return { s, g, net, ns, to(k, X, Y) { A(g, { transform: `translate(${f1(X)} ${f1(Y)}) scale(${k.toFixed(4)})` }); }, k0, x, y };
}
const pin = (root, l) => { const e = h('div', 'abs', `<svg width=104 height=132 viewBox="0 0 104 132" style="overflow:visible"><path d="M52 130C28 96 6 76 6 50a46 46 0 0 1 92 0c0 26-22 46-46 80z" fill="#f5f2ea" stroke="#0f2f33" stroke-width=6 /><text x=52 y=69 text-anchor=middle style="font:800 54px Inter" fill="#143322">${l}</text></svg>`, root); return e; };
const mid = c => { const b = TR[c].bb; return [(b[0] + b[2]) / 2, (b[1] + b[3]) / 2]; };
TPL.round3 = (root, sc) => {
  const c = sc.cues; SEA(root); const m = big(root, 0, 0, 1500); m.to(1.5, 330, 300); const a = h('div', 'abs d', 'Round 3', root), b = h('div', 'abs d', 'Where on the island?', root); S(a, { left: '120px', top: '90px', 'font-size': '60px', 'font-weight': 900, color: '#ffd229' }); S(b, { left: '116px', top: '160px', 'font-size': '120px', 'font-weight': 900 }); S(m.s, { 'transform-origin': '960px 700px' });
  const ps = [['PR 8', 'A'], ['PR 6.2', 'B'], ['PR 1', 'C']].map(([k, l]) => { const q = mid(k), e = pin(root, '?'); S(e, { left: 330 + q[0] * 1.5 - 52 + 'px', top: 300 + q[1] * 1.5 - 130 + 'px' }); return e; });
  return t => { const k = P(t, 0, .9); S(m.s, { opacity: P(t, 0, .4), scale: .94 + .06 * k }); rise(a, t, .1); rise(b, t, .25); ps.forEach((e, i) => { const k = P(t, c.s[0] + .1 + i * .3, .45, E.back); S(e, { opacity: clamp(k * 3), y: -120 * (1 - k) }); }); };
};
TPL.where = (root, sc) => {
  const d = sc.data, c = sc.cues; SEA(root); const k0 = 1.42, X0 = 100, Y0 = 336, m = big(root), tr = TR[d.code], ln2 = svg('path', { d: tr.line, fill: 'none', stroke: '#143322', 'stroke-width': 17, ...m.ns }, m.g), ln = svg('path', { d: tr.line, fill: 'none', stroke: '#ffd229', 'stroke-width': 10, ...m.ns }, m.g), q0 = mid(d.code);
  const ps = d.pins.map(([k, l], i) => { const q = mid(k), e = pin(root, l); return { e, q, ok: i === d.ok }; });
  const xy = [...tr.line.matchAll(/([\d.]+) ([\d.]+)/g)].map(m => [+m[1], +m[2]]), ends = d.ends.map(([nm, i, dx, dy, al]) => [h('div', 'abs', nm, root), xy[i ? xy.length - 1 : 0], dx, dy, al]); ends.forEach(([e]) => S(e, { left: '0px', top: '0px', 'font-size': '36px', 'font-weight': 700, 'white-space': 'nowrap' }));
  const box = h('div', 'panel', null, root); S(box, { left: '1070px', top: '136px', width: '770px', height: '380px', background: '#0c2529' }); bar(root, 3, 'Where on the island?', d.n);
  const ch = chart(root, d.code, { x0: 1220, x1: 1780, yT: 200, yB: 400, vmin: d.vmin, vmax: d.vmax, base: 400, ticks: d.ticks, kms: d.kms, kmy: 470, grid: '#28555a', stroke: '#ffd229', fill: '#1b4b50', lw: 7 }), wk = walker(ch, { dot: '#f5f2ea', ring: '#143322', up: 60 });
  const sl = svg('line', { x1: 1220, x2: 1790, y1: 400, y2: 400, stroke: '#7fd0e6', 'stroke-width': 8, 'stroke-linecap': 'round' }, ch.over), st = svg('text', { x: 1780, y: 436, 'text-anchor': 'end', class: 'axis', style: 'fill:#7fd0e6' }, ch.over); st.textContent = '';
  const an = h('div', 'panel', null, root); S(an, { left: '80px', top: '136px', width: '900px', height: '846px', background: '#143322' });
  const wh = h('div', 'abs d', d.where, an), nm = h('div', 'abs d', `<span class=code style="font-size:46px;line-height:76px;margin-bottom:22px">${tr.code}</span><br>${tr.name}`, an), fg = h('div', 'abs', '<div style="display:grid;grid-template-columns:auto auto;gap:26px 70px;justify-content:start">' + d.fig.map(([b, s]) => `<div class=figs style="position:static;display:block"><b>${b}</b><span>${s}</span></div>`).join('') + '</div>', an), n = h('div', 'note', d.note, an);
  S(wh, { left: '56px', top: '44px', 'font-size': '46px', 'font-weight': 700, color: '#7fd0e6' }); S(nm, { left: '56px', top: '122px', width: '800px', 'font-size': '72px', 'font-weight': 900, 'line-height': 1.08 }); S(fg, { left: '56px', top: '430px' }); S(n, { left: '56px', top: '700px', width: '790px' });
  const src = h('div', 'src', '', root), fc = [...fg.firstChild.children]; S(src, { left: '84px' });
  return t => {
    const r = c.timer[1], q = c.name[0] - .25, z = P(t, q, 1.5, E.io), k = lerp(k0, d.zoom, z), sx = lerp(X0 + q0[0] * k0, 1400, z), sy = lerp(Y0 + q0[1] * k0, 760, z), X = sx - q0[0] * k, Y = sy - q0[1] * k; m.to(k, X, Y); S(m.s, { opacity: 1 });
    ends.forEach(([e, p, dx, dy, al]) => S(e, { transform: `translate(${f1(X + p[0] * k + dx)}px,${f1(Y + p[1] * k + dy)}px) translateX(${al})`, opacity: P(t, q + 1.5, .4) }));
    [ln, ln2].forEach(e => S(e, { opacity: P(t, r + .1, .5) }));
    ps.forEach((p, i) => { const a = P(t, c.ask[0] - .5 + i * .22, .45, E.back), px = X + p.q[0] * k, py = Y + p.q[1] * k, gone = p.ok ? P(t, q + .2, .5) : P(t, r, .4); S(p.e, { left: '0px', top: '0px', x: px - 52, y: py - 130 - 110 * (1 - a) - (p.ok ? 24 * P(t, r, .3, E.back) * (1 - z) : 0), opacity: clamp(a * 3) * (1 - gone) }); if (p.ok) A(p.e.querySelector('path'), { fill: t >= r ? '#ffd229' : '#f5f2ea' }); });
    ch.draw(P(t, c.draw[0] - .1, 2.6, E.io)); S(sl, { opacity: P(t, c.sea[0] + (d.n === 12 ? .6 : 0), .4), 'stroke-width': 8 }); T(st, 'sea level'); S(st, { opacity: P(t, c.sea[0] + (d.n === 12 ? .6 : 0), .4) }); wk(t, c.timer);
    const o = P(t, q, .6); S(an, { opacity: o, x: -80 * (1 - o) }); rise(wh, t, q + .2, 14); rise(nm, t, q + .3, 20); fc.forEach((e, i) => rise(e, t, c.stats[0] + i * .3, 18)); rise(n, t, c.note[0], 16);
    T(src, t < q + .1 ? `${d.ex} · ${EXPL}` : (d.star || CARD)); S(src, { opacity: P(t, .6, .4) });
  };
};

TPL.half = (root, sc) => {
  const c = sc.cues, a = h('div', 'big d', '6 down, 6 to go', root), b = h('div', 'big', 'Guessing gets you 2 or 3. <span style="color:#ffd229;font-weight:800">4 or more is good.</span>', root); S(a, { top: '210px', 'font-size': '170px' }); S(b, { top: '450px', 'font-size': '60px', 'font-weight': 600, color: '#a9c0ae' });
  const s = svg('svg', { class: 'full', width: 1920, height: 1080 }, root), tot = TH.order.reduce((q, k) => q + TR[k].len + 1.1, -1.1), px = 1680 / tot; let x = 120;
  const it = TH.order.map((k, j) => { const t = TR[k], w = t.len * px, n = t.p.length - 1; let q = ''; t.p.forEach((m, i) => q += (i ? 'L' : 'M') + f1(x + w * i / n) + ' ' + f1(960 - m * .17)); const g = svg('g', {}, s), dn = j < 6; svg('path', { d: q + `L${f1(x + w)} 960L${f1(x)} 960Z`, fill: dn ? '#2b6343' : '#1b4029' }, g); svg('path', { d: q, fill: 'none', stroke: dn ? '#ffd229' : '#4f8a68', 'stroke-width': 5, 'stroke-linejoin': 'round', 'stroke-linecap': 'round' }, g); x += w + 1.1 * px; return g; });
  return t => { rise(a, t, .05); rise(b, t, c.s[0]); it.forEach((g, j) => { const k = P(t, .15 + j * .1, .45); S(g, { opacity: k, y: 50 * (1 - k) }); }); };
};
// the twelve at one scale: 46 px per km, heights stretched 2.2 times
TPL.recap = (root, sc) => {
  const c = sc.cues, hd = h('div', 'abs d', 'All twelve at the same scale <span style="color:#a9c0ae;font-weight:600">· pause to keep it</span>', root); S(hd, { left: '80px', top: '30px', 'font-size': '54px', 'font-weight': 800 });
  const srt = TH.order.slice().sort((a, b) => TR[b].len - TR[a].len), rows = [srt.slice(0, 3), srt.slice(3, 7), srt.slice(7)], PX = 46, VY = .1012, base = [262, 536, 752], BR = { 'PR 6': 'das ', 'PR 8': 'Ponta ', 'PR 22': 'Chão ', 'PR 20': 'do ', 'PR 11': 'dos ' }, s = svg('svg', { class: 'full', width: 1920, height: 1080 }, root), it = [];
  rows.forEach((r, j) => { let x = 80; r.forEach((k, i) => { const t = TR[k], w = t.len * PX, y0 = base[j], g = svg('g', {}, s), n = t.p.length - 1; if (j === 2) x = [80, 460, 840, 1220, 1560][i]; let d = ''; t.p.forEach((m, q) => d += (q ? 'L' : 'M') + f1(x + w * q / n) + ' ' + f1(y0 - m * VY));
    svg('path', { d: d + `L${f1(x + w)} ${y0}L${x} ${y0}Z`, fill: '#2b6343' }, g); svg('path', { d, fill: 'none', stroke: '#ffd229', 'stroke-width': 5, 'stroke-linejoin': 'round', 'stroke-linecap': 'round' }, g); svg('line', { x1: x, x2: x + w, y1: y0, y2: y0, stroke: '#7fd0e6', 'stroke-width': 4 }, g);
    const e = h('div', 'abs', `<b style="font-weight:800;color:#ffd229">${t.code}</b> · ${f1(t.len)} km<br>${BR[k] ? t.name.replace(BR[k], BR[k] + '<br>') : t.name}`, root); S(e, { left: x + 'px', top: y0 + 5 + 'px', 'font-size': '27px', 'line-height': '31px', 'font-weight': 600, 'white-space': 'nowrap' }); it.push({ g, e }); x += w + [44, 60][j]; }); });
  const q1 = h('div', 'abs d', '<span style="color:#ffd229;font-size:92px;font-weight:900;margin-right:30px;vertical-align:-12px">10+</span>You can read this island without a map. Take one anyway.', root), q2 = h('div', 'abs d', '<span style="color:#ffd229;font-weight:900">Your score?</span> Tell us in the comments, with the line that fooled you.', root);
  [q1, q2].forEach(e => S(e, { left: '80px', width: '1500px', 'font-size': '46px', 'font-weight': 700, 'white-space': 'nowrap' })); S(q1, { top: '896px' }); S(q2, { top: '922px' });
  const src = h('div', 'src', 'Heights stretched 2.2 times, blue line = sea level · Lengths: Visit Madeira · ' + EXPL, root); S(src, { left: '80px' });
  return t => { rise(hd, t, .1, 14); it.forEach((o, i) => { const k = P(t, .3 + i * .17, .5); S(o.g, { opacity: k, y: 30 * (1 - k) }); S(o.e, { opacity: k }); }); rise(q1, t, c.s1[0], 20); S(q1, { opacity: P(t, c.s1[0], .4) * (1 - P(t, c.com[0] - .35, .3)) }); rise(q2, t, c.com[0], 20); S(src, { opacity: P(t, 1, .4) }); };
};
// one set of axes, five lines in turn
TPL.first = (root, sc) => {
  const d = sc.data, c = sc.cues, hd = h('div', 'abs d', 'Which one first?', root); S(hd, { left: '120px', top: '56px', 'font-size': '84px', 'font-weight': 900 });
  const x0 = 120, px = 58.75, yb = 850, vy = .235, ax = svg('svg', { class: 'full', width: 1920, height: 1080 }, root); [500, 1000, 1500].forEach(m => { svg('line', { x1: x0, x2: x0 + 15 * px, y1: yb - m * vy, y2: yb - m * vy, stroke: '#2f6044', 'stroke-width': 1.5 }, ax); svg('text', { x: x0 + 15 * px + 14, y: yb - m * vy + 10, class: 'axis' }, ax).textContent = fmt(m) + ' m'; });
  [0, 5, 10, 15].forEach(k => svg('text', { x: x0 + k * px, y: yb + 44, 'text-anchor': k ? (k === 15 ? 'end' : 'middle') : 'start', class: 'axis' }, ax).textContent = k ? k + ' km' : 'start');
  const it = d.items.map(([code, lab, num, sub, q], i) => { const t = TR[code], ch = chart(root, code, { x0, x1: x0 + t.len * px, yT: yb - 1900 * vy, yB: yb, vmin: 0, vmax: 1900, base: yb, stroke: '#ffd229', fill: '#2b6343', lw: 8 }), b = h('div', 'abs d', `<span style="font-size:124px;font-weight:900;color:#ffd229;line-height:1;letter-spacing:-.03em">${num}</span><span style="font:600 38px Inter;letter-spacing:0;margin-left:28px">${sub}</span>`, root); S(b, { left: '120px', top: '196px', 'white-space': 'nowrap' });
    const r = h('div', 'panel', `<div style="font-size:32px;font-weight:600" class=lb>${lab}</div><div class=d style="font-size:${t.name.length > 26 ? 37 : 42}px;font-weight:800;margin-top:6px;white-space:nowrap">${t.name}</div>`, root); S(r, { left: '1150px', top: 188 + i * 136 + 'px', width: '690px', height: '120px', padding: '16px 28px', 'border-radius': '22px' }); return { ch, b, r, q, lb: r.querySelector('.lb') }; });
  const sea = svg('line', { x1: x0, x2: x0 + 15 * px, y1: yb, y2: yb, stroke: '#7fd0e6', 'stroke-width': 5, 'stroke-linecap': 'round' }, svg('svg', { class: 'full', width: 1920, height: 1080 }, root));
  const st = h('div', 'abs d', 'Check the official status on the day you go.', root), src = h('div', 'src', 'Same scale for all five, heights stretched 4 times, blue line = sea level · Visit Madeira, ' + EXPL.replace('Profile: ', 'profiles: '), root); S(st, { left: '120px', top: '930px', 'font-size': '54px', 'font-weight': 800 });
  return t => { rise(hd, t, .1); S(ax, { opacity: P(t, .3, .5) }); it.forEach((o, i) => { const a = c[o.q][0], nx = i < 4 ? c[it[i + 1].q][0] : 1e9, out = P(t, nx - .3, .3), on = t >= a - .1 && t < nx - .15; o.ch.draw(P(t, a, 1.5, E.io)); S(o.ch.s, { opacity: 1 - out }); S(o.b, { opacity: P(t, a + .3, .4) * (1 - out), y: 20 * (1 - P(t, a + .3, .4)) }); const k = P(t, a - .1, .45); S(o.r, { opacity: k, x: 60 * (1 - k), background: on ? '#ffd229' : '#1f4d32', color: on ? '#143322' : '#f5f2ea' }); }); S(sea, { opacity: P(t, .3, .5) }); rise(st, t, c.st[0], 20); S(src, { opacity: P(t, .8, .4) }); };
};
TPL.pitch = (root, sc) => {
  const d = sc.data, l0 = sc.lines[0], at = f => lerp(l0[0], l0[1], f), t0 = TR[d.code], l = h('div', 'abs', `<div style="width:210px;height:210px;border-radius:46px;overflow:hidden;box-shadow:0 0 0 4px #f5f2ea55">${TH.icon}</div><div class=d style="font-size:122px;font-weight:900;line-height:1;margin-top:44px">Madeira Ativa</div><div style="font-size:46px;font-weight:600;color:#a9c0ae;margin-top:24px;line-height:1.35">Every trail in this quiz,<br>and today's official status</div>`, root); S(l, { left: '140px', top: '250px', width: '900px' });
  const ph = h('div', 'panel', null, root); S(ph, { left: '1130px', top: '70px', width: '560px', height: '940px', background: '#f5f2ea', border: '14px solid #0b1f13', 'border-radius': '64px', overflow: 'hidden', color: '#17301f' });
  const nm = h('div', 'abs d', `<span class=code style="font-size:34px;line-height:54px">${t0.code}</span><div style="font-size:54px;font-weight:800;margin-top:14px;white-space:nowrap">${t0.name}</div>`, ph); S(nm, { left: '36px', top: '50px' });
  const is = island(ph, { x: 36, y: 212, w: 460, ...PAPER, hi: d.code, towns: 0, hw: 7 }), bx = h('div', 'abs', null, ph); S(bx, { left: '-1144px', top: '-84px', width: '1920px', height: '1080px' }); const ch = chart(bx, d.code, { x0: 1180, x1: 1640, yT: 540, yB: 670, vmin: 1050, vmax: 1450, base: 690, stroke: '#1f4d32', fill: '#cfdcc3', lw: 7 });
  const row = (y, a, b) => { const e = h('div', 'abs', `<span style="color:#5d6f60">${a}</span><span style="font-weight:800">${b}</span>`, ph); S(e, { left: '36px', top: y + 'px', width: '460px', display: 'flex', 'justify-content': 'space-between', 'font-size': '34px', 'font-weight': 600, padding: '15px 0', 'border-top': '2px solid #d8cdb4' }); return e; };
  const r1 = row(634, 'Official length', f1(t0.len) + ' km'), r2 = row(708, 'Official time', t0.time), r3 = h('div', 'abs', '<i style="width:24px;height:24px;border-radius:50%;background:#ffd229;display:block"></i>Official status today', ph); S(r3, { left: '36px', top: '796px', width: '460px', height: '84px', 'border-radius': '24px', background: '#1f4d32', color: '#f5f2ea', 'font-size': '34px', 'font-weight': 700, display: 'flex', 'align-items': 'center', 'justify-content': 'center', gap: '20px' });
  return t => { rise(l, t, .05); const k = P(t, .1, .6); S(ph, { opacity: k, y: 90 * (1 - k) }); is.draw(t, .7); ch.draw(P(t, at(.24), 1.5, E.io)); S(ch.s, { opacity: P(t, at(.24), .3) }); rise(r1, t, at(.42), 16); rise(r2, t, at(.5), 16); const q = P(t, at(.66), .45, E.back); S(r3, { opacity: clamp(q * 2), scale: .8 + .2 * q }); };
};
TPL.endcard = (root, sc) => { const i = h('img', 'abs', null, root); i.src = 'data:image/png;base64,' + TL.theme.endcard; S(i, { inset: 0, width: '1920px', height: '1080px' }); return () => {}; };
TPL.endscreen = (root, sc) => {
  const a = h('div', 'big d', sc.data.title, root); S(a, { top: '110px', 'font-size': '84px' });
  const b = h('div', 'abs', '', root), e = h('div', 'abs', '', root); [[b, 130], [e, 1010]].forEach(([x, l]) => S(x, { left: l + 'px', top: '300px', width: '780px', height: '439px', 'border-radius': '20px', background: '#0f2819', border: '3px solid #2f6044' }));
  const l1 = h('div', 'abs d', sc.data.l1, root), l2 = h('div', 'abs d', sc.data.l2, root); S(l1, { left: '130px', top: '762px', 'font-size': '40px', 'font-weight': 700 }); S(l2, { left: '1010px', top: '762px', 'font-size': '40px', 'font-weight': 700 });
  return t => { rise(a, t, .2); [b, l1].forEach(x => rise(x, t, .4)); [e, l2].forEach(x => rise(x, t, .6)); };
};
