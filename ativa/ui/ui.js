// Madeira Ativa — the shell every page shares: language, theme, menu, and the
// small helpers the page scripts use. Language and theme are set before first
// paint by the inline bootstrap in each page's <head> (see build_next.py); this
// keeps them in step afterwards.
(function () {
  var html = document.documentElement;
  // Russian is the fourth, reached from the menu only: the header keeps
  // EN / PT / DE, and any of those brings you back.
  var LANGS = ['en', 'pt', 'de', 'ru'];
  var NEXT_LANG = { en: 'pt', pt: 'de', de: 'ru', ru: 'en' };
  var LANG_NAME = { en: 'English', pt: 'Português', de: 'Deutsch', ru: 'Русский' };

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
    if (here === l) return false;
    var q = new URLSearchParams(location.search); q.delete('lang');
    store('lang', l);
    var s = q.toString();
    location.href = '/ativa/' + (l === 'en' ? '' : l + '/') + sub + (s ? '?' + s : '') + location.hash;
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
    lang: function () { return LANGS.indexOf(html.lang) > 0 ? html.lang : 'en'; },
    // German comes from window.MA_DE (de.js, built from scripts/data/strings_de.json),
    // keyed by the English; a string not translated yet stays English.
    t: function (en, pt) { var l = MA.lang(); return l === 'pt' ? (pt == null ? en : pt) : l === 'de' ? ((window.MA_DE || {})[en] || en) : l === 'ru' ? ((window.MA_RU || {})[en] || en) : en; },
    // "161 событие", "44 маршрута": Russian counts need one of three forms.
    // Elsewhere: the number and the translated word.
    n: function (num, en, pt) {
      var f = MA.lang() === 'ru' && (window.MA_RU_N || {})[en];
      if (!f) {
        var one = num === 1 && ONE[en] && ONE[en][MA.lang()];
        return num + ' ' + (one || MA.t(en, pt));
      }
      var a = Math.abs(num) % 100, b = a % 10;
      return num + ' ' + (a > 10 && a < 20 ? f[2] : b === 1 ? f[0] : b >= 2 && b <= 4 ? f[1] : f[2]);
    },
    onLang: function (fn) { listeners.push(fn); },
    setLang: function (l) {
      if (LANGS.indexOf(l) < 0) l = 'en';
      if (crossLang(l)) return;
      html.lang = l; store('lang', l);
      document.querySelectorAll('.seg [data-set]').forEach(function (b) { b.classList.toggle('on', b.dataset.set === l); });
      listeners.forEach(function (fn) { try { fn(l); } catch (e) { console.error(e); } });
      retitle(); paintLangNext();
    },
    esc: function (s) { return String(s == null ? '' : s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); },
    get: function (u) { return fetch(u).then(function (r) { return r.ok ? r.json() : null; }).catch(function () { return null; }); },
    today: function () { return new Intl.DateTimeFormat('sv-SE', { timeZone: 'Atlantic/Madeira' }).format(new Date()); },
    addDays: function (iso, n) { var d = new Date(iso + 'T00:00:00Z'); d.setUTCDate(d.getUTCDate() + n); return d.toISOString().slice(0, 10); },
    day: function (iso) {
      var d = new Date(iso + 'T00:00:00Z');
      var l = MA.lang();
      var W = l === 'pt' ? ['dom', 'seg', 'ter', 'qua', 'qui', 'sex', 'sáb'] : l === 'de' ? ['So', 'Mo', 'Di', 'Mi', 'Do', 'Fr', 'Sa'] : l === 'ru' ? ['Вс', 'Пн', 'Вт', 'Ср', 'Чт', 'Пт', 'Сб'] : ['Sun', 'Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat'];
      var M = l === 'pt' ? ['jan', 'fev', 'mar', 'abr', 'mai', 'jun', 'jul', 'ago', 'set', 'out', 'nov', 'dez'] : l === 'de' ? ['Jan', 'Feb', 'Mär', 'Apr', 'Mai', 'Jun', 'Jul', 'Aug', 'Sep', 'Okt', 'Nov', 'Dez'] : l === 'ru' ? ['янв', 'фев', 'мар', 'апр', 'мая', 'июн', 'июл', 'авг', 'сен', 'окт', 'ноя', 'дек'] : ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'];
      return { d: d.getUTCDate(), w: W[d.getUTCDay()], m: M[d.getUTCMonth()] };
    },
    emo: function (c) { return c >= 95 ? '⛈' : c >= 80 ? '🌧' : c >= 61 ? '🌧' : c >= 51 ? '🌦' : c >= 45 ? '🌫' : c === 3 ? '☁️' : c >= 1 ? '🌤' : '☀️'; },
    // A trail's own page, in the reader's language: last buses, fee, open
    // alternatives and events live there. The slug is slugify() of
    // scripts/gen_trail_pages.py. Inside the app (?app=1) the light page stays.
    trailUrl: function (l) {
      if (html.classList.contains('app')) return '/ativa/route?code=' + encodeURIComponent(l.code) + (l.island === 'Porto Santo' ? '&island=ps' : '');
      var slug = (l.code + ' ' + l.name).normalize('NFKD').replace(/[^\x00-\x7f]/g, '').toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-+|-+$/g, '');
      var g = MA.lang();
      return '/ativa/' + (g === 'en' ? '' : g + '/') + 'trail/' + slug;
    },
    // PR 2 before PR 10, PR 6.1 after PR 6.
    codeSort: function (a, b) { return String(a).localeCompare(String(b), undefined, { numeric: true }); },
  };

  // The tab title follows the language too (the trail page sets its own).
  var titleEn = document.title;
  function retitle() {
    var b = document.body; if (!b || b.dataset.page === 'trail') return;
    var l = MA.lang();
    document.title = l === 'pt' ? (b.dataset.titlePt || titleEn) : l === 'de' ? (b.dataset.titleDe || titleEn) : l === 'ru' ? (b.dataset.titleRu || titleEn) : titleEn;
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
  // The language row in the menu names the next language in the cycle.
  function paintLangNext() {
    document.querySelectorAll('[data-lang-next]').forEach(function (b) { b.textContent = '🌐 ' + LANG_NAME[NEXT_LANG[MA.lang()]]; });
  }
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
    var t = e.target.closest('[data-set],[data-lang-next],[data-theme-btn],[data-menu],[data-close],#scrim');
    if (!t) return;
    if (t.dataset.set) { MA.setLang(t.dataset.set); }
    else if (t.hasAttribute('data-lang-next')) { MA.setLang(NEXT_LANG[MA.lang()]); openMenu(false); }
    else if (t.hasAttribute('data-theme-btn')) { toggleTheme(); }
    else if (t.hasAttribute('data-menu')) { openMenu(true); }
    else { openMenu(false); }
  });
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape') openMenu(false); });

  function ready() {
    document.querySelectorAll('.seg [data-set]').forEach(function (b) { b.classList.toggle('on', b.dataset.set === MA.lang()); });
    paintTheme();
    retitle();
    paintLangNext();
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', ready); else ready();
})();
