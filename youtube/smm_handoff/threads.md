# SMM Threads (новая ветка)

**Зачем канал.** Threads — текстовая «разговорная» пара к Instagram @azenha.ai: вопросы, опросы, квизы и короткие вертикальные ролики. Охват здесь дают ответы, а не ссылки, поэтому каждый пост заканчивается вопросом.

**Продукты:**
- **подходят:** PapaGaio (слова Португалия/Бразилия), BullDozer (квизы «угадай страну», опросы), Madeira Ativa (статус троп, PR 23), студия Azenha.AI;
- **ограниченно:** AlfaCat — не чаще одного поста в две недели, всегда с «Not investment advice», без опросов «купить/продать»;
- **пока нет:** Lunario Duo — в репозитории нет ни одного файла; пост-заготовка ниже держится до запуска.

## Форматы и лимиты (проверено 1.12.2026)

| Что | Лимит | Источник |
|---|---|---|
| Текст | 500 знаков (эмодзи считаются по байтам UTF-8); вложение-текст до 10 000 знаков | документация Meta Threads API |
| Видео | до 5:00 (300 с), до 1 ГБ, MP4/MOV, рекомендуется 9:16 | там же |
| Фото | JPEG/PNG до 8 МБ; карусель 2–20 элементов | там же |
| Ссылки | кликабельны; не больше 5 ссылок в посте (с 22.12.2025); карточка-превью только у поста без медиа | там же |
| Опрос | 2–4 варианта, до 25 знаков каждый, только в посте без медиа | там же |
| Тема (topic tag) | одна на пост, 1–50 знаков | там же |
| ИИ-метка | «AI info»: Meta может требовать её для фотореалистичного видео и реалистичного звука, созданных или изменённых ИИ | справка Meta |

**Не подтверждено:** длительность опроса (сторонние источники: 24 часа, без выбора); где именно в композере Threads включается ИИ-метка; работает ли сейчас встроенный планировщик (появился в январе 2025).

**Что не помещается в 5:00:** `alfacat_nvidia_case_file` (5:19), `ativa_pr23_levada_da_azenha_slow_walk` (5:04), `bulldozer_cultural_map` (9:20) — только ссылкой на YouTube. Видео стартует без звука: для роликов с голосом берём версии со вшитыми субтитрами (`*_en.mp4`, `*_en_subs.mp4`).

## Календарь на 4 недели (ср 2.12 – вт 29.12)

Ролики — на следующий день после YouTube, 12:00 (в один день с Reels). Ссылка на длинный ролик — в день выхода, 19:30. Время — предположение, поправить по Insights.

| Дата | Файл | На YouTube с | ИИ | Заметка |
|---|---|---|---|---|
| Ср 2.12 | `ready/shorts_9x16/bulldozer_guess_country_prt_1080x1920.mp4` | 30.11 | нет | старт аккаунта; только если Short уже вышел |
| Чт 3.12 | `ready/shorts_9x16/papagaio_coffee_1080x1920.mp4` | 2.12 | нет | вопрос про кофе |
| Пт 4.12 | текст + `30_bulldozer_cultural_map.png` + ссылка на YouTube | 1.12 | нет | «Где была бы Португалия?» |
| Вс 6.12 | `ready/shorts_9x16/papagaio_comboio_1080x1920.mp4` | 5.12 | нет | |
| Вт 8.12, 19:30 | опрос (текст) + ссылка на `bulldozer_chimp_quiz` на YouTube | 8.12 | нет | «Beat the chimp» |
| Чт 10.12 | `ativa_levada_walk/levada_facts_walk_en_1080x1920.mp4` | 9.12 | нет | утром проверить статус PR 10; участок не называть |
| Пт 11.12 | `ready/shorts_9x16/papagaio_quiz_1080x1920.mp4` | 10.12 | нет | просить счёт в ответах |
| Сб 12.12 | `video_madeira_docs/ativa_how_levadas_were_built_1920x1080_en_subs.mp4` | 11.12 | нет | 2:49, помещается |
| Пн 14.12 | `ready/shorts_9x16/azenha_studio_reel_1080x1920.mp4` | 13.12 | нет | закрепить в профиле |
| Ср 16.12 | `app_videos/papagaio/papagaio_day_in_madeira_1920x1080_en.mp4` | 15.12 | нет | 4:31, помещается |
| Чт 17.12 | `ready/shorts_9x16/ativa_guess_PR10_1080x1920.mp4` | 16.12 | **да** | проверить «закрыта» и «15 из 44» |
| Пт 18.12 | `ready/shorts_9x16/alfacat_guess_stock_1080x1920.mp4` | 17.12 | нет | **только пересобранный файл**; «Not investment advice» |
| Вс 20.12 | `ativa_pr23_levada_da_azenha/pr23_what_is_this_stone_en_1080x1920.mp4` | 19.12 | нет | квиз про жёрнов |
| Пн 21.12 | `ready/shorts_9x16/ativa_guess_PR9_1080x1920.mp4` | 20.12 | **да** | проверить, что PR 9 открыт |
| Вт 22.12 | `ativa_pr23_levada_da_azenha/pr23_levada_da_azenha_facts_walk_en_1080x1920.mp4` | 21.12 | нет | проверить статус PR 23; есть версия `_pt_` |
| Сб 26.12 | `ativa_levada_walk/ativa_madeira_levada_slow_walk_stories_1920x1080.mp4` | 25.12 | нет | 4:28, помещается; проверить статус PR 10 |
| Пн 28.12 | `ativa_pr23_levada_da_azenha/azenha_studio_why_the_name_en_1080x1920.mp4` | 27.12 | нет | новый закреп |
| Вт 29.12, 19:30 | текст + ссылка на слоу-ТВ PR 23 на YouTube | 29.12 | нет | ролик 5:04 — нативно не помещается |

После окна: сб 2.1 → вс 3.1 `ativa_pr23_levada_da_azenha/pr23_guess_the_trail_en_1080x1920.mp4`.

## Готовые посты

**1. PapaGaio (к `papagaio_coffee`)**
```
Bica, cimbalino, chinesa. Three words, one coffee counter, depending on where in Portugal you're standing.
Which one do you say? PapaGaio teaches the Portuguese of Portugal and Madeira: azenha.ai/papagaio
```
PT: `Bica, cimbalino, chinesa. Três palavras ao mesmo balcão, conforme o sítio do país. Qual é a tua? azenha.ai/papagaio`

**2. BullDozer, опрос (вт 8.12)**
```
A chimp picking at random scores about 12 out of 50 on our country quiz. I scored 10. What did you get?
```
Варианты: `Under 12` · `12–25` · `26–40` · `41–50`. Ссылку на ролик — ответом под постом.

**3. BullDozer (Cultural Map)**
```
63 countries, two questions about values. Portugal isn't in World Values Survey wave 7, so it's missing from the map. Where would you put it? Guess both axes, 0 to 1.
Source: World Values Survey wave 7.
```

**4. Madeira Ativa (к `levada_facts_walk`)**
```
We walked three kilometres beside a levada to reach PR 10, Levada do Furado. Tape across the bridge: closed. Madeira Ativa already listed it.
Have you ever walked to a closed trail? Check the status first: azenha.ai/ativa
```
PT: `Andámos três quilómetros até ao PR 10, Levada do Furado. Fita na ponte: fechado. A Madeira Ativa já o indicava. Vê o estado antes de ir: azenha.ai/ativa`

**5. Madeira Ativa, PR 23**
```
PR 23 Levada da Azenha, Caniço: 1.3 km, about 20 minutes, six points of interest, buses 110, 113 and 155 near the start, no entry fee. Madeira's easiest history lesson?
Today's status: azenha.ai/ativa
```

**6. Студия (к `azenha_studio_why_the_name`)**
```
Why Azenha? It's a water mill, and a levada in Caniço is named after one: PR 23, Levada da Azenha. An azenha takes a flow and turns it into something useful. We do the same with data. Apps and AI analytics, from Funchal.
```
PT: `Porquê Azenha? É um moinho de água, e deu o nome a uma levada no Caniço. A azenha pega num caudal e transforma-o em algo útil. Fazemos o mesmo com os dados.`

**7. AlfaCat (не чаще раза в две недели)**
```
I asked a cat if I should buy Nvidia. It refused to answer. AlfaCat shows end-of-day closes, charts and filings, and never tells you what to do.
Not investment advice. Data as of 27 Nov 2026. azenha.ai/alfacat
```

**8. Lunario Duo — держать до запуска**
```
Lunario Duo: a star atlas and a birth chart in one almanac. It works with no signal, needs no account, and makes no network requests.
```
Цифр в посте нет намеренно: в README проекта их нет, брать только со страницы azenha.ai/lunario.

## Правила
- **ИИ-метка** «AI info» — на роликах с «да» в календаре; дополнительно в тексте: `AI-generated scene`.
- **AlfaCat:** в каждом посте «Not investment advice» и дата данных.
- **Левада от 9.12:** участок не называем, старт и маршрут не описываем. Называем только PR 10 и PR 23.
- **PR 9, PR 10, PR 23:** утром в день поста проверить статус в Madeira Ativa; если изменился, пост не выходит.
- **Цифры** только из роликов и README. Число индикаторов BullDozer не пишем: в задании 291, на сайте 1.12.2026 — «304 public, parsed datasets».
- Раньше даты YouTube ничего не публикуем.

## Что измерять
- просмотры поста и ролика;
- ответы на пост (главная метрика);
- подписчики;
- клики по ссылкам на azenha.ai (метка `utm_source=threads`).

**Цель на первый месяц (предположение, базы нет):** 150–400 подписчиков, в среднем 5–15 ответов на пост, 100–300 переходов на сайт.
