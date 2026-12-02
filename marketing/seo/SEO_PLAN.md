# Azenha.AI: SEO-аудит и план

Дата проверки: 1 декабря 2026. Проверял живой сайт https://azenha.ai через curl (72 запроса, включая 6 запросов к App Store и Google Play), локальное зеркало `ativa/` и папку `youtube/`. На сайте ничего не менялось.

**Как читать пометки.** «Проверено» значит, что я видел это в ответе сервера 1.12.2026. «Рекомендация» значит моё предложение, не факт о сайте. Объёмы поиска я нигде не привожу: инструмента с частотностью у меня не было, поэтому у всех запросов стоит «объём не проверен». Веб-поиск использовался только чтобы убедиться, что запрос живой, и посмотреть, кто в выдаче; этот поиск не Google и работает из США.

---


> **Статус на 2.12.2026.**
> - **Сделано на ветках, ждёт выкладки:** P0 №1, 2, 4, 7 (1,3 км), 8, 9; P1 №18, 21, 25 (PapaShopa); `llms.txt`. Ветки: `azenha:seo/p0-fixes`, `bulldozer:seo/breadcrumb-slash`, `alfacat:seo/nosnippet-headlines`.
> - **Решено владельцем:** №3 — «Lunario Duo»; №6 — «300+»; №7 — 1,3 км; MIUT — «3 300+».
> - **Тексты сторов (№26):** в `marketing/play_store/listings/`.

## 1. Сводка в 10 строк

1. Техническая база у четырёх старых продуктов в порядке: у всех проверенных страниц есть title, description, canonical на себя и robots `index, follow`; редиректы (`www`, `.html`, слэш) и 404 работают правильно.
2. Lunário выпадает целиком: нет canonical, hreflang, Open Graph, Twitter-тегов, JSON-LD и баннера приложения; на него нет ссылки с главной; в сторах приложение называется «Lunario Duo», а на сайте «Lunário».
3. У главной Ativa (`/ativa/`, `/ativa/pt/`, `/ativa/ru/`) нет `<h1>`. Английские URL портала отдают в одном HTML сразу четыре языка, а страница истории Мадейры существует в одном URL без hreflang.
4. Словарь PapaGaio заявляет 110 000 слов, но страниц слов в sitemap 11 089, и `/papagaio/palavra/azenha/` отдаёт 404: у студии нет страницы для собственного имени.
5. Число показателей BullDozer везде разное: 291 в description, 304 в тексте главной, «300+» на `/apps/`, 290 в App Store, «150+» в Google Play.
6. Страница PR 23 Levada da Azenha (тропа, в честь которой названа студия) показывает 0,9 км, а официальный щит и ваши же ролики называют 1,3 км. На страницах троп нет ни одной фотографии.
7. Sitemap содержит 40 062 URL, из них 25 270 это тонкие страницы «страна × показатель» BullDozer; `lastmod` нет нигде, кроме PapaGaio, где у всех 11 160 URL одна дата.
8. Самые сильные незанятые точки роста: постраничные спряжения глаголов (PapaGaio), правила оплаты и брони троп с 2026 года и «тропы на автобусе» (Ativa), развёрнутые статьи про Inglehart–Welzel и Hofstede с вашим видео (BullDozer).
9. В сторах у всех приложений 0 оценок в App Store и 5–10+ установок в Google Play; листинги только на английском, хотя сайт Ativa работает на четырёх языках.
10. По брендовым запросам («azenha meaning», «Levada da Azenha PR 23») сайт в выдаче моего поиска не появился; выдачу держат словари и thisismadeiraisland.com. Индексацию в Google я проверить не мог, нужен Search Console.

---

## 2. Бэклог

### P0: исправить на этой неделе

| № | Страница | Что сделать | Почему |
|---|---|---|---|
| 1 | `/lunario/` | Добавить `<link rel="canonical" href="https://azenha.ai/lunario/">`, Open Graph (`og:title`, `og:description`, `og:url`, `og:image` 1200×630, `og:type`), `twitter:card=summary_large_image`, JSON-LD `MobileApplication` (как у PapaGaio), `<meta name="apple-itunes-app" content="app-id=6819652268">`, manifest, ссылки на `/` и `/apps/` в подвале | Проверено: ничего из этого нет. Без canonical и OG страница нового продукта плохо шарится и не связана со студией |
| 2 | `/` | Добавить ссылку на `/lunario/` в блок Apps и в верхний ряд | Проверено: на главной ссылки на Ativa, BullDozer, AlfaCat, PapaGaio, но не на Lunário |
| 3 | `/lunario/`, сторы | Решить, как зовут продукт. Либо сайт пишет «Lunário (Lunario Duo)» в title и H1, либо листинг меняется | Проверено: в App Store `Lunario Duo`, на сайте везде `Lunário`. Брендовый запрос сейчас не связывает сайт и стор |
| 4 | `/ativa/`, `/ativa/pt/`, `/ativa/de/`, `/ativa/ru/` | Добавить `<h1>`: EN `Madeira trails, levadas and events today`, PT `Levadas, percursos e eventos da Madeira hoje`, DE `Madeira: Levadas, Wanderwege und Events heute`, RU `Левады, тропы и события Мадейры сегодня` | Проверено на EN, PT, RU: `h1` = 0. DE не открывал, шаблон тот же |
| 5 | `/papagaio/palavra/azenha/` | Создать страницу слова «azenha» (и проверить «lunário»), добавить в sitemap | Проверено: 404. Это естественная посадочная для «azenha meaning» и «o que é uma azenha» |
| 6 | `/bulldozer/` и листинги | Привести число показателей к одному значению из одного источника при сборке: meta description, H1-лид, `/apps/`, App Store, Google Play | Проверено: 291, 304, 300+, 290, 150+. Разнобой в сниппетах подрывает главный тезис «every number sourced» |
| 7 | `/ativa/trail/pr-23-levada-da-azenha` (4 языка) | Сверить длину: в данных 0,9 км и 17 м подъёма, на официальном щите 1,3 км и 20 минут. Показать оба значения с пояснением или взять официальное | Проверено: title «PR 23 Levada da Azenha, Madeira: 0.9 km». Ролики 19–29.12 говорят 1,3 км и ведут на эту страницу |
| 8 | `/bulldozer/dataset/*` | Исправить в `BreadcrumbList` адрес `https://azenha.ai/bulldozer/surveys//` (двойной слэш) | Проверено на `/dataset/whr-happiness/`. Ошибка шаблона, вероятно на всех 153 опросных страницах |
| 9 | `/` | Убрать второй `<meta name="twitter:card" content="summary">` | Проверено: на главной два противоречащих тега `twitter:card` |
| 10 | Описания YouTube | Ссылку `…/bulldozer/stories/cultural-map?utm_…` писать со слэшем: `…/cultural-map/?utm_…` | Проверено: без слэша идёт редирект 308. UTM-метки при нём сохраняются, но лишний переход не нужен |
| 11 | Search Console и Bing Webmaster | Убедиться, что отправлены все шесть sitemap из robots.txt, посмотреть «Страницы → Не проиндексировано» по разделам | Я не мог проверить индексацию. На главной есть `google-site-verification`, значит ресурс заведён |

### P1: в этом месяце

| № | Страница | Что сделать | Почему |
|---|---|---|---|
| 12 | `/ativa/madeira_history` | Развести на четыре URL (`/ativa/pt/madeira_history` и т. д.) с hreflang, как уже сделано для троп; добавить JSON-LD `Article`, проставить `width`/`height` у 41 картинки | Проверено: один URL, 11 183 слова на четырёх языках подряд, hreflang нет, JSON-LD нет. Лучший текстовый актив Ativa сейчас может ранжироваться только по-английски |
| 13 | `/ativa/`, `/ativa/levada` (EN) | Отдавать в EN-версии только английский текст, как уже делает `/ativa/pt/` | Проверено: в EN-HTML все четыре языка в `<span data-l>`; `/ativa/pt/` чистый |
| 14 | `/ativa/trails/*`, `/ativa/race/*`, `/ativa/series/*`, festas, webcams, ships | Перевести хотя бы `/trails/*` (6 страниц-ответов) на PT, DE, RU с hreflang; у `/trails/open` сократить title с 77 до 60 знаков | Проверено: hreflang = 0. Это страницы под вопросы «какие тропы открыты», которые ищут на всех четырёх языках |
| 15 | `/ativa/trail/*` | Добавить 1–3 своих фото с alt на каждую тропу, начать с PR 23 (кадры из съёмки 30.11) и PR 10; встроить видео с `VideoObject` | Проверено: `<img>` = 0 на страницах троп. Поиск по картинкам и превью в выдаче сейчас не работают |
| 16 | `/papagaio/verbs/` | Title `European Portuguese Verb Conjugator: every tense, pt-PT`; H1 по смыслу; статические страницы `/papagaio/verbo/<глагол>/` для 300–500 частотных глаголов | Проверено: title «Verbs — PapaGaio» (16 знаков), H1 «Verbs», 182 слова, таблиц в HTML нет |
| 17 | `/papagaio/madeirense/` | Title `Madeiran Portuguese: 1,782 regional words with meanings`; разбить по буквам, как `/papagaio/palavras/a/` | Проверено: 1,83 МБ HTML (246 КБ в сжатии), 37 525 слов, 721 ссылка на одной странице |
| 18 | `/alfacat/*` | Обернуть ленты чужих заголовков в `data-nosnippet` | Проверено: на страницах AlfaCat стоят заголовки Yahoo/Motley Fool вида «Best … Stocks to Buy for 2027». Дисклеймер есть, но Google может взять в сниппет именно их |
| 19 | `/alfacat/ticker/*`, `/themes/*`, `/screener/`, `/glossary/` | Удлинить title: `NVDA: NVIDIA stock data, chart, P/E and RSI · AlfaCat`; `Stock Screener: 2,600+ instruments, end-of-day data · AlfaCat`; `Investing Glossary: P/E, RSI, beta explained · AlfaCat` | Проверено: 23, 22, 18 и 18 знаков. Потенциал title не использован |
| 20 | `/bulldozer/stories/cultural-map/`, `/cultural-dimensions/` | Дописать текст до 1 200–1 500 слов (как читать оси, кластеры, ограничения), встроить видео, поставить H1 с ключом, свою `og:image` с графиком, `og:type=article`, `dateModified` | Проверено: 346 и 328 слов, H1 «The map of the world's values.», `og:image` общая, description у Hofstede 89 знаков |
| 21 | `/apps/` | Title `Apps by Azenha.AI: Madeira Ativa, PapaGaio, BullDozer, AlfaCat, Lunário`; alt у 11 иконок; исправить «43 classified walks» на 44 и «English, Portuguese and German» (есть ещё русский); якорь «Levada da Azenha» вести на `/ativa/trail/pr-23-levada-da-azenha` | Проверено: title 16 знаков, все 11 `alt=""`, цифры расходятся с Ativa, ссылка ведёт на общий список |
| 22 | `/studio/` | Превратить в страницу About (см. раздел 8): `og:image`, JSON-LD `Organization` + `AboutPage`, robots meta, блок про PR 23 с видео | Проверено: нет `og:image`, нет JSON-LD, нет robots meta |
| 23 | Все продукты | Общий подвал «Azenha.AI: Ativa · BullDozer · AlfaCat · PapaGaio · Lunário» | Проверено: Ativa, PapaGaio и Lunário не ссылаются на соседей; связаны только AlfaCat и BullDozer |
| 24 | `/` | Title `Azenha.AI: data studio in Madeira. Trails, world data, markets, Portuguese`; в `Organization.sameAs` добавить YouTube, App Store, Google Play, GitHub | Проверено: title «azenha.ai — the living levada» (29 знаков), 68 слов текста, в `sameAs` только Instagram и Facebook |
| 25 | Sitemap | Убрать `/papashopa/cart/`, `/checkout/`, `/account/`; добавить честный `lastmod`; объявить hreflang в sitemap для Ativa и PapaGaio | Проверено: служебные страницы демо-магазина в sitemap; `lastmod` есть только у PapaGaio и везде равен 2026-11-17 |
| 26 | Сторы | Локализовать листинги: Ativa на PT, DE, RU; PapaGaio на PT, RU; остальные на PT (тексты в разделах 3–7) | Проверено: `languageCodesISO2A = EN` у всех пяти |
| 27 | Сторы | Набрать первые оценки: попросить знакомых пользователей, проверить, что запрос оценки срабатывает | Проверено: 0 оценок в App Store у всех пяти |

### P2: позже

| № | Страница | Что сделать | Почему |
|---|---|---|---|
| 28 | `/bulldozer/country/*/*` | Посмотреть в Search Console долю проиндексированных из 25 270; если мала, оставить в sitemap только страны с данными за последние два года либо добавить на страницу соседей и сравнение | Проверено на одном образце: 245 слов. Риск «просканировано, не проиндексировано» на молодом домене |
| 29 | `/papagaio/palavra/*` | Расширять набор страниц слов с 11 089 дальше по частотности; подумать о RU- и PT-версиях с hreflang | Проверено: сейчас на странице английский и русский вперемешку, hreflang нет; один замер TTFB 2,9 с |
| 30 | `/alfacat/screener/`, `/bulldozer/dataset/*` | Сократить HTML: 1,05 МБ и 654 КБ (193 и 98 КБ в сжатии), отдавать таблицу порциями | Проверено. Влияет на скорость на телефоне |
| 31 | Глубокие ссылки | Добавить AlfaCat и Lunário в `apple-app-site-association` и `assetlinks.json`; расширить BullDozer на `/country/*` и `/stories/*`; в баннере BullDozer передавать URL страницы, а не `bulldozerstats://open/` | Проверено: в обоих файлах только PapaGaio, Ativa и BullDozer (у него лишь `/dataset/*` и `/economy/`) |
| 32 | `/bulldozer/` подвал | Уточнить фразу «built on Madeira Ativa» и описание в JSON-LD «Marketing analytics & research» | Проверено. Не сходится с позиционированием «the world in numbers» |
| 33 | `/lunario/pt/` | Португальская версия Lunário с hreflang | Проверено: 404. Название португальское, история Lunário Perpétuo тоже |
| 34 | `/ativa/trail/*` | Разметка `FAQPage` для блока Common questions | Рекомендация с оговоркой: расширенные сниппеты FAQ Google с 2023 года показывает в основном госсайтам и медицине; польза скорее для ИИ-ответов |
| 35 | `/dl/`, `/ativa/privacy`, `/ativa/support` | Description у `/dl/` 79 знаков; у privacy и support несколько `<h1>` (по зеркалу) | Мелочи |

---

## 3. Madeira Ativa (`/ativa/`)

**Что проверено.** Тропы сделаны образцово: отдельный URL на каждый из четырёх языков, hreflang с `x-default`, JSON-LD `TouristAttraction` + `BreadcrumbList`, своя `og:image`, баннер приложения с адресом страницы. Слабые места в P0 и P1: нет H1 на главной, смешение языков, история без языковых версий, нет фотографий. В sitemap 360 URL Ativa: 132 забега, 176 страниц троп (44 × 4 языка), 14 серий, 6 подборок. По зеркалу в sitemap не попали `ask`, `madeira_numbers`, `madeira_words`, `ships`; вживую я их не открывал.

**Кто в выдаче.** По статусу троп: visitmadeira.com (карта и PDF), ifcn.madeira.gov.pt, timesofmadeira.com («All Currently Closed Levadas And Hiking Paths»), thisismadeiraisland.com, madeiraislandnews.com, dnoticias.pt; упоминается приложение Walk Me Madeira. По отдельным тропам: visitmadeira.com, komoot, блоги (journeyera, jonnymelon, saltinourhair, earthtrekkers). По оплате: ifcn.madeira.gov.pt (FAQ), visitmadeira.com, saltinourhair, beyondmadeira, euronews.

### Карта запросов (объём не проверен)

| Запрос | Язык | Интент | Страница |
|---|---|---|---|
| madeira trails open today / madeira levada closed | EN | информационный | `/ativa/trails/open` (есть) |
| PR 6 levada das 25 fontes (и остальные 43 кода) | EN | информационный | `/ativa/trail/pr-6-levada-das-25-fontes` (есть) |
| madeira hiking fees 2026 / how to book madeira trails | EN | информационный | создать `/ativa/trails/fees-and-booking`; сейчас есть только список `/ativa/trails/paid` |
| madeira levada walks by bus / madeira hiking without a car | EN | информационный | `/ativa/trails/by-bus` (есть), расширить |
| easy short levada walks madeira | EN | информационный | `/ativa/trails/short` (есть) |
| levada da azenha / PR 23 caniço | EN, PT | навигационный | `/ativa/trail/pr-23-levada-da-azenha` (есть) |
| history of madeira levadas / who built the levadas | EN | информационный | `/ativa/madeira_history` (есть), лучше отдельная статья |
| MIUT results 2026 / madeira island ultra trail finishers | EN | информационный | `/ativa/race/madeira-island-ultra-trail-2026`, `/ativa/series/miut` (есть) |
| madeira webcams / pico do arieiro webcam | EN | навигационный | `/ativa/webcams` (есть) |
| madeira hiking app / levada app | EN | транзакционный | `/ativa/` (есть) |
| percursos pedestres madeira abertos / encerrados hoje | PT | информационный | `/ativa/pt/levada` (есть), создать `/ativa/pt/trails/open` |
| taxa percursos pedestres madeira / reserva SIMplifica | PT | информационный | создать `/ativa/pt/trails/fees-and-booking` |
| Madeira Wanderwege gesperrt aktuell / Levada geöffnet | DE | информационный | `/ativa/de/levada` (есть), создать `/ativa/de/trails/open` |
| Madeira Wandern Gebühr 2026 / Reservierung Wanderweg | DE | информационный | создать `/ativa/de/trails/fees-and-booking` |
| Madeira wandern ohne Auto / Levada mit Bus | DE | информационный | создать `/ativa/de/trails/by-bus` |
| левады Мадейры открыты / закрытые тропы Мадейры | RU | информационный | `/ativa/ru/levada` (есть), создать `/ativa/ru/trails/open` |
| Мадейра тропы оплата 2026 / бронирование троп | RU | информационный | создать `/ativa/ru/trails/fees-and-booking` |

### Контент-план

| № | Title | Slug | Данные |
|---|---|---|---|
| 1 | Madeira Hiking Fees and Booking in 2026: What Each PR Trail Costs | `/ativa/trails/fees-and-booking` (+pt, de, ru) | `levadas.json` (`fee`, `charge`: 37 платных, 7 бесплатных), `trails_status.json`; ссылка на официальный FAQ IFCN. Суммы брать только с IFCN |
| 2 | Which Madeira Trails Are Open Today? (переводы) | `/ativa/{pt,de,ru}/trails/open` | `trails_status.json`, `ifcn_notes.json` |
| 3 | Madeira Levada Walks by Bus: 44 Trails, Lines and Stops | `/ativa/trails/by-bus` (+de) | `levadas.json → access.ends[].lines`, `bus/network.json` |
| 4 | Levada da Azenha (PR 23): the Mill Walk in Caniço | существующая страница PR 23 | 6 точек со щита, панели Ponte da Azenha и Ponte das Capitanias, слоу-ролик 5:04, 3 фото |
| 5 | PR 10 Levada do Furado: Why It Is Closed and How to Check | страница PR 10 | статус, `ifcn_notes.json`, ролик «slow walk … PR 10 is closed» |
| 6 | How the Levadas Were Built: 600 Years in 5 Minutes | `/ativa/stories/how-levadas-were-built` | `madeira_history`, документальный ролик 2:32 |
| 7 | Madeira Trails With Tunnels, Railings and Exposed Sections | `/ativa/trails/exposed`, `/tunnels` (есть, расширить) | `exposure` (railing, narrow, tunnels) |
| 8 | MIUT by the Data: 141 Runners in 2008, 49 Countries in 2026 | `/ativa/stories/miut-by-the-data` | `miut_data.json`, `dnf_by_race.json`, `country_performance.json` |
| 9 | Madeira Trail Elevation Profiles: All 44 PR Routes Compared | `/ativa/trails/elevation` | `profile`, `ascent_m`, `descent_m`; ссылка на игру Guess the Levada |
| 10 | Cruise Ships in Funchal Today: Arrivals and Passengers Ashore | `/ativa/ships` (добавить в sitemap) | `cruise_calls.json`, `ship_capacity.json` |
| 11 | Sport and Outdoors on Madeira: Races, Trails, Calendar | `/ativa/stories/sport-on-madeira` | `events.json`, `trail_calendar.json`, ролик 2:25 |

Перед публикацией п. 8 сверьте число участников MIUT 2026: на странице забега 3 437, в `PLAN.md` для видео 3 282.

**YouTube.** В готовых описаниях слоу-роликов уже есть главы и ключи. Рекомендации: в первой строке описания держать код тропы и слово «Madeira»; название файла загружать с ключом (`pr-23-levada-da-azenha-madeira.mp4`); в плейлист «Madeira Levadas & Trails, PR by PR» ставить ролики в порядке кодов; на странице тропы встраивать ролик и давать ссылку обратно. Для шортсов «Guess the trail» закреплённый комментарий со ссылкой на `/ativa/levada-game`.

### ASO

Сейчас (проверено): App Store «Madeira Ativa», подзаголовок «Levadas, trails and events», категория Travel. Google Play «Madeira Ativa: Trails & Events», короткое описание «Levadas, sports, trail status, island buses and what's on across Madeira.»

| Язык | Название (≤30) | Подзаголовок (≤30) | Ключевые слова App Store (≤100) |
|---|---|---|---|
| EN | Madeira Ativa: Levada Hikes | Trail status, buses, events | `hiking,walks,pr,funchal,webcam,weather,map,miut,trail,closed,open,ifcn,porto santo,festa,cruise` |
| PT | Madeira Ativa: Levadas | Percursos, autocarros, eventos | `veredas,trilhos,caminhada,funchal,webcam,tempo,mapa,miut,ifcn,abertos,encerrados,festas,navios` |
| DE | Madeira Ativa: Levadas | Wanderwege, Busse, Events | `wandern,wanderweg,gesperrt,geöffnet,funchal,webcam,wetter,karte,bus,pr,levada wanderung,feste` |
| RU | Madeira Ativa: левады | Тропы, автобусы, события | `мадейра,поход,тропа,маршрут,фуншал,вебкамеры,погода,карта,автобус,открыты,закрыты,праздники` |

Google Play, короткое описание (≤80): EN «Madeira's 44 official trails: open or closed today, buses, weather, events.» PT «Os 44 percursos da Madeira: abertos ou encerrados hoje, autocarros, eventos.» DE «Madeiras 44 Wanderwege: heute offen oder gesperrt, Busse, Wetter, Events.» RU «44 официальные тропы Мадейры: открыты ли сегодня, автобусы, погода, события.»

Первый абзац длинного описания: начать с задачи пользователя («Is the levada open today?»), а не с истории левад; исторический абзац опустить ниже.

---

## 4. BullDozer Stats (`/bulldozer/`)

**Что проверено.** Сильная разметка: `WebSite` + `SearchAction`, `Dataset` + `DataDownload` на страницах показателей, `Article` на историях. В sitemap 25 838 URL: 304 показателя, 234 страны, 25 270 пар «страна × показатель», 7 историй. Проблемы: разнобой чисел, тонкие истории, двойной слэш в крошках, тяжёлый HTML показателя.

**Кто в выдаче.** Cultural map: Wikipedia, worldvaluessurvey.org, vividmaps. Hofstede: geerthofstede.com (свой инструмент сравнения), The Culture Factor, Wikipedia. Квизы: JetPunk, Sporcle, mappr «Country Clues», geofactbook. Профили стран: World Bank, OECD, worldscorecard.com (прямой аналог: сравнение стран и квизы).

### Карта запросов (объём не проверен)

| Запрос | Интент | Страница |
|---|---|---|
| inglehart welzel cultural map explained | информационный | `/bulldozer/stories/cultural-map/` (есть, расширить) |
| cultural map of the world 2026 / world values survey map | информационный | та же |
| where is [country] on the cultural map | информационный | создать блок или `/bulldozer/stories/cultural-map/<country>/` |
| hofstede cultural dimensions by country | информационный | `/bulldozer/stories/cultural-dimensions/` (есть, расширить) |
| power distance by country / individualism index ranking | информационный | `/bulldozer/dataset/hofstede-*` (есть) |
| happiest countries in the world 2026 | информационный | `/bulldozer/stories/happiest-countries/`, `/dataset/whr-happiness/` (есть) |
| [country] happiness ranking / portugal happiness index | информационный | `/bulldozer/country/portugal/whr-happiness/` (есть) |
| portugal statistics / [country] key indicators | информационный | `/bulldozer/country/portugal/` (есть) |
| compare countries statistics / country comparison tool | транзакционный | `/bulldozer/explore/` (есть), создать `/bulldozer/compare/` с понятным title |
| guess the country quiz / country statistics quiz | транзакционный | `/bulldozer/quiz/` (есть) |
| what do people die of by country | информационный | `/bulldozer/stories/what-people-die-of/` (есть) |
| strongest democracies / democracy index ranking | информационный | `/bulldozer/stories/strongest-democracies/` (есть) |
| country data app / world statistics app | транзакционный | `/bulldozer/apps/` (есть) |
| bulldozer stats | навигационный | `/bulldozer/` |

### Контент-план

| № | Title | Slug | Данные |
|---|---|---|---|
| 1 | The Inglehart–Welzel Cultural Map, Explained (63 Countries, WVS Wave 7) | существующая история | `wvs-secular`, `wvs-emancipative`; видео 9:20 с `VideoObject`; честно сказать, что Португалии в волне 7 нет |
| 2 | Hofstede's Cultural Dimensions by Country: Scores, Maps and Limits | существующая история | `hofstede-*.json` (5 измерений) |
| 3 | Cultural Map vs Hofstede: Two Ways to Measure Culture | `/bulldozer/stories/cultural-map-vs-hofstede/` | оба набора |
| 4 | USA vs Japan, Russia vs China: Reading Country Pairs on the Cultural Map | `/bulldozer/stories/cultural-map-pairs/` | пары из сценария видео |
| 5 | Portugal in 10 Numbers: Where It Ranks | `/bulldozer/stories/portugal-in-numbers/` | 168 показателей профиля; шортс «Guess the country: Portugal» |
| 6 | Guess the Country From 5 Statistics | `/bulldozer/quiz/` (расширить текст) | квиз; шортсы про Португалию и Финляндию |
| 7 | Trust in Institutions by Country: Courts, Police, Parliament | `/bulldozer/stories/trust-by-country/` | наборы `cb-trust-*`, `afro-trust-*` |
| 8 | The Big Mac Index, Mapped | `/bulldozer/stories/big-mac-index/` | `bigmac-dollar-price`, `bigmac-usd-valuation` |
| 9 | How to Read a Ranking: Median, Ties and Margins of Error | `/bulldozer/edu/how-to-read-rankings/` | методика рейтингов из приложения |
| 10 | Economy This Week: 43 Economies in One Table | `/bulldozer/economy/` (расширить вводный текст) | макроданные |

**YouTube.** У Cultural Map заголовок и главы готовы. Рекомендации: закрепить ответ в комментариях со ссылкой на страницу со слэшем; когда выйдет ролик про Hofstede, связать оба конечными заставками и плейлистом; в описании первой строкой повторить «Inglehart–Welzel cultural map» и «World Values Survey».

### ASO

Сейчас (проверено): «BullDozer Stats», подзаголовок «Macro data & polls by country», Education. Google Play: «Country statistics, datasets and polls. Every figure names its source.»

| Язык | Название | Подзаголовок | Ключевые слова App Store |
|---|---|---|---|
| EN | BullDozer Stats: World Data | Country rankings, maps, quiz | `gdp,population,happiness,compare,countries,economy,inflation,survey,geography,facts,hofstede,atlas` |
| PT | BullDozer Stats: dados | Rankings de países e mapas | `pib,população,felicidade,comparar,países,economia,inflação,inquéritos,geografia,estatística,quiz` |

Google Play: EN «World data by country: 300 indicators, rankings, maps, quiz. Every figure sourced.» (число подставить после п. 6 бэклога). PT «Dados do mundo por país: rankings, mapas, quiz. Cada número com a sua fonte.»

---

## 5. AlfaCat (`/alfacat/`)

**Что проверено.** Дисклеймеры на месте: «Not investment advice», «not a recommendation to buy or sell NVDA», у чужих заголовков «not an endorsement» и `rel="nofollow"`. В описании App Store сказано, что вопросы «купить или продать» отклоняются. Риск остался один: чужие заголовки в сниппетах (п. 18). В sitemap 2 666 URL, из них 2 646 тикеров. На страницах тикеров и тем нет JSON-LD. В App Store написано «Five equal-weight baskets», на сайте тем семь.

**Правило для ключей.** Не целиться в «best stocks to buy», «stock picks», «should I buy», «price target», «forecast». Только инструментальные и справочные запросы. В каждом title и description держать слова «data», «end-of-day», «reference».

**Кто в выдаче.** Скринеры: Finviz, TradingView, обзоры NerdWallet и Finder. Корзины ИИ-акций: Bloomberg, Nasdaq, WisdomTree. Соревноваться в лоб не получится; ниша AlfaCat это «спокойные данные на конец дня, без аккаунта».

### Карта запросов (объём не проверен)

| Запрос | Интент | Страница |
|---|---|---|
| free stock screener no account | транзакционный | `/alfacat/screener/` (есть) |
| end of day stock data / EOD stock screener | транзакционный | `/alfacat/screener/`, `/alfacat/markets/` (есть) |
| NVDA P/E ratio / nvidia RSI | информационный | `/alfacat/ticker/NVDA/` (есть) |
| compare NVDA vs AMD | информационный | `/alfacat/compare/` (есть) |
| what is RSI / RSI 30 70 meaning | информационный | создать `/alfacat/glossary/rsi/` (сейчас 40 терминов на одной странице) |
| what is P/E ratio / what is beta in stocks | информационный | создать `/alfacat/glossary/pe-ratio/`, `/beta/` |
| AI stocks list / AI infrastructure companies list | информационный | `/alfacat/themes/ai/` (есть) |
| semiconductor stocks list / defence stocks list | информационный | `/alfacat/themes/semis/`, `/defence/` (есть) |
| GLP-1 stocks list / cybersecurity stocks list | информационный | `/alfacat/themes/glp1/`, `/cyber/` (есть) |
| earnings calendar this week | информационный | `/alfacat/calendar/` (есть) |
| position size calculator / risk reward calculator | транзакционный | `/alfacat/lab/` (есть), лучше отдельные страницы |
| stock portfolio tracker no account offline | транзакционный | `/alfacat/portfolio/`, `/alfacat/apps/` (есть) |
| alfacat stocks | навигационный | `/alfacat/` |

### Контент-план

| № | Title | Slug | Данные |
|---|---|---|---|
| 1 | RSI Explained: What the 30 and 70 Bands Mean (With Live Examples) | `/alfacat/glossary/rsi/` | RSI по 2 646 инструментам |
| 2 | P/E Ratio Explained: How It Is Calculated and Where It Misleads | `/alfacat/glossary/pe-ratio/` | распределение P/E по секторам |
| 3 | Beta, Drawdown, Dividend Yield: три отдельные страницы глоссария | `/alfacat/glossary/<term>/` | определения из текущего глоссария |
| 4 | The AI Build-Out Basket: 19 Companies and How They Are Weighted | `/alfacat/themes/ai/` (расширить текст о методике) | состав корзины |
| 5 | How AlfaCat Builds a Theme Basket: Equal Weight, Rules, Limits | `/alfacat/methodology/` | правила корзин |
| 6 | Position Size Calculator | `/alfacat/tools/position-size/` | калькулятор из Lab |
| 7 | Reward-to-Risk Calculator | `/alfacat/tools/reward-risk/` | калькулятор из Lab |
| 8 | Why End-of-Day Data Is Enough for Most People | `/alfacat/stories/end-of-day-data/` | объяснение модели данных |
| 9 | Nvidia in Numbers: a Case File | `/alfacat/stories/nvidia-case-file/` | длинный ролик 4.12 с `VideoObject` и датой данных |
| 10 | Earnings Calendar: Who Reports This Week | `/alfacat/calendar/` (title и вводный текст) | календарь отчётов |

На страницах тикеров добавить JSON-LD `WebPage` + `BreadcrumbList`. Тип `FinancialProduct` не использовать: это не продукт.

**YouTube.** В первой строке описания и в закреплённом комментарии: «Not investment advice. Data as of <дата>». В заголовках не использовать «buy», «sell», «prediction».

### ASO

Сейчас (проверено): «AlfaCat Stocks», подзаголовок «Portfolio, screener, backtest», Finance. Google Play: «End-of-day markets: screener, portfolio, position sizer and Ask AI (beta).»

| Язык | Название | Подзаголовок | Ключевые слова App Store |
|---|---|---|---|
| EN | AlfaCat: Stock Screener | End-of-day data, no account | `etf,watchlist,portfolio,tracker,rsi,pe,dividend,market,earnings,calendar,crypto,forex,offline,charts` |
| PT | AlfaCat: Ações e ETFs | Dados de fecho, sem conta | `bolsa,carteira,filtro,dividendos,mercados,resultados,cripto,divisas,gráficos,offline,euronext,psi` |

Google Play: EN «Stock screener and portfolio on end-of-day data. No account, no ads. Not advice.» PT «Filtro de ações e carteira com dados de fecho. Sem conta, sem anúncios.» В длинном описании исправить число корзин.

---

## 6. PapaGaio (`/papagaio/`)

**Что проверено.** Языковые версии EN, PT, RU с hreflang на 14 разделах. Страница слова хорошая: title «obrigado — thank you · European Portuguese | PapaGaio», JSON-LD `DefinedTerm`, своя `og:image`. В sitemap 11 160 URL, из них 11 089 слов и 27 буквенных указателей. Остальные слова из 110 000 доступны только через поиск в инструменте и для Google не существуют как страницы. robots.txt закрывает `/papagaio/palavra/` только для ElevenlabsCrawler и MJ12bot; Googlebot открыт.

**Кто в выдаче.** Приложения: Practice Portuguese (главный конкурент), Fluentus, Goospeak, Memrise, Drops; подборки portugalist.com и portugal.com. Словари: Priberam, Infopédia, Wiktionary. Спряжения: по запросу «conjugação do verbo ser português europeu» мой поиск не нашёл ни одного специализированного европейского конъюгатора, в выдаче Wikipedia, QuillBot, MosaLingua с бразильскими примерами. Мадейрские слова: только научные статьи. Это две свободные ниши.

### Карта запросов (объём не проверен)

| Запрос | Язык | Интент | Страница |
|---|---|---|---|
| learn european portuguese app | EN | транзакционный | `/papagaio/` (есть) |
| european portuguese dictionary with audio | EN | транзакционный | `/papagaio/dictionary/` (есть; title «Dictionary — PapaGaio» усилить) |
| translate to european portuguese (not brazilian) | EN | транзакционный | `/papagaio/translate/` (есть) |
| european vs brazilian portuguese words | EN | информационный | создать `/papagaio/pt-vs-br/` |
| comboio vs trem / autocarro vs ônibus | EN | информационный | страницы слов + `/papagaio/pt-vs-br/` |
| ser conjugation european portuguese | EN | информационный | создать `/papagaio/verbo/ser/` |
| portuguese future subjunctive | EN | информационный | создать `/papagaio/grammar/future-subjunctive/` |
| obrigado meaning / what does saudade mean | EN | информационный | `/papagaio/palavra/<слово>/` (есть) |
| madeiran portuguese words / madeira dialect | EN | информационный | `/papagaio/madeirense/` (есть) |
| portuguese phrases for AIMA appointment / at the café | EN | информационный | `/papagaio/phrasebook/` (есть), создать тематические страницы |
| conjugação do verbo ser / conjugar verbo ir | PT | информационный | создать `/papagaio/pt/verbo/ser/` |
| palavras madeirenses / vocabulário madeirense | PT | информационный | `/papagaio/pt/madeirense/` (есть) |
| o que é uma azenha / significado de azenha | PT | информационный | создать `/papagaio/palavra/azenha/` |
| европейский португальский приложение | RU | транзакционный | `/papagaio/ru/` (есть) |
| португальский словарь с озвучкой | RU | транзакционный | `/papagaio/ru/dictionary/` (есть) |
| отличия португальского Португалии и Бразилии | RU | информационный | создать `/papagaio/ru/pt-vs-br/` |
| спряжение глагола ser португальский | RU | информационный | создать `/papagaio/ru/verbo/ser/` |

### Контент-план

| № | Title | Slug | Данные |
|---|---|---|---|
| 1 | Ser: European Portuguese Conjugation in Every Tense (и ещё 300–500 глаголов) | `/papagaio/verbo/<verb>/` | генератор спряжений, 12 времён; пометки отличий от Бразилии |
| 2 | European vs Brazilian Portuguese: 100 Words That Differ | `/papagaio/pt-vs-br/` (+pt, ru) | помеченные расхождения из переводчика; шортсы comboio и coffee |
| 3 | Madeiran Portuguese: 1,782 Words From the 1950 Vocabulário Popular | `/papagaio/madeirense/` + буквенные страницы | словарь madeirense |
| 4 | 20 Madeiran Words You Will Hear in Funchal | `/papagaio/madeirense/top-20/` | выборка оттуда же |
| 5 | Azenha: Meaning, Pronunciation and Origin | `/papagaio/palavra/azenha/` | словарная статья, аудио, ссылки на `/studio/` и PR 23 |
| 6 | Portuguese for AIMA, the Bank and the Doctor: Phrases With Audio | `/papagaio/phrasebook/<situation>/` | 170+ фраз, сценарии AI Coach |
| 7 | The Future Subjunctive in European Portuguese | `/papagaio/grammar/future-subjunctive/` | 154 грамматических упражнения |
| 8 | How to Order Coffee in Portugal: bica, cimbalino, chinesa | `/papagaio/phrasebook/coffee/` | шортс coffee, страницы слов |
| 9 | A Day in Madeira in Portuguese | `/papagaio/stories/day-in-madeira/` | длинный ролик 15.12 с `VideoObject` |
| 10 | Portugal or Brazil? Quiz | `/papagaio/quiz/` | блок с главной вынести на свой URL; шортс quiz |
| 11 | Европейский и бразильский португальский: чем отличаются | `/papagaio/ru/pt-vs-br/` | русские значения из словаря |

**YouTube.** Плейлист «European Portuguese vs Brazilian (PapaGaio)» уже запланирован. В заголовках шортсов ставить оба слова пары («comboio or trem?»), в описании ссылку на страницу слова.

### ASO

Сейчас (проверено): «PapaGaio Portugal», подзаголовок «Learn European Portuguese», Education. Google Play: «European Portuguese: AI Coach, offline dictionary, verbs and flashcards.»

| Язык | Название | Подзаголовок | Ключевые слова App Store |
|---|---|---|---|
| EN | PapaGaio: Learn Portuguese | European Portuguese, pt-PT | `portugal,dictionary,verbs,conjugation,flashcards,translator,lisbon,madeira,speak,coach,audio,offline` |
| PT | PapaGaio: Português Europeu | Dicionário, verbos, tutor IA | `aprender,português,pt-pt,conjugação,tradutor,cartões,vocabulário,pronúncia,estrangeiros,madeira,áudio` |
| RU | PapaGaio: португальский | Европейский вариант, словарь | `португалия,учить,глаголы,спряжение,переводчик,карточки,произношение,мадейра,лиссабон,разговорник` |

Google Play: PT «Português europeu: tutor IA, dicionário offline, verbos e cartões.» RU «Европейский португальский: ИИ-собеседник, офлайн-словарь, глаголы, карточки.»

---

## 7. Lunário (`/lunario/`)

**Что проверено.** Текст страницы хороший и конкретный (870 слов, таблица точности, примеры с часовыми поясами). Технически страница пустая, см. P0. Страниц кроме главной и privacy (`noindex`) нет. `/lunario/pt/` отдаёт 404. Google Play «in testing», на сайте только App Store и APK.

**Кто в выдаче.** Звёздные карты: Stellarium Mobile, Star Walk 2, StarTracker, SkyLumi. Натальные карты: Time Nomad, Astro Gold, Zodiac Wheel (тоже заявляет офлайн и историю часовых поясов). По «Lunário Perpétuo» выдачу держат научные статьи; популярного объяснения нет, это свободная ниша для бренда.

### Карта запросов (объём не проверен)

| Запрос | Язык | Интент | Страница |
|---|---|---|---|
| offline star map app / star atlas no internet | EN | транзакционный | `/lunario/` (есть) |
| birth chart calculator offline | EN | транзакционный | `/lunario/` (есть) |
| what time zone was I born in / historical time zone birth chart | EN | информационный | создать `/lunario/birth-time-zone/` |
| portugal time zone history 1992 1996 | EN | информационный | там же |
| sidereal vs tropical zodiac difference | EN | информационный | создать `/lunario/tropical-vs-sidereal/` |
| house systems explained placidus whole sign | EN | информационный | создать `/lunario/house-systems/` |
| find latitude from polaris | EN | информационный | создать `/lunario/latitude-from-polaris/` |
| magnetic declination true north vs magnetic north | EN | информационный | создать `/lunario/magnetic-declination/` |
| how accurate are birth chart apps | EN | информационный | создать `/lunario/accuracy/` |
| lunario duo / lunário app | EN, PT | навигационный | `/lunario/` |
| Lunário Perpétuo o que é | PT | информационный | создать `/lunario/pt/lunario-perpetuo/` |
| mapa astral grátis offline | PT | транзакционный | создать `/lunario/pt/` |
| mapa do céu app offline | PT | транзакционный | `/lunario/pt/` |

### Контент-план

| № | Title | Slug | Данные |
|---|---|---|---|
| 1 | Why Your Birth Time Zone Is Probably Wrong: Lisbon 1993, Funchal 1993, Moscow 2012 | `/lunario/birth-time-zone/` | таблица с главной, база IANA |
| 2 | Tropical vs Sidereal Zodiac: What Moves and by How Much | `/lunario/tropical-vs-sidereal/` | два зодиака в приложении, сдвиг около 24° |
| 3 | Lunário Perpétuo: the Almanac Behind the Name | `/lunario/lunario-perpetuo/` (+pt) | история альманаха |
| 4 | Find Your Latitude From Polaris: a 1500s Method on a Phone | `/lunario/latitude-from-polaris/` | урок навигации из приложения |
| 5 | How Accurate Is Lunário? Checked Against Meeus | `/lunario/accuracy/` | таблица точности (Солнце 0,01°, Луна 10″) |
| 6 | Four House Systems, and Why We Leave Houses Out Without a Birth Time | `/lunario/house-systems/` | четыре системы домов |
| 7 | True North vs Magnetic North in Madeira and Portugal | `/lunario/magnetic-declination/` | World Magnetic Model 2025 |
| 8 | Dark-Sky Sites and Observatories in Portugal | `/lunario/dark-sky-portugal/` | список мест из приложения |
| 9 | Lunário: mapa do céu e mapa astral, totalmente offline | `/lunario/pt/` | перевод главной |

В текстах сохранять нынешний честный тон: астрономия считает, астрология толкует; прогнозов не обещать.

### ASO

Сейчас (проверено): «Lunario Duo», подзаголовок «Star atlas & birth chart», Education, версия 1.0.0 от 18.11.2026.

| Язык | Название | Подзаголовок | Ключевые слова App Store |
|---|---|---|---|
| EN | Lunario Duo: Sky & Birth Chart | Offline star atlas, no account | `stars,planets,moon,constellations,astrology,natal,horoscope,zodiac,sidereal,vedic,compass,polaris,night` |
| PT | Lunário: céu e mapa astral | Atlas das estrelas, offline | `estrelas,planetas,lua,constelações,astrologia,horóscopo,zodíaco,ascendente,bússola,almanaque,signos` |

Google Play (когда выйдет из теста): EN «Star atlas and birth chart in one offline almanac. No account, no data sent.» PT «Atlas do céu e mapa astral num almanaque offline. Sem conta, sem dados enviados.»

---

## 8. Студия: бренд, About, ссылки

### Брендовые запросы (объём не проверен)

| Запрос | Кто в выдаче сейчас | Куда вести |
|---|---|---|
| azenha / azenha meaning / o que é uma azenha | kaikki.org, копии Wiktionary, proz.com | `/papagaio/palavra/azenha/` (создать) и блок на `/studio/` |
| levada da azenha / PR 23 caniço | thisismadeiraisland.com (даёт 6,8 км туда-обратно), tracestrack, komoot, PDF madeira.gov.pt | `/ativa/trail/pr-23-levada-da-azenha` |
| azenha ai / azenha.ai | сайт не найден; выдача забита похожими названиями (azena.ai из Штутгарта, Azna AI) | `/` и `/studio/` |
| madeira data studio / analytics studio funchal | не проверял | `/studio/` |

Из-за похожих имён писать бренд везде одинаково: «Azenha.AI», и добавлять «Madeira» или «Funchal» в title главной и в профили.

### Страница About (рекомендация)

URL: оставить `/studio/`, title `About Azenha.AI: a data studio in Funchal, named after a levada`.

Структура:
1. Первый экран: «An azenha takes a flow and turns it into something useful. We do the same with data.»
2. Имя: PR 23 Levada da Azenha в Caniço, 1,3 км, руины мельницы. Встроить шортс «Why we are called Azenha» и слоу-ролик, ссылка на страницу тропы и на страницу слова.
3. Слово: azenha от арабского as-sāniya, родственное испанскому aceña. Аккуратность: по словарям azenha это мельница с вертикальным колесом, а исследование Arquivo Histórico da Madeira (2021) описывает мадейрские мельницы как rodízio с горизонтальным колесом. Утверждение Elucidário Madeirense о первой мельнице в Caniço подавать как «по преданию». Документальный ролик о мельницах встроить сюда.
4. Пять продуктов по одной строке, каждая со ссылкой.
5. Принципы: только открытые данные с источником, без рекламы и аккаунтов.
6. Контакты, YouTube, GitHub.

Разметка: `Organization` (`name`, `alternateName: "Azenha AI"`, `foundingLocation: Funchal`, `sameAs`) и `AboutPage`. На `/apps/` сейчас сказано «above Santa Cruz»: Caniço входит в муниципалитет Santa Cruz, но для запроса лучше писать «in Caniço».

Продавцом в сторах указан частный разработчик, а не Azenha AI (проверено). Если важен бренд, нужен аккаунт организации; это решение владельца.

### Ссылки (рекомендации)

| Идея | Что предложить | Кому |
|---|---|---|
| Истории на данных для журналистов | «Сколько троп Мадейры было закрыто по дням в 2026 году» из архива статусов; «MIUT за 17 изданий» | dnoticias.pt, JM Madeira, madeiraislandnews.com, The Portugal News |
| Открытые датасеты | Выложить CSV статусов троп и профилей высот с лицензией и DOI (Zenodo), страницу `/ativa/data/` | GitHub, Zenodo, data.europa.eu; `/modellab/` уже размечена как `Dataset` |
| Туристические сайты Мадейры | Бесплатный виджет «тропа открыта или закрыта сегодня» со ссылкой на Ativa | гостевые дома, прокат авто, гиды, thisismadeiraisland.com, timesofmadeira.com |
| Подборки приложений | Попросить добавить PapaGaio | portugalist.com «Best Apps For Learning European Portuguese», portugal.com |
| Model Lab | «22 open models on a 16 GB Mac» | Hacker News, r/LocalLLaMA |
| Product Hunt | По одному продукту; начать с PapaGaio или BullDozer (так и в `smm_handoff`). Lunário запускать после P0 | Product Hunt |
| Wikimedia Commons | Загрузить свои фото PR 23 с указанием автора; в статье Wikipedia о левадах возможна ссылка на датасет как на источник, если его примут редакторы | Commons, Wikipedia |
| Сообщества | r/madeira, r/Portuguese, r/dataisbeautiful по правилам каждого; AlfaCat в инвест-сабреддиты не нести | Reddit |
| Университет Мадейры | Словарь madeirense как учебный ресурс | UMa, преподаватели португальского |

---

## 9. Что не удалось проверить

- Индексацию в Google и Bing, позиции, показы и клики: нужен Search Console.
- Объёмы поиска: нет инструмента.
- Core Web Vitals и полный вес страниц с JS, CSS и шрифтами: без браузера измерял только HTML.
- Редирект с `http://`: прокси среды пропускает только HTTPS.
- Валидность JSON-LD в Rich Results Test: смотрел только типы и явные ошибки.
- Страницы `/ativa/de/*`, `/ativa/events`, `/ativa/bus`, `/ativa/webcams`, `/games/`, `/cats/`, `/walkadog/`, `/papashopa/`: не открывал, выводы о них по шаблону или по зеркалу от 24.11.
- Локализацию листингов в португальском, немецком и русском сторах: смотрел только витрину США.
- Состояние YouTube-канала: не открывал; по `UPLOAD_GUIDE.md` на момент записи ничего не опубликовано.
- Выдачу именно Google: веб-поиск в моём распоряжении другой.

---

## Приложение A. Sitemap (проверено)

robots.txt: `Allow: /` для всех; ElevenlabsCrawler и MJ12bot закрыты от `/papagaio/palavra/` и `/bulldozer/country/`. Объявлено 6 sitemap, все отвечают 200.

| Sitemap | URL | Состав |
|---|---|---|
| `/sitemap.xml` | 369 | Ativa 360; `/`, `/apps/`, `/dl/`, `/studio/`, `/modellab/`, `/games/`, `/games/tunnels`, `/cats/`, `/lunario/` |
| `/bulldozer/sitemap-0.xml` | 568 | 304 dataset, 234 country, 7 stories, 4 edu, 19 разделов |
| `/bulldozer/sitemap-country-indicators.xml` | 25 270 | 233 страны × до 262 показателей |
| `/papagaio/sitemap.xml` | 11 160 | 11 089 palavra, 27 palavras, по 14 разделов на pt и ru, 16 на en |
| `/alfacat/sitemap-0.xml` | 2 666 | 2 646 ticker, 7 themes, 13 разделов |
| `/papashopa/sitemap-0.xml` | 29 | 24 product, а также cart, checkout, account, loyalty |
| **Всего** | **40 062** | дублей между файлами нет; `xhtml:link` hreflang нет ни в одном |

## Приложение B. Страницы (проверено 1.12.2026)

T и D это длина title и description в знаках. Вес: HTML без сжатия / в сжатии. «Баннер» это `apple-itunes-app`.

| URL | lang | T | D | h1 | canonical | hreflang | og:image | JSON-LD | Слов | Вес, КБ | Баннер |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `/` | en | 29 | 160 | 1 | да | 0 | да | Organization | 68 | 62 / 17 | нет |
| `/apps/` | en+pt | 16 | 165 | 1 | да | 0 | да | VideoObject ×4 | 1063 | 56 / 12 | нет |
| `/studio/` | en+pt | 37 | 159 | 1 | да | 0 | нет | нет | 1094 | 50 / 13 | нет |
| `/modellab/` | en | 61 | 169 | 1 | да | 0 | да | Dataset | 2420 | 125 / 24 | нет |
| `/dl/` | en | 21 | 79 | 1 | да | 0 | нет | нет | 376 | 10 / 3 | нет |
| `/ativa/` | en (4 языка в HTML) | 51 | 152 | 0 | да | 5 | да | WebSite, MobileApplication, Festival… | 563 | 67 / 10 | да |
| `/ativa/pt/` | pt-PT | 42 | 147 | 0 | да | 5 | да | WebSite, MobileApplication | 184 | 16 / 5 | да |
| `/ativa/ru/` | ru | 42 | 147 | 0 | да | 5 | да | WebSite, MobileApplication | 168 | 17 / 5 | да |
| `/ativa/levada` | en (4 языка) | 34 | 153 | 1 | да | 5 | да | нет | 941 | 25 / 8 | да |
| `/ativa/trail/pr-23-levada-da-azenha` | en | 39 | 145 | 1 | да | 5 | своя | TouristAttraction, BreadcrumbList | 538 | 22 / 7 | да, с URL |
| `/ativa/ru/trail/pr-23-…` | ru | 39 | 148 | 1 | да | 5 | своя | то же | 463 | 24 / 8 | да, с URL |
| `/ativa/madeira_history` | en (4 языка) | 34 | 154 | 1 | да | 0 | да | нет | 11183 | 133 / 44 | да |
| `/ativa/trails/open` | en | 77 | 152 | 1 | да | 0 | да | BreadcrumbList | 523 | 18 / 5 | да |
| `/ativa/race/madeira-island-ultra-trail-2026` | en | 53 | 148 | 1 | да | 0 | да | SportsEvent, BreadcrumbList | 224 | 12 / 4 | да |
| `/bulldozer/` | en | 47 | 148 | 1 | да | 0 | да | WebSite, SearchAction, MobileApplication | 2736 | 152 / 49 | да |
| `/bulldozer/stories/cultural-map/` | en | 56 | 113 | 1 | да | 0 | общая | Article | 346 | 70 / 16 | да |
| `/bulldozer/stories/cultural-dimensions/` | en | 49 | 89 | 1 | да | 0 | общая | Article | 328 | 71 / 16 | да |
| `/bulldozer/country/portugal/` | en | 59 | 124 | 1 | да | 0 | общая | Place | 2444 | 115 / 19 | да |
| `/bulldozer/dataset/whr-happiness/` | en | 56 | 150 | 1 | да | 0 | общая | Dataset, BreadcrumbList (ошибка `//`) | 2292 | 639 / 98 | да |
| `/bulldozer/country/portugal/whr-happiness/` | en | 52 | 140 | 1 | да | 0 | общая | Dataset | 245 | 10 / 3 | нет |
| `/bulldozer/quiz/` | en | 24 | 146 | 1 | да | 0 | общая | нет | 263 | 36 / 12 | да |
| `/alfacat/` | en | 39 | 147 | 1 (внизу) | да | 0 | да | MobileApplication | 1356 | 81 / 18 | да |
| `/alfacat/ticker/NVDA/` | en | 23 | 116 | 1 | да | 0 | своя | нет | 643 | 49 / 14 | да |
| `/alfacat/themes/ai/` | en | 22 | 155 | 1 | да | 0 | общая | нет | 732 | 71 / 17 | да |
| `/alfacat/screener/` | en | 18 | 154 | 1 | да | 0 | общая | нет | 317 | 1024 / 188 | да |
| `/alfacat/glossary/` | en | 18 | 151 | 1 | да | 0 | общая | нет | 920 | 44 / 13 | да |
| `/papagaio/` | en | 52 | 155 | 1 | да | 4 | да | MobileApplication | 781 | 56 / 17 | да |
| `/papagaio/pt/` | pt-PT | 44 | 149 | 1 | да | 4 | да | MobileApplication | 908 | 57 / 18 | да |
| `/papagaio/ru/` | ru | 49 | 152 | 1 | да | 4 | да | MobileApplication | 757 | 61 / 19 | да |
| `/papagaio/dictionary/` | en | 21 | 152 | 1 | да | 4 | общая | нет | 245 | 47 / 15 | да |
| `/papagaio/verbs/` | en | 16 | 146 | 1 | да | 4 | общая | нет | 182 | 43 / 14 | да |
| `/papagaio/madeirense/` | en | 21 | 147 | 1 | да | 4 | общая | нет | 37525 | 1785 / 246 | да |
| `/papagaio/palavra/obrigado/` | en (+ru в тексте) | 53 | 150 | 1 | да | 0 | своя | DefinedTerm, BreadcrumbList | 390 | 50 / 15 | да |
| `/papagaio/palavra/azenha/` | | | | | | | | **404** | | | |
| `/lunario/` | en | 59 | 151 | 1 | **нет** | 0 | **нет** | **нет** | 870 | 14 / 5 | **нет** |
| `/lunario/privacy/` | en | 24 | 97 | 1 | нет | 0 | нет | нет (`noindex`) | 375 | 5 / 2 | нет |
| `/lunario/pt/` | | | | | | | | **404** | | | |

Title и description у всех открытых страниц уникальны. Все `og:image`, которые я запросил (8 штук), отвечают 200.

**Картинки и alt.** На страницах продуктов почти нет `<img>`: единственная картинка это иконка приложения с пустым `alt`. Исключение: история Мадейры, 41 изображение, у 40 содержательный alt, ни у одного нет `width`/`height`. На `/apps/` 11 иконок, все с `alt=""`.

**Редиректы и ошибки.** `www.azenha.ai` → 301 на `azenha.ai`. `/ativa/levada/` и `/ativa/levada.html` → 308 на `/ativa/levada`. `/ativa` → 308 на `/ativa/`. Несуществующие адреса отдают 404 с `noindex`. UTM-параметры в canonical не попадают.

**Ссылки между продуктами.** Главная ссылается на Ativa, BullDozer, AlfaCat, PapaGaio, `/apps/`, `/studio/`, `/modellab/`; на Lunário нет. `/apps/` ссылается на все. Ativa: только `/apps/` и `/studio/`. BullDozer: `/apps/`, с профиля страны на AlfaCat. AlfaCat: `/apps/`, `/studio/`, главная, со страницы тикера на BullDozer. PapaGaio: главная и `/apps/`. Lunário: никуда внутри сайта, кроме своей privacy.

**Сторы.** App Store (витрина США): Madeira Ativa «Levadas, trails and events»; BullDozer Stats «Macro data & polls by country»; AlfaCat Stocks «Portfolio, screener, backtest»; PapaGaio Portugal «Learn European Portuguese»; Lunario Duo «Star atlas & birth chart». У всех 0 оценок и язык EN. У Ativa в листинге есть события приложения. Google Play: Ativa 10+ установок, BullDozer 5+, AlfaCat 10+, PapaGaio 10+; Lunário нет.

**Ссылки на сторы с сайта.** Прямые ссылки на App Store и Google Play есть на всех четырёх старых продуктах, в мобильных баннерах с метками кампаний (`ct=mobile_banner`, `referrer=utm_source%3Dsite`). У Lunário только App Store без меток и APK.
