/* The words of the three 3D maps (map3d, mapfly, mapbay) in the reader's
   language: ?lang= from the app, else the choice saved on the site. The pages
   are written in English; a word not listed here stays English. */
(function () {
  var W = {
    '🏠 Main': ['🏠 Início', '🏠 Start', '🏠 Главная'],
    '← Levadas': ['← Levadas', '← Levadas', '← Левады'],
    'Madeira · Flyover': ['Madeira · Sobrevoo', 'Madeira · Überflug', 'Мадейра · Облёт'],
    'Madeira · Aerial': ['Madeira · Vista aérea', 'Madeira · Luftbild', 'Мадейра · Аэросъёмка'],
    'Madeira 3D': ['Madeira 3D', 'Madeira 3D', 'Мадейра 3D'],
    'drag = move · right-drag = rotate · scroll = zoom': ['arrastar = mover · botão direito = rodar · roda do rato = zoom', 'ziehen = bewegen · rechte Taste = drehen · Mausrad = Zoom', 'тянуть = двигать · правой кнопкой = вращать · колесо = масштаб'],
    'drag = move · two fingers = rotate · pinch = zoom': ['arrastar = mover · dois dedos = rodar · afastar os dedos = zoom', 'ziehen = bewegen · zwei Finger = drehen · Finger spreizen = Zoom', 'тянуть = двигать · двумя пальцами = вращать · развести пальцы = масштаб'],
    'click a trail → fly along it': ['toque num trilho → sobrevoe-o', 'Weg antippen → daran entlangfliegen', 'нажмите на тропу → пролёт вдоль неё'],
    'Layers': ['Camadas', 'Ebenen', 'Слои'],
    'Levadas (PR)': ['Percursos PR', 'PR-Wege', 'Тропы PR'],
    'All levadas': ['Todas as levadas', 'Alle Levadas', 'Все левады'],
    'Cities & labels': ['Localidades', 'Orte', 'Города'],
    'Roads': ['Estradas', 'Straßen', 'Дороги'],
    'Road tunnels': ['Túneis rodoviários', 'Straßentunnel', 'Дорожные туннели'],
    'Tunnels': ['Túneis', 'Tunnel', 'Туннели'],
    'Open': ['Aberto', 'Offen', 'Открыт'],
    'Partially open': ['Parcialmente aberto', 'Teilweise offen', 'Частично открыт'],
    'Closed': ['Encerrado', 'Gesperrt', 'Закрыт'],
    '⏸ Pause orbit': ['⏸ Parar rotação', '⏸ Drehung anhalten', '⏸ Пауза'],
    '▶ Resume orbit': ['▶ Retomar rotação', '▶ Weiterdrehen', '▶ Вращать'],
    '▶ Fly along': ['▶ Sobrevoar', '▶ Entlangfliegen', '▶ Пролететь вдоль'],
  };
  var KEY = {};  // a word in any language -> the English one
  Object.keys(W).forEach(function (en) { [en].concat(W[en]).forEach(function (x) { KEY[x] = KEY[x] || en; }); });
  function lang() {
    var l = new URLSearchParams(location.search).get('lang');
    if (!l) try { l = localStorage.getItem('lang'); } catch (e) {}
    return ['pt', 'de', 'ru'].indexOf(l) >= 0 || (frameX() || {}).lang === l ? l : 'en';
  }
  // The languages under the header's "Others": the page around this frame has
  // their dictionary loaded (window.MA_X, ui.js).
  function frameX() { try { return window.parent.MA_X || null; } catch (e) { return null; } }
  window.W = function (en) {
    var x = frameX();
    if (x && x.lang === lang()) return x.s[en] || en;
    var i = ['pt', 'de', 'ru'].indexOf(lang());
    return i >= 0 && W[en] ? W[en][i] : en;
  };
  function apply() {
    document.documentElement.lang = lang();
    var walk = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT), n;
    while ((n = walk.nextNode())) {
      var s = n.nodeValue.trim();
      if (KEY[s]) n.nodeValue = n.nodeValue.replace(s, window.W(KEY[s]));
    }
  }
  apply();
  // The frame around the map switches the language in place.
  window.addEventListener('storage', function (e) { if (e.key === 'lang') apply(); });
})();
