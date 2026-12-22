// Deterministic scene player. TPL.name = (root, sc, H) => draw(t); t = seconds from scene start. seek(T) returns true if anything changed.
const TPL = {}; let DIRTY = true;
const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
const E = { out: x => 1 - Math.pow(1 - x, 3), io: x => x < .5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2, lin: x => x, back: x => 1 + 2.2 * Math.pow(x - 1, 3) + 1.2 * Math.pow(x - 1, 2) };
const P = (t, at, dur = .5, e = E.out) => e(clamp((t - at) / dur));           // progress of a tween that starts at `at`
const lerp = (a, b, k) => a + (b - a) * k;
const h = (tag, cls, html, parent) => { const e = document.createElement(tag); if (cls) e.className = cls; if (html != null) e.innerHTML = html; if (parent) parent.appendChild(e); return e; };
const svg = (tag, at, parent) => { const e = document.createElementNS('http://www.w3.org/2000/svg', tag); for (const k in at) e.setAttribute(k, at[k]); if (parent) parent.appendChild(e); return e; };
const _s = new WeakMap();
// S(el, {opacity, x, y, scale, rot, ...css}) — writes only when the rounded value changes
const S = (el, o) => {
  let c = _s.get(el); if (!c) _s.set(el, c = {});
  if ('x' in o || 'y' in o || 'scale' in o || 'rot' in o) { const g = k => k in o ? o[k] : (k === 'scale' ? 1 : 0);
    o.transform = `translate(${g('x').toFixed(1)}px,${g('y').toFixed(1)}px) scale(${g('scale').toFixed(4)}) rotate(${g('rot').toFixed(2)}deg)`; delete o.x; delete o.y; delete o.scale; delete o.rot; }
  for (const k in o) { const v = k === 'opacity' ? (+o[k]).toFixed(3) : String(o[k]); if (c[k] !== v) { c[k] = v; el.style.setProperty(k, v); DIRTY = true; } }
};
const A = (el, o) => { let c = _s.get(el); if (!c) _s.set(el, c = {}); for (const k in o) { const v = typeof o[k] === 'number' ? (+o[k].toFixed(2)).toString() : String(o[k]); if (c['@' + k] !== v) { c['@' + k] = v; el.setAttribute(k, v); DIRTY = true; } } };
const T = (el, s) => { if (el._t !== s) { el._t = s; el.textContent = s; DIRTY = true; } };
const C = (el, name, on) => { if (el.classList.contains(name) !== !!on) { el.classList.toggle(name, !!on); DIRTY = true; } };
const rise = (el, t, at, dy = 34, dur = .55) => { const k = P(t, at, dur); S(el, { opacity: k, y: dy * (1 - k) }); };  // fade + rise in
const fmt = n => Math.round(n).toLocaleString('en-US');
const RUN = {}; const XF = .35;
let stage, bgDraw = null;
function BOOT() { stage = document.getElementById('stage'); if (window.BG) bgDraw = window.BG(document.getElementById('bg')); seek(0); }
function seek(G) {
  DIRTY = false; if (bgDraw) bgDraw(G, TL);
  for (const sc of TL.scenes) {
    const on = G >= sc.t0 - 1e-6 && G < sc.t0 + sc.dur + (sc.i === TL.scenes.length - 1 ? 1 : XF) - 1e-6, r = RUN[sc.i];
    if (!on) { if (r) { r.el.remove(); delete RUN[sc.i]; DIRTY = true; } continue; }
    let q = r; if (!q) { const el = h('section', 'scene tpl-' + sc.tpl, null, stage); if (!TPL[sc.tpl]) throw new Error('no template ' + sc.tpl); q = RUN[sc.i] = { el, draw: TPL[sc.tpl](el, sc) }; DIRTY = true; }
    const t = G - sc.t0, inn = sc.i === 0 ? 1 : P(t, 0, XF, E.lin), out = t > sc.dur ? 1 - clamp((t - sc.dur) / XF) : 1;
    S(q.el, { opacity: Math.min(inn, out), 'z-index': sc.i }); q.draw(Math.min(t, sc.dur + XF), sc);
  }
  return DIRTY;
}
