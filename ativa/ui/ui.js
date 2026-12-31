// Madeira Ativa — the shell every page shares: language, theme, menu, and the
// small helpers the page scripts use. Language and theme are set before first
// paint by the inline bootstrap in each page's <head> (see build_next.py); this
// keeps them in step afterwards.
(function () {
  var html = document.documentElement;
  // All ten are at the top of the menu. English, Portuguese, German and Russian
  // are written into the pages; the languages of MA_MORE (set in each page's
  // <head>, from MORE_LANGS in build_next.py) ride on the English at run time: their dictionary, lang/<code>.js
  // (window.MA_X), is loaded only by a reader of that language, and twins()
  // writes it over the English halves of the page.
  var MORE = window.MA_MORE || [];
  var LANGS = ['en', 'pt', 'de', 'ru'].concat(MORE);
  function isMore(l) { return MORE.indexOf(l) >= 0; }
  // The loaded dictionary, when it is the one of the language on show.
  function X() { return window.MA_X && window.MA_X.lang === html.lang ? window.MA_X : null; }
  function loadMore(l, done) {
    if (window.MA_X && window.MA_X.lang === l) return done(true);
    var s = document.createElement('script');
    s.src = window.MA_LANG_SRC(l);
    s.onload = function () { done(true); };
    s.onerror = function () { s.remove(); done(false); };
    document.head.appendChild(s);
  }

  // "1 event", not "1 events" (Russian has its own table, MA_RU_N).
  var ONE = {
    'events': { en: 'event', pt: 'evento', de: 'Event' },
    'events today': { en: 'event today', pt: 'evento hoje', de: 'Event heute' },
    'trails': { en: 'trail', pt: 'percurso', de: 'Weg' },
    'levadas open': { en: 'levada open', pt: 'levada aberta' },
    'trails with a bus at one end or both': { en: 'trail with a bus at one end or both', pt: 'percurso com autocarro num extremo ou em ambos' },
  };
  function store(k, v) { try { localStorage.setItem(k, v); } catch (e) {} }

  // Home, Levadas, Events and Bus also live at /ativa/pt/, /ativa/de/ and
  // /ativa/ru/, so search has a page in each language to show. On those pages
  // and their English originals the URL decides the language: choosing another
  // goes to that language's address (the twins carry only their own language).
  // Elsewhere, and inside the app (?app=1), the page switches in place as before.
  var TWIN_PAGES = { '': '', 'index.html': '', 'levada': 'levada', 'events': 'events', 'bus': 'bus' };
  function crossLang(l) {
    if (html.classList.contains('app')) return false;
    var m = location.pathname.match(/^\/ativa(?:\/(pt|de|ru))?(?:\/(.*))?$/);
    if (!m || !Object.prototype.hasOwnProperty.call(TWIN_PAGES, (m[2] || '').replace(/\/$/, ''))) return false;
    var here = m[1] || 'en', sub = TWIN_PAGES[(m[2] || '').replace(/\/$/, '')];
    // The languages of MA_MORE have no addresses of their own: they show on the
    // English page, so only a reader on a /pt/, /de/ or /ru/ page has to move.
    if (isMore(l)) { if (here === 'en') return false; }
    else if (here === l) return false;
    var q = new URLSearchParams(location.search); q.delete('lang');
    store('lang', l);
    var s = q.toString();
    location.href = '/ativa/' + (l === 'en' || isMore(l) ? '' : l + '/') + sub + (s ? '?' + s : '') + location.hash;
    return true;
  }

  // The footer's language links are plain links; following one is a choice too.
  document.addEventListener('click', function (e) {
    var a = e.target.closest && e.target.closest('#alt-lang a[hreflang]');
    if (a) store('lang', a.getAttribute('hreflang').slice(0, 2));
  });

  // ---- language
  var listeners = [];
  window.MA = {
    // (English too when a dictionary of MA_MORE did not load.)
    lang: function () { return LANGS.indexOf(html.lang) > 0 && (!isMore(html.lang) || X()) ? html.lang : 'en'; },
    // German comes from window.MA_DE (de.js, built from scripts/data/strings_de.json),
    // keyed by the English; a string not translated yet stays English.
    t: function (en, pt) { var l = MA.lang(), x = X(); return x ? (x.s[en] || en) : l === 'pt' ? (pt == null ? en : pt) : l === 'de' ? ((window.MA_DE || {})[en] || en) : l === 'ru' ? ((window.MA_RU || {})[en] || en) : en; },
    // "161 событие", "44 маршрута": Russian counts need one of three forms.
    // Elsewhere: the number and the translated word.
    n: function (num, en, pt) {
      var w = MA.form(num, en);
      if (w) return num + ' ' + w;
      var one = num === 1 && ONE[en] && ONE[en][MA.lang()];
      return num + ' ' + (one || MA.t(en, pt));
    },
    // The counted word alone, where its forms are listed; null where they are
    // not. Three forms (1 / 2–4 / 5+) in Russian, Ukrainian and Polish — Polish
    // keeps the first for 1 itself — and two (1 / the rest) elsewhere.
    form: function (num, en) {
      var x = X(), f = MA.lang() === 'ru' ? (window.MA_RU_N || {})[en] : x && x.n[en];
      if (!f) return null;
      var n = Math.abs(num), a = n % 100, b = a % 10;
      if (f.length === 2) return n === 1 ? f[0] : f[1];
      if (html.lang === 'pl' && b === 1 && n !== 1) return f[2];
      return a > 10 && a < 20 ? f[2] : b === 1 ? f[0] : b >= 2 && b <= 4 ? f[1] : f[2];
    },
    // The dictionary of a language from MA_MORE (dates, units, locale), or null.
    x: X,
    // Languages the data files have; the others read their English.
    dataLang: function () { return X() ? 'en' : MA.lang(); },
    // "km", "m", "km/h" as the language writes them.
    unit: function (u) {
      var x = X();
      return MA.lang() === 'ru' ? ({ km: 'км', m: 'м', 'km/h': 'км/ч' })[u] || u : (x && x.unit[u]) || u;
    },
    twins: twins,
    onLang: function (fn) { listeners.push(fn); },
    setLang: function (l) {
      if (LANGS.indexOf(l) < 0) l = 'en';
      wanted = l;
      if (crossLang(l)) return;
      // Its dictionary first, so the page never stands half switched; if that
      // cannot be fetched (offline), the page stays in the language it was in.
      if (isMore(l)) loadMore(l, function (ok) { if (ok && wanted === l) show(l); });
      else show(l);
    },
    esc: function (s) { return String(s == null ? '' : s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); },
    get: function (u) { return fetch(u).then(function (r) { return r.ok ? r.json() : null; }).catch(function () { return null; }); },
    today: function () { return new Intl.DateTimeFormat('sv-SE', { timeZone: 'Atlantic/Madeira' }).format(new Date()); },
    addDays: function (iso, n) { var d = new Date(iso + 'T00:00:00Z'); d.setUTCDate(d.getUTCDate() + n); return d.toISOString().slice(0, 10); },
    day: function (iso) {
      var d = new Date(iso + 'T00:00:00Z');
      var l = MA.lang(), x = X();
      if (x) return { d: d.getUTCDate(), w: x.wd[d.getUTCDay()], m: x.mo[d.getUTCMonth()] };
      var W = l === 'pt' ? ['dom', 'seg', 'ter', 'qua', 'qui', 'sex', 'sáb'] : l === 'de' ? ['So', 'Mo', 'Di', 'Mi', 'Do', 'Fr', 'Sa'] : l === 'ru' ? ['Вс', 'Пн', 'Вт', 'Ср', 'Чт', 'Пт', 'Сб'] : ['Sun', 'Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat'];
      var M = l === 'pt' ? ['jan', 'fev', 'mar', 'abr', 'mai', 'jun', 'jul', 'ago', 'set', 'out', 'nov', 'dez'] : l === 'de' ? ['Jan', 'Feb', 'Mär', 'Apr', 'Mai', 'Jun', 'Jul', 'Aug', 'Sep', 'Okt', 'Nov', 'Dez'] : l === 'ru' ? ['янв', 'фев', 'мар', 'апр', 'мая', 'июн', 'июл', 'авг', 'сен', 'окт', 'ноя', 'дек'] : ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'];
      return { d: d.getUTCDate(), w: W[d.getUTCDay()], m: M[d.getUTCMonth()] };
    },
    emo: function (c) { return c >= 95 ? '⛈' : c >= 80 ? '🌧' : c >= 61 ? '🌧' : c >= 51 ? '🌦' : c >= 45 ? '🌫' : c === 3 ? '☁️' : c >= 1 ? '🌤' : '☀️'; },
    // A trail's own page, in the reader's language: last buses, fee, open
    // alternatives and events live there. The slug is slugify() of
    // scripts/gen_trail_pages.py. Inside the app (?app=1) the light page stays,
    // and the languages of MA_MORE get it too: it is the one that speaks them.
    trailUrl: function (l) {
      if (html.classList.contains('app') || X()) return '/ativa/route?code=' + encodeURIComponent(l.code) + (l.island === 'Porto Santo' ? '&island=ps' : '');
      var slug = (l.code + ' ' + l.name).normalize('NFKD').replace(/[^\x00-\x7f]/g, '').toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-+|-+$/g, '');
      var g = MA.lang();
      return '/ativa/' + (g === 'en' ? '' : g + '/') + 'trail/' + slug;
    },
    // PR 2 before PR 10, PR 6.1 after PR 6.
    codeSort: function (a, b) { return String(a).localeCompare(String(b), undefined, { numeric: true }); },
  };

  // ---- the languages of MA_MORE on the page's own text
  // The English half of each pair is swapped for its translation, looked up by
  // its inner HTML as the build's dictionaries are; the original is kept, to go
  // back. A string without a translation stays English.
  var COUNT = /(<bdi class="race-count">)([^<]*)(<\/bdi>)/;
  var originals = new Map(), byText = null, byTextOf = null, seen = null;
  function squash(s) { return s.replace(/\s+/g, ' ').trim(); }
  // Keys as the browser serialises them (&amp;, quotes, entities).
  function index(x) {
    if (byTextOf === x) return byText;
    var box = document.createElement('template');
    byText = {}; byTextOf = x;
    Object.keys(x.s).forEach(function (k) {
      var n = squash(k);
      if (/[<&>]/.test(k)) { box.innerHTML = k; n = squash(box.innerHTML); }
      byText[n] = x.s[k];
    });
    return byText;
  }
  function twinOne(el, dict) {
    var src = originals.has(el) ? originals.get(el) : el.innerHTML;
    // The build writes the race count into the page; the dictionary has 0.
    var c = COUNT.exec(el.innerHTML), v = dict[squash(src.replace(COUNT, '$10$3'))];
    if (!v) return;
    if (!originals.has(el)) originals.set(el, src);
    el.innerHTML = c ? v.replace(COUNT, function (m, a, b, z) { return a + c[2] + z; }) : v;
  }
  var EN_HALF = '[data-l="en"],[data-lang="en"]';
  function twins() {
    var x = X();
    if (!x) {
      if (seen) { seen.disconnect(); seen = null; }
      originals.forEach(function (src, el) {
        var c = COUNT.exec(el.innerHTML);
        el.innerHTML = c ? src.replace(COUNT, function (m, a, b, z) { return a + c[2] + z; }) : src;
      });
      originals.clear();
      return;
    }
    var dict = index(x);
    document.querySelectorAll(EN_HALF).forEach(function (el) { twinOne(el, dict); });
    // Pairs a page script writes later.
    if (!seen && document.body) {
      seen = new MutationObserver(function (list) {
        var y = X(); if (!y) return;
        var d = index(y);
        list.forEach(function (m) { m.addedNodes.forEach(function (n) {
          if (n.nodeType !== 1) return;
          if (n.matches(EN_HALF) && !originals.has(n)) twinOne(n, d);
          n.querySelectorAll(EN_HALF).forEach(function (el) { if (!originals.has(el)) twinOne(el, d); });
        }); });
      });
      seen.observe(document.body, { childList: true, subtree: true });
    }
  }

  var wanted = null;
  function show(l) {
    html.lang = l; store('lang', l);
    twins(); paintLang();
    listeners.forEach(function (fn) { try { fn(l); } catch (e) { console.error(e); } });
    retitle();
  }
  // The chosen language is filled in the menu; the menu button carries its code.
  function paintLang() {
    var l = MA.lang();
    document.querySelectorAll('[data-set]').forEach(function (b) {
      var on = b.dataset.set === l;
      b.classList.toggle('on', on);
      if (on) b.setAttribute('aria-current', 'true'); else b.removeAttribute('aria-current');
    });
    document.querySelectorAll('[data-code-now]').forEach(function (b) { b.textContent = l === 'uk' ? 'UA' : l.toUpperCase(); });
  }

  // The tab title follows the language too (the trail page sets its own).
  var titleEn = document.title;
  function retitle() {
    var b = document.body; if (!b || b.dataset.page === 'trail') return;
    var l = MA.lang(), x = X();
    document.title = x ? (x.s[titleEn] || titleEn) : l === 'pt' ? (b.dataset.titlePt || titleEn) : l === 'de' ? (b.dataset.titleDe || titleEn) : l === 'ru' ? (b.dataset.titleRu || titleEn) : titleEn;
  }

  // ---- theme
  function paintTheme() {
    var dark = html.classList.contains('dark');
    document.querySelectorAll('[data-theme-btn]').forEach(function (b) {
      b.innerHTML = dark
        ? '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M12 7a5 5 0 1 0 0 10 5 5 0 0 0 0-10zm0-5 1.5 3h-3zm0 20-1.5-3h3zM2 12l3-1.5v3zm20 0-3 1.5v-3zM4.9 4.9l3.2 1-2.1 2.1zm14.2 14.2-3.2-1 2.1-2.1zM4.9 19.1l1-3.2 2.1 2.1zM19.1 4.9l-1 3.2-2.1-2.1z"/></svg>'
        : '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M20 15.3A8 8 0 0 1 8.7 4a8 8 0 1 0 11.3 11.3z"/></svg>';
      b.setAttribute('aria-label', dark ? 'Light theme' : 'Dark theme');
    });
  }
  function toggleTheme() {
    var dark = !html.classList.contains('dark');
    html.classList.toggle('dark', dark); html.classList.toggle('light', !dark);
    store('ma-theme', dark ? 'dark' : 'light'); paintTheme();
  }

  // ---- menu
  var menuFrom = null;
  function openMenu(open) {
    var d = document.getElementById('drawer'), s = document.getElementById('scrim');
    if (!d) return;
    d.hidden = !open; s.hidden = !open;
    document.body.style.overflow = open ? 'hidden' : '';
    // While the menu is open the page behind takes no focus; closing gives it back.
    Array.prototype.forEach.call(document.body.children, function (x) { if (x !== d && x !== s && x.tagName !== 'SCRIPT') x.inert = open; });
    if (open) { menuFrom = document.activeElement; var c = d.querySelector('[data-close]') || d.querySelector('a,button'); if (c) c.focus(); }
    else if (menuFrom) { menuFrom.focus(); menuFrom = null; }
  }

  document.addEventListener('click', function (e) {
    var t = e.target.closest('[data-set],[data-theme-btn],[data-menu],[data-close],#scrim');
    if (!t) return;
    if (t.dataset.set) { MA.setLang(t.dataset.set); if (t.closest('#drawer')) openMenu(false); }
    else if (t.hasAttribute('data-theme-btn')) { toggleTheme(); }
    else if (t.hasAttribute('data-menu')) { openMenu(true); }
    else { openMenu(false); }
  });
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape') { var d = document.getElementById('drawer'); if (d && !d.hidden) openMenu(false); } });

  function ready() {
    twins();
    paintLang();
    paintTheme();
    retitle();
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', ready); else ready();
})();
