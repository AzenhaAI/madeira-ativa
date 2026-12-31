// Ask — beta.
//
// Answers questions about Madeira's trails, where to go today, the weather and
// what's on, from Madeira Ativa's own live data: levadas.json (IFCN status,
// Visit Madeira walking times, car parks, bus lines), events.json, IPMA warnings
// and Open-Meteo forecasts. It recognises what is being asked, assembles the
// facts and writes a short summary on top of them.
//
// It uses no language model yet, on purpose: every sentence it writes is built
// from a field it just read, so it cannot invent a closure, a bus or a date.
// That same fact assembly is what a conversational model would be given as its
// context in the next version — so this is the first half of that feature, not a
// throwaway.
//
// Needs trail-core.js (difficulty, walking time, zones, ranking) and ipma.js.
(function () {
  var data = { levadas: null, events: null };
  var lang = 'en';
  // German and Russian ride on the English: lang stays en/pt for the data, de
  // or ru picks that language's word wherever a table has one.
  var de = false;
  var ru = false;

  var T = {
    thinking:  { en: 'Looking it up…', pt: 'A procurar…', de: 'Suche…', ru: 'Ищу…' },
    aiWriting: { en: 'Writing a short answer…', pt: 'A escrever uma resposta curta…', de: 'Schreibe eine kurze Antwort…', ru: 'Пишу короткий ответ…' },
    aiNote:    { en: 'AI answers can be wrong — the facts below are the source.',
                 pt: 'As respostas da IA podem ter erros — a fonte são os factos em baixo.',
                 de: 'KI-Antworten können falsch sein — die Fakten unten sind die Quelle.', ru: 'ИИ может ошибаться — опирайтесь на факты ниже.' },
    noAnswer:  { en: 'I can answer about a trail (by name or PR code), where to go today, the weather and what’s on. Try one of the examples above.',
                 pt: 'Posso responder sobre um percurso (pelo nome ou código PR), onde ir hoje, o tempo e o que se passa. Experimente um dos exemplos acima.' , de: 'Ich kann zu einem Weg (Name oder PR-Code), zum Ziel für heute, zum Wetter und zu Events antworten. Probier eines der Beispiele oben.', ru: 'Я могу рассказать о тропе (по названию или коду PR), подсказать, куда пойти сегодня, какая погода и что происходит. Попробуйте один из примеров выше.' },
    glance:    { en: 'Before you ask — today at a glance', pt: 'Antes de perguntar — o dia em resumo',
                 de: 'Bevor du fragst — der Tag im Überblick', ru: 'Прежде чем спросить — день вкратце' },
    failed:    { en: 'One of the live sources did not answer. Try again in a moment.',
                 pt: 'Uma das fontes em direto não respondeu. Tente de novo daqui a pouco.',
                 de: 'Eine der Live-Quellen hat nicht geantwortet. Versuch es gleich noch einmal.', ru: 'Один из источников данных не ответил. Попробуйте ещё раз чуть позже.' },
    open:      { en: 'is open', pt: 'está aberto' , de: 'ist geöffnet', ru: 'открыта' },
    partial:   { en: 'is partly open', pt: 'está parcialmente aberto' , de: 'ist teilweise geöffnet', ru: 'частично открыта' },
    closed:    { en: 'is closed', pt: 'está encerrado' , de: 'ist gesperrt', ru: 'закрыта' },
    statusSrc: { en: 'IFCN, updated', pt: 'IFCN, atualizado a' , de: 'IFCN, aktualisiert', ru: 'IFCN, обновлено' },
    walk:      { en: 'Walk', pt: 'Percurso' , de: 'Strecke', ru: 'Маршрут' },
    stOpen:    { en: 'Open', pt: 'Aberto' , de: 'Geöffnet', ru: 'Открыта' },
    stPartial: { en: 'Partly open', pt: 'Parcialmente aberto' , de: 'Teilweise geöffnet', ru: 'Частично открыта' },
    stClosed:  { en: 'Closed', pt: 'Encerrado' , de: 'Gesperrt', ru: 'Закрыта' },
    carParksBoth: { en: 'car parks at both ends', pt: 'parques nos dois extremos' , de: 'Parkplätze an beiden Enden', ru: 'парковки на обоих концах' },
    and:       { en: 'and', pt: 'e' , de: 'und', ru: 'и' },
    away:      { en: 'away', pt: 'de distância' , de: 'entfernt', ru: 'от тропы' },
    thereBack: { en: 'there and back', pt: 'ida e volta', de: 'hin und zurück', ru: 'туда и обратно' },
    oneWay:    { en: 'one way', pt: 'só ida' , de: 'Streckenwanderung', ru: 'в одну сторону' },
    loop:      { en: 'loop', pt: 'circular' , de: 'Rundweg', ru: 'кольцевой' },
    climb:     { en: 'climb', pt: 'subida' , de: 'Aufstieg', ru: 'набор высоты' },
    nowAt:     { en: 'Now on the trail', pt: 'Agora no percurso' , de: 'Jetzt am Weg', ru: 'Сейчас на тропе' },
    rainToday: { en: 'chance of rain 9:00–17:00', pt: 'probabilidade de chuva 9:00–17:00' , de: 'Regenrisiko 9:00–17:00', ru: 'вероятность дождя 9:00–17:00' },
    wind:      { en: 'wind', pt: 'vento' , de: 'Wind', ru: 'ветер' },
    noWarn:    { en: 'No IPMA warning for its zone.', pt: 'Sem aviso do IPMA para a sua zona.' , de: 'Keine IPMA-Warnung für die Zone.', ru: 'Для её зоны нет предупреждений IPMA.' },
    getThere:  { en: 'Getting there', pt: 'Como chegar' , de: 'Anfahrt', ru: 'Как добраться' },
    carPark:   { en: 'car park', pt: 'parque' , de: 'Parkplatz', ru: 'парковка' },
    atUpper:   { en: 'at the upper end', pt: 'no extremo superior' , de: 'am oberen Ende', ru: 'у верхнего конца' },
    atLower:   { en: 'at the lower end', pt: 'no extremo inferior' , de: 'am unteren Ende', ru: 'у нижнего конца' },
    atOneEnd:  { en: 'at one end', pt: 'num extremo' , de: 'an einem Ende', ru: 'у одного из концов' },
    atStart:   { en: 'at the start', pt: 'no início' , de: 'am Start', ru: 'у старта' },
    bus:       { en: 'bus', pt: 'autocarro' , de: 'Bus', ru: 'автобус' },
    buses:     { en: 'buses', pt: 'autocarros' , de: 'Busse', ru: 'автобусы' },
    noBus:     { en: 'no bus route mapped near either end', pt: 'sem linha de autocarro mapeada perto dos extremos' , de: 'keine Buslinie in der Nähe der Enden kartiert', ru: 'рядом с концами тропы автобусных линий не найдено' },
    trailPage: { en: 'Full trail page', pt: 'Página do percurso' , de: 'Ganze Wegseite', ru: 'Страница тропы' },
    nextBus:   { en: 'Next bus', pt: 'Próximo autocarro' , de: 'Nächster Bus', ru: 'Ближайший автобус' },
    onPath:    { en: 'On the path', pt: 'No trilho' , de: 'Auf dem Weg', ru: 'На тропе' },
    pathSrc:   { en: 'OpenStreetMap; route mapped on', pt: 'OpenStreetMap; percurso mapeado em' , de: 'OpenStreetMap; kartiert auf', ru: 'OpenStreetMap; на карте отмечено' },
    webcam:    { en: 'Live webcam', pt: 'Webcam em direto' , de: 'Live-Webcam', ru: 'Веб-камера онлайн' },
    todayHead: { en: 'Best bets for today', pt: 'Melhores opções para hoje' , de: 'Die besten Optionen für heute', ru: 'Лучшее на сегодня' },
    todayWarn: { en: 'Every Madeira zone has a warning today — these are the least affected.',
                 pt: 'Todas as zonas da Madeira têm aviso hoje — estes são os menos afetados.' , de: 'Für jede Zone Madeiras gilt heute eine Warnung — diese sind am wenigsten betroffen.', ru: 'Сегодня предупреждения действуют во всех зонах Мадейры — эти затронуты меньше всего.' },
    moreToday: { en: 'Full ranking on the Levadas page', pt: 'Lista completa na página das Levadas' , de: 'Ganze Rangliste auf der Levadas-Seite', ru: 'Полный рейтинг на странице левад' },
    weatherHd: { en: 'Weather now', pt: 'Tempo agora' , de: 'Wetter jetzt', ru: 'Погода сейчас' },
    coast:     { en: 'Funchal', pt: 'Funchal' , de: 'Funchal', ru: 'Funchal' },
    summit:    { en: 'Pico do Arieiro', pt: 'Pico do Arieiro' , de: 'Pico do Arieiro', ru: 'Pico do Arieiro' },
    sea:       { en: 'sea', pt: 'mar' , de: 'Meer', ru: 'море' },
    waves:     { en: 'waves', pt: 'ondas' , de: 'Wellen', ru: 'волны' },
    warnings:  { en: 'IPMA warnings', pt: 'Avisos IPMA' , de: 'IPMA-Warnungen', ru: 'Предупреждения IPMA' },
    noWarnAll: { en: 'No yellow, orange or red IPMA warning for Madeira right now.',
                 pt: 'Sem avisos amarelos, laranja ou vermelhos do IPMA para a Madeira neste momento.' , de: 'Derzeit keine gelbe, orange oder rote IPMA-Warnung für Madeira.', ru: 'Сейчас для Мадейры нет жёлтых, оранжевых или красных предупреждений IPMA.' },
    eventsHd:  { en: 'What’s on', pt: 'O que se passa' , de: 'Was los ist', ru: 'Афиша' },
    noEvents:  { en: 'Nothing in the calendar for that period.', pt: 'Nada no calendário para esse período.' , de: 'Für diesen Zeitraum steht nichts im Kalender.', ru: 'На этот период в календаре ничего нет.' },
    allEvents: { en: 'Full calendar', pt: 'Calendário completo' , de: 'Ganzer Kalender', ru: 'Весь календарь' },
    today:     { en: 'today', pt: 'hoje' , de: 'heute', ru: 'сегодня' },
    tomorrow:  { en: 'tomorrow', pt: 'amanhã' , de: 'morgen', ru: 'завтра' },
    weekend:   { en: 'this weekend', pt: 'este fim de semana' , de: 'an diesem Wochenende', ru: 'в эти выходные' },
    week:      { en: 'in the next 7 days', pt: 'nos próximos 7 dias' , de: 'in den nächsten 7 Tagen', ru: 'в ближайшие 7 дней' },
    moreEv:    { en: 'more', pt: 'mais' , de: 'weitere', ru: 'ещё' },
    placeholder: { en: 'Vereda do Areeiro, where to go today, weather…', pt: 'Vereda do Areeiro, onde ir hoje, tempo…', de: 'Vereda do Areeiro, wohin heute, Wetter…', ru: 'Vereda do Areeiro, куда пойти сегодня, погода…' },
  };
  var DAYS = { en: ['Sun', 'Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat'], pt: ['dom', 'seg', 'ter', 'qua', 'qui', 'sex', 'sáb'],
               de: ['So', 'Mo', 'Di', 'Mi', 'Do', 'Fr', 'Sa'], ru: ['Вс', 'Пн', 'Вт', 'Ср', 'Чт', 'Пт', 'Сб'] };
  // Warning levels as adjectives agreeing with "предупреждение" (ipma.js has no
  // Russian), and the bare level names for the list.
  var RU_LEVEL = { red: 'Красное', orange: 'Оранжевое', yellow: 'Жёлтое' };
  var RU_LEVEL_NAME = { red: 'Красный', orange: 'Оранжевый', yellow: 'Жёлтый' };
  // IPMA warning types (keyed by IPMA's Portuguese name) and zones, same reason.
  var RU_IPMA = {
    'Trovoada': 'Гроза', 'Precipitação': 'Сильный дождь', 'Vento': 'Ветер', 'Agitação Marítima': 'Сильное волнение',
    'Nevoeiro': 'Туман', 'Tempo Quente': 'Жара', 'Tempo Frio': 'Холод', 'Neve': 'Снег',
    MRM: 'Горы', MCN: 'Северное побережье', MCS: 'Южное побережье', MPS: 'Porto Santo',
  };

  // The languages under "Others" (ui.js): their dictionary is keyed by the
  // English, so each table above serves them through its en. m() fills {x}.
  function X() { return window.MA && MA.x ? MA.x() : null; }
  function m(en, v) { return MA.t(en).replace(/\{(\w+)\}/g, function (_, k) { return v[k]; }); }
  function L(o) { return X() ? (o.en ? MA.t(o.en) : '') : (ru && o.ru) || (de && o.de) || o[lang]; }
  function tri(en, pt, dd, rr) { return X() ? MA.t(en) : ru ? rr : de ? dd : lang === 'pt' ? pt : en; }
  // Russian units and decimal comma; the languages under "Others" theirs.
  function U(u) { return X() ? MA.unit(u) : ru ? ({ m: 'м', km: 'км', 'km/h': 'км/ч' })[u] : u; }
  function num(x) { return ru || X() ? String(x).replace('.', ',') : String(x); }
  // 1 событие, 2 события, 5 событий.
  function plural(n, one, few, many) {
    var a = n % 10, b = n % 100;
    return a === 1 && b !== 11 ? one : a >= 2 && a <= 4 && (b < 12 || b > 14) ? few : many;
  }
  function lvName(lv, key) { return ru ? (lv.ru || RU_LEVEL_NAME[key] || lv.en) : L(lv); }
  function ipmaL(o, key) { return ru ? (o.ru || RU_IPMA[key] || o.en) : L(o); }
  function t(k) { return L(T[k] || {}) || k; }
  function esc(s) { return String(s == null ? '' : s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  function norm(s) { return String(s || '').normalize('NFD').replace(/[̀-ͯ]/g, '').toLowerCase(); }
  // Same rule as scripts/gen_trail_pages.py, so the link lands on a real page.
  function slugify(s) {
    return String(s).normalize('NFKD').replace(/[^\x00-\x7f]/g, '').toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-+|-+$/g, '');
  }
  function madeiraToday() {
    return new Intl.DateTimeFormat('sv-SE', { timeZone: 'Atlantic/Madeira', year: 'numeric', month: '2-digit', day: '2-digit' }).format(new Date());
  }
  function addDays(iso, n) { var d = new Date(iso + 'T00:00:00Z'); d.setUTCDate(d.getUTCDate() + n); return d.toISOString().slice(0, 10); }
  function dayLabel(iso) { var d = new Date(iso + 'T00:00:00Z'); return (X() ? X().wd : DAYS[ru ? 'ru' : de ? 'de' : lang])[d.getUTCDay()] + ' ' + d.getUTCDate(); }
  // "10 Jan", with the year for a day about a year away or more.
  function lastDay(iso) {
    var far = Date.parse(iso) - Date.now() > 330 * 864e5;
    return new Date(iso + 'T12:00:00Z').toLocaleDateString(X() ? X().locale : tri('en-GB', 'pt-PT', 'de-DE', 'ru-RU'), { day: 'numeric', month: 'short', year: far ? 'numeric' : undefined, timeZone: 'UTC' });
  }
  function emo(c) { return c >= 95 ? '⛈' : c >= 80 ? '🌧' : c >= 61 ? '🌧' : c >= 51 ? '🌦' : c >= 45 ? '🌫' : c === 3 ? '☁️' : c >= 1 ? '🌤' : '☀️'; }

  function load(name, url) {
    if (data[name]) return Promise.resolve(data[name]);
    return fetch(url).then(function (r) { if (!r.ok) throw new Error(url); return r.json(); })
      .then(function (j) { data[name] = j; return j; });
  }
  function warningsNow() {
    return ipmaReady().then(function (api) { return api ? api.live() : []; });
  }

  // ------------------------------------------------------------ recognising
  var WORDS = {
    today:   ['today', 'hoje', 'where to go', 'onde ir', 'recommend', 'suggest', 'sugere', 'sugest', 'heute', 'wohin', 'empfehl', 'сегодня', 'куда'],
    weather: ['weather', 'tempo', 'meteo', 'rain', 'chuva', 'wind', 'vento', 'temperature', 'temperatura', 'sea', ' mar', 'waves', 'ondas', 'warning', 'aviso', 'storm', 'trovoada', 'wetter', 'regen', 'temperatur', 'meer', 'wellen', 'warnung', 'gewitter', 'погода', 'дожд'],
    events:  ['event', 'what\'s on', 'whats on', 'race', 'prova', 'corrida', 'festa', 'festival', 'concert', 'concerto',
              'weekend', 'fim de semana', 'this week', 'esta semana', 'agenda', 'veranstaltung', 'rennen', 'konzert', 'wochenende', 'diese woche', 'событи', 'выходн'],
    getThere:['bus', 'autocarro', 'get there', 'chegar', 'parking', 'car park', 'estacionamento', 'anfahrt', 'parkplatz', 'автобус', 'добрат'],
  };
  function has(q, list) { return list.some(function (w) { return q.indexOf(w) >= 0; }); }

  var STOP = ['levada', 'levadas', 'vereda', 'caminho', 'percurso', 'trail', 'trilho', 'what', 'about', 'the', 'and', 'with',
              'como', 'para', 'sobre', 'esta', 'this', 'there', 'status', 'estado', 'open', 'aberto', 'closed', 'weather', 'tempo',
              'today', 'hoje', 'bus', 'real', 'pico',
              // three-letter words: only these reach the matcher and would
              // otherwise hit "dos"/"das" in half the names.
              'das', 'dos', 'del', 'que', 'uma', 'com', 'qual', 'how', 'can', 'you', 'for', 'are', 'any', 'best', 'most',
              'top', 'one', 'who', 'why', 'get', 'see', 'day', 'not', 'has', 'was', 'our', 'mais', 'pra',
              'heute', 'wohin', 'wetter', 'nach', 'und', 'der', 'die', 'zum', 'zur', 'wie', 'ist', 'weg', 'gibt'];

  function findTrail(q) {
    var list = data.levadas.levadas;
    var ps = q.indexOf('porto santo') >= 0;
    var m = q.match(/\bpr\s*(\d+(?:\.\d+)?)/);
    if (m) {
      var code = 'PR ' + m[1];
      var hit = list.filter(function (l) { return l.code === code && (ps ? l.island === 'Porto Santo' : l.island !== 'Porto Santo'); })[0] ||
        list.filter(function (l) { return l.code === code; })[0];
      if (hit) return hit;
    }
    // Words of four letters or more, and numbers ("25" in 25 Fontes is the one
    // word that tells PR 6 from PR 13.1, whose far end is also called 25 Fontes).
    var words = q.split(/[^a-z0-9']+/).filter(function (w) {
      return (w.length >= 3 || /^\d+$/.test(w)) && STOP.indexOf(w) < 0;
    });
    if (!words.length) return null;
    var best = null, bestScore = 0;
    list.forEach(function (l) {
      var name = ' ' + norm(l.name) + ' ', ends = norm((l.from || '') + ' ' + (l.to || ''));
      var score = 0;
      words.forEach(function (w) {
        if (name.indexOf(' ' + w + ' ') >= 0 || (w.length >= 4 && name.indexOf(w) >= 0)) score += 3;
        else if (ends.indexOf(w) >= 0) score += 1;
      });
      if (q.indexOf(norm(l.name)) >= 0) score += 10;  // the whole name was typed
      if (score > bestScore) { best = l; bestScore = score; }
    });
    return bestScore ? best : null;
  }

  // -------------------------------------------------------------- answering
  function answerTrail(l) {
    var ends = (l.access && l.access.ends) || [];
    var c = l.center || (ends[0] ? [ends[0].lat, ends[0].lon] : null);
    var wx = c ? fetch('https://api.open-meteo.com/v1/forecast?latitude=' + c[0] + '&longitude=' + c[1] +
      '&current=temperature_2m,weather_code,wind_speed_10m&hourly=precipitation_probability&forecast_days=1&timezone=Atlantic%2FMadeira')
      .then(function (r) { return r.json(); }).catch(function () { return null; }) : Promise.resolve(null);
    return Promise.all([wx, warningsNow()]).then(function (res) {
      var w = res[0], warn = warnFor(l, res[1] || []);
      var df = difficulty(l), time = walkTime(l);
      var status = l.status === 'closed' ? t('closed') : l.status === 'partial' ? t('partial') : t('open');

      // The short summary: every clause comes from a field read above.
      var s = [esc(l.code + ' ' + l.name) + ' ' + status + '.'];
      if (warn) s.push(warnSentence(warn));
      var rain = null;
      if (w && w.current) {
        var hp = (w.hourly && w.hourly.precipitation_probability) || [];
        var day = hp.slice(9, 18).filter(function (x) { return x != null; });
        rain = day.length ? Math.max.apply(null, day) : null;
        s.push(Math.round(w.current.temperature_2m) + '° ' + tri('on the trail now', 'no percurso agora', 'jetzt am Weg', 'сейчас на тропе') +
          (rain != null ? ', ' + rain + '% ' + tri('max chance of rain today', 'de chuva máx. hoje', 'max. Regenrisiko heute', 'макс. вероятность дождя сегодня') : '') + '.');
      }
      s.push((time ? time + ', ' : '') + L(df).toLowerCase() + ', ' + num(walkKm(l) || '?') + ' ' + U('km') + (backKm(l) ? ' ' + t('thereBack') : '') + '.');
      var reach = reachSentence(ends);
      if (reach) s.push(reach);

      var html = '<p class="a-sum">' + s.join(' ') + '</p><dl class="a-facts">';
      var badge = X() ? MA.t(l.status === 'closed' ? 'closed' : l.status === 'partial' ? 'partly open' : 'open') : l.status === 'closed' ? t('stClosed') : l.status === 'partial' ? t('stPartial') : t('stOpen');
      html += '<dt>' + tri('Status', 'Estado', 'Status', 'Статус') + '</dt><dd><span class="a-badge ' + esc(l.status) + '">' + badge + '</span></dd>';
      html += '<dt>' + t('walk') + '</dt><dd>' + num(walkKm(l) || '?') + ' ' + U('km') + ' · ↑' + walkClimb(l) + ' ' + U('m') + ' ' + t('climb') +
        (time ? ' · ⏱ ' + time : '') + ' · ' + L(df) + ' · ' + t(l.roundtrip ? 'loop' : backKm(l) ? 'thereBack' : 'oneWay') + '</dd>';
      if (w && w.current) {
        html += '<dt>' + t('nowAt') + '</dt><dd>' + emo(w.current.weather_code) + ' ' + Math.round(w.current.temperature_2m) + '° · ' +
          Math.round(w.current.wind_speed_10m) + ' ' + U('km/h') + ' ' + t('wind') + (rain != null ? ' · ' + rain + '% ' + t('rainToday') : '') + '</dd>';
      }
      html += '<dt>IPMA</dt><dd>' + (warn ? warnSentence(warn) : t('noWarn')) + '</dd>';
      if (reach) html += '<dt>' + t('getThere') + '</dt><dd>' + reach + '</dd>';
      // Next departures where Funchal's urban timetable reaches an end.
      ends.forEach(function (e) {
        var nb = e.bus ? nextBuses(e.bus.departures, 3) : [];
        if (nb.length) html += '<dt>' + t('nextBus') + '</dt><dd>' + nb.map(function (b) {
          return (b.today ? '' : t('tomorrow') + ' ') + b.time + ' ' + esc(b.line) + ' → ' + esc(b.to);
        }).join(' · ') + ' (' + esc(e.bus.stop.replace(/\s*\([^)]*\)\s*$/, '')) + ')</dd>';
      });
      // Railings, narrow ledges, tunnels — the question a tester asked first.
      var pf = pathFacts(l.exposure, ru ? 'ru' : de ? 'de' : lang);
      if (pf.length) html += '<dt>' + t('onPath') + '</dt><dd>' + pf.map(esc).join('; ') + '. <span class="a-soft">(' +
        t('pathSrc') + ' ' + l.exposure.mapped_pct + '%)</span></dd>';
      ((l.access && l.access.webcams) || []).forEach(function (c) {
        html += '<dt>' + t('webcam') + '</dt><dd><a href="' + esc(c.url) + '" target="_blank" rel="noopener">' + esc(c.name) + ' ↗</a></dd>';
      });
      html += '</dl><p class="a-links"><a href="/ativa/trail/' + slugify(l.code + ' ' + l.name) + '">' + t('trailPage') + ' →</a></p>';
      return html;
    });
  }

  function warnSentence(warn) {
    var api = window.AtivaIPMA; if (!api) return '';
    var lv = api.LEVELS[warn.level];
    var types = warn.types.map(function (x) { var tt = api.TYPES[x]; return tt ? ipmaL(tt, x).toLowerCase() : x.toLowerCase(); }).join(', ');
    var zone = ipmaL(api.ZONES[warn.zone], warn.zone).toLowerCase();
    return '<span style="color:' + lv.colour + ';font-weight:700">⚠ ' +
      tri(lv.en + ' IPMA warning', 'Aviso ' + lv.pt.toLowerCase() + ' do IPMA', 'IPMA-Warnstufe ' + lv.de, RU_LEVEL[warn.level] + ' предупреждение IPMA') + ': ' + esc(types) + ' — ' + esc(zone) + '.</span>';
  }

  // "car park 83 m from the lower end" / "parque a 83 m do extremo inferior".
  function parkAt(dist, end) {
    var en = { upper: 'the upper end', lower: 'the lower end', one: 'one end', start: 'the start' };
    var pt = { upper: 'do extremo superior', lower: 'do extremo inferior', one: 'de um dos extremos', start: 'do início' };
    var dd = { upper: 'vom oberen Ende', lower: 'vom unteren Ende', one: 'von einem Ende', start: 'vom Start' };
    var rr = { upper: 'от верхнего конца', lower: 'от нижнего конца', one: 'от одного из концов', start: 'от старта' };
    if (X()) return m('car park {n} m from ' + en[end], { n: dist });
    return tri('car park ' + dist + ' m from ' + en[end], 'parque a ' + dist + ' m ' + pt[end], 'Parkplatz ' + dist + ' m ' + dd[end],
      'парковка в ' + dist + ' м ' + rr[end]);
  }

  function reachSentence(ends) {
    if (!ends.length) return '';
    var spread = ends.length === 2 ? ends[0].elev - ends[1].elev : 0;
    var named = ends.length === 1 || spread >= 150;
    function where(i) { return ends.length === 1 ? t('atStart') : i === 0 ? t('atUpper') : t('atLower'); }
    function lineLinks(ls) {
      return ls.map(function (x) {
        return x.timetable ? '<a href="' + esc(x.timetable) + '" target="_blank" rel="noopener">' + esc(x.line) + '</a>' : esc(x.line);
      }).join(' · ');
    }
    var bits = [];
    var parks = ends.map(function (e) { return e.parking ? e.parking.dist : null; });
    if (named) {
      // "83 m from the lower end", not "at the lower end (83 m)": both models
      // tested read the bracketed figure as an altitude, and so might a reader.
      ends.forEach(function (e, i) { if (e.parking) bits.push(parkAt(e.parking.dist, ends.length === 1 ? 'start' : i === 0 ? 'upper' : 'lower')); });
    } else if (parks[0] != null && parks[1] != null) {
      bits.push(t('carParksBoth') + ' (' + parks[0] + ' ' + U('m') + ' ' + t('and') + ' ' + parks[1] + ' ' + U('m') + ' ' + t('away') + ')');
    } else if (parks[0] != null || parks[1] != null) {
      bits.push(parkAt(parks[0] != null ? parks[0] : parks[1], 'one'));
    }
    // Lines are kept with the end they serve: at PR 10 the mountain buses stop
    // at Ribeiro Frio and a different line at Portela, 280 m lower.
    var anyLines = false;
    ends.forEach(function (e, i) {
      var ls = e.lines || [];
      if (!ls.length) return;
      anyLines = true;
      bits.push((ls.length > 1 ? t('buses') : t('bus')) + ' ' + lineLinks(ls) + ' ' + (named ? where(i) : t('atOneEnd')));
    });
    if (!anyLines && ends.some(function (e) { return e.lines !== undefined; })) bits.push(t('noBus'));
    if (!bits.length) return '';
    var txt = bits.join('; ');
    return txt.charAt(0).toUpperCase() + txt.slice(1) + '.';
  }


  function answerToday() {
    return rankToday(data.levadas.levadas).then(function (picks) {
      if (!picks.length) return '<p class="a-sum">' + t('failed') + '</p>';
      var allWarned = picks.every(function (p) { return p.warn && p.warn.severe; });
      var sum = picks.map(function (p) {
        return esc(p.l.code + ' ' + p.l.name) + ' (' + Math.round(p.temp) + '°, ' + p.rain + '% ' +
          tri('rain', 'chuva', 'Regen', 'дождя') + (walkTime(p.l) ? ', ' + walkTime(p.l) : '') + ')';
      });
      var html = '<p class="a-sum">' + tri('Today: ', 'Hoje: ', 'Heute: ', 'Сегодня: ') + sum.join('; ') + '.' +
        (allWarned ? ' ' + t('todayWarn') : '') + '</p><ol class="a-list">';
      picks.forEach(function (p) {
        html += '<li><a href="/ativa/trail/' + slugify(p.l.code + ' ' + p.l.name) + '"><b>' + esc(p.l.code) + '</b> ' + esc(p.l.name) + '</a>' +
          '<span>' + emo(p.code) + ' ' + Math.round(p.temp) + '° · ' + p.rain + '% ' + tri('rain', 'chuva', 'Regen', 'дождя') + ' · ' +
          Math.round(p.wind) + ' ' + U('km/h') + ' · ' + L(difficulty(p.l)) + (walkTime(p.l) ? ' · ⏱ ' + walkTime(p.l) : '') + '</span>' +
          (p.warn ? '<span>' + warnSentence(p.warn) + '</span>' : '') + '</li>';
      });
      return html + '</ol><p class="a-links"><a href="/ativa/levada">' + t('moreToday') + ' →</a></p>';
    });
  }

  function answerWeather() {
    var wx = 'https://api.open-meteo.com/v1/forecast?latitude=32.648,32.735&longitude=-16.908,-16.929' +
      '&elevation=50,1818&current=temperature_2m,weather_code,wind_speed_10m';
    var sea = 'https://marine-api.open-meteo.com/v1/marine?latitude=32.63&longitude=-16.92&current=wave_height,sea_surface_temperature';
    function get(u) { return fetch(u).then(function (r) { return r.json(); }).catch(function () { return null; }); }
    return Promise.all([get(wx), get(sea), warningsNow()]).then(function (res) {
      var pts = Array.isArray(res[0]) ? res[0] : [];
      var coast = pts[0] && pts[0].current, peak = pts[1] && pts[1].current, m = res[1] && res[1].current;
      var parts = [];
      if (coast) parts.push(t('coast') + ' ' + emo(coast.weather_code) + ' ' + Math.round(coast.temperature_2m) + '°, ' + Math.round(coast.wind_speed_10m) + ' ' + U('km/h'));
      if (peak) parts.push(t('summit') + ' ' + emo(peak.weather_code) + ' ' + Math.round(peak.temperature_2m) + '°, ' + Math.round(peak.wind_speed_10m) + ' ' + U('km/h'));
      if (m && m.sea_surface_temperature != null) parts.push(t('sea') + ' ' + num(m.sea_surface_temperature.toFixed(1)) + '°' +
        (m.wave_height != null ? ', ' + t('waves') + ' ' + num(m.wave_height.toFixed(1)) + ' ' + U('m') : ''));
      var warns = res[2] || [];
      var api = window.AtivaIPMA, rows = {};
      warns.forEach(function (w) {
        var k = w.awarenessLevelID + '|' + w.awarenessTypeName;
        (rows[k] = rows[k] || { w: w, z: [] }).z.push(w.idAreaAviso);
      });
      var wl = Object.keys(rows).map(function (k) {
        var r = rows[k], lv = api.LEVELS[r.w.awarenessLevelID], ty = api.TYPES[r.w.awarenessTypeName];
        return '<li><span style="color:' + lv.colour + ';font-weight:700">' + lvName(lv, r.w.awarenessLevelID) + '</span> · ' +
          esc(ty ? ipmaL(ty, r.w.awarenessTypeName) : r.w.awarenessTypeName) + ' — ' + r.z.sort(function (a, b) {
            return ['MRM', 'MCN', 'MCS', 'MPS'].indexOf(a) - ['MRM', 'MCN', 'MCS', 'MPS'].indexOf(b);
          }).map(function (z) { return ipmaL(api.ZONES[z], z); }).join(', ') + '</li>';
      });
      var html = '<p class="a-sum">' + (parts.length ? parts.join(' · ') + '.' : t('failed')) + ' ' +
        (wl.length ? X() ? m('IPMA warnings in force: {n}.', { n: wl.length }) : tri(wl.length + ' IPMA warning' + (wl.length > 1 ? 's' : '') + ' in force.', wl.length + ' aviso(s) do IPMA em vigor.', wl.length + ' IPMA-Warnung' + (wl.length > 1 ? 'en' : '') + ' aktiv.',
          plural(wl.length, 'Действует', 'Действуют', 'Действует') + ' ' + wl.length + ' ' + plural(wl.length, 'предупреждение', 'предупреждения', 'предупреждений') + ' IPMA.') : t('noWarnAll')) + '</p>';
      if (wl.length) html += '<p class="a-sub">' + t('warnings') + '</p><ul class="a-list">' + wl.join('') + '</ul>';
      return html;
    });
  }

  function answerEvents(q) {
    return load('events', '/ativa/events.json').then(function (d) {
      var all = (d.events || []).filter(function (e) { return e.date; });
      var today = madeiraToday(), from = today, to = addDays(today, 6), label = t('week');
      if (has(q, ['tomorrow', 'amanha', 'morgen', 'завтра'])) { from = to = addDays(today, 1); label = t('tomorrow'); }
      else if (has(q, ['today', 'hoje', 'tonight', 'esta noite', 'heute', 'сегодня'])) { from = to = today; label = t('today'); }
      else if (has(q, ['weekend', 'fim de semana', 'wochenende', 'выходн'])) {
        // Saturday and Sunday; on a Sunday, what is left of it.
        var dow = new Date(today + 'T00:00:00Z').getUTCDay();
        if (dow === 0) { from = to = today; }
        else { from = addDays(today, 6 - dow); to = addDays(from, 1); }
        label = t('weekend');
      }
      var kinds = [
        [['trail', 'trilho', 'ultra'], ['trail']], [['run', 'corrida', 'road', 'estrada', 'lauf'], ['road']],
        [['bike', 'cycling', 'bicicleta', 'ciclismo', 'fahrrad', ' rad '], ['cycling']], [['swim', 'natacao'], ['swim']],
        [['festa', 'festival', 'concert', 'concerto', 'music', 'musica', 'fest', 'konzert', 'musik'], ['festivals', 'festival', 'concert']],
        [['kids', 'crianca', 'family', 'familia', 'kinder', 'familie'], ['kids', 'family']],
      ];
      var want = null;
      kinds.forEach(function (k) { if (!want && has(q, k[0])) want = k[1]; });
      var list = all.filter(function (e) {
        var end = e.date_end || e.date;
        return end >= from && e.date <= to && (!want || want.indexOf(e.mode) >= 0 || want.indexOf(e.event_type) >= 0);
      }).map(function (e) {
        // On since before the days asked about ("since": the feed itself dates
        // such a run the day it was built): after what starts then.
        return e.date < from || e.since ? Object.assign({}, e, { date: from, time: '', on: 1 }) : e;
      }).sort(function (a, b) {
        var key = function (e) { return e.on ? '~' + e.date_end : e.date + (e.time || '~'); };
        return key(a) < key(b) ? -1 : key(a) > key(b) ? 1 : 0;
      });
      if (!list.length) return '<p class="a-sum">' + t('noEvents') + '</p><p class="a-links"><a href="/ativa/">' + t('allEvents') + ' →</a></p>';
      var shown = list.slice(0, 8);
      var html = '<p class="a-sum">' + (X() ? MA.n(list.length, 'events') : list.length + ' ' + (list.length === 1 ? tri('event', 'evento', 'Event', 'событие') :
        tri('events', 'eventos', 'Events', plural(list.length, 'событие', 'события', 'событий')))) +
        ' ' + label + '.' + '</p><ul class="a-list">';
      shown.forEach(function (e) {
        var name = String(e.name || '').replace(/^"([^"]*)"$/, '$1');
        html += '<li>' + (e.url ? '<a href="' + esc(e.url) + '" target="_blank" rel="noopener"><b>' + esc(name) + '</b></a>' : '<b>' + esc(name) + '</b>') +
          '<span>' + (e.on ? tri('until', 'até', 'bis', 'до') + ' ' + lastDay(e.date_end) : dayLabel(e.date)) + (e.time ? ', ' + esc(e.time) : '') + (e.location ? ' · ' + esc(e.location) : '') +
          (e.price ? ' · ' + esc(e.price === 'Free' ? tri('Free', 'Grátis', 'Kostenlos', 'Бесплатно') : e.price) : '') + '</span></li>';
      });
      html += '</ul>';
      if (list.length > shown.length) html += '<p class="a-sub">+' + (list.length - shown.length) + ' ' + t('moreEv') + '</p>';
      return html + '<p class="a-links"><a href="/ativa/">' + t('allEvents') + ' →</a></p>';
    });
  }

  function answer(question) {
    var q = ' ' + norm(question) + ' ';
    return load('levadas', '/ativa/levadas.json').then(function () {
      var trail = findTrail(q);
      if (trail) return answerTrail(trail);
      if (has(q, WORDS.events)) return answerEvents(q);
      if (has(q, WORDS.today)) return answerToday();
      if (has(q, WORDS.weather)) return answerWeather();
      return answerGeneral();
    });
  }

  // A question none of the above recognises ("the most beautiful levada",
  // "something easy with kids") still goes to the model: the page shows today's
  // picks, and the model also gets one line per trail — status, difficulty,
  // time, length, ends, railings, bus — to answer from.
  var catalogue = '';
  function trailLine(l) {
    var x = l.exposure || {};
    return l.code + ' ' + l.name + (l.island === 'Porto Santo' ? ' (Porto Santo)' : '') + ': ' + (l.status || 'open') +
      '; ' + difficulty(l).en.toLowerCase() + (walkTime(l) ? '; ' + walkTime(l) : '') + (walkKm(l) ? '; ' + walkKm(l) + ' km' + (backKm(l) ? ' there and back' : '') : '') +
      (l.from || l.to ? '; ' + (l.from || '?') + ' to ' + (l.to || '?') : '') + (l.roundtrip ? ' (loop)' : '') +
      (x.railing_pct != null ? '; railings on ' + x.railing_pct + '% of mapped path' : '') + (x.tunnels ? '; ' + x.tunnels + ' tunnels' : '') +
      '; by bus: ' + (reachableByBus(l) ? 'yes' : 'no') + (l.access && l.access.webcams && l.access.webcams.length ? '; webcam nearby' : '');
  }
  function answerGeneral() {
    catalogue = 'ALL TRAILS (status from IFCN; difficulty and time official where published):\n' +
      data.levadas.levadas.map(trailLine).join('\n');
    return answerToday();
  }

  // -------------------------------------------------------------------- UI
  function start() {
    var form = document.getElementById('askForm'), input = document.getElementById('askInput'), out = document.getElementById('askOut');
    if (!form) return;
    function setLang() {
      var hl = document.documentElement.lang || 'en';
      lang = hl === 'pt' ? 'pt' : 'en'; de = hl === 'de'; ru = hl === 'ru';
      input.placeholder = t('placeholder');
    }
    setLang();
    // The menu switch: keep the placeholder in step (the observer below also
    // re-runs the last question).
    if (window.MA && MA.onLang) MA.onLang(setLang);
    var last = '';
    function run(qs) {
      if (!qs.trim()) return;
      last = qs;
      catalogue = '';
      setLang();
      out.innerHTML = '<p class="a-wait">' + t('thinking') + '</p>';
      out.hidden = false;
      answer(qs).then(function (html) {
        if (qs !== last) return;
        out.innerHTML = html;
        converse(qs);
      }).catch(function () { if (qs === last) out.innerHTML = '<p class="a-sum">' + t('failed') + '</p>'; });
      // Keep ?app=1 and ?lang: inside the app a reload must stay in app mode
      // (no analytics, no site header), so only q is replaced.
      try { var sp = new URLSearchParams(location.search); sp.set('q', qs); history.replaceState(null, '', '?' + sp.toString()); } catch (e) {}
    }
    // The conversational layer: the facts just rendered go to the model with
    // the question, and its reply is shown above them. Only when there are
    // facts to give it — a question the page could not ground is not sent —
    // and only if it answers; otherwise the facts stand alone, as before.
    function converse(qs) {
      var facts = (out.innerText + (catalogue ? '\n\n' + catalogue : '')).slice(0, 11500);
      catalogue = '';
      if (!facts.trim()) return;
      var box = document.createElement('div');
      box.className = 'a-ai';
      box.innerHTML = '<span class="a-ai-tag">✨ AI</span><p class="a-ai-text">' + t('aiWriting') + '</p>';
      out.insertBefore(box, out.firstChild);
      fetch('/ativa/api/ask', {
        method: 'POST',
        headers: { 'content-type': 'application/json' },
        body: JSON.stringify({ q: qs, lang: X() ? X().lang : ru ? 'ru' : de ? 'de' : lang, facts: facts }),
      }).then(function (r) { return r.ok ? r.json() : null; }).then(function (j) {
        if (qs !== last) return;
        if (!j || !j.answer) { box.remove(); return; }
        box.querySelector('.a-ai-text').textContent = j.answer;
        box.insertAdjacentHTML('beforeend', '<p class="a-ai-note">' + t('aiNote') + '</p>');
      }).catch(function () { box.remove(); });
    }

    form.addEventListener('submit', function (e) { e.preventDefault(); run(input.value); });
    document.querySelectorAll('[data-ask]').forEach(function (b) {
      b.addEventListener('click', function () {
        var q = b.getAttribute('data-ask-' + (document.documentElement.lang || 'en')) || b.getAttribute('data-ask');
        // The matcher reads English; the field shows the question as it was pressed.
        input.value = X() ? b.textContent.trim() : q; run(q);
      });
    });
    new MutationObserver(function () { setLang(); if (last) run(last); })
      .observe(document.documentElement, { attributes: true, attributeFilter: ['lang'] });
    var q0 = new URLSearchParams(location.search).get('q');
    if (q0) { input.value = q0; run(q0); }
    else {
      // An empty page under the examples read as broken. Before any
      // question, the same ranking the "where to go today" answer uses —
      // live weather on three trails — fills it. No model call: this is
      // the facts layer alone, and the first real question replaces it.
      // A line at once, so the space under the chips is not blank while
      // the three trails are being ranked (the weather for each is live).
      out.innerHTML = '<p class="a-glance">' + t('glance') + '</p><p class="a-wait">' + t('thinking') + '</p>';
      out.hidden = false;
      answer('today').then(function (html) {
        if (last) return;
        out.innerHTML = '<p class="a-glance">' + t('glance') + '</p>' + html;
      }).catch(function () { if (!last) out.hidden = true; });
    }
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', start); else start();
})();
