// Home on a big screen: the island on a map with layers and an hour slider, a
// planner that answers with real buses there and back, a day to put together
// and the island at a glance. pages.js loads it from 1100 px up; below that Home
// stays the phone's page, and only a shared day (?day=) is shown above it.
// Data, warnings, translations and rows are the ones the rest of the site uses.
(function () {
  var t = MA.t, esc = MA.esc, U = MA.ui, root = document.getElementById('desk');
  if (!root || root.dataset.on) return;
  root.dataset.on = '1';
  var $ = function (s) { return root.querySelector(s); };
  var fmt = U.fmt;
  function pad(n) { return (n < 10 ? '0' : '') + n; }
  function hm(m) { return pad(Math.floor(m / 60) % 24) + ':' + pad(m % 60); }
  function dur(m) { return U.dur(m); }
  var clk = madeiraClock(), TODAY = clk.date, NOWMIN = +clk.time.slice(0, 2) * 60 + +clk.time.slice(3, 5);
  var NOWH = Math.min(22, Math.max(6, Math.floor(NOWMIN / 60))), H = NOWH;
  // From three in the afternoon a walk is planned for tomorrow; ?day= names
  // another day and, after it, what was put into it: 2027-01-02|t:PR 8|e:<event>.
  // Each part is encoded on its own, since an event's name may hold a "|".
  var DEF = NOWMIN >= 15 * 60 ? MA.addDays(TODAY, 1) : TODAY;
  var SHARE = (new URLSearchParams(location.search).get('day') || '').split('|').map(function (x) { try { return decodeURIComponent(x); } catch (e) { return x; } });
  var okDay = /^\d{4}-\d\d-\d\d$/.test(SHARE[0]) && !isNaN(Date.parse(SHARE[0])) && new Date(SHARE[0]).toISOString().slice(0, 10) === SHARE[0];
  var expired = okDay && SHARE[0] < TODAY && SHARE.length > 1;
  if (!okDay || SHARE[0] < TODAY) SHARE = null;
  var PLAN = SHARE ? SHARE[0] : DEF;
  var AHEAD = Math.round((Date.parse(PLAN) - Date.parse(TODAY)) / 864e5), OFF = 24 * AHEAD, LATE = AHEAD > 0;
  function dayWord() { return AHEAD === 0 ? t('Today', 'Hoje') : AHEAD === 1 ? t('Tomorrow', 'Amanhã') : esc(U.longDate(PLAN)); }
  // Where the weather is read. The label stands off the point (dx, dy in px),
  // so it covers neither the town's name nor its events.
  var WXP = [['Funchal', 32.648, -16.908, -34, 24], ['Pico do Arieiro', 32.735, -16.929, 12, -44], ['Santana', 32.801, -16.888, 18, -62], ['Porto Moniz', 32.866, -17.167, -8, -54],
    ['São Vicente', 32.797, -17.044, -34, -60], ['Calheta', 32.718, -17.177, -84, 16], ['Machico', 32.7176, -16.769, 28, -12], ['Ribeira Brava', 32.674, -17.062, -44, 22], ['✈', 32.698, -16.774, 18, 6]];
  var TOWNS = [['Funchal', 32.649, -16.9085], ['Machico', 32.7176, -16.769], ['Santana', 32.801, -16.888], ['São Vicente', 32.797, -17.044], ['Calheta', 32.718, -17.177], ['Porto Moniz', 32.866, -17.167], ['Ribeira Brava', 32.674, -17.062]];
  var PLACES = TOWNS.concat([['Câmara de Lobos', 32.65, -16.977], ['Curral das Freiras', 32.72, -16.964], ['Santa Cruz', 32.6883, -16.793], ['Camacha', 32.679, -16.848], ['Porto da Cruz', 32.771, -16.83], ['Seixal', 32.825, -17.103],
    ['Ponta do Sol', 32.681, -17.101], ['Porto Santo', 33.07, -16.34], ['Caniço', 32.65, -16.837], ['São Jorge', 32.828, -16.905], ['Faial', 32.788, -16.854]]);
  var CAMS = [['Pico do Arieiro', 'pico-do-arieiro', 32.7357, -16.9285], ['Rabaçal', 'rabacal-madeira', 32.755, -17.134], ['Achada do Teixeira', 'achada-do-teixeira', 32.765, -16.92], ['Funchal', 'funchal-baia-do-funchal', 32.644, -16.911]];
  function fold(s) { return String(s || '').toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g, ''); }
  function townOf(loc) {
    var n = fold(loc), best = null;
    PLACES.forEach(function (p) { if (n.indexOf(fold(p[0])) >= 0 && (!best || p[0].length > best[0].length)) best = p; });
    return best;
  }
  var D = { lev: [], geo: null, ev: [], evPlan: [], ships: [], wx: null, warn: [], sea: null, rise: null, set: null }, RANK = [], BUS = null, busTried = false;
  var DESK = function () { return document.documentElement.classList.contains('desk'); };

  // ------------------------------------------------------------ data
  var url = function (path, la, lo) {
    return '/ativa/api/om/' + path + '?latitude=' + la.join(',') + '&longitude=' + lo.join(',');
  };
  function soon(p, ms) { return Promise.race([p, new Promise(function (ok) { setTimeout(function () { ok(null); }, ms); })]); }
  Promise.all([MA.get('/ativa/levadas.json'), MA.get('/ativa/trails_geo.json'), MA.get('/ativa/events.json'), MA.get('/ativa/cruise_calls.json'),
    soon(MA.get('https://api.ipma.pt/open-data/forecast/warnings/warnings_www.json'), 6000),
    soon(MA.get('/ativa/api/om/marine?latitude=32.63&longitude=-16.92&current=wave_height,sea_surface_temperature&timezone=Atlantic%2FMadeira'), 6000)]).then(function (r) {
    D.lev = (r[0] && r[0].levadas) || []; D.geo = r[1]; D.sea = r[5] && r[5].current;
    var all = (r[2] && r[2].events) || [], on = function (day) {
      return U.dedupe(all.filter(function (e) { return e.date <= day && (e.date_end || e.date) >= day; }).map(function (e) { return e.date < day ? Object.assign(U.onDay(e, day), { time: '' }) : e; })).sort(U.byTime);
    };
    D.all = all; D.ev = on(TODAY); D.evPlan = on(PLAN);
    D.ships = ((r[3] && r[3].calls) || []).filter(function (x) { return x.superseded !== true && x.superseded !== 'True' && x.arrival && x.departure && x.arrival.slice(0, 10) <= TODAY && x.departure.slice(0, 10) >= TODAY; });
    // The warnings that touch the hours a walk takes on the day it is planned for.
    D.warn = (r[4] || []).filter(function (w) { return w.awarenessLevelID !== 'green' && w.startTime <= PLAN + 'T18:00' && w.endTime >= PLAN + 'T09:00'; });
    D.wxTrails = D.lev.filter(function (l) { return l.center && l.status !== 'closed' && l.island !== 'Porto Santo'; });
    layout(); fill();
    var pts = WXP.map(function (p) { return [p[1], p[2]]; }).concat(D.wxTrails.map(function (l) { return l.center; }));
    return soon(MA.get(url('forecast', pts.map(function (p) { return p[0].toFixed(4); }), pts.map(function (p) { return p[1].toFixed(4); })) +
      '&hourly=temperature_2m,precipitation_probability,wind_speed_10m,wind_gusts_10m,wind_direction_10m,weather_code&daily=sunrise,sunset&forecast_days=' + Math.max(2, Math.min(16, AHEAD + 1)) + '&timezone=Atlantic%2FMadeira'), 12000);
  }).then(function (w) {
    D.wx = Array.isArray(w) ? w : null;
    if (D.wx && D.wx[0].daily) {
      var f = function (s) { return +s.slice(11, 13) + (+s.slice(14, 16)) / 60; };
      D.rise = f(D.wx[0].daily.sunrise[0]); D.set = f(D.wx[0].daily.sunset[0]);
      var dl = D.wx[0].daily, di = Math.min(AHEAD, dl.sunset.length - 1);
      D.riseP = f(dl.sunrise[di]); D.setP = f(dl.sunset[di]);
      D.riseT = D.wx[0].daily.sunrise[0].slice(11, 16); D.setT = D.wx[0].daily.sunset[0].slice(11, 16);
    }
    MEMO = {}; rank(); fill();
    // The network and timetables (300 KB on the wire) after the page is up.
    var s = document.createElement('script');
    s.src = MA_LANG_SRC('en').replace('lang/en.js', 'busnet.js');
    s.onload = function () { MABus().then(function (b) { BUS = b; busDone(); }); };
    s.onerror = busDone;
    document.head.appendChild(s);
  });
  function busDone() { busTried = true; results(); paintDay(); }
  MA.onLang(function () { stop(); layout(); fill(); });

  // Same weights as trail-core.js rankToday, over the day the walk is for.
  function rank() {
    RANK = D.wxTrails.map(function (l, i) {
      var h = (D.wx && D.wx[WXP.length + i] || {}).hourly || {};
      var rain = 0, wind = 0, n = 0;
      if (h.temperature_2m) for (var k = 9 + OFF; k <= 17 + OFF; k++) { if (h.temperature_2m[k] == null) continue; rain += h.precipitation_probability[k] || 0; wind = Math.max(wind, h.wind_speed_10m[k] || 0); n++; }
      rain = n ? Math.round(rain / n) : null;
      var warn = warnFor(l, D.warn);
      return { l: l, h: n ? h : null, rain: rain, wind: Math.round(wind), warn: warn, score: rain * 1.3 + wind * 0.7 + (l.status === 'partial' ? 30 : 0) + (warn ? warn.penalty : 0) };
    }).sort(function (a, b) { return a.score - b.score; });
  }
  function noon(p) { if (!p.h) return ''; var k = 13 + OFF; return MA.emo(p.h.weather_code[k]) + ' ' + Math.round(p.h.temperature_2m[k]) + '°'; }

  // ------------------------------------------------------------ layout
  var dayCard = function () {
    return '<aside class="card dk-day" id="dkDay"><div class="lbl">' + t('My day', 'O meu dia') + ' · ' + esc(U.longDate(PLAN)) + '</div><ol id="dkList"></ol><div id="dkNote"></div>' +
      '<div class="dk-share" id="dkShare" hidden><div class="qr" id="dkQr"></div><div><button class="btn ghost" id="dkCopy" type="button">' + t('Copy link', 'Copiar ligação') + '</button><div>' +
      t('Scan to open this day on your phone.', 'Leia o código para abrir este dia no telemóvel.') + '</div></div></div></aside>';
  };
  var wasDark = document.documentElement.classList.contains('dark');
  var map = null, G = {}, ON = { weather: 1, trails: 1, events: 1, webcams: 0, buses: 0, ships: 1 }, CNT = {};
  function layout() {
    if (map) { map.remove(); map = null; }
    root.className = 'dk';
    if (!DESK()) { root.innerHTML = DAY.length || SHARE || expired ? dayCard() : ''; wireDay(); return; }
    var hr = +clk.time.slice(0, 2);
    root.innerHTML = '<div class="dk-greet"><h1>' + (hr < 5 || NOWMIN >= ((D.set || 18.5) - 1) * 60 ? t('Good evening', 'Boa noite') : hr < 12 ? t('Good morning', 'Bom dia') : t('Good afternoon', 'Boa tarde')) + '</h1><span class="date">' + esc(U.longDate(TODAY)) + '</span>' +
      '<div class="dk-find"><input id="dkQ" type="search" autocomplete="off" role="combobox" aria-expanded="false" aria-controls="dkHits" placeholder="' + t('Trails, events, towns', 'Percursos, eventos, localidades') + '" aria-label="' + t('Search', 'Pesquisar') + '"><kbd>' + (/Mac/.test(navigator.platform) ? '⌘K' : 'Ctrl K') + '</kbd><div class="dk-hits" id="dkHits" role="listbox" hidden></div></div></div>' +
      '<div class="dk-stage"><div class="dk-map"><div class="dk-frame"><div id="dkMap"></div><div id="dkNight"></div><div class="dk-layers" id="dkLayers"></div></div>' +
      '<div class="dk-time"><div><div class="clock num" id="dkClock"></div><div class="what" id="dkTod"></div></div><div class="dk-track"><span class="dk-sun" id="dkRise"></span><span class="dk-sun" id="dkSet"></span>' +
      '<input type="range" id="dkHour" min="6" max="22" step="1" aria-label="' + t('Hour of the day', 'Hora do dia') + '"><div class="dk-ticks num"><span>06</span><span>08</span><span>10</span><span>12</span><span>14</span><span>16</span><span>18</span><span>20</span><span>22</span></div></div>' +
      '<div class="btns"><button class="btn ghost" id="dkNow" type="button">' + t('Now', 'Agora') + '</button><button class="btn ghost" id="dkPlay" type="button">▶ ' + t('Play the day', 'Ver o dia') + '</button></div></div></div>' +
      '<aside class="dk-side"><div class="card"><div class="lbl">' + t('Today', 'Hoje') + '</div><div class="dk-stats" id="dkStats"></div></div>' +
      '<div class="card"><div class="lbl">' + t('Best trails', 'Melhores percursos') + ' · ' + dayWord() + '</div><div id="dkBest" style="margin-top:6px"></div></div>' +
      '<div class="card"><div class="lbl" id="dkAtL"></div><div id="dkAt" style="margin-top:6px"></div></div></aside></div>' +
      '<section class="dk-sec"><div class="dk-h"><h2>' + t('Where to go?', 'Onde ir?') + '</h2><div class="dk-seg">' + [0, 1, 2, 3].map(function (n) {
        var d = MA.addDays(TODAY, n);
        return '<a href="?day=' + d + '"' + (d === PLAN ? ' class="on" aria-current="date"' : '') + '>' + (n === 0 ? t('Today', 'Hoje') : n === 1 ? t('Tomorrow', 'Amanhã') : esc(U.longDate(d).replace(/,?\s*\d{4}.*$/, ''))) + '</a>';
      }).join('') + '</div><a class="dk-bus" href="/ativa/bus">' + t('Plan any trip by bus', 'Planear qualquer viagem de autocarro') + ' →</a></div><p>' +
      t('Open trails that fit your time, by the forecast along the route, with the buses there and back.', 'Percursos abertos que cabem no seu tempo, pela previsão ao longo do percurso, com os autocarros de ida e volta.') + '</p>' +
      '<div class="dk-plan"><div><div class="dk-ask" id="dkAsk"></div><p class="dk-why" id="dkWhy" aria-live="polite"></p><div class="dk-res" id="dkRes"></div><h2 style="font-size:20px;margin:26px 0 0">' + t('Events', 'Eventos') + ' <span style="color:var(--soft);font-weight:500">' + dayWord() + '</span></h2><div class="dk-res" id="dkEv"></div></div>' + dayCard() + '</div></section>' +
      '<section class="dk-sec"><h2 id="dkLiveH"></h2><div class="dk-live" id="dkLive"></div><div class="dk-cams" id="dkCams"></div></section>';
    makeMap(); wire(); wireDay();
  }
  function fill() {
    if (DESK() && $('#dkMap')) { drawStatic(); stats(); setHour(H); askUI(); eventsUI(); }
    fromUrl(); paintDay();
  }

  // ------------------------------------------------------------ map
  function icon(html, dx, dy) { return L.divIcon({ html: html, className: '', iconSize: [0, 0], iconAnchor: [-(dx || 0), -(dy || 0)] }); }
  function makeMap() {
    map = L.map($('#dkMap'), { scrollWheelZoom: false, preferCanvas: true, zoomSnap: 0.25 }).fitBounds([[32.645, -17.25], [32.87, -16.69]], { paddingTopLeft: [0, 40], paddingBottomRight: [70, 0] });
    map.zoomControl.setPosition('topright');
    L.tileLayer('https://tile.openstreetmap.org/{z}/{x}/{y}.png', { maxZoom: 17, attribution: '© OpenStreetMap' }).addTo(map);
    Object.keys(ON).forEach(function (k) { G[k] = L.layerGroup(); });
    busDrawn = false;
  }
  function chips() {
    var LAB = { weather: t('Weather', 'Tempo'), trails: t('Trails', 'Percursos'), events: t('Events', 'Eventos'), webcams: t('Webcams', 'Webcams'), buses: t('Buses', 'Autocarros'), ships: t('Ships', 'Navios') };
    var f = document.activeElement && document.activeElement.dataset ? document.activeElement.dataset.k : null;
    $('#dkLayers').innerHTML = Object.keys(G).map(function (k) { return '<button type="button" aria-pressed="' + !!ON[k] + '" class="' + (ON[k] ? 'on' : '') + '" data-k="' + k + '">' + LAB[k] + (CNT[k] != null ? '<small>' + CNT[k] + '</small>' : '') + '</button>'; }).join('');
    if (f) { var b = $('#dkLayers [data-k="' + f + '"]'); if (b) b.focus({ preventScroll: true }); }
    Object.keys(G).forEach(function (k) { if (ON[k]) G[k].addTo(map); else map.removeLayer(G[k]); });
  }
  function counted(status) { return D.lev.filter(function (l) { return l.status === status; }).length; }
  function drawStatic() {
    ['trails', 'events', 'webcams'].forEach(function (k) { G[k].clearLayers(); });
    var dark = document.documentElement.classList.contains('dark'), col = dark ? { open: '#4FD0A2', partial: '#E3B341', closed: '#F08573' } : { open: '#0F6E56', partial: '#B07A12', closed: '#A33A2C' }, word = { open: t('open', 'aberto'), partial: t('partly open', 'parcialmente aberto'), closed: t('closed', 'encerrado') };
    ((D.geo && D.geo.trails) || []).forEach(function (g) {
      var l = D.lev.find(function (x) { return x.code === g.code && (x.island === 'Porto Santo') === (g.island === 'Porto Santo'); }) || D.lev.find(function (x) { return x.code === g.code; });
      if (!l) return;
      var st = l.status;
      L.polyline(g.lines, { color: col[st] || col.open, weight: st === 'closed' ? 2.5 : 4, opacity: st === 'closed' ? 0.6 : 0.95, dashArray: st === 'closed' ? '4 5' : null })
        .bindTooltip('<b>' + esc(l.code) + '</b> ' + esc(l.name) + ' · ' + (word[st] || ''), { sticky: true }).on('click', function () { location.href = MA.trailUrl(l); }).addTo(G.trails);
    });
    CNT.trails = counted('open') + counted('partial');
    var by = {};
    D.ev.forEach(function (e) { var p = townOf(e.location); if (p) (by[p[0]] = by[p[0]] || { p: p, l: [] }).l.push(e); });
    Object.keys(by).forEach(function (k) {
      var b = by[k];
      L.marker([b.p[1], b.p[2]], { icon: icon('<span class="dk-ev">' + b.l.length + '</span>', 20, -16), zIndexOffset: 300, title: k })
        .bindPopup('<b>' + esc(k) + '</b><br>' + b.l.slice(0, 6).map(function (e) { return esc((e.time ? e.time + ' ' : '') + e.name); }).join('<br>') + (b.l.length > 6 ? '<br>…' : '') + '<br><a href="/ativa/events">' + t('calendar', 'calendário') + ' →</a>', { maxWidth: 300 }).addTo(G.events);
    });
    CNT.events = D.ev.length;
    CAMS.forEach(function (c) { L.marker([c[2], c[3]], { icon: icon('<span class="dk-pin">📷</span>'), title: c[0] }).on('click', function () { window.open('https://www.netmadeira.com/webcams-madeira/' + c[1], '_blank', 'noopener'); }).addTo(G.webcams); });
    CNT.webcams = CAMS.length;
    if (ON.buses) loadStops();
    $('#dkCams').innerHTML = CAMS.map(function (c) { return '<a class="chip" href="https://www.netmadeira.com/webcams-madeira/' + c[1] + '" target="_blank" rel="noopener">📷 ' + esc(c[0]) + ' ↗</a>'; }).join('') +
      '<a class="chip" href="https://www.youtube.com/@MadeiraAirport" target="_blank" rel="noopener">✈ Madeira Airport Spotting ↗</a><a class="chip" href="/ativa/webcams">' + t('Webcams', 'Webcams') + ' →</a>';
  }
  var busDrawn = false;
  function loadStops() {
    if (busDrawn) return; busDrawn = true;
    MA.get('/ativa/bus/network.json').then(function (n) {
      if (!n || !map) return;
      n.stops.forEach(function (s) { L.circleMarker([s[2], s[3]], { radius: 2.4, weight: 0, fillColor: '#C96A1B', fillOpacity: 0.8 }).bindTooltip(esc(s[1])).addTo(G.buses); });
      CNT.buses = n.stops.length; chips();
    });
  }
  function shipsAt(T) { var seen = {}; return D.ships.filter(function (x) { var k = x.ship.toUpperCase(); if (x.arrival > T || x.departure < T || seen[k]) return false; seen[k] = 1; return true; }); }
  function stats() {
    var o = counted('open'), p = counted('partial'), s = shipsAt(TODAY + 'T' + clk.time).length;
    $('#dkStats').innerHTML = '<a href="/ativa/levada?f=open"><b>' + o + '</b>' + t('Open trails', 'Percursos abertos') + (p ? '<br><span>+' + p + ' ' + t('partly open', 'parcialmente aberto') + '</span>' : '') + '</a>' +
      '<a href="/ativa/events"><b>' + D.ev.length + '</b>' + t('Events', 'Eventos') + '</a><a href="/ativa/ships"><b>' + s + '</b>' + t('Ships in port', 'Navios no porto') + '</a>';
  }

  // ------------------------------------------------------------ the hour
  function setHour(h) {
    H = h; $('#dkHour').value = h; $('#dkHour').setAttribute('aria-valuetext', pad(h) + ':00'); $('#dkClock').textContent = pad(h) + ':00';
    var rise = D.rise == null ? 7.5 : D.rise, set = D.set == null ? 18.5 : D.set, pos = function (x) { return ((x - 6) / 16 * 100) + '%'; };
    $('#dkNight').style.opacity = h < rise - 0.5 || h > set + 0.5 ? 0.42 : h < rise + 0.7 || h > set - 0.7 ? 0.18 : 0;
    $('#dkTod').textContent = h === Math.floor(NOWMIN / 60) ? t('now', 'agora') : t('Today', 'Hoje');
    if (D.riseT) { $('#dkRise').style.left = pos(rise); $('#dkRise').textContent = '☀ ' + D.riseT; $('#dkSet').style.left = pos(set); $('#dkSet').textContent = '☾ ' + D.setT; }
    G.weather.clearLayers();
    if (D.wx) WXP.forEach(function (p, i) {
      var x = D.wx[i] && D.wx[i].hourly; if (!x) return;
      var html;
      if (p[0] === '✈') {
        var c = cross(x, h);
        html = '✈ ' + (c >= 28 ? t('diversions likely', 'desvios prováveis') : c >= 20 ? t('gusty', 'rajadas') : t('calm', 'calmo')) + '<small>' + t('crosswind', 'vento cruzado') + ' ' + c + ' ' + MA.unit('km/h') + '</small>';
      } else html = MA.emo(x.weather_code[h]) + ' ' + Math.round(x.temperature_2m[h]) + '°<small>' + p[0] + '</small>';
      L.marker([p[1], p[2]], { icon: icon('<span class="dk-wx num' + (p[0] === '✈' ? ' air' : '') + '">' + html + '</span>', p[3], p[4]), zIndexOffset: 200, interactive: false, keyboard: false }).addTo(G.weather);
    });
    var T = TODAY + 'T' + pad(h) + ':00', sh = shipsAt(h === NOWH ? TODAY + 'T' + clk.time : T);
    G.ships.clearLayers(); CNT.ships = sh.length;
    if (sh.length) L.marker([32.634, -16.9], { icon: icon('<span class="dk-pin">🛳</span>'), zIndexOffset: 400 }).bindTooltip(sh.map(function (x) { return esc(x.ship); }).join('<br>')).on('click', function () { location.href = '/ativa/ships'; }).addTo(G.ships);
    chips();
    $('#dkBest').innerHTML = RANK.length ? RANK.slice(0, 5).map(function (p) {
      return '<a class="dk-r" href="' + MA.trailUrl(p.l) + '"><span class="c">' + esc(p.l.code) + '</span><span><b>' + esc(p.l.name) + '</b><span>' + esc([walkMin(p.l) && dur(walkMin(p.l)), U.diff(p.l), p.h && p.rain + '% ' + t('rain', 'chuva')].filter(Boolean).join(' · ')) + '</span></span><span class="w num">' + noon(p) + '</span></a>';
    }).join('') : '<div class="dk-empty">' + (D.wx ? t('Live data did not load.', 'Os dados em direto não carregaram.') : '…') + '</div>';
    // What happens in this hour.
    $('#dkAtL').textContent = pad(h) + ':00–' + pad(h + 1) + ':00';
    var rows = [];
    D.ev.filter(function (e) { return e.time && +e.time.split(/[:hH]/)[0] === h; }).slice(0, 3).forEach(function (e) { rows.push(['🎭', e.name, e.time + ' · ' + (e.location || '')]); });
    D.ships.forEach(function (x) {
      if (x.arrival.slice(0, 13) === T.slice(0, 13)) rows.push(['🛳', x.ship, t('arrives', 'chega') + ' ' + x.arrival.slice(11, 16)]);
      if (x.departure.slice(0, 13) === T.slice(0, 13)) rows.push(['🛳', x.ship, t('leaves', 'parte') + ' ' + x.departure.slice(11, 16)]);
    });
    var bus = [], sb = {};
    D.lev.forEach(function (l) { ((l.access && l.access.ends) || []).forEach(function (e) { ((e.bus && e.bus.departures && e.bus.departures[TODAY]) || []).forEach(function (x) {
      var k = x[0] + x[1] + e.bus.stop; if (+x[0].slice(0, 2) === h && !sb[k]) { sb[k] = 1; bus.push(x[0] + ' ' + l.code + ' ' + e.bus.stop.replace(/\s*\([^)]*\)\s*$/, '')); } }); }); });
    if (bus.length) rows.push(['🚌', t('Buses from the trails', 'Autocarros dos percursos') + ': ' + bus.length, bus.sort().slice(0, 3).join(' · ')]);
    $('#dkAt').innerHTML = rows.slice(0, 5).map(function (r) { return '<div class="dk-r"><span class="c" style="font-size:18px" aria-hidden="true">' + r[0] + '</span><span><b>' + esc(r[1]) + '</b><span>' + esc(r[2]) + '</span></span><span></span></div>'; }).join('') || '<div class="dk-empty">' + t('Nothing starts in this hour.', 'Nada começa a esta hora.') + '</div>';
    live();
  }
  function cross(x, h) { return Math.round((x.wind_gusts_10m[h] || 0) * Math.abs(Math.sin((x.wind_direction_10m[h] - 50) * Math.PI / 180))); }
  function live() {
    $('#dkLiveH').textContent = H === NOWH ? t('The island now', 'A ilha agora') : fmt(t('The island at {0}', 'A ilha às {0}'), pad(H) + ':00');
    var el = $('#dkLive'); if (!D.wx) { el.innerHTML = ''; return; }
    var h = H, box = [0, 1, 2, 3].map(function (i) { var x = D.wx[i].hourly; return [WXP[i][0], MA.emo(x.weather_code[h]) + ' ' + Math.round(x.temperature_2m[h]) + '°', t('wind', 'vento') + ' ' + Math.round(x.wind_speed_10m[h]) + ' ' + MA.unit('km/h') + ' · ' + t('rain', 'chuva') + ' ' + (x.precipitation_probability[h] || 0) + '%']; });
    if (D.sea) box.push([t('Sea', 'Mar'), U.dec1(D.sea.sea_surface_temperature) + '°', t('waves', 'ondas') + ' ' + U.dec1(D.sea.wave_height) + ' ' + MA.unit('m')]);
    var ap = D.wx[8] && D.wx[8].hourly;
    if (ap) { var c = cross(ap, h); box.push(['✈ ' + t('Airport', 'Aeroporto'), c + ' ' + MA.unit('km/h'), t('crosswind', 'vento cruzado') + ' · ' + (c >= 28 ? t('diversions likely', 'desvios prováveis') : c >= 20 ? t('gusty', 'rajadas') : t('calm', 'calmo'))]); }
    if (D.riseT) box.push(['☀ ☾', D.riseT + '–' + D.setT, dur(Math.round((D.set - D.rise) * 60))]);
    el.innerHTML = box.map(function (a) { return '<div><div class="lbl">' + esc(a[0]) + '</div><b class="num">' + a[1] + '</b><span>' + a[2] + '</span></div>'; }).join('');
  }
  var timer = null;
  function stop() { if (timer) { clearInterval(timer); timer = null; if ($('#dkPlay')) $('#dkPlay').textContent = '▶ ' + t('Play the day', 'Ver o dia'); } }

  // ------------------------------------------------------------ where to go
  var Q = { time: 720, from: 'Funchal', car: 'no', diff: 'any' };
  function askUI() {
    var OPT = { time: [180, 300, 420, 720].map(function (m) { return [m, m === 720 ? t('All day', 'Todo o dia') : dur(m)]; }), from: TOWNS.map(function (p) { return [p[0], p[0]]; }),
      car: [['no', '🚌 ' + t('Bus', 'Autocarro')], ['yes', '🚗 ' + t('Car', 'Carro')]], diff: [['any', t('All', 'Todas')], [1, t('Easy', 'Fácil')], [2, t('Moderate', 'Moderado')], [3, t('Difficult', 'Difícil')]] };
    var QL = { time: t('Time I have, travel included', 'Tempo disponível, com viagens'), from: t('From', 'Partida de'), car: t('Getting there', 'Como chegar'), diff: t('Difficulty', 'Dificuldade') };
    var f = document.activeElement && document.activeElement.dataset ? document.activeElement.dataset : {}, fq = f.q, fv = f.v;
    $('#dkAsk').innerHTML = Object.keys(OPT).map(function (k) {
      return '<div role="group" aria-label="' + QL[k] + '"><div class="lbl">' + QL[k] + '</div><div class="dk-seg">' + OPT[k].map(function (o) { var on = String(Q[k]) === String(o[0]); return '<button type="button" data-q="' + k + '" data-v="' + o[0] + '" aria-pressed="' + on + '" class="' + (on ? 'on' : '') + '">' + o[1] + '</button>'; }).join('') + '</div></div>';
    }).join('');
    if (fq) $('#dkAsk').querySelectorAll('button').forEach(function (b) { if (b.dataset.q === fq && b.dataset.v === fv) b.focus({ preventScroll: true }); });
    results();
  }
  function km(a, b) { var r = Math.PI / 180, x = (b[0] - a[0]) * r, y = (b[1] - a[1]) * r, h = Math.sin(x / 2) * Math.sin(x / 2) + Math.cos(a[0] * r) * Math.cos(b[0] * r) * Math.sin(y / 2) * Math.sin(y / 2); return 12742 * Math.asin(Math.sqrt(h)); }
  // A linear trail reached at one end only, or with a car waiting at the start,
  // is walked there and back.
  function walkMin(l) { return (l.official && l.official.duration_min) || 0; }
  var MEMO = {};
  // { dep, arr, walk, back, home }: leave the town, reach the trail, walk, take
  // the bus back, be home. The shortest outing whose walk ends in daylight.
  function outing(l, notBefore) {
    var w = walkMin(l), ends = (l.access && l.access.ends) || [], dark = (D.setP || D.set || 18.5) * 60, light = (D.riseP || D.rise || 7.5) * 60 - 20;
    // Today: not a bus that leaves within ten minutes.
    var T0 = Math.max(notBefore || 0, LATE ? 0 : NOWMIN + 10, 6 * 60);
    if (!w || !ends.length) return null;
    var key = [l.code, Q.from, Q.car, T0].join('|');
    if (key in MEMO) return MEMO[key];
    // A loop, or a path whose official figures already count the way back.
    var town = TOWNS.find(function (p) { return p[0] === Q.from; }), rt = !!backKm(l) || l.roundtrip === true, best = null;
    if (Q.car === 'yes') {
      var e0 = ends.reduce(function (a, b) { return km([town[1], town[2]], [a.lat, a.lon]) <= km([town[1], town[2]], [b.lat, b.lon]) ? a : b; });
      if (rt) e0 = ends[0];
      // Roads on Madeira wind: 1.7 times the straight line at 40 km/h.
      var tr = Math.round(km([town[1], town[2]], [e0.lat, e0.lon]) * 1.7 / 40 * 60 / 5 + 1) * 5, ww = rt ? w : 2 * w, d0 = Math.max(T0, LATE || notBefore ? 9 * 60 : T0, light - tr);
      best = { dep: d0, arr: d0 + tr, walk: ww, back: d0 + tr + ww, home: d0 + 2 * tr + ww, est: true, both: !rt };
      if (best.back > dark) best = null;
    } else if (BUS) {
      var home = BUS.stops(town[0]), at = ends.map(function (e) { return BUS.stops([e.lat, e.lon]); }), ways = [];
      if (rt) { if (at[0]) ways.push([0, 0, w]); }
      else at.forEach(function (s, i) { if (!s) return; var j = at.length - 1 - i; ways.push(at[j] && j !== i ? [i, j, w] : [i, i, 2 * w]); });
      if (home) ways.forEach(function (x) {
        var seen = {};
        for (var t0 = T0; t0 + x[2] <= dark; t0 += 40) {
          var go = BUS.trip(home, at[x[0]], PLAN, t0);
          if (!go || go.arr + x[2] > dark) break;
          if (seen[go.arr] || go.arr < light) { t0 = Math.max(t0, go.dep - 39); continue; }
          seen[go.arr] = 1;
          // Five minutes from the end of the walk to the stop.
          var back = BUS.trip(at[x[1]], home, PLAN, go.arr + x[2] + 5);
          if (!back) break;
          if (!best || back.arr - go.dep < best.home - best.dep) best = { dep: go.dep, arr: go.arr, walk: x[2], back: back.dep, home: back.arr, both: !rt && x[0] === x[1], lines: go.lines, linesB: back.lines, a: ends[x[0]], b: ends[x[1]] };
          t0 = Math.max(t0, go.dep - 39);
        }
      });
    }
    return (MEMO[key] = best);
  }
  function busUrl(o, l, back) {
    var e = back ? o.b : o.a, ll = e.lat.toFixed(5) + ',' + e.lon.toFixed(5), n = encodeURIComponent(l.code + ' ' + l.name), f = encodeURIComponent(Q.from);
    return '/ativa/bus?' + (back ? 'from=' + ll + '&fromName=' + n + '&to=' + f : 'from=' + f + '&to=' + ll + '&toName=' + n) + '&at=' + hm(back ? o.back : o.dep) + '&date=' + PLAN;
  }
  function lines(a) { return a && a.length ? ' · ' + esc(a.join(' + ')) : ''; }
  function waitMin(o) { return o.est ? 0 : o.back - o.arr - o.walk; }
  function spark(p) {
    if (!p || p.length < 2) return '';
    var W = 240, Hh = 44, mn = Math.min.apply(null, p), mx = Math.max.apply(null, p), pts = p.map(function (v, i) { return (i / (p.length - 1) * W).toFixed(1) + ',' + (Hh - 3 - (v - mn) / ((mx - mn) || 1) * (Hh - 10)).toFixed(1); }).join(' ');
    return '<svg viewBox="0 0 ' + W + ' ' + Hh + '" preserveAspectRatio="none" aria-hidden="true"><polyline style="fill:var(--green-tint)" points="0,' + Hh + ' ' + pts + ' ' + W + ',' + Hh + '"/><polyline style="fill:none;stroke:var(--green)" stroke-width="1.8" points="' + pts + '"/></svg>';
  }
  function tripText(o, l) {
    if (o.est) return '🚗 ≈ ' + hm(o.dep) + ' → ' + hm(o.arr) + '<br>🚗 ≈ ' + hm(o.back) + ' → ' + hm(o.home);
    var wt = waitMin(o);
    return '<a href="' + busUrl(o, l) + '">🚌 ' + hm(o.dep) + ' → ' + hm(o.arr) + lines(o.lines) + '</a><br><a href="' + busUrl(o, l, 1) + '">🚌 ' + hm(o.back) + ' → ' + hm(o.home) + lines(o.linesB) + '</a>' +
      (wt >= 45 ? '<br>' + fmt(t('{0} waiting for the bus back', '{0} à espera do autocarro de volta'), dur(wt)) : '');
  }
  var token = 0;
  function results() {
    if (!DESK() || !$('#dkRes')) return;
    var me = ++token, why = $('#dkWhy'), res = $('#dkRes');
    if (!RANK.length || (Q.car === 'no' && !BUS)) {
      res.innerHTML = '';
      why.textContent = !busTried || !D.wx && !busTried ? t('Looking up departures…', 'A procurar partidas…') : t('Live data did not load.', 'Os dados em direto não carregaram.');
      return;
    }
    why.textContent = t('Looking up departures…', 'A procurar partidas…');
    // A few trails at a time, so the page keeps answering while it searches.
    var i = 0, out = [];
    (function step() {
      if (me !== token) return;
      var end = Date.now() + 25;
      while (i < RANK.length && Date.now() < end) { var p = RANK[i++]; out.push({ p: p, o: outing(p.l) }); }
      if (i < RANK.length) return void setTimeout(step, 0);
      var okDiff = function (x) { return Q.diff === 'any' || (Q.diff === '3' ? difficulty(x.p.l).level >= 3 : difficulty(x.p.l).level === +Q.diff); };
      var can = out.filter(function (x) { return x.o && okDiff(x) && !(x.p.warn && x.p.warn.severe); });
      var fit = can.filter(function (x) { return x.o.home - x.o.dep <= Q.time; }), none = out.filter(function (x) { return !x.o; }).length, near = false;
      // Nothing in that time: the shortest outings there are, said as such.
      if (!fit.length && can.length) { near = true; fit = can.slice().sort(function (a, b) { return (a.o.home - a.o.dep) - (b.o.home - b.o.dep); }).slice(0, 3); }
      why.textContent = (near ? fmt(t('Nothing fits in {0}. The shortest outings from {1}:', 'Nada cabe em {0}. As saídas mais curtas a partir de {1}:'), dur(Q.time), Q.from) : fmt(t('{0} of {1} open trails fit.', 'Cabem {0} de {1} percursos abertos.'), fit.length, RANK.length)) +
        (none && !near ? ' ' + (Q.car === 'no' ? fmt(t('{0} cannot be done by bus from {1} in daylight.', '{0} não se fazem de autocarro a partir de {1} com luz do dia.'), none, Q.from) : fmt(t('{0} have no official walking time or do not fit in daylight.', '{0} não têm tempo oficial ou não cabem nas horas de luz.'), none)) : '') +
        (Q.car === 'yes' ? ' ' + t('Driving times are estimates.', 'Os tempos de carro são estimativas.') : '');
      var card = function (x) {
        var l = x.p.l, o = x.o, id = 't:' + l.code;
        return '<div class="dk-tc" draggable="true" data-id="' + esc(id) + '"><div class="top num"><span class="code">' + esc(l.code) + '</span><span>' + (x.p.h ? noon(x.p) + ' · ' + x.p.rain + '% ' + t('rain', 'chuva') : '') + '</span></div><h3>' + esc(l.name) + '</h3>' + spark(l.profile) +
          '<div class="f"><b>🥾 ' + dur(o.walk) + '</b>' + (o.both ? ' (' + t('there and back', 'ida e volta') + ')' : '') + ' · ' + esc(U.diff(l)) + (x.p.warn ? ' · ⚠ IPMA' : '') + '</div>' +
          '<div class="f num">' + tripText(o, l) + '</div><div class="f"><b>' + dur(o.home - o.dep) + '</b> ' + t('door to door', 'porta a porta') + '</div>' +
          '<div class="foot"><a class="btn ghost" href="' + MA.trailUrl(l) + '">' + t('Details', 'Detalhes') + '</a><button class="btn" type="button" data-add="' + esc(id) + '">' + t('Add', 'Adicionar') + '</button></div></div>';
      };
      res.innerHTML = fit.slice(0, 9).map(card).join('') + (fit.length > 9 ? '<button class="btn ghost dk-more" type="button" id="dkMore">+' + (fit.length - 9) + '</button>' : '') ||
        '<div class="dk-empty">' + t('Nothing fits. Try more time or another town.', 'Nenhum percurso cabe. Experimente mais tempo ou outra localidade.') + '</div>';
      var more = $('#dkMore'); if (more) more.onclick = function () { more.outerHTML = fit.slice(9).map(card).join(''); marks(); };
      marks();
    })();
  }
  // What is already in the day says so on its button.
  function marks() { root.querySelectorAll('[data-add]').forEach(function (b) { var on = DAY.indexOf(b.dataset.add) >= 0; b.textContent = on ? '✓' : t('Add', 'Adicionar'); b.disabled = on; }); }
  function eventsUI() {
    var L6 = D.evPlan.filter(function (e) { return e.time; }).concat(D.evPlan.filter(function (e) { return !e.time; })).slice(0, 6);
    $('#dkEv').innerHTML = L6.map(function (e) {
      var id = 'e:' + e.name;
      return '<div class="dk-tc" draggable="true" data-id="' + esc(id) + '"><div class="top"><span class="lbl">' + esc(U.kindLabel(e)) + '</span><b class="num">' + esc(e.time || '') + '</b></div><h3>' + esc(e.name) + '</h3><div class="f">' + esc(e.location || '') + '</div><div class="foot"><button class="btn ghost" type="button" data-open="' + esc(e.name) + '">' + t('Details', 'Detalhes') + '</button><button class="btn" type="button" data-add="' + esc(id) + '">' + t('Add', 'Adicionar') + '</button></div></div>';
    }).join('') || '<div class="dk-empty">' + t('Nothing in the calendar yet.', 'Ainda nada no calendário.') + '</div>';
  }

  // ------------------------------------------------------------ my day
  var DAY = [], read = false;
  function item(id) {
    var v = id.slice(2);
    if (id[0] === 't') { var l = D.lev.find(function (x) { return x.code === v && x.island !== 'Porto Santo'; }); return l ? { id: id, l: l, title: l.code + ' ' + l.name } : null; }
    var e = D.evPlan.find(function (x) { return x.name === v; }), m = e && /(\d{1,2})\s*[:hH]\s*(\d{2})/.exec(e.time || '');
    return e ? { id: id, e: e, title: e.name, at: m ? +m[1] * 60 + +m[2] : null } : null;
  }
  function add(id) { if (item(id) && DAY.indexOf(id) < 0) { DAY.push(id); paintDay(); } }
  function wireDay() {
    var d = $('#dkDay'); if (!d) return;
    d.addEventListener('dragover', function (e) { e.preventDefault(); d.classList.add('over'); });
    d.addEventListener('dragleave', function () { d.classList.remove('over'); });
    d.addEventListener('drop', function (e) { e.preventDefault(); d.classList.remove('over'); add(e.dataTransfer.getData('text/plain')); });
  }
  function dayUrl() {
    var u = new URL(location.origin + location.pathname);
    if (DAY.length || PLAN !== DEF) u.searchParams.set('day', [PLAN].concat(DAY.map(encodeURIComponent)).join('|'));
    if (DAY.length) { u.searchParams.set('from', Q.from); if (Q.car === 'yes') u.searchParams.set('car', '1'); }
    return u.toString();
  }
  function paintDay() {
    if (!$('#dkList') || !D.lev.length) return;
    var its = DAY.map(item).filter(Boolean), li = function (time, title, sub, del) { return '<li' + (del ? '' : ' class="gap"') + '><span class="h">' + time + '</span><span>' + (del ? '<b>' + esc(title) + '</b>' : esc(title)) + (sub ? '<small>' + sub + '</small>' : '') + '</span>' + (del ? '<button class="x" type="button" data-del="' + esc(del) + '" aria-label="' + t('Remove', 'Remover') + '">✕</button>' : '<span></span>') + '</li>'; };
    if (!its.length) $('#dkList').innerHTML = '<li class="gap" style="grid-template-columns:1fr">' + t('Add a trail or an event: your day with its buses appears here.', 'Adicione um percurso ou um evento: o seu dia com os autocarros aparece aqui.') + '</li>';
    else {
      // Walks first, in the order added, each back in town before the next; the
      // events stand at their own hour.
      var rows = [], notes = [], free = 0;
      its.filter(function (x) { return x.l; }).forEach(function (x) {
        if (Q.car === 'no' && !BUS && !busTried) { rows.push([0, li('…', x.title, '', x.id)]); return; }
        var o = outing(x.l, free);
        if (!o) { rows.push([free, li('–', x.title, '', x.id)]); notes.push(fmt(t('{0}: no way to fit it into this day.', '{0}: não cabe neste dia.'), x.title)); return; }
        var c = o.est ? '🚗 ≈ ' : '🚌 ', wt = waitMin(o), bl = function (back) { return o.est ? '' : '<a href="' + busUrl(o, x.l, back) + '">' + t('timetable', 'horário') + ' →</a>'; };
        rows.push([o.dep, li(hm(o.dep), c + Q.from + ' →' + (o.lines && o.lines.length ? ' · ' + o.lines.join(' + ') : ''), bl(0)) + li(hm(o.arr), x.title, '🥾 ' + esc(dur(o.walk)) + (o.both ? ' (' + t('there and back', 'ida e volta') + ')' : ''), x.id) +
          li(hm(o.back), c + '→ ' + Q.from + ' ' + hm(o.home) + (o.linesB && o.linesB.length ? ' · ' + o.linesB.join(' + ') : ''), (wt >= 45 ? esc(fmt(t('{0} waiting for the bus back', '{0} à espera do autocarro de volta'), dur(wt))) + ' · ' : '') + bl(1))]);
        its.forEach(function (y) { if (y.e && y.at != null && y.at > o.dep - 60 && y.at < o.home + 30) notes.push(fmt(t('{0} overlaps with {1}.', '{0} sobrepõe-se a {1}.'), y.title, x.title)); });
        free = o.home;
      });
      its.filter(function (x) { return x.e; }).forEach(function (x) { rows.push([x.at == null ? 1439 : x.at, li(x.at == null ? '·' : hm(x.at), x.title, esc(x.e.location || ''), x.id)]); });
      $('#dkList').innerHTML = rows.sort(function (a, b) { return a[0] - b[0]; }).map(function (r) { return r[1]; }).join('');
      $('#dkNote').innerHTML = notes.length ? '<div class="dk-note">' + notes.map(esc).join('<br>') + '</div>' : '';
    }
    if (!its.length) $('#dkNote').innerHTML = expired ? '<div class="dk-note">' + t('This shared day has passed.', 'Este dia partilhado já passou.') + '</div>' : '';
    $('#dkShare').hidden = !its.length || !DESK();
    marks();
    if (DESK() && read && (its.length || !DAY.length)) {
      try { var q = new URLSearchParams(location.search); ['day', 'from', 'car'].forEach(function (k) { q.delete(k); }); var keep = q.toString(), u = dayUrl(); history.replaceState(null, '', u + (keep ? (u.indexOf('?') > 0 ? '&' : '?') + keep : '') + location.hash); } catch (e) {}
      if (its.length && window.qrcode) { try { var c = qrcode(0, 'L'); c.addData(dayUrl()); c.make(); $('#dkQr').innerHTML = c.createSvgTag({ cellSize: 2, margin: 0, scalable: true }); } catch (e) { $('#dkQr').innerHTML = ''; } }
    }
  }
  function fromUrl() {
    if (read || !D.lev.length) return; read = true;
    if (!SHARE) return;
    var q = new URLSearchParams(location.search);
    if (TOWNS.some(function (p) { return p[0] === q.get('from'); })) Q.from = q.get('from');
    if (q.get('car')) Q.car = 'yes';
    SHARE.slice(1).forEach(function (id) { if (id && DAY.indexOf(id) < 0 && item(id)) DAY.push(id); });
    if (DESK() && $('#dkAsk')) askUI();
  }

  // ------------------------------------------------------------ search
  var PAGES = function () { return [[t('Webcams', 'Webcams'), 'webcams'], [t('Buses', 'Autocarros'), 'bus'], [t('Ships', 'Navios'), 'ships'], [t('News', 'Notícias'), 'news'], ['Festas', 'festas'], [t('Map', 'Mapa'), 'map'], ['Ask AI', 'ask'], [t('History', 'História'), 'history'], [t('Orienteering basics', 'Orientação: o básico'), 'orienteering']]; };
  function find(q) {
    q = fold(q).trim(); if (!q) return [];
    var hit = function (s) { return fold(s).indexOf(q) >= 0; }, code = q.replace(/^pr\s*/, '');
    var tr = D.lev.filter(function (l) { return hit(l.code + ' ' + l.name) || hit(l.name) || (/^\d/.test(code) && l.code.replace(/^PR\s*/, '').indexOf(code) === 0); }).slice(0, 5).map(function (l) { return ['🥾', l.code + ' ' + l.name, MA.trailUrl(l), l.status === 'closed' ? t('closed', 'encerrado') : '']; });
    var ev = U.dedupe(U.upcoming(D.all || [])).filter(function (e) { return hit(e.name) || hit(e.location); }).slice(0, 5).map(function (e) { var d = MA.day(e.date); return ['📅', e.name, null, d.d + ' ' + d.m, e]; });
    var tw = PLACES.filter(function (p) { return hit(p[0]) && p[0] !== 'Porto Santo'; }).slice(0, 3).map(function (p) { return ['🚌', p[0], '/ativa/bus?to=' + encodeURIComponent(p[0]), t('Bus', 'Autocarro')]; });
    var pg = PAGES().filter(function (p) { return hit(p[0]); }).map(function (p) { return ['→', p[0], '/ativa/' + p[1], '']; });
    return tr.concat(tw, pg, ev).slice(0, 10);
  }
  var HITS = [], sel = -1;
  function paintHits() {
    var box = $('#dkHits'), inp = $('#dkQ'); HITS = find(inp.value); if (sel >= HITS.length) sel = -1;
    box.hidden = !inp.value.trim(); inp.setAttribute('aria-expanded', !box.hidden);
    box.innerHTML = HITS.map(function (h, i) { return '<a role="option" id="dkH' + i + '" aria-selected="' + (i === sel) + '" class="' + (i === sel ? 'on' : '') + '" data-i="' + i + '" href="' + esc(h[2] || (h[4] && h[4].url) || '/ativa/events') + '"><span aria-hidden="true">' + h[0] + '</span>' + esc(h[1]) + '<small>' + esc(h[3]) + '</small></a>'; }).join('') || '<div class="dk-empty" style="padding:8px 10px">' + t('Nothing found.', 'Nada encontrado.') + '</div>';
    if (sel >= 0) inp.setAttribute('aria-activedescendant', 'dkH' + sel); else inp.removeAttribute('aria-activedescendant');
  }
  function go(i) { var h = HITS[i]; if (!h) return; $('#dkHits').hidden = true; if (h[4]) U.openEvent(h[4]); else location.href = h[2]; }

  function wire() {
    $('#dkLayers').onclick = function (e) { var b = e.target.closest('button'); if (!b) return; var k = b.dataset.k; ON[k] = !ON[k]; if (k === 'buses' && ON[k]) loadStops(); chips(); };
    $('#dkHour').oninput = function () { stop(); setHour(+this.value); };
    $('#dkNow').onclick = function () { stop(); setHour(NOWH); };
    $('#dkPlay').onclick = function () {
      if (timer) { stop(); return; }
      this.textContent = '❚❚ ' + t('Pause', 'Pausa'); var h = 6; setHour(h);
      timer = setInterval(function () { h++; if (h > 22 || !$('#dkHour')) { stop(); if ($('#dkHour')) setHour(NOWH); return; } setHour(h); }, 900);
    };
    $('#dkAsk').onclick = function (e) { var b = e.target.closest('button'); if (!b) return; Q[b.dataset.q] = b.dataset.q === 'time' ? +b.dataset.v : b.dataset.v; askUI(); paintDay(); };
    new MutationObserver(function () { var d = document.documentElement.classList.contains('dark'); if (d !== wasDark && DESK() && D.lev.length && $('#dkMap')) { wasDark = d; drawStatic(); chips(); } }).observe(document.documentElement, { attributes: true, attributeFilter: ['class'] });
    var inp = $('#dkQ');
    inp.oninput = function () { sel = -1; paintHits(); };
    inp.onfocus = function () { if (inp.value) paintHits(); };
    inp.onkeydown = function (e) {
      if (e.key === 'ArrowDown' || e.key === 'ArrowUp') { e.preventDefault(); if (HITS.length) { sel = (sel + (e.key === 'ArrowDown' ? 1 : HITS.length + (sel < 0 ? 0 : -1))) % HITS.length; paintHits(); } }
      else if (e.key === 'Enter') { e.preventDefault(); go(sel < 0 ? 0 : sel); }
      else if (e.key === 'Escape') { inp.value = ''; paintHits(); inp.blur(); }
    };
    $('#dkHits').onclick = function (e) { var a = e.target.closest('a'); if (a && !e.metaKey && !e.ctrlKey) { e.preventDefault(); go(+a.dataset.i); } };
  }
  document.addEventListener('keydown', function (e) { if ((e.metaKey || e.ctrlKey) && e.key.toLowerCase() === 'k' && $('#dkQ')) { e.preventDefault(); $('#dkQ').focus(); $('#dkQ').select(); } });
  document.addEventListener('click', function (e) {
    if ($('#dkHits') && !e.target.closest('.dk-find')) $('#dkHits').hidden = true;
    var b = e.target.closest('#desk [data-add],#desk [data-del],#desk [data-open],#dkCopy'); if (!b) return;
    if (b.dataset.add) add(b.dataset.add);
    else if (b.dataset.del) { DAY.splice(DAY.indexOf(b.dataset.del), 1); paintDay(); }
    else if (b.dataset.open) { var it = item('e:' + b.dataset.open); if (it) U.openEvent(it.e); }
    else navigator.clipboard.writeText(dayUrl()).then(function () { b.textContent = '✓ ' + t('Link copied', 'Ligação copiada'); setTimeout(function () { b.textContent = t('Copy link', 'Copiar ligação'); }, 1500); }, function () {});
  });
  document.addEventListener('dragstart', function (e) { var c = e.target.closest && e.target.closest('.dk-tc'); if (c) e.dataTransfer.setData('text/plain', c.dataset.id); });
  MA.deskResize = function () { stop(); layout(); fill(); };
})();
