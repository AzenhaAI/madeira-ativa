# YouTube @azenhaai — длинные видео 16:9: старт

Все цифры ниже взяты из `ativa/levadas.json` (выгрузка от 2026-11-15), `ativa/miut_data.json`
и `bulldozer/src/data/surveys/wvs-*.json`. Тексты для зрителя — на английском, пояснения — на русском.

Файлы в этой папке:

| Файл | Куда |
|---|---|
| `01_avatar_800.png` | Фото профиля канала |
| `02_banner_2560x1440.png` | Баннер канала |
| `02b_banner_safezone_check.png` | Только для проверки: красная рамка 1546×423 (видно на всех устройствах), синяя — на планшете |
| `10_ativa_pr6_profile.png` | Видео 1, экран с профилем высот |
| `11_ativa_pr6_roundtrip.png` | Видео 1, «туда и обратно» |
| `12_ativa_pr6_profile_anim.mp4` | Видео 1, профиль рисуется за 8 с, потом 2 с стоит (1920×1080, 30 fps) |
| `20_thumb_ativa_pr6.jpg` | Обложка видео 1 (фон пока взят из `ativa/hero/day_levada.jpg`, лучше заменить своим кадром с 25 Fontes) |
| `30_bulldozer_cultural_map.png` | Видео 2, карта 63 стран |
| `31_bulldozer_extremes.png` | Видео 2, четыре крайние точки |
| `40_thumb_bulldozer_cultural_map.jpg` | Обложка видео 2 |

Генератор: `../gen.py` (Pillow + ffmpeg). Если данные обновятся, перезапусти его, и графика пересоберётся.

---

## 1. Оформление канала

### Шаги в YouTube Studio (≈30 мин)
1. **Studio → Настройка канала → Брендинг**: загрузи `01_avatar_800.png` как фото профиля, `02_banner_2560x1440.png` как баннер. В превью проверь, что текст не обрезается на телефоне.
2. **Брендинг → Водяной знак**: можно поставить тот же аватар, показ «на протяжении всего видео».
3. **Основные сведения**: имя `Azenha.AI`, псевдоним `@azenhaai`, описание и ссылки (ниже).
4. **Контент → Плейлисты → Новый плейлист** ×4 (ниже). Видимость: «Открытый доступ».
5. **Настройка канала → Макет**: трейлер для новых зрителей поставь, когда выйдет первое видео (видео 1). Разделы: «Плейлист: Madeira Ativa», «Плейлист: BullDozer», «Видео».
6. **Настройки → Канал → Расширенные**: страна — Португалия. **Настройки → Загрузка видео (по умолчанию)**: язык видео English, категория «Образование» (для Ativa потом можно менять на «Путешествия»).

### Описание канала (English)
```
Data stories from Madeira, by Azenha.AI, an analytics studio in Funchal.

• Madeira trails by the numbers: levada codes (PR 1–PR 28), distance, climb and elevation profiles
• The Madeira Island Ultra-Trail (MIUT) through 17 editions of results
• Culture maps and national values: World Values Survey, Hofstede
• European Portuguese vs Brazilian Portuguese

Every figure comes from public, sourced data. New long video every other week.

Apps & site: https://azenha.ai/apps/?utm_source=youtube&utm_medium=social&utm_campaign=profile
```

### Ссылки в шапке канала (Брендинг → Основные сведения → Ссылки)
| Название | URL |
|---|---|
| Azenha.AI apps | https://azenha.ai/apps/?utm_source=youtube&utm_medium=social&utm_campaign=profile |
| Madeira Ativa: trails & races | https://azenha.ai/ativa/?utm_source=youtube&utm_medium=social&utm_campaign=profile |
| BullDozer: world data | https://azenha.ai/bulldozer/?utm_source=youtube&utm_medium=social&utm_campaign=profile |
| PapaGaio: Portuguese | https://azenha.ai/papagaio/?utm_source=youtube&utm_medium=social&utm_campaign=profile |
| AlfaCat | https://azenha.ai/alfacat/?utm_source=youtube&utm_medium=social&utm_campaign=profile |

Первой ставь ссылку на `/apps/`: только она видна рядом с описанием, остальные прячутся за «ещё N ссылок».

### 4 плейлиста
| Название (под поиск) | Описание |
|---|---|
| **Madeira Levadas & Trails, PR by PR (Madeira Ativa)** | Madeira's classified walking trails (PR codes) one at a time: distance, climb, elevation profile, access, current status. Data: azenha.ai/ativa |
| **MIUT & Madeira Trail Running by the Data** | The Madeira Island Ultra-Trail and the island's race calendar, analysed from official results. |
| **Cultural Map & Hofstede Dimensions (BullDozer)** | How to read culture and values dashboards: the Inglehart–Welzel cultural map, Hofstede's cultural dimensions, world data. azenha.ai/bulldozer |
| **European Portuguese vs Brazilian (PapaGaio)** | Learn European Portuguese, the version spoken in Portugal and Madeira, and where it differs from Brazilian. |

У MIUT отдельный плейлист, потому что так его проще найти. AlfaCat-плейлист не заводим, пока нет видео: пустой плейлист выглядит хуже, чем никакого.

---

## 2. Видео 1 — Ativa: PR 6 Levada das 25 Fontes

### Данные (из `levadas.json`)
- Код **PR 6**, статус **open** (по выгрузке IFCN от 15.11.2026, в день записи перепроверь на azenha.ai/ativa/levada)
- В одну сторону **4,3 км**, официально **8,6 км туда-обратно**; сложность **Moderate**, официально **3 h**
- Старт **Rabaçal (ER 105)**, финиш **25 Fontes**. Высота по профилю EU-DEM **1259 → 978 м**; официальные max/min **1288 / 964 м**
- Набор **0 м**, сброс **275 м** в одну сторону, то есть на обратном пути все эти ~275 м нужно подняться
- На маршруте платный вход (`fee: true`; суммы в данных нет, в кадре цену не называем)
- Маркировка **жёлтая**; парковка в **133 м** от старта (бесплатная по OSM); автобусов у обоих концов нет
- По OSM: **39 %** длины — узкая тропа, перила на **4 %**, участок без перил **3 %**, тоннелей нет
- Рядом другие тропы кластера Rabaçal: PR 6.1 Levada do Risco 3,0 км, PR 6.2 Levada do Alecrim 3,5 км, PR 6.3 Vereda da Lagoa do Vento 1,8 км

### Заголовок (≤ 70 символов, ключ в начале)
**`PR6 Levada das 25 Fontes: Full Hike + Elevation Profile (Madeira 2026)`**

Запасные варианты для A/B-теста («Тест и сравнение» в Studio):
- `Levada das 25 Fontes (PR6): The Climb Is on the Way Back`
- `PR6 25 Fontes & Risco from Rabaçal: What to Know Before You Go`

### Обложка
`20_thumb_ativa_pr6.jpg`: плашка «PR 6», крупно «25 FONTES», подпись «the climb is on the way BACK» и мини-профиль с «+275 m». Фон замени своим кадром водопада или левады: слева должно быть темно, справа светло. Слой с текстом пересоберу под твоё фото за минуту.

### Раскадровка (≈10 минут)
| Время | Кадр | Голос (англ., тезисы) | Графика |
|---|---|---|---|
| 0:00–0:30 | Самый красивый кадр: 25 Fontes, вода | «PR 6 is 4.3 km one way and drops 275 m. Which means the hard part is the walk back. Here's the whole trail, with data.» | `12_..._anim.mp4` поверх видео, 50 % |
| 0:30–1:30 | Запись экрана azenha.ai/ativa/levada → карточка PR 6 | Что такое код PR, где смотреть статус (open / partial / closed), откуда данные (IFCN, OSM, EU-DEM) | Обведи статус и код |
| 1:30–2:30 | Парковка ER 105, табличка, касса | Старт Rabaçal, парковка в 133 м, автобусов нет: нужна машина или такси. Вход платный, актуальную цену проверить на месте | Плашка «Start 1259 m · parking 133 m» |
| 2:30–4:00 | Спуск по дороге к домику Rabaçal | Первые ~2,3 км теряем почти всю высоту: от ~1259 до ~984 м | `10_ativa_pr6_profile.png` с маркером «you are here» |
| 4:00–6:00 | Левада, узкие места, перила | Дальше почти ровно. 39 % тропы узкие, перила только на 4 %. Обувь, дождь, кому подходит маршрут | Плашка «39 % narrow · 4 % railing» |
| 6:00–7:30 | 25 Fontes | Сама цель, высота ~978 м. Обещание из интро выполнено | — |
| 7:30–8:30 | Обратный путь, подъём | Тот же профиль, отражённый: все +275 м в конце, закладывай время | `11_ativa_pr6_roundtrip.png` |
| 8:30–9:30 | Экран Ativa: PR 6.1 Risco, 3D-карта map3d | Как совместить с Risco (3,0 км), где смотреть 3D-рельеф | Список PR 6.x |
| 9:30–10:00 | Говорящая голова или кадр левады | CTA: приложение Ativa, следующий выпуск про MIUT | Конечная заставка 20 с: 2 видео + подписка |

### Что снять и сколько это займёт
| Задача | Время |
|---|---|
| Поход с телефоном (горизонтально, 4K/30, по 5–10 с на каждую точку из таблицы, звук воды отдельно) | 4–5 ч вместе с дорогой из Фуншала |
| Запись экрана сайта (OBS или встроенная запись, 1920×1080) | 20 мин |
| Голос за кадром (телефон или петличка, тихая комната, по блокам из таблицы) | 40 мин |
| Монтаж: склейка, наложение 3 график, субтитры автоматом (CapCut / DaVinci Resolve) | 2–3 ч |
| Загрузка, описание, главы, обложка | 30 мин |
| **Итого** | **≈ 1,5 дня** |

Если в поход в ближайшие две недели не выбраться, есть план Б: запись экрана map3d/mapfly (облёт маршрута) плюс свои фото. Это 3–4 часа работы, но смотреть будут хуже.

### Описание (вставить как есть)
```
PR 6 Levada das 25 Fontes in Madeira: the full hike from Rabaçal, with the real elevation profile. It's 4.3 km one way and drops 275 m, so the climb is on the way back.

🗺 PR 6 status, profile & map: https://azenha.ai/ativa/levada?utm_source=youtube&utm_medium=social&utm_campaign=levada
📱 Madeira Ativa for iPhone: https://apps.apple.com/app/id6796836699?pt=129240922&ct=youtube_levada
🤖 Madeira Ativa for Android: https://play.google.com/store/apps/details?id=ai.azenha.ativa&referrer=utm_source%3Dyoutube%26utm_medium%3Dsocial%26utm_campaign%3Dlevada

Chapters
0:00 PR 6 in 30 seconds
0:30 How to read a levada code & trail status
1:30 Start: Rabaçal (ER 105), parking, fee
2:30 The descent to Rabaçal
4:00 Along the levada: narrow sections
6:00 25 Fontes
7:30 The way back: +275 m
8:30 Add PR 6.1 Levada do Risco
9:30 Next: MIUT by the data

Trail facts (data as of Nov 2026)
• Code: PR 6 · Moderate · official time 3 h
• 4.3 km one way / 8.6 km round trip (official)
• Start Rabaçal (ER 105) → end 25 Fontes
• Descent 275 m one way (EU-DEM profile); official altitude 1288 m / 964 m
• Trail fee applies · yellow waymarks · no bus at either end

Always check the current IFCN status before you go. Trails close after storms.

Data: IFCN (status), © OpenStreetMap contributors (trail), EU-DEM via opentopodata (elevation).

#madeira #levada #pr6 #25fontes #madeirahiking
```
Теги (Studio → «Ещё»): `pr6 levada das 25 fontes, levada das 25 fontes, 25 fontes madeira, rabaçal, pr6 madeira, madeira hiking, levada walks madeira, levada do risco`

---

## 3. Видео 2 — BullDozer: как читать культурную карту

### Данные (WVS wave 7, 2017–2022, индексы Welzel 0–1, 63 страны)
- Самая **секулярная**: Czech Republic (0,574); следом South Korea (0,564) и Mongolia (0,544)
- Самая **традиционная**: Egypt (0,174), Jordan (0,175), Ethiopia (0,181)
- Больше всего **self-expression**: Germany (0,676), Netherlands (0,660), UK (0,650)
- Больше всего **survival**: Egypt (0,237), Pakistan (0,254), Libya (0,256)
- Пары для сравнения: USA 0,560 / 0,381 против Japan 0,556 / 0,439 (почти одинаково по X, Япония секулярнее); Russia 0,398 / 0,446 против China 0,392 / 0,401; Brazil 0,466 / 0,349
- **Португалии в этой волне нет.** Скажи об этом в кадре честно: это хороший повод для комментария «где была бы Португалия?»

### Заголовок
**`The Cultural Map of the World, Explained (Inglehart–Welzel, 63 Countries)`**

Запасные варианты:
- `Where Does Your Country Sit on the World Values Map?`
- `How to Read the Inglehart–Welzel Cultural Map (World Values Survey)`

### Обложка
`40_thumb_bulldozer_cultural_map.jpg`: «WHERE DOES YOUR COUNTRY SIT?», плашка «THE CULTURAL MAP», справа точки стран.

### Раскадровка (≈9 минут, только экран и голос)
| Время | Кадр | Голос (тезисы) | Графика |
|---|---|---|---|
| 0:00–0:30 | `30_...png`, медленный зум | «63 countries, two questions about values. Germany, Egypt and the Czech Republic end up in three different corners.» | Карта |
| 0:30–1:30 | Сайт: azenha.ai/bulldozer/stories/cultural-map | Что такое WVS, волна 7, кто такие Inglehart и Welzel | — |
| 1:30–3:00 | Пустые оси, затем точки | Ось X: survival → self-expression. Ось Y: traditional → secular. Что значит 0 и 1 | `30` с подписями осей |
| 3:00–5:00 | Четыре угла | Чехия, Египет, Германия. Египет сразу в двух крайних точках | `31_bulldozer_extremes.png` |
| 5:00–6:30 | Сравнения пар | США против Японии, Россия против Китая, Бразилия | Зум на точки в монтаже |
| 6:30–7:30 | Explore: `/explore/?bx=wvs-secular&by=wvs-emancipative#bivariate` | Как самому найти страну, навести, скачать CSV | Запись экрана |
| 7:30–8:30 | — | Ограничения: это не все страны, Португалии нет, индекс — это среднее, а не конкретный человек | Плашка «63 of ~195 countries» |
| 8:30–9:00 | — | CTA: следующее видео про измерения Hofstede, ссылка на сайт | Конечная заставка |

### Что записать и сколько это займёт
| Задача | Время |
|---|---|
| Запись экрана сайта BullDozer (2–3 дубля) | 30 мин |
| Голос за кадром | 40 мин |
| Монтаж: зумы по PNG, подписи | 2 ч |
| Загрузка и оформление | 30 мин |
| **Итого** | **≈ 4 ч** |

### Описание
```
The Inglehart–Welzel cultural map plots 63 countries from the World Values Survey (wave 7, 2017–2022) on two value dimensions: traditional vs secular, and survival vs self-expression. Here's how to read it, and where the extremes are.

📊 Interactive cultural map: https://azenha.ai/bulldozer/stories/cultural-map?utm_source=youtube&utm_medium=social&utm_campaign=culture
🔍 Explore both dimensions yourself: https://azenha.ai/bulldozer/explore/?bx=wvs-secular&by=wvs-emancipative&utm_source=youtube&utm_medium=social&utm_campaign=culture#bivariate
📱 BullDozer for iPhone: https://apps.apple.com/app/id6797664814?pt=129240922&ct=youtube_culture
🤖 BullDozer for Android: https://play.google.com/store/apps/details?id=ai.azenha.bulldozer&referrer=utm_source%3Dyoutube%26utm_medium%3Dsocial%26utm_campaign%3Dculture

Chapters
0:00 63 countries, two questions
0:30 What the World Values Survey is
1:30 How to read the two axes
3:00 The four extremes
5:00 USA vs Japan, Russia vs China
6:30 Find your own country
7:30 What this map can't tell you
8:30 Next: Hofstede's cultural dimensions

Extremes in WVS wave 7
• Most secular: Czech Republic
• Most traditional & most survival-oriented: Egypt
• Most self-expression: Germany

Source: World Values Survey wave 7, Welzel's SACSECVAL & RESEMAVAL indices (public aggregates).

#culturalmap #worldvaluessurvey #inglehart #hofstede #dataviz
```
Теги: `cultural map, inglehart welzel cultural map, world values survey, cultural map of the world, hofstede cultural dimensions, cultural values by country, how to read a dashboard`

В UTM-ссылке на explore метка стоит перед `#bivariate`: якорь должен идти последним, иначе метка потеряется.

---

## 4. План на 2 месяца (раз в две недели, четверг)

| Дата | Видео | Приложение | Объём работы | Заметки |
|---|---|---|---|---|
| **чт 26 ноя** | PR 6 Levada das 25 Fontes (видео 1) | Ativa | 1,5 дня, нужен поход | Ставь трейлером канала |
| **чт 10 дек** | Cultural Map explained (видео 2) | BullDozer | 4 ч | Только экран |
| **вт 22 дек** (чт 24-го — сочельник) | 10 words that differ: Portugal vs Brazil | PapaGaio | 4–5 ч | Голова в кадре или экран + текст. Нужен список 10 слов: сверю с PapaGaio. Пришли доступ к данным или сам список |
| **чт 7 янв** | MIUT by the data: 141 → 3,300+ runners | Ativa | 5 ч, только графика | Данные ниже. Хорошо выходить к открытию регистрации на MIUT 2027 |
| **чт 21 янв** | Hofstede's cultural dimensions explained | BullDozer | 4 ч | Главный ключ BullDozer в Google. В BullDozer 5 измерений (`hofstede-*.json`), indulgence нет + story `cultural-dimensions` |

Запасная тема, если что-то сорвётся: **PR 1 Vereda do Areeiro → PR 1.2 Pico Ruivo**. Сейчас PR 1 в статусе `partial`, поэтому снимать только после смены статуса на `open`.

### Факты для MIUT-видео (уже из `miut_data.json`)
- 2008: 141 зарегистрирован, 95 финишёров, 9 стран → 2026: 3 300+ / 2 638 / 49 стран; рекорд — 3 415 в 2024
- За все годы 97 стран. Изданий 2010 и 2020 в данных нет
- Доля сходов (DNF / зарегистрированные): 20,6 % в 2008, пик среди массовых лет 14,7 % в 2018, минимум 5,1 % в 2025, 6,8 % в 2026
- 2021 (ноябрь, после COVID): 1 355 участников, финишёров заметно меньше — 749

AlfaCat в эти два месяца не трогаем: для видео нужен реальный пример котировок, а его даёшь ты.

Shorts по тем же темам делает другая сессия. Здесь длинные выпуски дают глубину (полный маршрут, разбор осей), а Shorts могут ссылаться на них через «Связанное видео».
