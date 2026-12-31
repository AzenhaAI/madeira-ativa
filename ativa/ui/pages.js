// Madeira Ativa — page scripts for /ativa/. One file, one init per page
// (body[data-page]). Everything renders from the same public files the live
// site uses, and re-renders when the language changes.
(function () {
  var $ = function (s) { return document.querySelector(s); };
  var esc = MA.esc, t = MA.t;
  var page = document.body.dataset.page;

  function KMH() { return ' ' + MA.unit('km/h'); }
  var KINDS = {
    trail: ['Trail', 'Trail'], road: ['Road', 'Estrada'], orienteering: ['Orient', 'Orientação'], cycling: ['Bike', 'Bike'],
    kids: ['Kids', 'Crianças'], pro: ['Pro', 'Pro'], swim: ['Swim', 'Natação'], festivals: ['Festa', 'Festa'], other: ['Other', 'Outros'],
  };
  var CATS = {
    concert: ['Concerts', 'Concertos'], festival: ['Festivals', 'Festivais'], arraial: ['Arraiais', 'Arraiais'], theatre: ['Theatre', 'Teatro'],
    exhibition: ['Exhibitions', 'Exposições'], cinema: ['Cinema', 'Cinema'], dance: ['Dance', 'Dança'], folklore: ['Folklore', 'Folclore'],
    family: ['Family', 'Família'], workshop: ['Workshops', 'Oficinas'], religious: ['Religious', 'Religioso'], talk: ['Talks', 'Palestras'],
    market: ['Markets', 'Mercados'], food: ['Food & wine', 'Gastronomia'], show: ['Shows', 'Espetáculos'], sport: ['Sport', 'Desporto'], culture: ['Culture', 'Cultura'],
  };
  function kindOf(e) { return e.event_type === 'orienteering' ? 'orienteering' : e.mode; }
  // A culture event shows what it is (Concert, Exhibition…), not just "Festa";
  // a sport event in the festas feed (a race) shows "Sport".
  var CAT1 = { concert: ['Concert', 'Concerto'], festival: ['Festival', 'Festival'], arraial: ['Arraial', 'Arraial'], theatre: ['Theatre', 'Teatro'],
    exhibition: ['Exhibition', 'Exposição'], cinema: ['Cinema', 'Cinema'], dance: ['Dance', 'Dança'], folklore: ['Folklore', 'Folclore'],
    family: ['Family', 'Família'], workshop: ['Workshop', 'Oficina'], religious: ['Religious', 'Religioso'], talk: ['Talk', 'Palestra'],
    market: ['Market', 'Mercado'], food: ['Food & wine', 'Gastronomia'], show: ['Show', 'Espetáculo'], sport: ['Sport', 'Desporto'], culture: ['Culture', 'Cultura'] };
  function kindLabel(e) {
    if (e.mode === 'festivals' && CAT1[e.category]) return t(CAT1[e.category][0], CAT1[e.category][1]);
    var k = KINDS[kindOf(e)]; return k ? t(k[0], k[1]) : '';
  }
  function statusPill(s) {
    return s === 'closed' ? '<span class="pill bad">' + t('closed', 'encerrado') + '</span>'
      : s === 'partial' ? '<span class="pill warn">' + t('partly open', 'parcial') + '</span>'
      : '<span class="pill ok">' + t('open', 'aberto') + '</span>';
  }
  // Objects keyed en/pt from the shared scripts: German falls back to the English.
  function pick(o) { return o ? (MA.x() ? t(o.en) : o[MA.lang()] || o.en || '') : ''; }
  function diff(l) { var o = l.official || {}; return o.difficulty ? MA.t(o.difficulty, DIFF_PT[o.difficulty] || o.difficulty) : (window.difficulty ? pick(difficulty(l)) : ''); }
  var DIFF_PT = { 'Easy': 'Fácil', 'Moderate': 'Moderado', 'Difficult': 'Difícil', 'Very difficult': 'Muito difícil' };
  // Visit Madeira writes durations in English ("5 hours", "6:30 hours").
  function dur(x) {
    if (!x) return '';
    if (MA.lang() === 'pt') return String(x).replace(/\bhours\b/g, 'horas').replace(/\bhour\b/g, 'hora').replace(/\bminutes\b/g, 'minutos');
    if (MA.lang() === 'de') return String(x).replace(/\bhours?\b/g, 'Std.').replace(/\bminutes\b/g, 'Min.');
    if (MA.lang() === 'ru') return String(x).replace(/\bhours?\b/g, 'ч').replace(/\bminutes\b/g, 'мин');
    var X = MA.x();
    if (X) return String(x).replace(/\bhours?\b/g, X.dur[0]).replace(/\bminutes\b/g, X.dur[1]);
    return x;
  }
  // backKm, walkKm and walkClimb are trail-core.js's: the walk, not the path.
  function kmText(l) {
    var b = backKm(l), k = walkKm(l);
    return k ? dec1(k).replace(/[.,]0$/, '') + ' ' + MA.unit('km') + (b ? ' ' + t('there and back', 'ida e volta') : '') : '';
  }
  function time(l) { var o = l.official || {}; return dur(o.duration); }

  // The registration window a race publishes (lap2go): one short line, only
  // while it matters — before it closes, or "full" while it is still open.
  function regLine(e) {
    var r = e.registration; if (!r || !r.closes) return '';
    var today = MA.today(), c = MA.day(r.closes), o = r.opens ? MA.day(r.opens) : null;
    var days = Math.round((new Date(r.closes + 'T00:00:00Z') - new Date(today + 'T00:00:00Z')) / 864e5);
    var txt, cls = 'reg';
    if (r.status === 'closed' || days < 0) { txt = t('Registration closed', 'Inscrições encerradas'); cls += ' off'; }
    else if (r.status === 'soon' && o) txt = fmt(t('Registration opens {0} {1}', 'Inscrições abrem a {0} {1}'), o.d, o.m);
    else if (r.status === 'full') { txt = t('Sold out', 'Esgotado'); cls += ' off'; }
    else if (days <= 7) { txt = days === 0 ? t('Registration closes today', 'Inscrições terminam hoje') : fmt(t('Registration closes in {0} days', 'Inscrições terminam em {0} dias'), days); cls += ' hot'; }
    else txt = fmt(t('Registration until {0} {1}', 'Inscrições até {0} {1}'), c.d, c.m);
    return '<span class="' + cls + '">' + esc(txt) + '</span>';
  }
  function fmt(s) { var a = arguments; return s.replace(/\{(\d)\}/g, function (_, i) { return a[+i + 1]; }); }
  // A run under way: the feed dates it the day it was built and gives its first
  // day as "since".
  function began(e) { return !!e.since && e.since < e.date; }
  // A run shown on a later day of it.
  function onDay(e, iso) { return Object.assign({}, e, { date: iso, since: e.since || e.date }); }
  // "10 Jan", with the year where the reader would take another one: the
  // Waterline sculptures have stood since June 2023 and stay until June 2028.
  function dayFar(iso) {
    var d = MA.day(iso), far = Math.abs(Date.parse(iso) - Date.parse(MA.today())) > 330 * 864e5;
    return d.d + ' ' + d.m + (far ? ' ' + iso.slice(0, 4) : '');
  }
  function runDays(e) { return dayFar(e.since) + ' – ' + dayFar(e.date_end); }
  function untilText(e) { return e.date_end && e.date_end > e.date ? fmt(t('until {0}', 'até {0}'), dayFar(e.date_end)) : ''; }
  // Time, or "until 30 Nov" for a run with no start time; place; price, or an
  // honest "price not listed" on a cultural event (Kirill, 24.10.2026: it
  // was not clear when, where and whether it is free).
  function evMeta(e) {
    var price = /^(free|grátis|gratuito|entrada livre)$/i.test(e.price || '') ? t('Free', 'Grátis') : e.price;
    if (!price && e.mode === 'festivals') price = t('Price not listed', 'Preço não indicado');
    var when = began(e) ? [runDays(e), e.time].filter(Boolean).join(' · ') : e.time || untilText(e);
    if (soldOut(e)) price = t('Sold out', 'Esgotado') + (price ? ' (' + price + ')' : '');
    // Price before the place: a long venue is cut at the end, the price is not.
    return [when, price, e.location].filter(Boolean).join(' · ');
  }
  // The line under a name: the weekday goes where the row is about one day.
  function rowMeta(e) { return [began(e) ? '' : MA.day(e.date).w, evMeta(e)].filter(Boolean).join(' · '); }
  function soldOut(e) { return /esgotad|sold out/i.test(e.about || ''); }
  // Descriptions in the reader's language (scripts/translate_event_about.py);
  // one not translated yet stays as the organiser wrote it.
  var ABOUT = {};
  function aboutText(e) { var a = ABOUT[e.about] || {}; return a[MA.lang()] || (MA.x() && a.en) || e.about || ''; }
  function aboutLine(e) { return e.about ? '<span class="ab">' + esc(aboutText(e)) + '</span>' : ''; }
  function getEvents() {
    return Promise.all([MA.get('/ativa/events.json'), MA.get('/ativa/event_about.json')]).then(function (r) { ABOUT = r[1] || {}; return r[0]; });
  }

  // ---- favourites: kept in this browser only, nothing is sent.
  var FAV = {}; try { (JSON.parse(localStorage.getItem('ma-fav')) || []).forEach(function (k) { FAV[k] = 1; }); } catch (e) {}
  // The feed moves a running event's date on every build; its last day stays put.
  function evKey(e) { return 'event:' + e.name + '|' + (e.date_end || e.date); }
  function trKey(l) { return 'trail:' + l.code + (l.island === 'Porto Santo' ? '|ps' : ''); }
  function star(key) {
    var on = !!FAV[key];
    return '<button type="button" class="fav' + (on ? ' on' : '') + '" data-fav="' + esc(key) + '" aria-pressed="' + on + '" aria-label="' + esc(t('Favourite', 'Favorito')) + '">' + (on ? '★' : '☆') + '</button>';
  }
  document.addEventListener('click', function (ev) {
    var b = ev.target.closest('[data-fav]'); if (!b) return;
    var k = b.dataset.fav; if (FAV[k]) delete FAV[k]; else FAV[k] = 1;
    try { localStorage.setItem('ma-fav', JSON.stringify(Object.keys(FAV))); } catch (e) {}
    document.querySelectorAll('[data-fav]').forEach(function (x) {
      if (x.dataset.fav !== k) return;
      x.classList.toggle('on', !!FAV[k]); x.setAttribute('aria-pressed', !!FAV[k]); x.textContent = FAV[k] ? '★' : '☆';
    });
  });

  // ---- the event card, as in the app: what it is, calendar, share, the page.
  var EVS = {}, sheet = null;
  var GENERIC = /\.pdf(\?|$)|\/calendario|\/calendar|\/eventos\/?$|fpacompeticoes\.pt\/?$|visitmadeira\.com\/[a-z]{2}(\/[a-z-]+)?\/?$/i;
  function longDate(iso) { var d = MA.day(iso); return d.w + ', ' + d.d + ' ' + d.m + ' ' + iso.slice(0, 4); }
  function whenText(e) { return [began(e) ? runDays(e) : longDate(e.date), e.time, began(e) ? '' : untilText(e)].filter(Boolean).join(' · '); }
  function openEvent(e) {
    if (!sheet) {
      sheet = document.createElement('dialog'); sheet.className = 'sheet';
      document.body.appendChild(sheet);
      // Back closes the card and leaves the reader on the list.
      window.addEventListener('popstate', function () { if (sheet.open) sheet.close(); });
      sheet.addEventListener('close', function () { document.documentElement.style.overflow = ''; if (history.state && history.state.card) history.back(); });
      sheet.addEventListener('click', function (ev) {
        // The dialog's own padding is the card, not the backdrop.
        var q = sheet.getBoundingClientRect();
        var out = ev.target === sheet && (ev.clientX < q.left || ev.clientX > q.right || ev.clientY < q.top || ev.clientY > q.bottom);
        if (out || ev.target.closest('[data-x]')) { sheet.close(); return; }
        if (ev.target.closest('[data-ics]')) ics(sheet._e);
        var sb = ev.target.closest('[data-share]'); if (sb) share(sheet._e, sb);
        if (ev.target.closest('[data-orig]')) { sheet._orig = !sheet._orig; paintSheet(); }
      });
    }
    sheet._e = e; sheet._orig = false; paintSheet();
    if (sheet.showModal) { if (!sheet.open) { history.pushState({ card: 1 }, ''); sheet.showModal(); document.documentElement.style.overflow = 'hidden'; } } else sheet.setAttribute('open', '');
    sheet.scrollTop = 0;
  }
  MA.onLang(function () { if (sheet && sheet.open) paintSheet(); });
  function paintSheet() {
    var e = sheet._e, r = e.registration;
    var own = aboutText(e), moved = own !== (e.about || '');
    var price = /^(free|grátis|gratuito|entrada livre)$/i.test(e.price || '') ? t('Free', 'Grátis') : e.price || (e.mode === 'festivals' ? t('Price not listed', 'Preço não indicado') : '');
    var line = function (ico, x) { return x ? '<p class="sh-l"><span aria-hidden="true">' + ico + '</span><span>' + x + '</span></p>' : ''; };
    var gen = GENERIC.test(e.url || '');
    sheet.setAttribute('aria-label', e.name);
    sheet.innerHTML = '<div class="sh-h"><b>' + esc(e.name) + '</b>' + star(evKey(e)) + '<button type="button" class="icon-btn" data-x aria-label="' + esc(t('Close', 'Fechar')) + '">✕</button></div>' +
      line('🗓', esc(whenText(e))) +
      line('📍', e.location ? '<a href="https://www.openstreetmap.org/search?query=' + encodeURIComponent(e.location + (/madeira|porto santo/i.test(e.location) ? '' : ', Madeira')) + '" target="_blank" rel="noopener">' + esc(e.location) + '</a>' : '') +
      line('💶', esc(soldOut(e) ? t('Sold out', 'Esgotado') + (price ? ' · ' + price : '') : price)) + line('🏷', esc(kindLabel(e))) +
      (e.about ? '<p class="sh-a">' + esc(sheet._orig ? e.about : own) + '</p>' + (moved ? '<p class="sub"><button type="button" class="linkish" data-orig>' + (sheet._orig ? t('Show the translation', 'Ver a tradução') : t('Translated automatically · show the original', 'Tradução automática · ver o original')) + '</button></p>' : '') : '') +
      (e.organizer ? '<p class="sub">' + t('Organised by', 'Organização:') + ' ' + esc(e.organizer) + '</p>' : '') +
      (r ? '<p class="sh-r">' + regLine(e) + ((r.prices || []).length ? '<small class="sub">' + r.prices.map(function (p) { return esc((p.distance ? p.distance + ' ' : '') + '€' + String(p.eur).replace(/\.0$/, '')); }).join(' · ') + '</small>' : '') + '</p>' : '') +
      '<div class="sh-b">' +
      (r && r.url && r.status !== 'closed' ? '<a class="btn" href="' + esc(r.url) + '" target="_blank" rel="noopener">' + t('Registration', 'Inscrição') + ' ↗</a>' : '') +
      (e.url ? '<a class="btn' + (r && r.status !== 'closed' ? ' ghost' : '') + '" href="' + esc(e.url) + '" target="_blank" rel="noopener">' + (gen ? t('Season calendar', 'Calendário da época') : t('Event page', 'Página do evento')) + ' ↗</a>' : '') +
      '<button type="button" class="btn ghost" data-ics>' + t('Add to calendar', 'Adicionar ao calendário') + '</button>' +
      '<button type="button" class="btn ghost" data-share>' + t('Share', 'Partilhar') + '</button>' +
      (kindOf(e) === 'orienteering' ? '<a class="btn ghost" href="/ativa/orienteering">🧭 ' + t('Orienteering basics', 'Orientação: o básico') + '</a>' : '') + '</div>';
  }
  // A calendar entry at the event's own hour; all day where no hour is known.
  function ics(e) {
    var x = function (s) { return String(s || '').replace(/\\/g, '\\\\').replace(/([,;])/g, '\\$1').replace(/\r?\n/g, '\\n'); };
    var hm = /^(\d{1,2}):(\d{2})/.exec(e.time || ''), d = e.date.replace(/-/g, ''), when;
    // Several days: an all-day span to the last one, with the hour in the note.
    var many = e.date_end && e.date_end > e.date;
    if (hm && !many) {
      // Madeira time to UTC, so the entry is right in any time zone.
      var u = new Date(e.date + 'T' + hm[1].padStart(2, '0') + ':' + hm[2] + ':00Z');
      var off = +new Intl.DateTimeFormat('en-GB', { timeZone: 'Atlantic/Madeira', hour: '2-digit', hour12: false }).format(new Date(e.date + 'T12:00:00Z')) - 12;
      u = new Date(u.getTime() - off * 36e5);
      var z = function (q) { return q.toISOString().replace(/[-:]/g, '').replace(/\.\d+/, ''); };
      when = 'DTSTART:' + z(u) + '\r\nDTEND:' + z(new Date(u.getTime() + 72e5));
    } else when = 'DTSTART;VALUE=DATE:' + d + '\r\nDTEND;VALUE=DATE:' + MA.addDays(many ? e.date_end : e.date, 1).replace(/-/g, '');
    var body = ['BEGIN:VCALENDAR', 'VERSION:2.0', 'PRODID:-//Azenha AI//Madeira Ativa//EN', 'BEGIN:VEVENT',
      'UID:' + encodeURIComponent(evKey(e)).replace(/%/g, '') + '@azenha.ai', 'DTSTAMP:' + new Date().toISOString().replace(/[-:]/g, '').replace(/\.\d+/, ''), when,
      'SUMMARY:' + x(e.name), 'LOCATION:' + x(e.location), 'DESCRIPTION:' + x([many ? e.time : '', aboutText(e), e.url].filter(Boolean).join('\n')), 'END:VEVENT', 'END:VCALENDAR'].join('\r\n');
    var a = document.createElement('a');
    a.href = URL.createObjectURL(new Blob([body], { type: 'text/calendar;charset=utf-8' })); a.download = 'event.ics';
    document.body.appendChild(a); a.click(); a.remove(); setTimeout(function () { URL.revokeObjectURL(a.href); }, 5000);
  }
  function share(e, btn) {
    var url = e.url || 'https://azenha.ai/ativa/events?p=year&q=' + encodeURIComponent(e.name);
    var text = [e.name, whenText(e) + (e.location ? ' · ' + e.location : '')].join('\n');
    if (navigator.share) { navigator.share({ title: e.name, text: text, url: url }).catch(function () {}); return; }
    if (navigator.clipboard) navigator.clipboard.writeText(text + '\n' + url).then(function () { btn.textContent = t('Copied', 'Copiado'); });
  }
  // A plain click opens the card; Cmd/Ctrl-click still opens the event's page.
  function rowClick(ev) {
    var r = ev.target.closest('.row[data-ev]'); if (!r || ev.metaKey || ev.ctrlKey || ev.shiftKey || !EVS[r.dataset.ev]) return;
    ev.preventDefault(); openEvent(EVS[r.dataset.ev]);
  }
  document.addEventListener('click', rowClick);
  document.addEventListener('keydown', function (ev) { if ((ev.key === 'Enter' || ev.key === ' ') && ev.target.matches && ev.target.matches('.row[role=button]')) rowClick(ev); });

  function eventRow(e) {
    var d = MA.day(e.date), key = evKey(e);
    EVS[key] = e;
    // Some organisers give no page: such a row only opens the card.
    return '<div class="rw">' + (e.url ? '<a class="row ev" data-ev="' + esc(key) + '" href="' + esc(e.url) + '" target="_blank" rel="noopener">' : '<div class="row ev" role="button" tabindex="0" data-ev="' + esc(key) + '">') +
      '<div class="d"><b>' + d.d + '</b><span>' + d.m + '</span></div>' +
      '<div class="t"><b>' + esc(e.name) + '</b><span>' + esc(rowMeta(e)) + '</span>' + aboutLine(e) + regLine(e) + '</div>' +
      '<div class="k">' + esc(kindLabel(e)) + '</div>' + (e.url ? '</a>' : '</div>') + star(key) + '</div>';
  }
  function trailRow(l, extra) {
    var code = l.code.replace(/^PR\s*/, '');
    // The other island, a ferry away, is named: "PS" in the badge told nobody.
    var bits = [l.island === 'Porto Santo' && t('Porto Santo', 'Porto Santo'), kmText(l), time(l), diff(l)].filter(Boolean).join(' · ');
    return '<div class="rw"><a class="row" href="' + MA.trailUrl(l) + '">' +
      '<div class="d"><b>' + esc(code) + '</b><span>' + (l.island === 'Porto Santo' ? 'PS' : 'PR') + '</span></div>' +
      '<div class="t"><b>' + esc(l.name) + '</b><span>' + esc(extra || bits) + '</span></div>' +
      '<div class="k">' + statusPill(l.status) + '</div></a>' + star(trKey(l)) + '</div>';
  }
  // A ranked pick: the weather on the trail leads (icon, temperature at the
  // trail's height, rain, wind); code and name follow, so "23" is never read as 23°.
  function pickRow(q) {
    var l = q.l;
    var bits = [q.rain + '% ' + t('rain', 'chuva'), Math.round(q.wind) + KMH(), time(l), diff(l)].filter(Boolean).join(' · ');
    return '<a class="row pick" href="' + MA.trailUrl(l) + '">' +
      '<div class="d wx"><b>' + MA.emo(q.code) + '</b><span class="tp ' + (q.temp < 10 ? 't0' : q.temp < 15 ? 't1' : q.temp < 20 ? 't2' : q.temp < 25 ? 't3' : 't4') + '">' + Math.round(q.temp) + '°</span></div>' +
      '<div class="t"><b>' + esc(l.code + ' · ' + l.name) + '</b><span>' + esc(bits) + '</span></div>' +
      '<div class="k">' + statusPill(l.status) + '</div></a>';
  }
  // The feed dates a running exhibition or festival to the day it was built,
  // so a feed built yesterday still says yesterday. Keep such an event, as
  // today's, until its last day — the app does the same (fetchEvents). Its hour
  // goes, as in the feed: it was the opening's.
  function upcoming(list) {
    var today = MA.today();
    return list.map(function (e) {
      return e.date < today && (e.date_end || '') >= today ? Object.assign(onDay(e, today), { time: '' }) : e;
    }).filter(function (e) { return e.date >= today; }).sort(byTime);
  }
  // Within a day by the hour, then the rows with no hour, and last what has been
  // on since an earlier day, the soonest to end first (the app's order): on 31
  // December the markets that run for weeks stood among that night's concerts.
  function byTime(a, b) {
    var key = function (e) { return e.date + (began(e) ? '~~' + e.date_end : e.time ? e.time.padStart(5, '0') : '~'); };
    var x = key(a), y = key(b);
    return x < y ? -1 : x > y ? 1 : 0;
  }
  function running(e) { return began(e) || (e.date_end || '') > e.date; }
  // Still worth going to: not a timed event that began over two hours ago
  // today. Runs of several days stay, their time is opening hours.
  function eventAhead(e) {
    var today = MA.today(), m = /(\d{1,2})\s*[:hH]\s*(\d{2})/.exec(e.time || '');
    if (e.date !== today || (e.date_end || '') > today || !m) return true;
    var now = new Intl.DateTimeFormat('en-GB', { timeZone: 'Atlantic/Madeira', hour: '2-digit', minute: '2-digit', hourCycle: 'h23' }).format(new Date()).split(':');
    return +m[1] * 60 + +m[2] + 120 >= +now[0] * 60 + +now[1];
  }
  // "Expected in January 2027" comes from the pipeline in English.
  var MONTHS = {
    en: ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December'],
    pt: ['janeiro', 'fevereiro', 'março', 'abril', 'maio', 'junho', 'julho', 'agosto', 'setembro', 'outubro', 'novembro', 'dezembro'],
    de: ['Januar', 'Februar', 'März', 'April', 'Mai', 'Juni', 'Juli', 'August', 'September', 'Oktober', 'November', 'Dezember'],
    ru: ['январе', 'феврале', 'марте', 'апреле', 'мае', 'июне', 'июле', 'августе', 'сентябре', 'октябре', 'ноябре', 'декабре'],
  };
  function expected(s) {
    var m = /^Expected in (\w+) (\d{4})$/.exec(s || ''), i = m ? MONTHS.en.indexOf(m[1]) : -1, l = MA.lang(), X = MA.x();
    if (i < 0) return { text: s || '', mon: '' };
    if (X) return { mon: X.mo1[i], text: t('Expected: {month} {year}').replace('{month}', X.months[i]).replace('{year}', m[2]) };
    var mo = MONTHS[l][i], y = m[2];
    return { mon: l === 'ru' && i === 4 ? 'май' : MA.day(y + '-' + ('0' + (i + 1)).slice(-2) + '-01').m,
      text: l === 'pt' ? 'Previsto para ' + mo + ' de ' + y : l === 'de' ? 'Erwartet im ' + mo + ' ' + y : l === 'ru' ? 'Ожидается в ' + mo + ' ' + y : s };
  }
  function dedupe(list) {
    var seen = {};
    return list.filter(function (e) { var k = e.date + '|' + e.name; if (seen[k]) return false; seen[k] = 1; return true; });
  }
  // A row rebuilt after a press keeps the keyboard where it was.
  function refocus(el, attr, fill) {
    var f = el.contains(document.activeElement) ? document.activeElement.getAttribute(attr) : null;
    fill();
    if (f != null) { var b = el.querySelector('[' + attr + '="' + f + '"]'); if (b) b.focus({ preventScroll: true }); }
  }
  function chips(el, items, current, onPick) {
    refocus(el, 'data-v', function () { el.innerHTML = items.map(function (it) {
      return '<button type="button" class="chip' + (it[0] === current ? ' on' : '') + '" data-v="' + esc(it[0]) + '">' + esc(it[1]) + '</button>';
    }).join(''); });
    el.onclick = function (e) { var b = e.target.closest('.chip'); if (b) onPick(b.dataset.v); };
    // On a phone the strip scrolls: bring the chosen chip into view.
    var on = el.querySelector('.chip.on');
    if (on && el.scrollWidth > el.clientWidth) {
      var a = on.getBoundingClientRect(), b = el.getBoundingClientRect();
      if (a.left < b.left || a.right > b.right) el.scrollLeft += a.left - b.left - (b.width - a.width) / 2;
    }
  }
  function rerender(fn) { fn(); MA.onLang(fn); }

  // ------------------------------------------------------------ home
  function home() {
    var today = MA.today(), data = {};
    Promise.all([
      MA.get('/ativa/api/om/forecast?latitude=32.648,32.735,32.698,32.867&longitude=-16.908,-16.929,-16.774,-17.169&elevation=50,1818,58,20&current=temperature_2m,weather_code,wind_speed_10m,wind_gusts_10m,wind_direction_10m&daily=sunrise,sunset&forecast_days=1&timezone=Atlantic%2FMadeira'),
      MA.get('/ativa/api/om/marine?latitude=32.63&longitude=-16.92&current=wave_height,sea_surface_temperature&timezone=Atlantic%2FMadeira'),
      MA.get('/ativa/trails_status.json'), MA.get('/ativa/cruise_calls.json'),
      MA.get('https://api.ipma.pt/open-data/forecast/warnings/warnings_www.json'),
      getEvents(), MA.get('/ativa/levadas.json'), MA.get('/ativa/island.json'), MA.get('/ativa/ship_capacity.json'),
    ]).then(function (r) {
      data = { wx: r[0] || [], sea: r[1] && r[1].current, st: r[2], ships: r[3], warn: r[4] || [], ev: r[5], lev: r[6], isl: r[7], cap: (r[8] && r[8].ships) || {} };
      rerender(paint);
      if (data.lev && window.rankToday) rankToday(data.lev.levadas).then(function (p) { data.picks = p; paintTrails(); paint(); }).catch(paintTrails);
      else paintTrails();
    });
    // Temperature on one scale for air and sea: cool blue to hot red.
    function tcls(v) { return v < 10 ? 't0' : v < 15 ? 't1' : v < 20 ? 't2' : v < 25 ? 't3' : v < 30 ? 't4' : 't5'; }
    function cell(icon, label, body, cls, href, ext) {
      var inner = '<span class="ni" aria-hidden="true">' + icon + '</span><div class="nb"><div class="lbl">' + label + (ext ? ' ↗' : '') + '</div>' + body + '</div>';
      return '<div class="nc' + (cls ? ' ' + cls : '') + '">' + (href ? '<a class="cell-link" href="' + href + '"' + (ext ? ' target="_blank" rel="noopener"' : '') + '>' + inner + '</a>' : inner) + '</div>';
    }
    var CAMS = [['Pico do Arieiro', 'https://www.netmadeira.com/webcams-madeira/pico-do-arieiro', 'Arieiro'], ['Rabaçal', 'https://www.netmadeira.com/webcams-madeira/rabacal-madeira', 'Rabaçal'],
      ['Achada do Teixeira', 'https://www.netmadeira.com/webcams-madeira/achada-do-teixeira', 'Teixeira']];

    // ---- the face: a photo by the hour, the island with the weather on it,
    // and what today is good for. Same rules as the app.
    function sky(code) { if (code == null) return ''; return code >= 61 ? t('rain', 'chuva') : code >= 51 ? t('showers', 'aguaceiros') : code >= 45 ? t('fog', 'nevoeiro') : code === 3 ? t('cloud', 'nublado') : code >= 1 || dayPart() === 'night' ? t('clear', 'limpo') : t('sunny', 'sol'); }
    function hm(iso) { return iso && iso.length >= 16 ? iso.slice(11, 16) : ''; }
    function hours(iso) { return iso ? +iso.slice(11, 13) + (+iso.slice(14, 16)) / 60 : null; }
    function dayPart() {
      var d0 = data.wx[0] && data.wx[0].daily, sr = hours(d0 && d0.sunrise && d0.sunrise[0]) || 7.5, ss = hours(d0 && d0.sunset && d0.sunset[0]) || 18.5;
      // Madeira's clock as numbers; the earlier "02:22" string made an
      // Invalid Date and every hour read as evening.
      var hp = new Intl.DateTimeFormat('en-GB', { timeZone: 'Atlantic/Madeira', hour: '2-digit', minute: '2-digit', hour12: false }).format(new Date()).split(':');
      var h = (+hp[0] % 24) + (+hp[1]) / 60;
      if (h < sr - 0.5 || h >= ss + 1.2) return 'night';
      if (h < 12) return 'morning';
      if (h < ss - 1) return 'afternoon';
      return 'evening';
    }
    // Photo pools by the time of day and the sky; same as the app
    // (lib/home_face.dart, _heroPools). Wide, so pictures rarely repeat.
    var HERO = {
      morning: {
        clear: ['morning_umbrella', 'morning_rays', 'day_rocks', 'ps_ferry', 'day_cloudfall_village', 'ps_ferry_wake', 'day_levada', 'day_cloudsea_turbines', 'day_blossom', 'day_poppies', 'day_pine_fence', 'day_pico_path', 'day_rock_window', 'day_harbour_light', 'morning_desertas_sunrise', 'day_regatta', 'day_sea_boat', 'day_breakwater_liner', 'sunrise_cloudsea', 'day_north_cliff'],
        cloud: ['morning_funchal_sea', 'cloud_ridge', 'morning_rays', 'cloud_sea', 'day_cloudfall_ridge', 'day_cloudfall_village', 'ps_beach_clouds', 'day_cloudsea_turbines', 'day_rainbow', 'day_nuns_valley', 'rain_cruise_port', 'cloud_aloe_valley', 'day_harbour_light', 'morning_desertas_sunrise', 'day_regatta', 'grey_pebble_shore', 'sunrise_cloudsea', 'ps_harbour_dusk', 'cloud_cliff_town', 'fog_laurel_pool', 'rain_spray_rainbow', 'cloud_rays_ridge', 'cloud_tallship_port', 'day_levada_pipe', 'day_north_cliff', 'fog_levada_rockwall'],
        fog: ['fog_valley', 'fog_heath', 'cloud_sea', 'cloud_eucalyptus', 'day_levada', 'cloud_aloe_valley', 'fog_sun_rail', 'fog_laurel_pool', 'cloud_rays_ridge', 'day_levada_pipe', 'fog_levada_rockwall'],
        rain: ['morning_funchal_sea', 'grey_sea', 'rain_yachts', 'fog_valley', 'day_levada', 'day_rainbow', 'rain_cruise_port', 'grey_pebble_shore', 'cloud_cliff_town', 'fog_laurel_pool', 'rain_spray_rainbow', 'day_levada_pipe', 'fog_levada_rockwall']
      },
      afternoon: {
        clear: ['day_terraces', 'day_tallship', 'day_plane', 'day_valley', 'day_rocks', 'cloud_sea', 'ps_ferry', 'ps_ferry_wake', 'ps_beach_clouds', 'day_cloudfall_village', 'day_cloudfall_ridge', 'day_levada', 'day_cloudsea_turbines', 'day_poppies', 'day_peak', 'day_nuns_valley', 'day_pico_path', 'day_rock_window', 'day_cats', 'day_harbour_light', 'day_regatta', 'day_sea_boat', 'day_breakwater_liner', 'day_saolourenco_air', 'ps_vila_peak', 'day_portomoniz_pools', 'day_north_cliff', 'cloud_flower_festival'],
        cloud: ['cloud_sea', 'cloud_ridge', 'day_valley', 'day_terraces', 'day_cloudfall_village', 'day_cloudfall_ridge', 'ps_beach_clouds', 'cloud_eucalyptus', 'day_levada', 'rain_yachts', 'day_cloudsea_turbines', 'day_blossom', 'day_rainbow', 'day_peak', 'day_nuns_valley', 'rain_cruise_port', 'cloud_aloe_valley', 'day_harbour_light', 'day_regatta', 'grey_pebble_shore', 'day_saolourenco_air', 'ps_vila_peak', 'cloud_cliff_town', 'fog_laurel_pool', 'rain_spray_rainbow', 'cloud_rays_ridge', 'cloud_tallship_port', 'cloud_tallship_stern', 'day_portomoniz_pools', 'day_levada_pipe', 'day_north_cliff', 'day_waterfall', 'rain_fern_pool', 'day_kiwi_levada', 'fog_levada_rockwall', 'cloud_flower_festival'],
        fog: ['fog_valley', 'fog_heath', 'cloud_eucalyptus', 'cloud_sea', 'day_levada', 'cloud_aloe_valley', 'fog_laurel_pool', 'cloud_rays_ridge', 'day_levada_pipe', 'day_waterfall', 'rain_fern_pool', 'day_kiwi_levada', 'fog_levada_rockwall'],
        rain: ['rain_yachts', 'grey_sea', 'fog_valley', 'fog_heath', 'day_levada', 'day_rainbow', 'rain_cruise_port', 'grey_pebble_shore', 'cloud_cliff_town', 'fog_laurel_pool', 'rain_spray_rainbow', 'day_levada_pipe', 'day_waterfall', 'rain_fern_pool', 'fog_levada_rockwall']
      },
      evening: {
        clear: ['evening_banana', 'evening_redsun', 'dusk_islets', 'evening_firebelt', 'evening_goldsun', 'day_pine_fence', 'sunrise_cloudsea', 'evening_gull_haze', 'evening_three_liners', 'dusk_palm_desertas', 'evening_fire_clouds'], cloud: ['dusk_islets', 'evening_banana', 'evening_redsun', 'evening_firebelt', 'evening_goldsun', 'dusk_pink_clouds', 'evening_pebble_beach', 'grey_pebble_shore', 'evening_gull_haze', 'ps_harbour_dusk', 'evening_three_liners', 'cloud_tallship_port', 'dusk_palm_desertas', 'evening_fire_clouds'],
        fog: ['dusk_islets', 'evening_banana', 'dusk_pink_clouds', 'evening_pebble_beach', 'evening_gull_haze', 'fog_sun_rail'], rain: ['dusk_islets', 'evening_banana', 'dusk_pink_clouds', 'evening_pebble_beach']
      },
      night: {
        clear: ['night_sea', 'evening_redsun', 'dusk_islets', 'evening_firebelt', 'night_runway', 'night_moonpath'], cloud: ['night_sea', 'dusk_islets', 'night_runway', 'night_moonpath', 'night_moon_clouds'],
        fog: ['night_sea', 'dusk_islets', 'night_runway', 'night_moonpath'], rain: ['night_sea', 'dusk_islets', 'night_runway', 'night_moonpath', 'night_moon_clouds']
      }
    };
    function paintHero() {
      var el = $('#hero'); if (!el) return;
      var cw = data.wx[0] && data.wx[0].current, sw = data.wx[1] && data.wx[1].current;
      var cc = cw ? cw.weather_code : 0, sc = sw ? sw.weather_code : 0;
      var skyNow = cc >= 51 ? 'rain' : (cc >= 45 && cc <= 48) || (sc >= 45 && sc <= 48) ? 'fog' : cc === 3 || sc === 3 ? 'cloud' : 'clear';
      var part = dayPart();
      var pool = HERO[part][skyNow];
      var doy = Math.floor((new Date(today + 'T00:00:00Z') - new Date(today.slice(0, 4) + '-01-01T00:00:00Z')) / 864e5);
      var pi = { morning: 0, afternoon: 1, evening: 2, night: 3 }[part];
      var photo = pool[(doy + pi * 3) % pool.length];
      var greet = part === 'morning' ? t('Good morning', 'Bom dia') : part === 'afternoon' ? t('Good afternoon', 'Boa tarde') : part === 'evening' ? t('Good evening', 'Boa tarde') : t('Good night', 'Boa noite');
      var c = data.wx[0] && data.wx[0].current, d0 = data.wx[0] && data.wx[0].daily, dd = MA.day(today);
      var arr = (data.lev && data.lev.levadas) || [], open = arr.filter(function (x) { return x.status === 'open'; }).length;
      var parts = [dd.w + ' ' + dd.d + ' ' + dd.m];
      if (c) parts.push(Math.round(c.temperature_2m) + '° ' + t('in Funchal', 'no Funchal'));
      if (part === 'morning' && d0) parts.push(t('sunrise', 'nascer do sol') + ' ' + hm(d0.sunrise[0]));
      if (part === 'evening' && d0) parts.push(t('sunset', 'pôr do sol') + ' ' + hm(d0.sunset[0]));
      if (open && part !== 'evening') parts.push(MA.n(open, 'levadas open', 'levadas abertas'));
      // Something that changes every day, so a return visit shows news (SEO session goal, 17.11.2026).
      var evToday = (((data.ev && data.ev.events) || []).filter(function (e) { return e.date === today; })).length;
      if (evToday) parts.push(MA.n(evToday, 'events today', 'eventos hoje'));
      el.innerHTML = '<img src="/ativa/hero/' + photo + '.jpg" alt="Madeira" loading="eager"><div class="ov"><b>' + greet + '</b><small>' + esc(parts.join(' · ')) + '</small></div>';
      el.hidden = false;
    }
    function scores() {
      var c = data.wx[0] && data.wx[0].current, p = data.wx[1] && data.wx[1].current, a = data.wx[2] && data.wx[2].current, sea = data.sea;
      var sc = p ? p.weather_code : 0, cc = c ? c.weather_code : 0, rain = sc >= 51 || cc >= 51, fog = sc >= 45 && sc <= 48, cloudRidge = sc === 3 || fog;
      var gusts = a ? a.wind_gusts_10m || 0 : 0, cross = a && a.wind_gusts_10m != null ? a.wind_gusts_10m * Math.abs(Math.sin((a.wind_direction_10m - 50) * Math.PI / 180)) : null;
      var severe = data.warn.some(function (x) { return (x.awarenessLevelID === 'orange' || x.awarenessLevelID === 'red') && new Date(x.endTime) > new Date(); });
      var cl = function (v) { return Math.max(1, Math.min(5, v)); }, out = [];
      var h = 5, hw = [];
      if (rain) { h -= 3; hw.push(t('wet on the trails', 'molhado nas veredas')); } else hw.push(t('dry', 'seco'));
      if (p && p.temperature_2m < 5) { h -= 1; hw.push(t('cold on the summit', 'frio no cume')); }
      if (fog) { h -= 1; hw.push(t('ridge in cloud', 'cumeada nas nuvens')); }
      if (gusts > 55) { h -= 1; hw.push(t('gusts', 'rajadas') + ' ' + Math.round(gusts)); }
      if (severe) { h -= 2; hw.push(t('IPMA warning', 'aviso IPMA')); }
      out.push(['🥾', t('Hiking', 'Caminhadas'), cl(h), hw.join(' · '), '/ativa/levada', t('Trails', 'Percursos')]);
      var st = sea ? sea.sea_surface_temperature : 21, wv = sea ? sea.wave_height : 1, b = st >= 22 ? 4 : st >= 20 ? 3 : 2, bw = [t('sea', 'mar') + ' ' + dec1(st) + '°'];
      if (cc <= 1 && !rain) b += 1;
      if (wv > 2.5) { b -= 2; bw.push(t('sea too rough', 'mar demasiado agitado')); } else { if (wv > 1.5) b -= 1; bw.push(t('waves', 'ondas') + ' ' + dec1(wv) + ' m'); }
      if (rain) { b -= 2; bw.push(t('rain', 'chuva')); }
      if (c && c.wind_speed_10m > 30) { b -= 1; bw.push(t('strong wind', 'vento forte')); }
      out.push(['🏖', t('Beach', 'Praia'), cl(b), bw.join(' · ')]);
      var v = sc <= 1 ? 5 : sc === 2 ? 3 : 1, vw = [];
      if (rain) { v = 1; vw.push(t('rain', 'chuva')); } else if (cloudRidge) { vw.push(t('ridge in cloud', 'cumeada nas nuvens'), t('try the coast', 'tente a costa')); } else if (sc === 2) vw.push(t('cloud', 'nublado')); else vw.push(t('ridge clear', 'cumeada limpa'));
      out.push(['👁', t('Views', 'Vistas'), cl(v), vw.join(' · '), '/ativa/webcams', 'Webcams']);
      var fl = cross == null ? 4 : cross >= 28 ? 1 : cross >= 20 ? 3 : 5, fw = [];
      if (gusts > 60) fl = 1;
      if (cross == null) fw.push(t('calm', 'calmo')); else if (cross >= 28) fw.push(t('crosswind over the limit', 'vento cruzado acima do limite'), t('diversions likely', 'desvios prováveis')); else if (cross >= 20) fw.push(t('gusts', 'rajadas') + ' ' + Math.round(gusts), t('delays', 'atrasos')); else fw.push(t('calm for landings', 'calmo para aterrar'));
      out.push(['✈', t('Flights', 'Voos'), cl(fl), fw.join(' · '), 'https://www.aeroportomadeira.pt/en/fnc/flights-destinations/find-flights/real-time-arrivals', t('Arrivals', 'Chegadas')]);
      return out;
    }
    function paintFace() {
      var el = $('#face'), isl = data.isl, c = data.wx[0] && data.wx[0].current; if (!el || !isl || !c) return;
      var p = data.wx[1] && data.wx[1].current, a = data.wx[2] && data.wx[2].current, nn = data.wx[3] && data.wx[3].current, sea = data.sea;
      var P = isl.pts, W = isl.w, H = isl.h, padX = 170, padT = 64, padB = 96;
      var cloudy = p && (p.weather_code === 3 || (p.weather_code >= 45 && p.weather_code <= 48) || p.weather_code >= 51);
      var dark = document.documentElement.classList.contains('dark');
      var land1 = dark ? '#2E7A5E' : '#9CCBB4', land2 = dark ? '#1E4A3B' : '#CFE6DB', seaC = dark ? '#6FA8D6' : '#2F6F9E', cloudC = dark ? '#5A6065' : '#B9BEC2', green = dark ? '#7FC79C' : '#0F6E56', terra = dark ? '#E0885F' : '#993C1D', ink = dark ? '#E7ECE6' : '#15201A';
      var s = '<svg viewBox="' + (-padX) + ' ' + (-padT) + ' ' + (W + 2 * padX) + ' ' + (H + padT + padB) + '" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="' + t('The island now', 'A ilha agora') + '">';
      s += '<defs><clipPath id="islc"><path d="' + isl.path + '"/></clipPath><linearGradient id="islg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="' + land1 + '"/><stop offset="1" stop-color="' + land2 + '"/></linearGradient></defs>';
      s += '<path d="' + isl.path + '" fill="none" stroke="' + seaC + '" stroke-opacity=".22" stroke-width="40" stroke-linejoin="round"/>';
      s += '<path d="' + isl.path + '" fill="url(#islg)" stroke="' + green + '" stroke-width="5" stroke-linejoin="round"/>';
      if (cloudy) s += '<g clip-path="url(#islc)"><path d="M-100 -50 L1100 -50 L1100 150 Q 900 215 700 190 Q 500 165 300 230 Q 150 270 -100 240 Z" fill="' + cloudC + '" opacity=".55"/><path d="M-100 -50 L1100 -50 L1100 60 Q 800 120 500 90 Q 250 60 -100 120 Z" fill="' + cloudC + '" opacity=".5"/></g>';
      s += '<path d="M' + P.arieiro[0] + ' ' + P.arieiro[1] + ' L' + P.picoruivo[0] + ' ' + P.picoruivo[1] + '" stroke="' + ink + '" stroke-opacity=".35" stroke-width="5" stroke-dasharray="10 12"/>';
      var dot = function (q, col, r) { r = r || 24; return '<circle cx="' + q[0] + '" cy="' + q[1] + '" r="' + (r + 14) + '" fill="' + col + '" opacity=".18"/><circle cx="' + q[0] + '" cy="' + q[1] + '" r="' + r + '" fill="' + col + '" stroke="' + (dark ? '#171E19' : '#fff') + '" stroke-width="7"/>'; };
      var lab = function (x, y, big, sub, anchor, col, act) { anchor = anchor || 'start'; var da = act ? ' data-act="' + act + '" style="cursor:pointer' + (col ? ';fill:' + col : '') + '"' : (col ? ' style="fill:' + col + '"' : ''); return '<text x="' + x + '" y="' + y + '" class="big" text-anchor="' + anchor + '"' + da + '>' + esc(big) + '</text><text x="' + x + '" y="' + (y + 31) + '" class="sub" text-anchor="' + anchor + '"' + (act ? ' data-act="' + act + '" style="cursor:pointer"' : '') + '>' + esc(sub) + '</text>'; };
      var f = P.funchal, ap = P.airport, pm = P.portomoniz, ar = P.arieiro;
      s += dot(f, green) + lab(f[0], f[1] + 74, Math.round(c.temperature_2m) + '°', 'Funchal · ' + Math.round(c.wind_speed_10m) + KMH(), 'middle', null, 'day');
      if (p) s += dot(ar, ink, 20) + lab(ar[0] + 36, ar[1] + 4, Math.round(p.temperature_2m) + '°', 'Pico do Arieiro · ' + sky(p.weather_code), null, null, 'arieiro');
      if (a && a.wind_gusts_10m != null) { var cross = a.wind_gusts_10m * Math.abs(Math.sin((a.wind_direction_10m - 50) * Math.PI / 180)); s += dot(ap, terra) + lab(ap[0] + 44, ap[1] + 18, '✈ ' + Math.round(a.wind_speed_10m) + ' / ' + Math.round(a.wind_gusts_10m), cross >= 28 ? t('diversions likely', 'desvios prováveis') : cross >= 20 ? t('gusty', 'rajadas') + ' · ' + t('delays', 'atrasos') : t('calm for landings', 'calmo para aterrar'), null, null, 'air'); }
      if (nn) s += dot(pm, seaC, 20) + lab(pm[0] + 36, pm[1] + 54, Math.round(nn.temperature_2m) + '°', 'Porto Moniz · ' + sky(nn.weather_code));
      if (sea) s += lab(f[0] - 330, f[1] + 64, '🌊 ' + dec1(sea.sea_surface_temperature) + '°', t('sea', 'mar') + ' · ' + t('waves', 'ondas') + ' ' + dec1(sea.wave_height) + ' m', 'middle', seaC, 'day');
      // Tap targets over the points (a finger is bigger than a dot).
      var hit = function (q, act) { return '<circle cx="' + q[0] + '" cy="' + q[1] + '" r="95" fill="transparent" data-act="' + act + '" style="cursor:pointer"/>'; };
      s += hit(f, 'day') + hit(ap, 'air') + hit(ar, 'arieiro') + hit([f[0] - 330, f[1] + 40], 'day');
      s += '</svg>';
      var sc = scores(), colOf = function (n) { return n >= 4 ? green : n === 3 ? '#D9A441' : terra; };
      s += '<div class="gd">' + sc.map(function (x) { return '<button type="button" title="' + esc(x[3]) + '"><span class="gl"><span>' + x[0] + '</span>' + esc(x[1]) + '</span><span class="dots">' + [0, 1, 2, 3, 4].map(function (i) { return '<i' + (i < x[2] ? ' style="background:' + colOf(x[2]) + '"' : '') + '></i>'; }).join('') + '</span><span class="why">' + esc(x[3]) + (x[4] ? ' <b class="go">' + esc(x[5]) + ' ›</b>' : '') + '</span></button>'; }).join('') + '</div>';
      el.innerHTML = s; el.hidden = false;
      // First tap shows the reasons; with them shown, a verdict that has a
      // place to go (views → webcams, flights → arrivals board) goes there.
      el.querySelectorAll('.gd button').forEach(function (b, i) { b.onclick = function () {
        var go = sc[i] && sc[i][4];
        if (go && el.classList.contains('why')) { if (/^https?:/.test(go)) window.open(go, '_blank', 'noopener'); else location.href = go + location.search; }
        else el.classList.toggle('why');
      }; });
      // The island answers taps like the app's: Funchal and the sea open the
      // reasons for the day, the airport the flight board, Pico do Arieiro
      // its webcam; anywhere else on the drawing opens the map.
      var svgEl = el.querySelector('svg');
      if (svgEl) {
        svgEl.style.cursor = 'pointer';
        svgEl.addEventListener('click', function (e) {
          var act = e.target && e.target.getAttribute && e.target.getAttribute('data-act');
          if (act === 'day') { el.classList.add('why'); var g = el.querySelector('.gd'); if (g) g.scrollIntoView({ block: 'nearest', behavior: 'smooth' }); }
          else if (act === 'air') window.open('https://www.aeroportomadeira.pt/en/fnc/flights-destinations/find-flights/real-time-arrivals', '_blank', 'noopener');
          else if (act === 'arieiro') window.open('https://www.netmadeira.com/webcams-madeira/pico-do-arieiro', '_blank', 'noopener');
          else location.href = '/ativa/maps/' + location.search;
        });
      }
    }
    function paint() {
      paintHero(); paintFace();
      var face = !!(data.isl && data.wx[0] && data.wx[0].current);
      var c = data.wx[0] && data.wx[0].current, p = data.wx[1] && data.wx[1].current, a = data.wx[2] && data.wx[2].current, h = '';
      var seaCell = data.sea;
      if (face) { c = null; p = null; a = null; seaCell = null; }
      if (c) h += cell(MA.emo(c.weather_code), 'Funchal', '<div class="val"><span class="tp ' + tcls(c.temperature_2m) + '">' + Math.round(c.temperature_2m) + '°</span> <small>' + Math.round(c.wind_speed_10m) + ' km/h</small></div>');
      if (p) h += cell(MA.emo(p.weather_code), 'Pico do Arieiro', '<div class="val"><span class="tp ' + tcls(p.temperature_2m) + '">' + Math.round(p.temperature_2m) + '°</span> <small>1818 m</small></div>');
      if (seaCell) {
        var wv = seaCell.wave_height;
        h += cell('🌊', t('Sea', 'Mar'), '<div class="val"><span class="tp ' + tcls(data.sea.sea_surface_temperature) + '">' + dec1(data.sea.sea_surface_temperature) + '°</span> <small class="' + (wv >= 2.5 ? 'k-bad' : wv >= 1.5 ? 'k-warn' : 'k-ok') + '">' + t('waves', 'ondas') + ' ' + dec1(wv) + ' m</small></div>');
      }
      if (a && a.wind_gusts_10m != null) {
        var cross = Math.round(a.wind_gusts_10m * Math.abs(Math.sin((a.wind_direction_10m - 50) * Math.PI / 180)));
        var k = cross >= 28 ? 'k-bad' : cross >= 20 ? 'k-warn' : 'k-ok';
        h += cell('✈️', t('Airport', 'Aeroporto'), '<div class="val ' + k + '">' + (cross >= 28 ? t('diversions likely', 'desvios prováveis') : cross >= 20 ? t('gusty', 'rajadas') : t('calm', 'calmo')) +
          '</div><small class="sub2">' + t('crosswind', 'vento cruzado') + ' ' + cross + KMH() + '</small>', '', 'https://www.aeroportomadeira.pt/en/fnc/flights-destinations/find-flights/real-time-arrivals', true);
      }
      if (data.st) {
        // Levadas by status, each number a link to that list; under it today's best open ones.
        // Counted from levadas.json, the list the links open, so the numbers match it.
        var arr = (data.lev && data.lev.levadas) || data.st.trails || [], n = function (k) { return arr.filter(function (x) { return x.status === k; }).length; };
        var lk = function (f, num, en, pt, dot) { return '<a href="/ativa/levada?f=' + f + '"><i class="dot ' + dot + '"></i><b>' + num + '</b> ' + (MA.form(num, en) || t(en, pt)) + '</a>'; };
        h += '<div class="nc wide-cell"><span class="ni" aria-hidden="true">🥾</span><div class="nb"><div class="lbl">' + t('Levadas', 'Levadas') + '</div><div class="val st3">' + lk('open', n('open'), 'open', 'abertas', 'ok') +
          ' · ' + lk('partial', n('partial'), 'partly', 'parciais', 'warn') + ' · ' + lk('closed', n('closed'), 'closed', 'encerradas', 'bad') + '</div>' +
          // IFCN's own warning, when the block above its status table is one
          // (a storm closure): its heading, in its words, linked to the source.
          (data.st.announcement && data.st.announcement.kind === 'warning' ? '<small class="sub2"><a href="' + esc(data.st.source || '') + '" target="_blank" rel="noopener">⚠ IFCN: ' + esc(String(data.st.announcement.title || '').slice(0, 140)) + '</a></small>' : '') +
          '</div></div>';
      }
      h += '<div class="nc wide-cell"><span class="ni" aria-hidden="true">📷</span><div class="nb"><a class="cell-link" href="/ativa/webcams"><div class="lbl">' + t('Webcams', 'Webcams') + '</div><div class="val">' +
        t('Live views of the island', 'Vistas em direto da ilha') + ' <small>›</small></div></a></div><div class="camq">' +
        CAMS.slice(0, 3).map(function (x) { return '<a href="' + x[1] + '" target="_blank" rel="noopener" title="' + esc(x[0]) + '" aria-label="' + esc(x[0]) + '"><span>📷</span><small>' + esc(x[2]) + '</small></a>'; }).join('') + '</div></div>';
      if (data.ships && data.ships.calls) {
        // Funchal port calls from APRAM. A cruise ship is what changes a day in
        // Funchal (crowds in town, coaches at Pico do Arieiro and PR 6), so it
        // leads; ferries and freight follow in small type.
        var tmr = MA.addDays(today, 1), seen = {};
        // The capacity list first, as on the ships page: a tall ship or a small
        // cruise ship also berths at Terminal Norte.
        var capOf = function (x) { return data.cap[x.ship.toUpperCase()]; };
        var cruise = function (x) { var c = capOf(x); return c ? c.kind !== 'sail' : /Sul/.test(x.berth); };
        var kind = function (b, x) {
          var c = x && capOf(x);
          if (c) return c.kind === 'sail' ? t('tall ship', 'veleiro') : c.kind === 'expedition' ? t('expedition ship', 'navio de expedição') : t('cruise', 'cruzeiro');
          return /Cimenteiro/.test(b) ? t('cement carrier', 'cimenteiro') : /Norte/.test(b) ? t('ferry / cargo', 'ferry / carga') : t('at anchor', 'ao largo');
        };
        var calls = data.ships.calls.filter(function (x) { return x.superseded !== true && x.superseded !== 'True' && x.arrival && x.departure; });
        var on = function (day) { return calls.filter(function (x) { return inPort(x, day); }); };
        var hrs = function (x, day) { return x.arrival.slice(0, 10) === day ? x.arrival.slice(11, 16) + '–' + (x.departure.slice(0, 10) === day ? x.departure.slice(11, 16) : MA.day(x.departure.slice(0, 10)).w + ' ' + x.departure.slice(11, 16)) : ''; };
        var line = function (day, label) {
          // One line per ship and day: APRAM splits a stay over midnight in two.
          seen = {};
          var nowIso = MA.today() + 'T' + new Intl.DateTimeFormat('en-GB', { timeZone: 'Atlantic/Madeira', hour: '2-digit', minute: '2-digit', hour12: false }).format(new Date());
          var here = on(day).filter(function (x) { return day !== today || x.departure.slice(0, 16) > nowIso; })
            .filter(function (x) { var k2 = x.ship.toUpperCase(); if (seen[k2]) return false; seen[k2] = 1; return true; })
            .sort(function (x, y) { return cruise(y) - cruise(x); });
          // Tomorrow in one line of names: hours and people are on the ships page.
          if (day !== today) return here.length ? '<div><span class="when">' + label + ':</span> <small>' + here.map(function (x) { return esc(x.ship); }).join(', ') + '</small></div>' : '';
          return here.map(function (x) {
              var hh = hrs(x, day);
              return '<div><span class="when">' + label + ':</span> <b>' + esc(x.ship) + '</b> <small>' + kind(x.berth, x) + (hh ? ' · ' + hh : '') + '</small></div>';
            }).join('');
        };
        var body = line(today, t('Today', 'Hoje')) + line(tmr, t('Tomorrow', 'Amanhã'));
        if (body) h += '<div class="nc wide-cell"><a class="cell-link" href="/ativa/ships"><span class="ni" aria-hidden="true">🛳️</span><div class="nb"><div class="lbl">' + t('Port of Funchal', 'Porto do Funchal') + ' ›</div><div class="ships">' + body + '</div></div></a></div>';
      }
      $('#now').innerHTML = h || '<div class="wide-cell empty">' + t('Live data did not load.', 'Os dados em direto não carregaram.') + '</div>';
      var Z = { MRM: ['mountains', 'montanha'], MCN: ['north coast', 'costa norte'], MCS: ['south coast', 'costa sul'], MPS: ['Porto Santo', 'Porto Santo'] };
      var LV = { yellow: ['Yellow', 'Amarelo'], orange: ['Orange', 'Laranja'], red: ['Red', 'Vermelho'] };
      // IPMA names the hazard in Portuguese only.
      var HZ = { 'precipitação': 'heavy rain', 'vento': 'wind', 'agitação marítima': 'rough sea', 'nevoeiro': 'fog', 'tempo quente': 'hot weather',
        'tempo frio': 'cold weather', 'neve': 'snow', 'trovoada': 'thunderstorms' };
      var hz = function (x) { var p = x.awarenessTypeName.toLowerCase(); return HZ[p] ? t(HZ[p], p) : p; };
      var seenW = {}, w = data.warn.filter(function (x) { return Z[x.idAreaAviso] && LV[x.awarenessLevelID] && new Date(x.endTime) > new Date(); })
        .filter(function (x) { var k = x.awarenessTypeName + x.awarenessLevelID; if (seenW[k]) return false; seenW[k] = 1; return true; });
      var al = $('#alert');
      if (w.length) {
        al.innerHTML = '⚠ ' + esc(w.slice(0, 2).map(function (x) { var l = LV[x.awarenessLevelID]; return t(l[0] + ' warning', 'Aviso ' + l[1].toLowerCase()) + ': ' + hz(x) + ' — ' + t(Z[x.idAreaAviso][0], Z[x.idAreaAviso][1]); }).join(' · '));
        al.className = 'alert' + (w.some(function (x) { return x.awarenessLevelID !== 'yellow'; }) ? ' bad' : '');
        al.hidden = false;
      } else al.hidden = true;
      var E = dedupe(upcoming((data.ev && data.ev.events) || []));
      // The app's mix: two sport events first, or a Saturday with six village
      // festas pushes every race off; then what is on next, tonight's concerts
      // included, plus one thing running for days.
      E = E.filter(eventAhead);
      var sport = E.filter(function (e) { return e.mode !== 'festivals'; }).slice(0, 2);
      var fest = E.filter(function (e) { return e.mode === 'festivals'; });
      // That one thing is a festival or a market before a course or an exhibition.
      var runs = fest.filter(running), draw = runs.filter(function (e) { return /^(festival|market|arraial)$/.test(e.category || ''); });
      var mix = fest.filter(function (e) { return !running(e); }).slice(0, 5 - sport.length).concat(draw.concat(runs).slice(0, 1));
      fest.forEach(function (e) { if (mix.length < 6 - sport.length && mix.indexOf(e) < 0) mix.push(e); });
      E = sport.concat(mix).sort(byTime);
      $('#events').innerHTML = E.slice(0, 6).map(eventRow).join('') || '<p class="empty">' + t('Nothing in the calendar yet.', 'Ainda nada no calendário.') + '</p>';
      paintTrails();
    }
    function paintTrails() {
      var el = $('#trails'); if (!el) return;
      if (data.picks && data.picks.length) {
        el.innerHTML = data.picks.map(function (p) {
          var l = p.l;
          return pickRow(p);
        }).join('');
      } else if (data.lev) {
        var L = data.lev.levadas.filter(function (l) { return l.status === 'open' && l.island !== 'Porto Santo'; });
        var want = ['PR 6', 'PR 1', 'PR 11'];
        el.innerHTML = want.map(function (c) { return L.find(function (l) { return l.code === c; }); }).filter(Boolean).map(function (l) { return trailRow(l); }).join('');
      }
    }
  }

  // ------------------------------------------------------------ events
  function events() {
    var qEl = $('#q'); if (qEl) MA.onLang(function () { qEl.placeholder = t('Search', 'Procurar'); }), qEl.placeholder = t('Search', 'Procurar');
    var P = [['today', 'Today', 'Hoje', 0], ['weekend', 'Weekend', 'Fim de semana', -1], ['week', 'Week', 'Semana', 7], ['month', 'Month', 'Mês', 31],
      ['3mo', '3 months', '3 meses', 92], ['6mo', '6 months', '6 meses', 183], ['year', 'Year', 'Ano', 366]];
    var K = [['all', 'All', 'Todos'], ['trail', 'Trail', 'Trail'], ['road', 'Road', 'Estrada'], ['orienteering', 'Orient', 'Orientação'],
      ['cycling', 'Bike', 'Bike'], ['swim', 'Swim', 'Natação'], ['kids', 'Kids', 'Crianças'], ['pro', 'Pro', 'Pro'], ['festivals', 'Festas', 'Festas'], ['other', 'Other', 'Outros']];
    var q = new URLSearchParams(location.search);
    var per = q.get('p') || '3mo', kind = q.get('k') || 'all', E = [], W = [];
    var day = /^\d{4}-\d{2}-\d{2}$/.test(q.get('d') || '') && !isNaN(new Date(q.get('d'))) && q.get('d') >= MA.today() ? q.get('d') : '', sub = q.get('c') || '', favs = q.get('f') === '1';
    if (sub && !CATS[sub] && sub !== 'other') sub = '';
    if (!P.some(function (x) { return x[0] === per; })) per = '3mo';
    if (!K.some(function (x) { return x[0] === kind; })) kind = 'all';
    var fold = function (x) { return String(x || '').normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase(); };
    var text = fold((q.get('q') || '').trim());
    if (text) $('#q').value = q.get('q');
    // The filters live in the address, so Back and a language change keep them.
    function keep() {
      var u = new URL(location.href), set = function (k, v, dflt) { if (v && v !== dflt) u.searchParams.set(k, v); else u.searchParams.delete(k); };
      set('p', per, '3mo'); set('k', kind, 'all'); set('q', $('#q').value.trim(), ''); set('d', day, ''); set('c', kind === 'festivals' ? sub : '', ''); set('f', favs ? '1' : '', '');
      history.replaceState(history.state, '', u);
    }
    function catOf(e) { return CATS[e.category] ? e.category : 'other'; }
    function hit(e) { return (kind === 'all' || kindOf(e) === kind || (kind === 'kids' && e.category === 'family')) && (kind !== 'festivals' || !sub || catOf(e) === sub) && (!favs || FAV[evKey(e)]) && (!text || fold([e.name, e.location, e.about, aboutText(e), kindLabel(e)].join(' ')).indexOf(text) >= 0); }
    Promise.all([getEvents(), MA.get('/ativa/watchlist.json')]).then(function (r) {
      E = dedupe(upcoming((r[0] && r[0].events) || []));
      W = (r[1] && r[1].items) || [];
      rerender(paint);
    });
    $('#q').addEventListener('input', function (e) { text = fold(e.target.value.trim()); keep(); paint(); });
    // One day at a time, as in the app: a dot marks a day something starts on.
    function strip() {
      var el = $('#days'), today = MA.today(), has = {}, out = '', at = el.scrollLeft;
      E.forEach(function (e) { if (hit(e)) has[e.date] = 1; });
      // A narrowed list marks every day of a run: the starred market is there on
      // the 28th too. All of them would mark each day until June.
      var runs = favs || (kind === 'festivals' && sub) ? E.filter(function (e) { return hit(e) && (e.date_end || '') > e.date; }) : [];
      for (var i = 0; i < 120; i++) {
        var iso = MA.addDays(today, i), d = MA.day(iso), we = /^[06]$/.test(new Date(iso + 'T00:00:00Z').getUTCDay());
        out += '<button type="button" class="dy' + (iso === day ? ' on' : '') + (we ? ' we' : '') + (has[iso] || runs.some(function (e) { return e.date < iso && e.date_end >= iso; }) ? ' has' : '') + '" aria-pressed="' + (iso === day) + '" aria-label="' + esc(longDate(iso)) + '" data-d="' + iso + '"><span>' + esc(d.d === 1 ? d.m : d.w) + '</span><b>' + d.d + '</b><i></i></button>';
      }
      refocus(el, 'data-d', function () { el.innerHTML = out; });
      var on = el.querySelector('.on');
      if (on && !el.dataset.set) at = on.offsetLeft - el.clientWidth / 2;
      el.dataset.set = 1; el.scrollLeft = at;
      el.onclick = function (ev) { var b = ev.target.closest('.dy'); if (b) { day = day === b.dataset.d ? '' : b.dataset.d; keep(); paint(); } };
    }
    function range() {
      if (day) return [day, day];
      var today = MA.today(), p = P.find(function (x) { return x[0] === per; });
      if (p[3] === -1) { var d = new Date(today + 'T00:00:00Z').getUTCDay(), sat = (6 - d + 7) % 7; return [MA.addDays(today, d === 0 ? 0 : sat), MA.addDays(today, d === 0 ? 0 : sat + 1)]; }
      return [today, MA.addDays(today, p[3])];
    }
    function paint() {
      chips($('#periods'), P.map(function (p) { return [p[0], t(p[1], p[2])]; }), day ? '' : per, function (v) { per = v; day = ''; keep(); paint(); });
      strip();
      chips($('#kinds'), [['fav', '★ ' + t('Favourites', 'Favoritos')]].concat(K.map(function (k) { return [k[0], t(k[1], k[2])]; })), kind, function (v) { if (v === 'fav') { favs = !favs; if (favs) { day = ''; per = 'year'; } } else { kind = v; sub = ''; } keep(); paint(); });
      var fb = $('#kinds').querySelector('[data-v=fav]'); fb.classList.toggle('on', favs); fb.setAttribute('aria-pressed', favs);
      // Under Festas, the kinds of culture that have something coming.
      var r = range(), n = {}; E.forEach(function (e) { if (kindOf(e) === 'festivals' && e.date <= r[1] && (e.date >= r[0] || (e.date_end || '') >= r[0])) n[catOf(e)] = (n[catOf(e)] || 0) + 1; });
      $('#subs').hidden = kind !== 'festivals';
      if (kind === 'festivals') chips($('#subs'), [['', t('All', 'Tudo')]].concat(Object.keys(CATS).filter(function (c) { return n[c] || c === sub; }).map(function (c) { return [c, t(CATS[c][0], CATS[c][1]) + ' ' + (n[c] || 0)]; }), n.other ? [['other', t('Other', 'Outros') + ' ' + n.other]] : []), sub, function (v) { sub = v; keep(); paint(); });
      // Under Orient, the shelf leads to the basics, as in the app.
      var os = $('#orientShelf'); if (os) os.hidden = kind !== 'orienteering';
      var ml = $('#mapLink'); if (ml) ml.href = '/ativa/maps/?layer=events' + (day ? '&d=' + day : '') + (kind !== 'all' ? '&k=' + kind : '');
      // A run that began before the period but is still on belongs to it, dated
      // to the period's first day: an exhibition is there on Saturday too.
      var list = E.filter(hit).map(function (e) {
        return e.date < r[0] && (e.date_end || '') >= r[0] ? onDay(e, r[0]) : e;
      }).filter(function (e) { return e.date >= r[0] && e.date <= r[1]; }).sort(byTime);
      var later = day ? 0 : E.filter(function (e) { return e.date > r[1] && hit(e); }).length;
      $('#count').textContent = MA.n(list.length, 'events', 'eventos') + (later ? ' · ' + later + ' ' + t('later', 'mais tarde') : '');
      var out = '', month = '';
      list.forEach(function (e) {
        var m = e.date.slice(0, 7);
        if (m !== month) { month = m; var d = MA.day(e.date); out += '<h2 style="margin:16px 0 4px">' + (d.m === 'мая' ? 'Май' : d.m.charAt(0).toUpperCase() + d.m.slice(1)) + ' ' + e.date.slice(0, 4) + '</h2>'; }
        out += eventRow(e);
      });
      $('#list').innerHTML = out || '<p class="empty">' + (favs && !E.some(function (e) { return FAV[evKey(e)]; }) ? t('No favourites yet. Tap the star on an event to keep it here; favourites stay in this browser.', 'Ainda sem favoritos. Toque na estrela de um evento para o guardar aqui; os favoritos ficam neste navegador.')
        : text ? t('Nothing found.', 'Nada encontrado.') : t('Nothing in this period. Try a longer one.', 'Nada neste período. Experimente um mais longo.')) + '</p>';
      var w = W.filter(function (x) { return (kind === 'all' || x.mode === kind) && (!text || fold(x.name + ' ' + (x.location || '')).indexOf(text) >= 0); });
      $('#watch').innerHTML = w.map(function (x) {
        var ex = expected(x.expected);
        return '<a class="row" href="' + esc(x.url) + '" target="_blank" rel="noopener"><div class="d"><b>?</b><span>' + esc(ex.mon) + '</span></div>' +
          '<div class="t"><b>' + esc(x.name) + '</b><span>' + esc(ex.text + ' · ' + x.location) + '</span></div><div class="k">' + esc(KINDS[x.mode] ? t(KINDS[x.mode][0], KINDS[x.mode][1]) : '') + '</div></a>';
      }).join('');
      $('#watchWrap').hidden = !w.length || !!day || favs;
    }
  }

  // ------------------------------------------------------------ levadas
  function levadas() {
    var q = new URLSearchParams(location.search);
    var F = [['all', 'All', 'Todos'], ['fav', '★ Favourites', '★ Favoritos'], ['open', 'Open', 'Abertos'], ['partial', 'Partly open', 'Parciais'], ['closed', 'Closed', 'Encerrados'], ['bus', 'By bus', 'De autocarro'], ['ps', 'Porto Santo', 'Porto Santo']];
    var S = [['code', 'Number', 'Número'], ['dist', 'Distance', 'Distância'], ['climb', 'Climb', 'Subida'], ['time', 'Time', 'Duração']];
    var f = q.get('f') || 'all', sort = q.get('s') || 'code', text = '', L = [], picks = null;
    if (!F.some(function (x) { return x[0] === f; })) f = 'all';
    if (!S.some(function (x) { return x[0] === sort; })) sort = 'code';
    // Filters live in the address, so Back from a trail finds them again.
    function keep() {
      var u = new URL(location.href), set = function (k, v, d) { if (v && v !== d) u.searchParams.set(k, v); else u.searchParams.delete(k); };
      set('f', f, 'all'); set('s', sort, 'code'); set('q', $('#q').value.trim(), ''); set('x', ['tunnels', 'edges'].filter(function (k) { return xon[k]; }).join(','), '');
      history.replaceState(history.state, '', u);
    }
    // Two toggles from the OpenStreetMap exposure data (scripts/build_trail_exposure.py),
    // combined (AND) with the filter above. The same rules as the app's trail list:
    // a trail without exposure data never passes either one.
    var X = [['tunnels', 'No tunnels', 'Sem túneis'], ['edges', 'No exposed edges', 'Sem bordas expostas']];
    var xon = { tunnels: /tunnels/.test(q.get('x') || ''), edges: /edges/.test(q.get('x') || '') };
    function noTunnels(l) { var x = l.exposure; return !!x && x.tunnels === 0; }
    // PR 10 Levada do Furado passes on the OSM figures but has narrow ledges
    // over drops (Kirill, 15.11.2026) — kept out by hand; the app does the same.
    var EDGES_OUT = { 'PR 10': 1 };
    function noEdges(l) { var x = l.exposure; return !!x && !EDGES_OUT[l.code] && x.mapped_pct >= 50 && x.no_railing_pct <= 2 && x.narrow_pct <= 2 && x.demanding_pct <= 2; }
    if (q.get('q')) { $('#q').value = q.get('q'); text = norm(q.get('q').trim()); }
    MA.get('/ativa/levadas.json').then(function (j) {
      L = (j && j.levadas) || [];
      rerender(paint);
      if (window.rankToday) rankToday(L).then(function (p) { picks = p; paintToday(); }).catch(function () {});
    });
    $('#q').addEventListener('input', function (e) { text = e.target.value.trim().toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g, ''); keep(); paint(); });
    function norm(s) { return String(s || '').toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g, ''); }
    function paintToday() {
      if (!picks || !picks.length) { $('#todayWrap').hidden = true; return; }
      $('#todayWrap').hidden = false;
      $('#today').innerHTML = picks.map(pickRow).join('');
    }
    function paint() {
      chips($('#filters'), F.map(function (x) { return [x[0], t(x[1], x[2])]; }), f, function (v) { f = v; keep(); paint(); });
      chips($('#sorts'), S.map(function (x) { return [x[0], t(x[1], x[2])]; }), sort, function (v) { sort = v; keep(); paint(); });
      var xf = $('#xfilters');
      xf.innerHTML = X.map(function (x) {
        return '<button type="button" class="chip' + (xon[x[0]] ? ' on' : '') + '" aria-pressed="' + xon[x[0]] + '" data-v="' + x[0] + '">' + (xon[x[0]] ? '✓ ' : '') + esc(t(x[1], x[2])) + '</button>';
      }).join('');
      xf.onclick = function (e) { var b = e.target.closest('.chip'); if (b) { xon[b.dataset.v] = !xon[b.dataset.v]; keep(); paint(); } };
      $('#xnote').hidden = !(xon.tunnels || xon.edges);
      var list = L.filter(function (l) {
        if (xon.tunnels && !noTunnels(l)) return false;
        if (xon.edges && !noEdges(l)) return false;
        if (f === 'ps') { if (l.island !== 'Porto Santo') return false; }
        else if (f === 'fav') { if (!FAV[trKey(l)]) return false; }
        else if (f === 'bus') { if (!(window.reachableByBus && reachableByBus(l))) return false; }
        else if (f !== 'all' && l.status !== f) return false;
        return !text || norm(l.code + ' ' + l.name + ' ' + (l.from || '') + ' ' + (l.to || '') + ' ' + l.code.replace(/\s+/g, '') +
          (l.island === 'Porto Santo' ? ' Porto Santo Порту-Санту' : '')).indexOf(text) >= 0;
      });
      list.sort(function (a, b) {
        if (sort === 'dist') return walkKm(b) - walkKm(a);
        if (sort === 'climb') return walkClimb(b) - walkClimb(a);
        if (sort === 'time') return ((b.official || {}).duration_min || 0) - ((a.official || {}).duration_min || 0);
        return (a.island === 'Porto Santo') - (b.island === 'Porto Santo') || MA.codeSort(a.code, b.code);
      });
      $('#count').textContent = MA.n(list.length, 'trails', 'percursos');
      $('#list').innerHTML = list.map(function (l) { return trailRow(l); }).join('') || '<p class="empty">' + t('No trail matches.', 'Nenhum percurso corresponde.') + '</p>';
      paintToday();
    }
  }

  // ------------------------------------------------------------ trail
  function trail() {
    var q = new URLSearchParams(location.search), code = q.get('code') || 'PR 10', ps = q.get('island') === 'ps', T = null, wx = null;
    MA.get('/ativa/levadas.json').then(function (j) {
      var L = (j && j.levadas) || [];
      T = L.find(function (x) { return x.code === code && (ps ? x.island === 'Porto Santo' : x.island !== 'Porto Santo'); }) || L.find(function (x) { return x.code === code; });
      if (!T) { $('#name').textContent = t('Trail not found', 'Percurso não encontrado'); return; }
      // This address is still linked from outside; the trail's own page has more.
      // Not so for a language that page is not written in (MA.x): there this one
      // stays, until the reader picks another.
      var own = function () {
        if (document.documentElement.classList.contains('app') || MA.x()) return false;
        location.replace(MA.trailUrl(T)); return true;
      };
      if (own()) return;
      MA.onLang(own);
      // Next to a closed or partly open trail, only open ones are an alternative.
      // Same island only: Porto Santo's nearest Madeira trail is 50 km of sea away.
      T._near = L.filter(function (o) { return o !== T && o.center && T.center && (o.island || 'Madeira') === (T.island || 'Madeira') && (T.status === 'open' || o.status === 'open'); }).map(function (o) {
        var dx = (o.center[0] - T.center[0]) * 111, dy = (o.center[1] - T.center[1]) * 94; return [o, Math.sqrt(dx * dx + dy * dy)];
      }).sort(function (a, b) { return a[1] - b[1]; }).slice(0, 4);
      rerender(paint);
      if (T.center) MA.get('/ativa/api/om/forecast?latitude=' + T.center[0] + '&longitude=' + T.center[1] +
        '&current=temperature_2m,weather_code,wind_speed_10m&hourly=precipitation_probability&forecast_days=1&timezone=Atlantic%2FMadeira').then(function (w) { wx = w; paintWx(); });
      if (window.ipmaReady) ipmaReady().then(function (api) { if (api) api.live().then(function (all) { T._warn = window.warnFor ? warnFor(T, all || []) : null; T._api = api; paintWx(); }); });
    });
    function paintWx() {
      var parts = [];
      if (wx && wx.current) {
        var hp = ((wx.hourly && wx.hourly.precipitation_probability) || []).slice(9, 18).filter(function (v) { return v != null; });
        var rain = hp.length ? Math.max.apply(null, hp) : null;
        parts.push(MA.emo(wx.current.weather_code) + ' ' + Math.round(wx.current.temperature_2m) + '° ' + t('on the trail now', 'no percurso agora') + ' · ' + Math.round(wx.current.wind_speed_10m) + KMH() + (rain != null ? ' · ' + rain + '% ' + t('rain 9–17', 'chuva 9–17') : ''));
      }
      $('#wx').innerHTML = parts.map(esc).join('');
      $('#wx').hidden = !parts.length;
      var w = T && T._warn, api = T && T._api, al = $('#warn');
      if (w && api) {
        var lv = api.LEVELS[w.level], types = w.types.map(function (x) { var tt = api.TYPES[x]; return tt ? pick(tt).toLowerCase() : x; }).join(', ');
        al.textContent = '⚠ ' + t(lv.en + ' IPMA warning', 'Aviso ' + lv.pt.toLowerCase() + ' do IPMA') + ': ' + types + ' — ' + pick(api.ZONES[w.zone]).toLowerCase();
        al.className = 'alert' + (w.level !== 'yellow' ? ' bad' : ''); al.hidden = false;
      } else al.hidden = true;
    }
    function paint() {
      var o = T.official || {}, x = T.exposure || {}, a = T.access || {};
      document.title = T.code + ' ' + T.name + ' · Madeira Ativa';
      $('#code').textContent = T.code; $('#name').textContent = T.name;
      $('#status').outerHTML = '<span id="status">' + statusPill(T.status) + '</span>';
      // What "partly open" means for this trail, from IFCN's notice.
      if (T.status === 'partial' || T.status === 'closed') Promise.all([MA.get('/ativa/trails_status.json'), MA.get('/ativa/ifcn_notes.json')]).then(function (r) {
        var cur = ((r[0] || {}).trails || []).find(function (x) { return x.code === T.code && (x.island || 'Madeira') === (T.island || 'Madeira'); });
        var n = (((r[1] || {}).trails) || {})[T.code];
        var box = document.getElementById('ifcn'); if (!box || !cur) return;
        var txt = n && n.src === cur.name ? (n[MA.lang()] || n.en) : (T.status === 'partial' ? cur.name : '');
        var paint = function () {
          var t2 = n && n.src === cur.name ? (n[MA.lang()] || n.en) : txt;
          box.innerHTML = '<div><b>' + (T.status === 'closed' ? t('Closed by IFCN', 'Encerrado pelo IFCN') : t('Partly open', 'Parcialmente aberto')) + '</b>' + (t2 ? ' — ' + esc(t2) : '') +
            ' <a href="' + esc((r[0] || {}).source || 'https://ifcn.madeira.gov.pt/') + '" target="_blank" rel="noopener">IFCN ↗</a>' +
            ' · <a href="#near">' + t('Open trails nearby', 'Percursos abertos perto') + ' ↓</a></div>';
          box.hidden = false;
        };
        paint(); MA.onLang(paint);
      });
      $('#route').textContent = T.from && T.to ? (T.from === T.to ? T.from : T.from + ' → ' + T.to) : '';
      $('#facts').innerHTML = [[t('Distance', 'Distância'), kmText(T) || '—'], [t('Time', 'Duração'), dur(o.duration) || '—'],
        [t('Climb', 'Subida'), '↑' + walkClimb(T) + ' m ↓' + (backKm(T) ? walkClimb(T) : T.descent_m || 0) + ' m'], [t('Grade', 'Dificuldade'), diff(T) || '—']]
        .map(function (f) { return '<div><div class="lbl">' + f[0] + '</div><div class="val">' + esc(f[1]) + '</div></div>'; }).join('');
      // profile, cut at breaks in the mapped route instead of drawing a cliff
      var p = T.profile || [], br = T.profile_breaks || [];
      if (p.length > 1) {
        // A profile you can read: filled, with its highest and lowest point, a
        // km scale and both ends named (the old one was a bare line with no axes).
        var W = 600, H = 120, mn = Math.min.apply(null, p), mx = Math.max.apply(null, p), segs = [], cur = [], km = T.distance_km || 0;
        var y = function (v) { return (H - 4 - (v - mn) / ((mx - mn) || 1) * (H - 16)).toFixed(1); };
        p.forEach(function (v, i) {
          if (br.indexOf(i) >= 0 && cur.length) { segs.push(cur); cur = []; }
          cur.push([(i / (p.length - 1) * W).toFixed(1), y(v)]);
        });
        segs.push(cur);
        var svg = segs.map(function (sg) {
          var line = sg.map(function (q) { return q[0] + ',' + q[1]; }).join(' ');
          var area = sg[0][0] + ',' + H + ' ' + line + ' ' + sg[sg.length - 1][0] + ',' + H;
          return '<polygon fill="var(--green-tint)" points="' + area + '"/><polyline fill="none" stroke="var(--green)" stroke-width="2" vector-effect="non-scaling-stroke" points="' + line + '"/>';
        }).join('');
        var half = km ? (Math.round(km / 2 * 10) / 10) : '';
        $('#elev').innerHTML = '<div class="elevbox"><svg class="elev" viewBox="0 0 ' + W + ' ' + H + '" preserveAspectRatio="none">' + svg + '</svg>' +
          '<span class="ey top">' + mx + ' m</span><span class="ey bot">' + mn + ' m</span></div>' +
          '<div class="ex"><span>0 km' + (T.from ? ' · ' + esc(T.from) : '') + '</span>' + (km ? '<span>' + half + ' km</span>' : '') +
          '<span>' + (km ? km + ' km' : '') + (T.to && T.to !== T.from ? ' · ' + esc(T.to) : '') + '</span></div>';
      }
      // A small map of the route itself; the full map is one tap away.
      if (window.L && document.getElementById('tmap')) MA.get('/ativa/trails_geo.json').then(function (g) {
        var ps = T.island === 'Porto Santo';
        var tr = ((g || {}).trails || []).find(function (q) {
          var first = q.lines && q.lines[0] && q.lines[0][0];
          return q.code === T.code && first && ((first[0] > 32.95) === ps);
        });
        if (!tr) return;
        var box = document.getElementById('tmap'); box.hidden = false;
        var m = L.map(box, { scrollWheelZoom: false, dragging: !L.Browser.mobile, tap: false, attributionControl: true });
        m.attributionControl.setPrefix(false);
        L.tileLayer('https://tile.openstreetmap.org/{z}/{x}/{y}.png', { maxZoom: 17, attribution: '© OpenStreetMap' }).addTo(m);
        var col = T.status === 'closed' ? '#C0392B' : T.status === 'partial' ? '#D68910' : '#0F6E56';
        var grp = L.featureGroup(tr.lines.map(function (ln) { return L.polyline(ln, { color: col, weight: 4 }); })).addTo(m);
        m.fitBounds(grp.getBounds(), { padding: [14, 14] });
      });
      var path = window.pathFacts ? pathFacts(x, MA.lang()) : [];
      $('#path').innerHTML = path.length ? '<h2>' + t('On the path', 'No trilho') + '</h2><div class="card"><ul style="margin:0;padding-left:18px">' + path.map(function (s) { return '<li>' + esc(s) + '</li>'; }).join('') + '</ul><p class="sub" style="margin:8px 0 0">' + t('OpenStreetMap, where surveyed; mapped on', 'OpenStreetMap, onde levantado; mapeado em') + ' ' + (x.mapped_pct || 0) + '% ' + t('of the route', 'do percurso') + '</p></div>' : '';
      var ends = a.ends || [], spread = ends.length === 2 ? ends[0].elev - ends[1].elev : 0, rows = '';
      ends.forEach(function (e, i) {
        var title = ends.length === 1 ? t('Start and finish', 'Início e fim') : spread >= 150 ? (i === 0 ? t('Upper end', 'Extremo superior') : t('Lower end', 'Extremo inferior')) : t('Trail end', 'Extremo');
        var s = [];
        if (e.parking) s.push('<a href="https://www.google.com/maps/dir/?api=1&destination=' + e.parking.lat + ',' + e.parking.lon + '" target="_blank" rel="noopener">' + t('Car park', 'Parque') + ' ' + e.parking.dist + ' m ' + t('from the path', 'do trilho') + ' ↗</a>');
        else s.push('<a href="https://www.google.com/maps/search/?api=1&query=' + e.lat + ',' + e.lon + '" target="_blank" rel="noopener">' + t('Place on the map', 'Local no mapa') + ' ↗</a>');
        var lines = (e.lines || []).map(function (l) { return l.timetable ? '<a href="' + esc(l.timetable) + '" target="_blank" rel="noopener">' + esc(l.line) + '</a>' : esc(l.line); });
        if (lines.length) s.push(t('Bus', 'Autocarro') + ' ' + lines.join(', '));
        if (e.bus) {
          s.push(t('Stop', 'Paragem') + ' ' + esc(e.bus.stop.replace(/\s*\([^)]*\)\s*$/, '')) + ', ' + e.bus.dist + ' m');
          var nb = window.nextBuses ? nextBuses(e.bus.departures, 3) : [];
          if (nb.length) s.push('<b>' + t('Next', 'Próximo') + ':</b> ' + nb.map(function (b) { return (b.today ? '' : MA.day(b.day).w + ' ') + b.time + ' ' + esc(b.line) + ' → ' + esc(b.to); }).join(' · '));
          if (e.bus.note) s.push('<small class="sub2">' + esc(e.bus.note[MA.lang()] || e.bus.note.en) + '</small>');
        }
        // The island planner with this end as the destination, as in the app.
        if (lines.length || e.bus) s.push('<a href="/ativa/bus?to=' + e.lat.toFixed(5) + ',' + e.lon.toFixed(5) + '&toName=' +
          encodeURIComponent(T.code + ' · ' + title) + '">🗺 ' + t('Plan the trip here by bus', 'Planear a viagem de autocarro até aqui') + ' →</a>');
        rows += '<dt>' + title + ' · ' + e.elev + ' m</dt><dd>' + s.join('<br>') + '</dd>';
      });
      (a.webcams || []).forEach(function (c) { rows += '<dt>Webcam</dt><dd><a href="' + esc(c.url) + '" target="_blank" rel="noopener">' + esc(c.name) + ' ↗</a></dd>'; });
      $('#there').innerHTML = rows ? '<h2>' + t('How to get there', 'Como chegar') + '</h2><div class="card"><dl class="kv">' + rows + '</dl></div>' : '';
      $('#ask').href = '/ativa/ask?q=' + encodeURIComponent(T.code + ' ' + T.name);
      $('#official').innerHTML = T.url_en ? '<a href="' + esc(MA.lang() === 'pt' ? (T.url_pt || T.url_en) : T.url_en) + '" target="_blank" rel="noopener">' + t('Official route page', 'Página oficial do percurso') + ' ↗</a>' : '';
      $('#near').innerHTML = (T._near || []).map(function (n) { return trailRow(n[0], dec1(n[1]) + ' km ' + t('away', 'de distância')); }).join('');
      paintWx();
    }
  }

  // ------------------------------------------------------------ news
  function news() {
    var C = [['all', 'All', 'Tudo'], ['trail', 'Trail', 'Trail'], ['desporto', 'Sport', 'Desporto'], ['cultura', 'Culture', 'Cultura'],
      ['ocorrências', 'Incidents', 'Ocorrências'], ['política', 'Politics', 'Política'], ['educação', 'Education', 'Educação'], ['geral', 'General', 'Geral']];
    var cat = 'all', N = [];
    MA.get('/ativa/news_feed.json').then(function (j) {
      N = Array.isArray(j) ? j : (j && (j.items || Object.values(j).find(Array.isArray))) || [];
      rerender(paint);
    });
    // Headlines are translated into the site's languages by the pipeline
    // (TARGET_LANGS in fetch_news.py). They follow the interface language; a
    // choice made here holds until that changes.
    var ALL = [['', 'Original', 'Original'], ['en', 'EN'], ['pt', 'PT'], ['de', 'DE'], ['ru', 'RU'], ['fr', 'FR'], ['pl', 'PL'], ['es', 'ES'], ['it', 'IT'], ['nl', 'NL'], ['uk', 'UA']];
    // Only those this feed carries.
    function RL() { return ALL.filter(function (x) { return !x[0] || N.some(function (n) { return n.titles && n.titles[x[0]]; }); }); }
    var rl = null; try { rl = localStorage.getItem('news-lang'); } catch (e) {}
    MA.onLang(function () { rl = null; try { localStorage.removeItem('news-lang'); } catch (e) {} });
    function readLang() {
      var has = function (l) { return RL().some(function (x) { return x[0] === l; }); }, l = MA.lang();
      return rl !== null && has(rl) ? rl : has(l) ? l : 'en';
    }
    // A headline with no translation into the language is read in English.
    function pick(n, field, plural) {
      var l = readLang(), own = (n.lang || '').toLowerCase(), T = n[plural] || {};
      if (!l || own === l) return n[field] || '';
      return T[l] || (own !== 'en' && T.en) || n[field] || '';
    }
    function title(n) { return pick(n, 'title', 'titles'); }
    function paint() {
      chips($('#rl'), RL().map(function (x) { return [x[0], x[2] ? t(x[1], x[2]) : x[1]]; }), readLang(), function (v) {
        rl = v; try { localStorage.setItem('news-lang', v); } catch (e) {} paint();
      });
      chips($('#cats'), C.map(function (c) { return [c[0], t(c[1], c[2])]; }), cat, function (v) { cat = v; paint(); });
      var list = N.filter(function (n) { return cat === 'all' || n.cat === cat; });
      $('#list').innerHTML = list.map(function (n) {
        var d = MA.day(n.date);
        return '<a class="row wrap-text" href="' + esc(n.link) + '" target="_blank" rel="noopener"><div class="d"><b>' + d.d + '</b><span>' + d.m + '</span></div>' +
          '<div class="t"><b>' + esc(title(n)) + '</b><span>' + esc(n.source) + '</span>' + (pick(n, 'snippet', 'snippets') ? '<span class="ab">' + esc(pick(n, 'snippet', 'snippets')) + '</span>' : '') + '</div><div class="k">↗</div></a>';
      }).join('') || '<p class="empty">' + t('No news in this topic today.', 'Sem notícias neste tema hoje.') + '</p>';
    }
  }

  // ------------------------------------------------------------ festas
  function festas() {
    var cat = 'all', E = [];
    MA.get('/ativa/events.json').then(function (j) {
      E = dedupe(upcoming(((j && j.events) || []).filter(function (e) { return e.mode === 'festivals'; })));
      rerender(paint);
    });
    function paint() {
      var counts = {};
      E.forEach(function (e) { var c = CATS[e.category] ? e.category : 'other'; counts[c] = (counts[c] || 0) + 1; });
      var items = [['all', t('All', 'Tudo') + ' ' + E.length]].concat(Object.keys(CATS).filter(function (c) { return counts[c]; })
        .map(function (c) { return [c, t(CATS[c][0], CATS[c][1]) + ' ' + counts[c]]; }));
      if (counts.other) items.push(['other', t('Other', 'Outros') + ' ' + counts.other]);
      chips($('#cats'), items, cat, function (v) { cat = v; paint(); });
      var list = E.filter(function (e) { var c = CATS[e.category] ? e.category : 'other'; return cat === 'all' || c === cat; }).slice(0, 120);
      $('#list').innerHTML = list.map(function (e) {
        var d = MA.day(e.date);
        var c = CATS[e.category];
        return '<a class="row" href="' + esc(e.url || '#') + '"' + (e.url ? ' target="_blank" rel="noopener"' : '') + '><div class="d"><b>' + d.d + '</b><span>' + d.m + '</span></div>' +
          '<div class="t"><b>' + esc(e.name) + '</b><span>' + esc(rowMeta(e)) + '</span>' + aboutLine(e) + regLine(e) + '</div><div class="k">' + esc(c ? t(c[0], c[1]) : '') + '</div></a>';
      }).join('') || '<p class="empty">' + t('Nothing in this category.', 'Nada nesta categoria.') + '</p>';
    }
  }

  // ------------------------------------------------------------ webcams
  // Every NetMadeira camera, grouped by where the weather differs: the
  // summits (above or in the cloud), the north coast, the south and the east.
  // A camera near a trailhead also lists the trails it watches over.
  var CAM_GROUPS = [
    [['Summits and high ground', 'Picos e serras'], [
      ['Pico do Arieiro', 'pico-do-arieiro', 1818], ['Achada do Teixeira', 'achada-do-teixeira', 1592],
      ['Eira do Serrado', 'eira-do-serrado', 1095], ['Rabaçal', 'rabacal-madeira', 1064],
      ['Funchal – Parque Ecológico', 'funchal-parque-ecologico', 1000], ['Santo da Serra – Golf', 'santo-da-serra-golf', 680],
      ['Portela – Porto da Cruz', 'portela-porto-da-cruz', 620], ['Monte', 'monte', 550], ['Palheiro Golf', 'palheiro-golf', 500]]],
    [['North coast', 'Costa norte'], [
      ['Porto Moniz', 'porto-moniz'], ['Seixal', 'seixal'], ['São Jorge', 'sao-jorge'], ['Ponta Delgada', 'ponta-delgada'],
      ['Boaventura', 'boaventura'], ['Santana – Parque Temático', 'santana-parque-tematico'], ['Praia do Faial', 'praia-faial']]],
    [['South coast', 'Costa sul'], [
      ['Funchal – Baía', 'funchal-baia-do-funchal'], ['Funchal – Lido', 'funchal-lido'], ['Funchal – Pontinha', 'funchal-pontinha'],
      ['Câmara de Lobos', 'camara-de-lobos'], ['Câmara de Lobos – Baía', 'camara-de-lobos-baia'], ['Praia do Vigário', 'praia-do-vigario'],
      ['Ribeira Brava', 'ribeira-brava'], ['Ponta do Sol', 'ponta-do-sol']]],
    [['East', 'Leste'], [['Machico', 'machico'], ['Caniçal', 'canical'], ['Santa Cruz', 'santa-cruz']]],
    [['Porto Santo', 'Porto Santo'], [['Porto Santo', 'porto-santo']]]
  ];
  function webcams() {
    var L = [];
    MA.get('/ativa/levadas.json').then(function (j) { L = (j && j.levadas) || []; rerender(paint); });
    rerender(paint);
    function paint() {
      var trails = {};
      L.forEach(function (l) { ((l.access || {}).webcams || []).forEach(function (c) { var k = c.url.replace(/\/+$/, '').split('/').pop(); (trails[k] = trails[k] || []).push(l); }); });
      $('#list').innerHTML = CAM_GROUPS.map(function (g) {
        return '<h2>' + t(g[0][0], g[0][1]) + '</h2>' + g[1].map(function (c) {
          var tl = (trails[c[1]] || []).sort(function (a, b) { return MA.codeSort(a.code, b.code); });
          return '<div class="card"><div style="display:flex;align-items:center;gap:12px;justify-content:space-between;flex-wrap:wrap"><span><b>' + esc(c[0]) + '</b>' +
            (c[2] ? ' <small class="sub2">' + c[2] + ' ' + MA.unit('m') + '</small>' : '') + '</span>' +
            '<a class="btn" href="https://www.netmadeira.com/webcams-madeira/' + c[1] + '" target="_blank" rel="noopener">' + t('Watch live', 'Ver em direto') + ' ↗</a></div>' +
            (tl.length ? '<div class="chips" style="margin-top:10px">' + tl.map(function (l) {
              return '<a class="chip" href="' + MA.trailUrl(l) + '">' + esc(l.code + ' ' + l.name) + '</a>'; }).join('') + '</div>' : '') + '</div>';
        }).join('');
      }).join('') + '<h2>' + t('Airport', 'Aeroporto') + '</h2><div class="card"><div style="display:flex;align-items:center;gap:12px;justify-content:space-between;flex-wrap:wrap">' +
        '<span style="flex:1 1 200px"><b>Madeira Airport Spotting</b><br><small class="sub2">' + t('Landings filmed by plane spotters, some of them live.', 'Aterragens filmadas por spotters, algumas em direto.') + '</small></span>' +
        '<a class="btn" href="https://www.youtube.com/@MadeiraAirport" target="_blank" rel="noopener">YouTube ↗</a></div></div>';
    }
  }

  // ------------------------------------------------------------ ships
  // APRAM's port calls, day by day. Cruise ships lead with an estimate of the
  // people ashore (normal capacity from ship_capacity.json); the ferry,
  // freight and cement carriers follow in small type.
  // One decimal the way each language writes it: 22.9 in English, 22,9 elsewhere.
  function dec1(v) { var x = (+v).toFixed(1); return MA.lang() === 'en' ? x : x.replace('.', ','); }

  // The people on the passenger ships of a list: normal capacity plus the full
  // crew, each rounded to the hundred they are good for. `more`: a passenger
  // ship whose size is not known is in port too.
  function aboard(list, cap) {
    var pax = 0, crew = 0, more = false;
    list.forEach(function (x) {
      var c = cap[x.ship.toUpperCase()];
      if (c && c.pax) pax += c.pax;
      if (c && c.crew) crew += c.crew;
      if (c ? c.kind !== 'sail' && !(c.pax && c.crew) : /Sul/.test(x.berth)) more = true;
    });
    var r = function (n) { return n < 1000 ? Math.round(n / 10) * 10 : Math.round(n / 100) * 100; };
    return { pax: r(pax), crew: r(crew), all: r(pax) + r(crew), more: more };
  }
  // In port on a day: not a ship that sails before six that morning (the liners
  // of New Year's Eve leave right after the fireworks), nor, today, one gone.
  function inPort(x, day) {
    if (x.arrival.slice(0, 10) > day || x.departure.slice(0, 10) < day) return false;
    if (x.arrival.slice(0, 10) < day && x.departure < day + 'T06:00') return false;
    return day !== MA.today() || x.departure.slice(0, 16) > day + 'T' + new Intl.DateTimeFormat('en-GB', { timeZone: 'Atlantic/Madeira', hour: '2-digit', minute: '2-digit', hour12: false }).format(new Date());
  }
  function num(n) { return n.toLocaleString(MA.x() ? MA.x().locale : MA.lang() === 'en' ? 'en-GB' : 'pt-PT'); }
  function aboardText(a) {
    return t('about {0} people on board: {1} passengers + {2} crew', 'cerca de {0} pessoas a bordo: {1} passageiros + {2} tripulantes')
      .replace('{0}', num(a.all) + (a.more ? '+' : '')).replace('{1}', num(a.pax)).replace('{2}', num(a.crew));
  }

  function ships() {
    var calls = null, cap = {};
    Promise.all([MA.get('/ativa/cruise_calls.json'), MA.get('/ativa/ship_capacity.json')]).then(function (r) {
      calls = ((r[0] && r[0].calls) || []).filter(function (x) { return x.superseded !== true && x.superseded !== 'True' && x.arrival && x.departure; });
      cap = (r[1] && r[1].ships) || {};
      rerender(paint);
    });
    // Terminal Norte also takes the small cruise ships (Amadea, Silver Muse),
    // so the capacity list decides first and the berth only after it.
    function kind(x) {
      var c = cap[x.ship.toUpperCase()];
      if (c) return c.kind === 'sail' ? t('tall ship', 'veleiro') : c.kind === 'expedition' ? t('expedition ship', 'navio de expedição') : t('cruise', 'cruzeiro');
      return /Sul/.test(x.berth) ? t('cruise', 'cruzeiro') : /Cimenteiro/.test(x.berth) ? t('cement carrier', 'cimenteiro') : /Norte/.test(x.berth) ? t('ferry / cargo', 'ferry / carga') : t('at anchor', 'ao largo');
    }
    function port(p) { return /Alto Mar/.test(p || '') ? t('open sea', 'alto mar') : p ? p.replace(/'S\b/g, "'s") : '?'; }
    function passenger(x) { return !!cap[x.ship.toUpperCase()] || /Sul/.test(x.berth); }
    function paint() {
      if (!calls) return;
      var today = MA.today(), last = calls.reduce(function (m, x) { return x.departure.slice(0, 10) > m ? x.departure.slice(0, 10) : m; }, today);
      var out = [];
      // Who arrives in the next seven days, each call once: APRAM may list one
      // call twice (06:00 and 07:00), and a stay lasts over several days below.
      var end = MA.addDays(today, 6), week = [];
      calls.filter(function (x) { var d = x.arrival.slice(0, 10); return d >= today && d <= end && x.departure > x.arrival && passenger(x); })
        .sort(function (a, b) { return a.arrival < b.arrival ? -1 : 1; })
        .forEach(function (x) {
          if (!week.some(function (y) { return y.ship.toUpperCase() === x.ship.toUpperCase() && x.arrival < y.departure; })) week.push(x);
        });
      if (week.length) {
        var W = aboard(week, cap);
        out.push('<div class="card"><div class="dayhead"><b>' + t('Arriving in the next 7 days', 'Chegadas nos próximos 7 dias') + '</b><span class="pill mute">' +
          t('ship calls: {0}', 'escalas: {0}').replace('{0}', week.length) + '</span></div>' +
          (W.all ? '<p class="sub" style="margin:2px 0 0">' + aboardText(W) + '</p>' : '') + '</div>');
      }
      for (var day = today, i = 0; day <= last && i < 21; day = MA.addDays(day, 1), i++) {
        var on = calls.filter(function (x) { return inPort(x, day); });
        // One card line per ship: APRAM splits a stay over midnight in two.
        var seen = {}; on = on.filter(function (x) { var k = x.ship.toUpperCase(); if (seen[k]) return false; seen[k] = 1; return true; });
        var pax = on.filter(passenger), other = on.filter(function (x) { return !passenger(x); });
        var A = aboard(pax, cap);
        // How busy the day is: a liner that comes at 21:30 fills the next one.
        var known = aboard(pax.filter(function (x) { return x.arrival < day + 'T18:00'; }), cap).pax;
        var badge = known >= 5000 ? ['bad', t('Very busy', 'Muito movimentado')] : known >= 2500 ? ['warn', t('Busy', 'Movimentado')]
          : pax.length ? ['mute', t('Cruise day', 'Dia de cruzeiro')] : ['ok', t('Quiet', 'Calmo')];
        var D = MA.day(day), hrs = function (x) {
          // A stay over midnight: "until 18:00" on its last day, "from 08:00" on its first.
          var a = x.arrival.slice(0, 10) === day, d = x.departure.slice(0, 10) === day;
          return a && d ? x.arrival.slice(11, 16) + '–' + x.departure.slice(11, 16) : a ? t('from {0}', 'desde {0}').replace('{0}', x.arrival.slice(11, 16))
            : d ? t('until {0}', 'até {0}').replace('{0}', x.departure.slice(11, 16)) : t('all day', 'todo o dia');
        };
        var row = function (x, small) {
          var c = cap[x.ship.toUpperCase()];
          return '<div class="shiprow' + (small ? ' small' : '') + '"><span><b>' + esc(x.ship) + '</b> <small class="sub2">' + kind(x) + ' · ' + hrs(x) +
            (x.from || x.to ? ' · ' + esc(port(x.from)) + ' → ' + esc(port(x.to)) : '') + '</small></span>' +
            (c && c.pax ? '<span class="pax">' + num(c.pax) + ' ' + t('passengers', 'pass.') + (c.crew ? '<br>+ ' + num(c.crew) + ' ' + t('crew', 'trip.') : '') + '</span>' : '') + '</div>';
        };
        out.push('<div class="card' + (i === 0 ? ' today' : '') + '"><div class="dayhead"><span><b>' + D.w + ', ' + D.d + ' ' + D.m + '</b>' +
          (i === 0 ? ' <small class="sub2">' + t('today', 'hoje') + '</small>' : i === 1 ? ' <small class="sub2">' + t('tomorrow', 'amanhã') + '</small>' : '') + '</span>' +
          '<span class="pill ' + badge[0] + '">' + badge[1] + '</span></div>' +
          (A.all ? '<p class="sub" style="margin:2px 0 6px">' + aboardText(A) + '</p>' : '') +
          pax.sort(function (a, b) { return a.arrival < b.arrival ? -1 : 1; }).map(function (x) { return row(x); }).join('') +
          (other.length ? other.map(function (x) { return row(x, true); }).join('') : '') +
          (!on.length ? '<p class="sub" style="margin:4px 0 0">' + t('No ships listed.', 'Sem navios previstos.') + '</p>' : '') + '</div>');
      }
      $('#list').innerHTML = out.join('');
    }
  }

  // ------------------------------------------------------------ bus
  function bus() {
    var L = [];
    MA.get('/ativa/levadas.json').then(function (j) { L = (j && j.levadas) || []; rerender(paint); });
    function paint() {
      var list = L.filter(function (l) { return window.reachableByBus && reachableByBus(l); }).sort(function (a, b) { return MA.codeSort(a.code, b.code); });
      $('#count').textContent = MA.n(list.length, 'trails with a bus at one end or both', 'percursos com autocarro num extremo ou em ambos');
      $('#list').innerHTML = list.map(function (l) {
        var rows = '';
        ((l.access || {}).ends || []).forEach(function (e) {
          if (!((e.lines && e.lines.length) || e.bus)) return;
          var s = [];
          var lines = (e.lines || []).map(function (x) { return x.timetable ? '<a href="' + esc(x.timetable) + '" target="_blank" rel="noopener">' + esc(x.line) + '</a>' : esc(x.line); });
          if (lines.length) s.push((lines.length === 1 ? t('Line', 'Linha') : t('Lines', 'Linhas')) + ' ' + lines.join(', '));
          if (e.bus) {
            s.push(t('Stop', 'Paragem') + ' ' + esc(e.bus.stop.replace(/\s*\([^)]*\)\s*$/, '')) + ', ' + e.bus.dist + ' m');
            var nb = window.nextBuses ? nextBuses(e.bus.departures, 3) : [];
            if (nb.length) s.push('<b>' + t('Next', 'Próximo') + ':</b> ' + nb.map(function (b) { return (b.today ? '' : MA.day(b.day).w + ' ') + b.time + ' ' + esc(b.line) + ' → ' + esc(b.to); }).join(' · '));
            if (e.bus.note) s.push('<small class="sub2">' + esc(e.bus.note[MA.lang()] || e.bus.note.en) + '</small>');
          }
          rows += '<dt>' + e.elev + ' m</dt><dd>' + s.join('<br>') + '</dd>';
        });
        return '<div class="card"><a href="' + MA.trailUrl(l) + '"><b>' + esc(l.code + ' ' + l.name) + '</b></a> ' + statusPill(l.status) +
          '<p class="sub" style="margin:2px 0 8px">' + esc(l.from && l.to ? l.from + ' → ' + l.to : '') + '</p><dl class="kv">' + rows + '</dl></div>';
      }).join('');
    }
  }

  // ------------------------------------------------------------ big screens
  // Home from 1100 px up is desk.js: map, hour, planner. It is loaded only
  // there, or for a shared day (?day=) opened on a phone.
  MA.ui = { fmt: fmt, dedupe: dedupe, upcoming: upcoming, onDay: onDay, byTime: byTime, kindLabel: kindLabel, longDate: longDate, time: time, diff: diff, dec1: dec1,
    openEvent: function (e) { EVS[evKey(e)] = e; openEvent(e); },
    dur: function (m) {
      var x = MA.x(), l = MA.lang(), hh = Math.floor(m / 60), mm = m % 60, u = x ? x.dur : l === 'ru' ? ['ч', 'мин'] : l === 'de' ? ['Std.', 'Min.'] : ['h', 'min'];
      return hh ? hh + ' ' + u[0] + (mm ? ' ' + (mm < 10 ? '0' : '') + mm : '') : mm + ' ' + u[1];
    } };
  function desk() {
    var h = document.documentElement, mq = window.matchMedia('(min-width:1100px)'), asked = false;
    if (h.classList.contains('app') || !document.getElementById('desk')) return;
    var shared = new URLSearchParams(location.search).has('day');
    function css(u) { var l = document.createElement('link'); l.rel = 'stylesheet'; l.href = u; document.head.appendChild(l); }
    function js(u) { return new Promise(function (ok, no) { var s = document.createElement('script'); s.src = u; s.onload = ok; s.onerror = no; document.head.appendChild(s); }); }
    function apply() {
      h.classList.toggle('desk', mq.matches);
      if (asked) { if (MA.deskResize) MA.deskResize(); return; }
      if (!mq.matches && !shared) return;
      asked = true;
      css('/ativa/vendor/leaflet.css'); css(MA_LANG_SRC('en').replace('lang/en.js', 'desk.css'));
      Promise.all([js('/ativa/vendor/leaflet.js'), js('/ativa/vendor/qrcode.js')]).then(function () { return js(MA_LANG_SRC('en').replace('lang/en.js', 'desk.js')); })
        // Nothing to show without them: the phone's page comes back.
        .catch(function () { h.classList.remove('desk'); });
    }
    if (mq.addEventListener) mq.addEventListener('change', apply); else mq.addListener(apply);
    apply();
  }
  var INIT = { home: home, events: events, levadas: levadas, trail: trail, news: news, webcams: webcams, ships: ships, bus: bus };
  if (INIT[page]) INIT[page]();
  if (page === 'home') desk();
})();
