const I = TL.theme.icons, ico = n => I[n];
const word = w => { const m = w.match(/^(o|a|um) (.+)$/); return m ? `<span class=art>${m[1]}</span>${m[2]}` : w; };
// azulejo background: a quiet tile lattice that drifts a few pixels between scenes (kept static inside a scene so frames can be reused)
window.BG = el => {
  const s = 240, q = `<g fill="none" stroke="#15392e" stroke-width="5"><path d="M120 0C120 70 70 120 0 120M120 0C120 70 170 120 240 120M120 240C120 170 70 120 0 120M120 240C120 170 170 120 240 120"/><circle cx="120" cy="120" r="30"/><path d="M120 60l18 42 42 18-42 18-18 42-18-42-42-18 42-18z"/><circle cx="0" cy="0" r="46"/><circle cx="240" cy="0" r="46"/><circle cx="0" cy="240" r="46"/><circle cx="240" cy="240" r="46"/></g>`;
  el.innerHTML = `<svg width="1920" height="1080"><defs><pattern id="az" width="${s}" height="${s}" patternUnits="userSpaceOnUse">${q}</pattern><radialGradient id="vg" cx=".5" cy=".42" r=".75"><stop offset="0" stop-color="#0d2a22" stop-opacity=".94"/><stop offset=".55" stop-color="#0d2a22" stop-opacity=".78"/><stop offset="1" stop-color="#0d2a22" stop-opacity=".25"/></radialGradient></defs><rect width="1920" height="1080" fill="#0d2a22"/><rect width="1920" height="1080" fill="url(#az)"/><rect width="1920" height="1080" fill="url(#vg)"/></svg>`;
  return () => {};
};
function head(root, d) {
  h('div', 'bar', `<span><span class=rn>ROUND ${d.round}</span><b>${d.rname}</b></span><span>Question <b>${d.n}</b> of 24</span>`, root);
  const dd = h('div', 'dots', null, root); for (let i = 1; i <= 24; i++) h('i', i <= d.n ? 'on' : '', null, dd);
}
function ring(root) {
  const g = svg('svg', { class: 'ring', viewBox: '0 0 360 360' }, root);
  svg('circle', { cx: 180, cy: 180, r: 166, fill: '#12362b', stroke: '#1f4639', 'stroke-width': 14 }, g);
  const c = svg('circle', { cx: 180, cy: 180, r: 166, fill: 'none', stroke: '#ffc53d', 'stroke-width': 14, 'stroke-linecap': 'round', transform: 'rotate(-90 180 180)', 'stroke-dasharray': 1043 }, g);
  return (t, q) => { const k = q ? clamp((t - q[0]) / (q[1] - q[0])) : 0; A(c, { 'stroke-dashoffset': 1043 * k, opacity: k >= 1 ? 0 : 1 }); };
}
const speak = (el, t, l, base = 1) => { if (!l) return 0; const k = P(t, l[0], .18) * (1 - P(t, l[1], .3)); return k; };

TPL.hook = (root, sc) => {
  const c = sc.cues, ic = h('div', 'ico', ico('bus'), root); S(ic, { width: '380px', height: '380px', margin: '-190px 0 0 -190px', top: '330px' });
  const L = h('div', 'card d', `<span class=art>o</span>autocarro<span class=fl>${ico('flag:pt')}</span>`, root), R = h('div', 'card d', `<span class=art>o</span>ônibus<span class=fl>${ico('flag:br')}</span>`, root);
  S(L, { left: '120px' }); S(R, { left: '1000px' });
  const n = h('div', 'note c d', 'Same language. Different word.', root); S(n, { 'font-size': '60px', top: '910px' });
  return t => { const k = P(t, 0, .5, E.back); S(ic, { opacity: 1, scale: .8 + .2 * k });
    rise(L, t, c.pt[0] - .1); rise(R, t, c.br[0] - .1); C(L, 'ok', t >= c.pt[0]); C(R, 'ok', 0); S(R, { background: '#ffd83a' }); rise(n, t, c.same[0]); };
};
TPL.rules = (root, sc) => {
  const c = sc.cues, a = h('div', 'big d', 'Portugal <span style="color:#a9c4b6">or</span> Brazil?', root); S(a, { top: '150px', 'font-size': '150px' });
  const items = [['24', 'questions', 'q'], ['4', 'rounds, each one harder', 'r'], ['1', 'point for every right answer', 'p']].map(([n, s, cue], i) => {
    const b = h('div', 'abs', `<div class=d style="font-size:190px;font-weight:900;color:#ffc53d;line-height:1">${n}</div><div style="font-size:44px;font-weight:600;margin-top:14px;line-height:1.25">${s}</div>`, root); S(b, { left: 160 + i * 560 + 'px', top: '470px', width: '480px', 'text-align': 'center' }); return [b, cue]; });
  return t => { rise(a, t, .1); items.forEach(([b, q]) => rise(b, t, c[q][0])); };
};
TPL.round = (root, sc) => {
  const d = sc.data, a = h('div', 'big d', `Round ${d.round}`, root), b = h('div', 'big d', d.rname, root), e = h('div', 'big', d.rule, root);
  S(a, { top: '300px', 'font-size': '64px', color: '#ffc53d' }); S(b, { top: '392px', 'font-size': '144px' }); S(e, { top: '610px', 'font-size': '50px', 'font-weight': 600, color: '#a9c4b6' });
  return t => { rise(a, t, .1); rise(b, t, .22); rise(e, t, sc.lines[1] ? sc.lines[1][0] : .8); };
};
TPL.pick = (root, sc) => {
  const d = sc.data, c = sc.cues; head(root, d); const rg = ring(root), ic = h('div', 'ico', ico(d.icon), root), en = h('div', 'eng d', d.en, root);
  const mk = (w, x, key, flag, nm) => { const e = h('div', 'card d', `<span class=key>${key}</span><span>${word(w)}</span><span class=fl>${ico(flag)}</span><span class=pl>${nm}</span>`, root); S(e, { left: x + 'px' }); const s = w.length; if (s > 13) S(e, { 'font-size': '76px' }); return e; };
  const ptLeft = d.left === 'pt', A1 = mk(ptLeft ? d.pt : d.br, 140, 'A', ptLeft ? 'flag:pt' : 'flag:br', ptLeft ? 'Portugal' : 'Brazil'), B1 = mk(ptLeft ? d.br : d.pt, 980, 'B', ptLeft ? 'flag:br' : 'flag:pt', ptLeft ? 'Brazil' : 'Portugal');
  const pt = ptLeft ? A1 : B1, br = ptLeft ? B1 : A1, n = d.note ? h('div', 'note c', d.note, root) : null;
  return t => {
    const r = c.timer[1]; S(ic, { scale: .7 + .3 * P(t, .05, .45, E.back), opacity: P(t, 0, .2) }); rise(en, t, .15, 20); rise(A1, t, .3); rise(B1, t, .42); rg(t, c.timer);
    C(pt, 'ok', t >= r); C(br, 'no', t >= r);
    [[pt, c.pt], [br, c.br]].forEach(([e, l]) => { const f = e.querySelector('.fl'), p = e.querySelector('.pl'), k = P(t, r + .02, .4, E.back); S(f, { scale: k, opacity: t >= r ? 1 : 0 }); S(p, { opacity: P(t, r + .1, .3) });
      const s = speak(e, t, l); if (t > .9) S(e, { y: -10 * s, scale: 1 + .025 * s }); });
    if (n) rise(n, t, c.note ? c.note[0] : r + .5, 20);
  };
};
TPL.opt3 = (root, sc) => {
  const d = sc.data, c = sc.cues; head(root, d); const rg = ring(root), ic = h('div', 'ico', ico(d.icon), root);
  const b = h('div', 'brsay d', `<span class=f>${ico('flag:br')}</span><span>${d.br}</span><span class=g>${d.en}</span>`, root);
  const os = d.opts.map((o, i) => { const e = h('div', 'opt d', `<span class=key>${'ABC'[i]}</span><span>${word(o[0])}</span>` + (o[0] === d.pt ? `<span class=fl>${ico('flag:pt')}</span>` : ''), root); S(e, { left: 140 + i * 560 + 'px' }); if (o[0].length > 13) S(e, { 'font-size': '56px' });
    const m = h('div', 'mean', o[0] === d.pt ? '' : '= ' + o[1], root); S(m, { left: 140 + i * 560 + 'px' }); return { e, m, ok: o[0] === d.pt }; });
  const n = d.note ? h('div', 'note c', d.note, root) : null; if (n) S(n, { top: '944px' });
  return t => {
    const r = c.timer[1]; S(ic, { scale: .7 + .3 * P(t, .05, .45, E.back), opacity: P(t, 0, .2) }); rise(b, t, c.br[0] - .1, 20); rg(t, c.timer);
    os.forEach((o, i) => { rise(o.e, t, c.ask[0] + .12 * i); C(o.e, 'ok', o.ok && t >= r); C(o.e, 'no', !o.ok && t >= r); S(o.m, { opacity: P(t, c.pt[1] + .1 + .15 * i, .4) });
      if (o.ok) { S(o.e.querySelector('.fl'), { scale: P(t, r, .4, E.back), opacity: t >= r ? 1 : 0 }); const s = speak(o.e, t, c.pt); if (t > r) S(o.e, { y: -10 * s, scale: 1 + .03 * s }); } });
    if (n) rise(n, t, c.note ? c.note[0] : r + .6, 20);
  };
};
TPL.listen = (root, sc) => {
  const d = sc.data, c = sc.cues; head(root, d); const g = svg('svg', { class: 'abs', width: 1920, height: 420, viewBox: '0 0 1920 420', style: 'top:170px' }, root), N = 72, bars = [];
  for (let i = 0; i < N; i++) bars.push(svg('rect', { x: 960 - N * 10 + i * 20, width: 11, rx: 5.5, y: 190, height: 11, fill: '#ffc53d' }, g));
  const ptc = h('div', 'card d', `<span class=f style="width:96px;height:96px;margin-right:30px">${ico('flag:pt')}</span>Portugal`, root), brc = h('div', 'card d', `<span class=f style="width:96px;height:96px;margin-right:30px">${ico('flag:br')}</span>Brazil`, root);
  S(ptc, { left: '140px', 'font-size': '84px' }); S(brc, { left: '980px', 'font-size': '84px' });
  const tb = h('div', 'abs', null, root); S(tb, { left: '460px', top: '596px', width: '1000px', height: '12px', 'border-radius': '6px', background: '#1f4639' }); const tf = h('div', 'abs', null, tb); S(tf, { height: '12px', left: 0, 'border-radius': '6px', background: '#ffc53d' });
  const s = h('div', 'sent d', d.html, root), e2 = h('div', 'alt', d.en, root), al = h('div', 'alt', `<span class=f>${ico(d.ans === 'pt' ? 'flag:br' : 'flag:pt')}</span>${d.alt}`, root), n = h('div', 'note c', d.note, root);
  S(s, { top: d.html.length > 60 ? '250px' : '270px' }); S(e2, { top: '392px' }); S(al, { top: '500px' });
  const ok = d.ans === 'pt' ? ptc : brc, no = d.ans === 'pt' ? brc : ptc;
  return t => {
    const r = c.timer[1]; let l = [c.a, c.b].find(l => t >= l[0] && t <= l[1]); const gone = P(t, r, .3);
    S(g, { opacity: 1 - gone }); if (gone < 1) bars.forEach((b, i) => { let v = .03; if (l) { const x = (t - l[0]) / (l[1] - l[0]) * (d.env.length - 1), j = Math.round(x - Math.abs(i - N / 2) * .32); v = Math.max(.03, (d.env[j] || 0) * (1 - Math.abs(i - N / 2) / N * 1.1)); } const hh = 11 + v * 330; A(b, { height: Math.round(hh), y: Math.round(210 - hh / 2) }); });
    rise(ptc, t, .2); rise(brc, t, .32); C(ok, 'ok', t >= r && d.ans === 'pt'); C(no, 'no', t >= r); if (d.ans === 'br') S(ok, { background: t >= r ? '#ffd83a' : '#fbf6e9' });
    const k = clamp((t - c.timer[0]) / (c.timer[1] - c.timer[0])); S(tb, { opacity: (t >= c.timer[0] ? 1 : 0) * (1 - gone) }); S(tf, { width: (1000 * (1 - k)).toFixed(0) + 'px' });
    rise(s, t, r + .1, 20); rise(e2, t, r + .35, 14); rise(al, t, c.alt[0], 14); rise(n, t, c.note[0], 14);
  };
};
TPL.trap = (root, sc) => {
  const d = sc.data, c = sc.cues; head(root, d);
  const w = h('div', 'big d', word(d.pt), root); S(w, { top: '210px', 'font-size': '168px' }); const q = h('div', 'big', `<span style="display:inline-block;width:56px;height:56px;vertical-align:-10px;margin-right:18px">${ico('flag:pt')}</span>${d.q}`, root); S(q, { top: '440px', 'font-size': '48px', 'font-weight': 600, color: '#a9c4b6' });
  const tb = h('div', 'abs', null, root); S(tb, { left: '460px', top: '548px', width: '1000px', height: '12px', 'border-radius': '6px', background: '#1f4639' }); const tf = h('div', 'abs', null, tb); S(tf, { height: '12px', left: 0, 'border-radius': '6px', background: '#ffc53d' });
  const os = d.opts.map((o, i) => { const e = h('div', 'card d', `<span class=key>${'AB'[i]}</span><span style="width:120px;height:120px;margin-right:32px">${ico(o[1])}</span><span>${o[0]}</span><span class=fl>${ico(i === d.ok ? 'flag:pt' : 'flag:br')}</span>`, root); S(e, { left: [140, 980][i] + 'px', 'font-size': o[0].length > 13 ? '58px' : '72px' }); return e; });
  const n = h('div', 'note c', d.note, root);
  return t => {
    const r = c.timer[1]; rise(w, t, .1); rise(q, t, c.ask[0], 16); os.forEach((e, i) => { rise(e, t, c.ask[0] + .25 + .5 * i); C(e, 'ok', i === d.ok && t >= r); C(e, 'no', i !== d.ok && t >= r); const at = i === d.ok ? r : c.br[0]; S(e.querySelector('.fl'), { scale: P(t, at, .4, E.back), opacity: t >= at ? 1 : 0 }); });
    const k = clamp((t - c.timer[0]) / (c.timer[1] - c.timer[0])); S(tb, { opacity: t >= c.timer[0] && t < r ? 1 : 0 }); S(tf, { width: (1000 * (1 - k)).toFixed(0) + 'px' }); rise(n, t, c.note[0], 14);
  };
};
TPL.score = (root, sc) => {
  const c = sc.cues, a = h('div', 'big d', 'Your score out of 24', root); S(a, { top: '130px', 'font-size': '96px' });
  const it = [['0–13', 'More surprises to come', 'thinking-face', 's1'], ['14–19', 'Café survivor', 'hot-beverage', 's2'], ['20–24', 'Nearly a local', 'noto:parrot', 's3']].map(([n, s, i, q], k) => {
    const b = h('div', 'abs', `<div style="width:170px;height:170px;margin:0 auto 26px">${ico(i)}</div><div class=d style="font-size:104px;font-weight:900;color:#ffc53d;line-height:1">${n}</div><div style="font-size:42px;font-weight:700;margin-top:22px;line-height:1.25">${s}</div>`, root); S(b, { left: 130 + k * 560 + 'px', top: '320px', width: '540px', height: '480px', 'text-align': 'center', 'border-radius': '36px', background: '#12362b', padding: '40px 24px' }); return [b, q]; });
  const n = h('div', 'note c d', 'Which word caught you out? Tell us in the comments.', root); S(n, { top: '880px', 'font-size': '50px', left: '160px', width: '1600px' });
  return t => { rise(a, t, .1); it.forEach(([b, q]) => rise(b, t, c[q][0])); rise(n, t, c.com[0]); };
};
TPL.recap = (root, sc) => {
  const a = h('div', 'big d', `All 24 on one screen <span style="color:#a9c4b6;font-weight:600">· pause to keep it</span>`, root); S(a, { top: '44px', 'font-size': '60px' });
  const R = sc.data.rows, els = []; const col = (x, w, rows, title, y0, rh) => { const g = h('div', 'abs', `<div style="font-size:26px;font-weight:800;color:#ffc53d;letter-spacing:.04em;height:44px">${title}</div>` + rows.map(r => `<div style="display:flex;height:${rh}px;align-items:center;border-top:2px solid #1f4639;font-size:31px;gap:14px"><span style="flex:1.06;color:#a9c4b6;font-weight:500">${r[0]}</span><span style="flex:1.2;font-weight:800">${r[1]}</span><span style="flex:1.1;color:#cfe0d6;font-weight:500">${r[2]}</span></div>`).join(''), root); S(g, { left: x + 'px', top: y0 + 'px', width: w + 'px' }); els.push(g); };
  const f = `<span style="display:inline-block;width:30px;height:30px;vertical-align:-6px;margin-right:8px">`; const H1 = `<div style="display:flex;gap:14px"><span style="flex:1.06">ENGLISH</span><span style="flex:1.2">${f}${ico('flag:pt')}</span>PORTUGAL</span><span style="flex:1.1">${f}${ico('flag:br')}</span>BRAZIL</span></div>`;
  col(100, 830, R.slice(0, 13), H1, 150, 58); col(970, 790, R.slice(13, 18), H1, 150, 58);
  const g = h('div', 'abs', `<div style="font-size:26px;font-weight:800;color:#ffc53d;letter-spacing:.04em;height:44px;display:flex;gap:14px"><span style="flex:.9">SAME WORD</span><span style="flex:1.1">${f}${ico('flag:pt')}</span>IN PORTUGAL</span><span style="flex:1">${f}${ico('flag:br')}</span>IN BRAZIL</span></div>` + R.slice(18).map(r => `<div style="display:flex;height:54px;align-items:center;border-top:2px solid #1f4639;font-size:31px;gap:14px"><span style="flex:.9;font-weight:800">${r[0]}</span><span style="flex:1.1;font-weight:600">${r[1]}</span><span style="flex:1;color:#cfe0d6;font-weight:500">${r[2]}</span></div>`).join(''), root); S(g, { left: '970px', top: '506px', width: '790px' }); els.push(g);
  return t => { rise(a, t, .1, 14); els.forEach((e, i) => rise(e, t, .25 + .18 * i, 24)); };
};
TPL.pitch = (root, sc) => {
  const c = sc.cues, p = h('div', 'abs', `<div style="font-size:34px;font-weight:600;color:#a9c4b6">You type</div><div class=d style="font-size:92px;font-weight:800;margin:6px 0 40px"><span style="display:inline-block;width:72px;height:72px;margin-right:22px;vertical-align:-8px">${ico('flag:br')}</span>ônibus</div><div style="font-size:34px;font-weight:600;color:#a9c4b6">In Portugal</div><div class=d style="font-size:120px;font-weight:900;color:#fff;margin-top:6px"><span style="display:inline-block;width:88px;height:88px;margin-right:22px;vertical-align:-8px">${ico('flag:pt')}</span>autocarro</div>`, root);
  S(p, { left: '980px', top: '290px', width: '800px' }); const l = h('div', 'abs', `<div style="width:250px;height:250px;margin-bottom:36px">${ico('noto:parrot')}</div><div class=d style="font-size:124px;font-weight:900;line-height:1">PapaGaio</div><div style="font-size:46px;font-weight:600;color:#a9c4b6;margin-top:22px;line-height:1.3">European Portuguese,<br>not Brazilian</div>`, root); S(l, { left: '160px', top: '250px', width: '760px' });
  const k = [...p.children]; return t => { rise(l, t, .1); rise(k[0], t, c.look[0]); rise(k[1], t, c.look[0] + .15); rise(k[2], t, c.look[0] + 1.5); rise(k[3], t, c.look[0] + 1.7); };
};
TPL.endcard = (root, sc) => { const i = h('img', 'abs', null, root); i.src = 'data:image/png;base64,' + TL.theme.endcard; S(i, { inset: 0, width: '1920px', height: '1080px' }); return () => {}; };
TPL.endscreen = (root, sc) => {
  const a = h('div', 'big d', sc.data.title, root); S(a, { top: '110px', 'font-size': '84px' });
  const b = h('div', 'abs', '', root), e = h('div', 'abs', '', root); [[b, 130], [e, 1010]].forEach(([x, l]) => S(x, { left: l + 'px', top: '300px', width: '780px', height: '439px', 'border-radius': '20px', background: '#12362b', border: '3px solid #1f4639' }));
  const l1 = h('div', 'abs d', sc.data.l1, root), l2 = h('div', 'abs d', sc.data.l2, root); S(l1, { left: '130px', top: '762px', 'font-size': '40px', 'font-weight': 700 }); S(l2, { left: '1010px', top: '762px', 'font-size': '40px', 'font-weight': 700 });
  return t => { rise(a, t, .2); [b, l1].forEach(x => rise(x, t, .4)); [e, l2].forEach(x => rise(x, t, .6)); };
};
