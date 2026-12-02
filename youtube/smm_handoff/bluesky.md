# SMM Bluesky (новая ветка)

**Зачем канал.** Bluesky — небольшая, но плотная аудитория дата-журналистов, исследователей, картографов и разработчиков. Здесь ценят источники и открытые данные, ссылки не режутся алгоритмом. Для студии это площадка репутации, а не охвата.

**Продукты:**
- **подходят:** BullDozer (Cultural Map, источники у каждой цифры), студия Azenha.AI, Madeira Ativa (данные о тропах, OpenStreetMap), PapaGaio (лингвистика);
- **осторожно:** AlfaCat — редко, только с «Not investment advice»;
- **хорошо подойдёт позже:** Lunario Duo (офлайн, без аккаунта и сетевых запросов) — после запуска; файлов в репозитории пока нет.

**Сразу сделать:** хэндл `@azenha.ai` через собственный домен (DNS-запись) — это и есть верификация.

## Форматы и лимиты (проверено 1.12.2026)

| Что | Лимит | Источник |
|---|---|---|
| Текст | 300 знаков | несколько справочников, совпадают |
| Видео | до 10 минут и 300 МБ (с августа 2026; раньше 3 мин и 100 МБ) | Engadget, 26.08.2026, со слов Bluesky |
| Видео в сутки | 25 роликов или 10 ГБ | анонс Bluesky 2024; в 2026 не менялось |
| Субтитры к видео | файлы VTT, до 20 штук | сторонние справочники |
| Фото | до 2 МБ на файл (с апреля 2026) | TechCrunch |
| Черновики | есть с февраля 2026 | TechCrunch |
| Ссылки в профиле | закреплённые Profile Links (с 22.10.2026) | блог Bluesky |
| Опросы | нативных нет | анонсов не найдено |
| ИИ-метка | специальной нет; самометки есть только для «взрослого» контента | документация Bluesky |

**Не подтверждено:** число фото в посте (4 по старым справочникам, 10 по одному сообщению о версии 1.123); нужна ли подтверждённая почта для загрузки видео; можно ли совмещать видео и карточку ссылки (по устройству протокола — нет: в посте либо медиа, либо карточка; ссылка в тексте остаётся кликабельной). У репозитория нет файлов `.vtt`, только `.srt`: конвертацию заказать в Video Generation.

**Все ролики репозитория проходят по длине и весу**, включая Cultural Map (9:20, 16,7 МБ). Ролики с голосом — версии со вшитыми субтитрами.

## Календарь на 4 недели (ср 2.12 – вт 29.12)

3–4 поста в неделю, 15:00 по Лиссабону (утро в США; время — предположение). Всегда не раньше даты YouTube.

| Дата | Файл | На YouTube с | ИИ | Заметка |
|---|---|---|---|---|
| Ср 2.12 | `video_cultural_map/bulldozer_cultural_map_1920x1080.mp4` | 1.12 | нет | целиком; источник в тексте; только если ролик вышел |
| Чт 3.12 | `ready/shorts_9x16/bulldozer_guess_country_prt_1080x1920.mp4` | 30.11 | нет | квиз, ответы в реплаях |
| Сб 5.12 | `ready/shorts_9x16/papagaio_coffee_1080x1920.mp4` | 2.12 | нет | |
| Вт 8.12 | `ready/shorts_9x16/bulldozer_guess_country_1080x1920.mp4` | 7.12 | нет | Финляндия |
| Ср 9.12 | `app_videos/bulldozer/bulldozer_chimp_quiz_1920x1080_en.mp4` | 8.12 | нет | 4:50 |
| Чт 10.12 | `ativa_levada_walk/levada_facts_walk_en_1080x1920.mp4` | 9.12 | нет | утром статус PR 10; участок не называть |
| Сб 12.12 | `video_madeira_docs/ativa_how_levadas_were_built_1920x1080_en_subs.mp4` | 11.12 | нет | «Routes © OpenStreetMap contributors» |
| Пн 14.12 | `ready/shorts_9x16/azenha_studio_reel_1080x1920.mp4` | 13.12 | нет | закрепить |
| Ср 16.12 | `app_videos/papagaio/papagaio_day_in_madeira_1920x1080_en.mp4` | 15.12 | нет | |
| Пт 18.12 | `ready/shorts_9x16/papagaio_quiz_1080x1920.mp4` | 10.12 | нет | «Portugal or Brazil?» |
| Сб 19.12 | `video_madeira_docs/azenha_water_mills_of_madeira_1920x1080_en_subs.mp4` | 18.12 | нет | в тексте: «Photo: Bene Riobó, CC BY-SA 4.0» |
| Пн 21.12 | `ativa_pr23_levada_da_azenha/pr23_what_is_this_stone_en_1080x1920.mp4` | 19.12 | нет | квиз про жёрнов |
| Ср 23.12 | `ativa_pr23_levada_da_azenha/pr23_levada_da_azenha_facts_walk_en_1080x1920.mp4` | 21.12 | нет | статус PR 23 |
| Сб 26.12 | `ativa_levada_walk/ativa_madeira_levada_slow_walk_stories_1920x1080.mp4` | 25.12 | нет | статус PR 10 |
| Пн 28.12 | `ativa_pr23_levada_da_azenha/azenha_studio_why_the_name_en_1080x1920.mp4` | 27.12 | нет | новый закреп |
| Вт 29.12, 19:30 | `ativa_pr23_levada_da_azenha/ativa_pr23_levada_da_azenha_slow_walk_1920x1080.mp4` | 29.12 | нет | 5:04; статус PR 23 |

Ролики с ИИ-сценами (`*_tour_short`, `ativa_guess_PR9/PR10`) и оба ролика AlfaCat в этот месяц на Bluesky не ставим: аудитория плохо принимает генерацию и финансовый контент. После окна: 2.1 `pr23_guess_the_trail_en_1080x1920.mp4`.

## Готовые посты (до 300 знаков)

**1. BullDozer, Cultural Map**
```
The Inglehart–Welzel cultural map: 63 countries from World Values Survey wave 7 (2017–2022) on two axes. Most secular: Czech Republic. Most self-expression: Germany. Egypt sits at two extremes at once.
Interactive: azenha.ai/bulldozer/stories/cultural-map
```

**2. BullDozer, квиз вместо опроса**
```
Guess the country from where it ranks:
• life expectancy #29 of 216
• broadband #10 of 151
• Global Peace Index #7 of 160
• renewable electricity 85.2%
Reply before you watch.
Data: World Bank, IEP, Our World in Data, via BullDozer.
```

**3. Madeira Ativa**
```
Madeira has more than 3,000 km of levadas, cut by hand from the 1460s. Of the 44 official walking routes, 16 follow one. They close after storms, so check the status on the day: azenha.ai/ativa
Routes © OpenStreetMap contributors.
```

**4. Madeira Ativa, PR 23**
```
PR 23 Levada da Azenha, Caniço, Madeira: 1.3 km, 20 minutes, from 271 to 304 m. A stone washhouse, a channel cut into volcanic rock, a stone arch bridge and the ruins of a water mill.
Today's status: azenha.ai/ativa
```
PT: `PR 23 Levada da Azenha, Caniço: 1,3 km, 20 minutos. Um lavadouro de pedra, um canal aberto na rocha vulcânica e as ruínas de uma azenha. Estado de hoje: azenha.ai/ativa`

**5. PapaGaio**
```
Portugal says comboio, autocarro, telemóvel. Brazil says trem, ônibus, celular. Many translators default to Brazilian. PapaGaio answers only in European Portuguese and flags the Brazilian word next to it. Free, no account: azenha.ai/papagaio
```

**6. Студия**
```
We're Azenha.AI, a small analytics studio in Funchal, Madeira. Named after the Levada da Azenha (PR 23, Caniço): an azenha takes a flow and turns it into something useful. We do the same with data.
azenha.ai
```
PT: `Somos a Azenha.AI, um estúdio de analítica no Funchal. A azenha pega num caudal e transforma-o em algo útil. Fazemos o mesmo com os dados.`

**7. Lunario Duo — держать до запуска**
```
Lunario Duo: star atlas and birth chart in one offline almanac. No account, no signal needed, no network requests.
```

## Правила
- **ИИ-метка:** своей метки у Bluesky нет. Если ролик с «да» всё же ставится, в тексте и в alt пишем `AI-generated scene`.
- **Alt-текст** у каждого фото и ролика, **источник данных** в каждом посте с цифрой.
- **AlfaCat:** только с «Not investment advice. Data as of 27 Nov 2026».
- **Левада от 9.12** без названия и без маршрута; называем только PR 10 и PR 23.
- **PR 9, PR 10, PR 23:** статус проверяется утром в день поста.
- Раньше даты YouTube не публикуем; число индикаторов BullDozer не пишем, пока не сверено (291 в задании, 304 на сайте).

## Что измерять
- подписчики;
- репосты и цитаты (здесь важнее лайков);
- ответы на квизы;
- переходы на azenha.ai (`utm_source=bluesky`).

**Цель на первый месяц (предположение):** 80–250 подписчиков, 3–10 репостов на лучший пост недели, 50–200 переходов.
