# Запуск @azenhaai: кит и первые две недели

Дополняет Azenha SMM Desk (статичные посты и ссылки в шапке остаются там). Здесь собрано то, чего в Desk нет: оформление профилей, 4 ролика MIUT и расписание 14 роликов.

## 1. Оформление профилей (`social/out/profile/`)

| Файл | Куда | Безопасная зона |
|---|---|---|
| `avatar_1080.png` | аватар во всех сетях | колесо азеньи по центру, круг не режет |
| `youtube_banner_2560x1440.png` | YouTube → Настроить канал → Брендинг | всё важное в центральных 1546×423 |
| `x_header_1500x500.png` | X → Edit profile → Header | слева внизу свободно под аватар |
| `linkedin_cover_1128x191.png` | LinkedIn Page → Edit → Cover | слева свободно под логотип |
| `facebook_cover_1640x624.png` | Facebook → обложка страницы | мобильный обрезает края, текст в центре |

Колесо — это набросок знака (azenha = водяная мельница), а не утверждённый логотип. Если у студии есть свой знак, пришлите его: пересоберу все файлы.

**Тексты профилей** (английский; в скобках лимит):

- **TikTok** (80): `Madeira trails, races & Portuguese words — in data. From Funchal 🇵🇹`
- **Instagram @azenhaai** (150): `Data studio from Funchal, Madeira 🌿 Trails, MIUT numbers, European Portuguese. Apps: Madeira Ativa · PapaGaio · BullDozer · AlfaCat ↓`
- **YouTube** (описание канала): `Azenha.AI is a small data studio in Funchal, Madeira. Short videos from our apps: guess-the-levada, MIUT in numbers, European vs Brazilian Portuguese, world data. azenha.ai`
- **X** (160): `Data studio from Funchal, Madeira. We turn public data into apps: Madeira Ativa, PapaGaio, BullDozer, AlfaCat. Every number sourced.`
- **LinkedIn tagline** (120): `Analytics studio in Funchal, Madeira — we turn public and private data into apps people actually open.`
- **Facebook intro** (101): `Data studio from Funchal, Madeira. Trails, races, Portuguese and world data, made into free apps.`

## 2. MIUT в одной цифре (4 ролика по 13 с, `social/out/miut_*.mp4`)

На экране большая цифра всегда равна значению того года, столбик которого сейчас растёт. Под конец ролик останавливается на ключевом годе. Источник — `ativa/miut_data.json` и `ativa/dnf_by_race.json`. Обложки ответа не скрывают: в этом формате нет загадки, сама цифра служит крючком.

### miut_01_growth — 141 → 3,282
```
141 runners in 2008. 3,282 in 2026. 📈
MIUT grew 23× — every edition in one chart.
Every edition, every number: link in bio
#MIUT #madeira #trailrunning #ultratrail #madeiraisland
```

### miut_02_women — 11% → 33%
```
In 2008, 11% of MIUT runners were women. In 2026: 33% — 1,074 women.
Every edition, every number: link in bio
#MIUT #womenintrail #trailrunning #madeira #ultrarunning
```

### miut_03_dnf — 37%
```
37% didn't finish. MIUT 2018, the 100+ km race: 287 of 783 starters. The toughest year on record. 😮‍💨
Were you there?
#MIUT #DNF #ultratrail #madeira #trailrunning
```

### miut_04_countries — 97
```
97 countries have sent runners to MIUT since 2008. 49 on the 2026 start list alone. 🌍
Which country are you from?
#MIUT #madeira #trailrunning #ultratrail #runningcommunity
```

Цифры я сверил с данными: 3 282 / 141 = 23,3; 1 074 / 3 282 = 32,7%; 16 / 141 = 11,3%; 2018 — 36,7% (287 из 783). 97 — это объединение стран за все годы.

Код PR в эти подписи не нужен: здесь поисковые слова — «MIUT» и «Madeira ultra trail».

## 3. Расписание: 14 роликов, по одному в день

Публикуйте около 19:00 по Мадейре. Сначала TikTok, через 0–24 ч тот же файл в Reels и Shorts (см. posting_guide.md). Подписи левад и PapaGaio лежат в captions.md.

| Дата | Ролик | Ссылка в шапке TikTok |
|---|---|---|
| Пн 30.11 | levada_01_pr6 | ativa · `utm_campaign=levada` |
| Вт 01.12 | miut_01_growth | ativa · `miut` |
| Ср 02.12 | levada_02_pr1 | ativa · `levada` |
| Чт 03.12 | miut_02_women | ativa · `miut` |
| Пт 04.12 | levada_03_pr9 | ativa · `levada` |
| Сб 05.12 | miut_03_dnf | ativa · `miut` |
| Вс 06.12 | levada_04_pr8 | ativa · `levada` |
| Пн 07.12 | papagaio_01_train | **papagaio** · `portuguese` |
| Вт 08.12 | papagaio_02_bus | papagaio · `portuguese` |
| Ср 09.12 | papagaio_03_mobile-phone | papagaio · `portuguese` |
| Чт 10.12 | papagaio_04_breakfast | papagaio · `portuguese` |
| Пт 11.12 | levada_05_pr1-2 | **ativa** · `levada` |
| Сб 12.12 | miut_04_countries | ativa · `miut` |
| Вс 13.12 | levada_06_pr1-1 | ativa · `levada` |

**Шаблоны ссылок в шапке:**
- `https://azenha.ai/ativa/?utm_source=tiktok&utm_medium=social&utm_campaign=<тема>`
- `https://azenha.ai/papagaio/?utm_source=tiktok&utm_medium=social&utm_campaign=portuguese`

Менять `campaign` каждый день не обязательно. Минимум такой: `levada` в первую неделю, `portuguese` с 7 по 10 декабря, `levada` с 11 декабря. Дробные метки (`miut`) просто точнее покажут, какая тема приводит людей.

**Закрепить в TikTok** (3 ролика вверху профиля): levada_01_pr6, miut_01_growth, papagaio_01_train. Последний закрепите, когда он выйдет.

**Первый день, до первого ролика:**
1. Поставить аватар, обложки и тексты профилей из п. 1.
2. Поставить ссылки в шапке из Desk; для TikTok — ссылку на тему недели.
3. В указателях @azenha.ai (Instagram и TikTok) поставить аватар и текст `Main account → @azenhaai`.
4. В YouTube создать плейлисты «Guess the Levada», «MIUT in one number» и «Portugal vs Brazil».
