// The live lines on a trail page: IPMA warnings for the trail's zone, the
// weather on the trail now, and the next Funchal urban buses where a timetable
// exists. The page is static (built by scripts/gen_trail_pages.py); this reads
// window.TRAIL, which that build embeds, and uses trail-core.js and ipma.js.
(function () {
  var t = window.TRAIL, box = document.getElementById('live');
  if (!t || !box) return;
  // The page is written in en, pt, de or ru (/ativa/<lang>/trail/...); its
  // <html lang> says which, and the live lines follow it. ipma.js names
  // levels, types and zones in en/pt/de; the Russian names live here.
  var hl = document.documentElement.lang;
  var lang = hl === 'pt' || hl === 'de' || hl === 'ru' ? hl : 'en';
  function L(en, pt, de, ru) { return { en: en, pt: pt, de: de, ru: ru }[lang]; }
  var RU = {
    levels: { red: 'Красное', orange: 'Оранжевое', yellow: 'Жёлтое' },
    types: { 'Trovoada': 'гроза', 'Precipitação': 'сильный дождь', 'Vento': 'ветер', 'Agitação Marítima': 'волнение на море',
      'Nevoeiro': 'туман', 'Tempo Quente': 'жара', 'Tempo Frio': 'холод', 'Neve': 'снег' },
    zones: { MRM: 'горы', MCN: 'северное побережье', MCS: 'южное побережье', MPS: 'Порту-Санту' }
  };
  var lines = [];
  // Same icons as the levada page keeps in its own script.
  function emo(c) { return c >= 95 ? '⛈' : c >= 80 ? '🌧' : c >= 71 ? '🌨' : c >= 61 ? '🌧' : c >= 51 ? '🌦' : c >= 45 ? '🌫' : c === 3 ? '☁️' : c >= 1 ? '🌤' : '☀️'; }
  function paint() { box.innerHTML = lines.join(''); box.hidden = !lines.length; }

  // Warnings for this trail's zone — only the zone, so a sea-state warning on
  // the south coast does not alarm a ridge walk.
  ipmaReady().then(function (api) {
    if (!api) return;
    return Promise.resolve(api.live()).then(function (all) {
      var w = warnFor(t, all || []);
      if (!w) return;
      var lv = api.LEVELS[w.level];
      // German keeps its capitals: nouns stay nouns.
      function low(s) { return lang === 'de' ? s : s.toLowerCase(); }
      var types = w.types.map(function (x) {
        if (lang === 'ru') return RU.types[x] || x;
        var tt = api.TYPES[x]; return tt ? low(tt[lang]) : x;
      }).join(', ');
      var zone = lang === 'ru' ? RU.zones[w.zone] : low(api.ZONES[w.zone][lang]);
      var head = L(lv.en + ' IPMA warning: ', 'Aviso ' + (lv.pt || '').toLowerCase() + ' do IPMA: ',
        'IPMA-Warnstufe ' + lv.de + ': ', RU.levels[w.level] + ' предупреждение IPMA: ');
      lines.unshift('<span class="warn" style="color:' + lv.colour + '">⚠ ' + head + types + ' — ' + zone + '</span>');
      paint();
    });
  });

  // Weather on the trail now, at its own coordinates.
  if (t.center) {
    fetch('https://api.open-meteo.com/v1/forecast?latitude=' + t.center[0] + '&longitude=' + t.center[1] +
      '&current=temperature_2m,weather_code,wind_speed_10m&hourly=precipitation_probability&forecast_days=1&timezone=Atlantic%2FMadeira')
      .then(function (r) { return r.json(); }).then(function (w) {
        if (!w || !w.current) return;
        var hp = (w.hourly && w.hourly.precipitation_probability) || [];
        var day = hp.slice(9, 18).filter(function (x) { return x != null; });
        var rain = day.length ? Math.max.apply(null, day) : null;
        var temp = Math.round(w.current.temperature_2m), wind = Math.round(w.current.wind_speed_10m);
        lines.push(emo(w.current.weather_code) + ' ' + L(
          temp + '° on the trail now · ' + wind + ' km/h wind' + (rain != null ? ' · ' + rain + '% chance of rain 9:00–17:00' : ''),
          temp + '° no percurso agora · vento a ' + wind + ' km/h' + (rain != null ? ' · ' + rain + '% de probabilidade de chuva entre as 9:00 e as 17:00' : ''),
          temp + '° jetzt am Weg · Wind ' + wind + ' km/h' + (rain != null ? ' · ' + rain + ' % Regenwahrscheinlichkeit 9–17 Uhr' : ''),
          temp + '° на тропе сейчас · ветер ' + wind + ' км/ч' + (rain != null ? ' · вероятность дождя ' + rain + '% с 9:00 до 17:00' : '')));
        paint();
      }).catch(function () {});
  }

  // Next buses at each end that has a Funchal urban stop.
  // From the daily file; the timetable embedded at build time is the fallback.
  var buses = !(t.departures || []).some(Boolean) ? Promise.resolve([]) :
    fetch('/ativa/trail_departures.json').then(function (r) { return r.json(); }).then(function (all) {
      var d = all[t.code + '|' + (t.island || 'Madeira')];
      return d && d.length === t.departures.length ? d : t.departures;
    }).catch(function () { return t.departures; });
  buses.then(function (deps) { deps.forEach(function (dep, i) {
    var el = document.querySelector('.gt-next[data-end="' + i + '"]');
    if (!el || !dep) return;
    var nb = nextBuses(dep, 4);
    // Not every stop is served every day: a departure two days off is dated, not called tomorrow.
    var d0 = new Date(madeiraClock().date + 'T12:00:00Z'); d0.setUTCDate(d0.getUTCDate() + 1);
    var tomorrow = d0.toISOString().slice(0, 10);
    if (!nb.length) return;
    el.innerHTML = L('🕒 Next bus: ', '🕒 Próximo autocarro: ', '🕒 Nächster Bus: ', '🕒 Ближайший автобус: ') + nb.map(function (b) {
      return '<b>' + (b.today ? '' : b.day === tomorrow ? L('tomorrow ', 'amanhã ', 'morgen ', 'завтра ') : b.day.slice(8, 10) + '.' + b.day.slice(5, 7) + ' ') + b.time + '</b> ' + esc(b.line) + (b.to ? ' → ' + dest(b.to) : '');
    }).join(' · ');
  }); });

  function esc(x) { return String(x == null ? '' : x).replace(/[&<>"']/g, function (c) { return '&#' + c.charCodeAt(0) + ';'; }); }
  function mins(hm) { var m = /^(\d\d):(\d\d)$/.exec(hm); return m ? +m[1] * 60 + +m[2] : null; }
  function hm(m) { return ('0' + Math.floor(m / 60)).slice(-2) + ':' + ('0' + (m % 60)).slice(-2); }
  // A run that does not come up to the stop named above carries the stop it does
  // leave from after a pin: "São Vicente · 📍 Túnel da Encumeada" goes from the
  // tunnel, 3 km below the pass by road.
  function ends(raw) { var p = String(raw || '').split(' · 📍'); return { to: p[0].trim(), from: (p[1] || '').trim() }; }
  function dest(raw) {
    var e = ends(raw), to = esc(e.to.replace(/ · /g, ' – ')), f = esc(e.from);
    return e.from ? to + ' (' + L('from the ' + f + ' stop', 'da paragem ' + f, 'ab Haltestelle ' + f, 'от остановки ' + f) + ')' : to;
  }
  // The city lines name their turn-offs after the end of the line ("Monte Via
  // Penteada", "Centro Autonomia"): nine variants of three directions.
  function town(to) { var h = to.split(/ via | até | · |,/i)[0].trim().replace(/^Igreja /, ''), m = /^(Centro|Monte)(?= |$)/.exec(h); return m ? m[0] : h; }
  // The official feed's word on this trail today, shared by the two blocks
  // below. Porto Santo's codes are written differently in the feed ("PR 1")
  // and in our data ("PR1", "PR 2 VE"): compared without spaces and variants.
  function key(code, island) { return String(code).replace(/\s+V[EO]$/, '').replace(/\s+/g, '') + '|' + (island || 'Madeira'); }
  var feed = fetch('/ativa/trails_status.json').then(function (r) { return r.json(); });
  var status = feed.then(function (st) {
    var by = {};
    (st.trails || []).forEach(function (x) { by[key(x.code, x.island)] = x.status; });
    return by;
  }).catch(function () { return {}; });

  // The last buses of the day from each end with a timetable, one per
  // direction, and when to set off for the one to Funchal: the bus most readers
  // need, and often not the last to leave the stop. The set-off time is only
  // given where the official walking time ends at this stop (TRAIL.claims, from
  // the build), with 20 minutes in hand, and never for a trail closed today.
  Promise.all([status, buses]).then(function (r) {
    var by = r[0], closed = by[key(t.code, t.island)] === 'closed';
    r[1].forEach(function (dep, i) {
      var el = document.querySelector('.gt-last[data-end="' + i + '"]');
      var claim = (t.claims || [])[i] || 0;
      var now = madeiraClock(), day = dep && dep[now.date], nowM = mins(now.time);
      if (!el || !day || claim < 0) return;
      var last = {};
      day.forEach(function (x) {
        var at = mins(x[0]); if (at == null || x.length < 2) return;
        // A run from another stop is told apart: the reader is not standing there.
        var e = ends(x[2]), w = town(e.to), k = w + '|' + e.from;
        if (!last[k] || at > last[k].at) last[k] = { at: at, time: x[0], line: x[1], raw: x[2] || '', town: w, from: e.from };
      });
      // It is worth a line only when it leaves later than this stop's own to the same town.
      var all = Object.keys(last).map(function (k) { return last[k]; }).filter(function (b) {
        var own = last[b.town + '|'];
        return !b.from || !own || own.at < b.at;
      }).sort(function (a, b) { return a.at - b.at; });
      if (!all.length) return;
      var left = all.filter(function (b) { return b.at >= nowM; });
      if (!left.length) {
        var g = all[all.length - 1].time;
        el.className += ' late';
        el.innerHTML = L('⚠️ The last bus today has left (' + g + ').', '⚠️ O último autocarro de hoje já partiu (' + g + ').',
          '⚠️ Der letzte Bus heute ist bereits abgefahren (' + g + ').', '⚠️ Последний автобус сегодня уже ушёл (' + g + ').');
        return;
      }
      var many = left.length > 1, late = false;
      var html = '🏁 ' + (many ? L('Last buses today', 'Últimos autocarros de hoje', 'Letzte Busse heute', 'Последние автобусы сегодня')
        : L('Last bus today', 'Último autocarro de hoje', 'Letzter Bus heute', 'Последний автобус сегодня')) + ': ' +
        left.map(function (b) { return '<b>' + b.time + '</b> ' + esc(b.line) + (b.raw ? ' → ' + dest(b.raw) : ''); }).join(' · ');
      // From a city stop the way home is the bus to its centre. Nobody is told
      // to hurry for any other: on weekdays the only bus from Paul do Mar goes
      // on to Porto Moniz. Only this stop's own runs count: the walk ends here.
      var homeTown = last['Funchal|'] ? 'Funchal' : 'Centro', home = last[homeTown + '|'];
      if (home && home.at < nowM) {
        late = true;
        html += ' — ' + L('the last one to ' + homeTown + ' left at ' + home.time, 'o último para o ' + homeTown + ' partiu às ' + home.time,
          'der letzte nach ' + homeTown + ' fuhr um ' + home.time, 'последний на ' + (homeTown === 'Funchal' ? 'Фуншал' : homeTown) + ' ушёл в ' + home.time);
      } else if (home && claim > 0 && t.minutes > 0 && !closed) {
        var by2 = home.at - t.minutes - 20, b = home.time;
        if (by2 < nowM) {
          late = true;
          html += ' — ' + L('too late today to walk the trail and catch the ' + b, 'hoje já é tarde para fazer o percurso e apanhar o das ' + b,
            'heute zu spät, um den Weg zu gehen und den Bus um ' + b + ' zu erreichen', 'сегодня уже поздно: пройти тропу и успеть на рейс в ' + b + ' не получится');
        } else if (claim === 2) {
          html += ' — ' + L('to finish here in time for the ' + b + ', set off from the other end by <b>' + hm(by2) + '</b>',
            'para terminar aqui a tempo do das ' + b + ', parta da outra ponta até às <b>' + hm(by2) + '</b>',
            'um hier den Bus um ' + b + ' zu erreichen, am anderen Ende spätestens um <b>' + hm(by2) + '</b> losgehen',
            'чтобы успеть сюда к рейсу в ' + b + ', выходите с другого конца не позже <b>' + hm(by2) + '</b>');
        } else {
          html += ' — ' + L('to catch the ' + b + ', set off by <b>' + hm(by2) + '</b> at the latest', 'para apanhar o das ' + b + ', comece o mais tardar às <b>' + hm(by2) + '</b>',
            'für den Bus um ' + b + ' spätestens um <b>' + hm(by2) + '</b> losgehen', 'чтобы успеть на рейс в ' + b + ', выходите не позже <b>' + hm(by2) + '</b>');
        }
      }
      if (late) el.className += ' late';
      el.innerHTML = html + '.';
    });
  });

  // Closed today: the nearest trails the official feed calls open, right under
  // the title, so the reader leaves with a plan and not only a "closed" badge.
  var alt = document.getElementById('alt');
  if (alt && t.code && t.near && t.near.length) {
    status.then(function (by) {
      var mine = by[key(t.code, t.island)];
      if (mine !== 'closed' && mine !== 'partial') return;
      var open = t.near.filter(function (n) { return by[key(n.code, n.island)] === 'open'; }).slice(0, 3);
      if (!open.length) return;
      alt.innerHTML = '<span><b>' + (mine === 'closed'
        ? L('This trail is closed today.', 'Este percurso está fechado hoje.', 'Dieser Weg ist heute gesperrt.', 'Сегодня эта тропа закрыта.')
        : L('Part of this trail is closed today.', 'Parte deste percurso está fechada hoje.', 'Ein Teil dieses Weges ist heute gesperrt.', 'Сегодня часть этой тропы закрыта.')) +
        '</b> ' + L('Open nearby:', 'Abertos por perto:', 'Geöffnet in der Nähe:', 'Рядом открыты:') + '</span>' +
        open.map(function (n) {
          var km = Number(n.km).toFixed(1).replace('.', lang === 'en' ? '.' : ',');
          return '<a href="' + esc(n.href) + '"><span>' + esc(n.code) + ' — ' + esc(n.name) + '</span><span class="m">' +
            L(km + ' km away', 'a ' + km + ' km', km + ' km entfernt', 'в ' + km + ' км') + ' →</span></a>';
        }).join('');
      alt.hidden = false;
    });
  }

  // What "partly open" or "closed" means here, from IFCN's own notice. Our
  // plain-language text is used only while the notice it was written from
  // still stands; otherwise a partial closure shows IFCN's words as they are.
  Promise.all([feed, fetch('/ativa/ifcn_notes.json').then(function (r) { return r.json(); }).catch(function () { return {}; })]).then(function (r) {
    var cur = (r[0].trails || []).filter(function (x) { return key(x.code, x.island) === key(t.code, t.island); })[0];
    if (!cur || (cur.status !== 'closed' && cur.status !== 'partial')) return;
    var n = ((r[1] || {}).trails || {})[t.code];
    var txt = n && n.src === cur.name && (t.island || 'Madeira') === 'Madeira' ? (n[lang] || n.en) : cur.status === 'partial' ? cur.name : '';
    if (!txt) return;
    var p = document.createElement('p'), lead = document.querySelector('.lead');
    p.style.cssText = 'margin:0 0 14px;font-weight:600';
    p.innerHTML = '⚠️ ' + esc(txt) + ' <a href="' + esc(r[0].source || 'https://ifcn.madeira.gov.pt/') + '" target="_blank" rel="noopener" style="color:var(--accent)">IFCN ↗</a>';
    if (lead) lead.parentNode.insertBefore(p, lead);
  }).catch(function () {});

  // The route on a small map, loaded only when the reader gets near it.
  var after = document.querySelector('.getapp');
  if (after && t.code) {
    var box2 = document.createElement('div'), started = false;
    box2.style.cssText = 'height:260px;margin:0 0 18px;border:1px solid var(--line);border-radius:12px;overflow:hidden;background:var(--card);position:relative;z-index:0';
    after.parentNode.insertBefore(box2, after);
    var drawMap = function () {
      if (started) return; started = true;
      var css = document.createElement('link'); css.rel = 'stylesheet'; css.href = '/ativa/vendor/leaflet.css'; document.head.appendChild(css);
      var lib = new Promise(function (ok, no) { var s = document.createElement('script'); s.src = '/ativa/vendor/leaflet.js'; s.onload = ok; s.onerror = no; document.head.appendChild(s); });
      Promise.all([fetch('/ativa/trails_geo.json').then(function (r) { return r.json(); }), status, lib]).then(function (r) {
        var ps = t.island === 'Porto Santo';
        var tr = (r[0].trails || []).filter(function (q) {
          var f = q.lines && q.lines[0] && q.lines[0][0];
          return q.code === t.code && f && (f[0] > 32.95) === ps;
        })[0];
        if (!tr) { box2.remove(); return; }
        var st = r[1][key(t.code, t.island)];
        var m = window.L.map(box2, { scrollWheelZoom: false, dragging: !window.L.Browser.mobile });
        m.attributionControl.setPrefix(false);
        window.L.tileLayer('https://tile.openstreetmap.org/{z}/{x}/{y}.png', { maxZoom: 17, attribution: '© OpenStreetMap' }).addTo(m);
        var g = window.L.featureGroup(tr.lines.map(function (ln) { return window.L.polyline(ln, { color: st === 'closed' ? '#C0392B' : st === 'partial' ? '#D68910' : '#0F6E56', weight: 4 }); })).addTo(m);
        m.fitBounds(g.getBounds(), { padding: [14, 14] });
      }).catch(function () { box2.remove(); });
    };
    if ('IntersectionObserver' in window) new IntersectionObserver(function (e, o) { if (e.some(function (x) { return x.isIntersecting; })) { o.disconnect(); drawMap(); } }, { rootMargin: '300px' }).observe(box2);
    else drawMap();
  }
})();
