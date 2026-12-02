# SMM WhatsApp: Channels и Status (новая ветка)

**Зачем канал.** На Мадейре и в Португалии WhatsApp — основной мессенджер, им пользуются и местные, и приезжие. Channel — односторонняя лента «что сегодня с тропами и что нового»; Status — суточный повтор лучшего поста для тех, у кого сохранён номер студии.

**Продукты:**
- **основной:** Madeira Ativa (статус троп, события, PR 23);
- **подходят:** PapaGaio (слово недели), студия Azenha.AI;
- **раз в неделю:** BullDozer — только квиз-опрос;
- **не публикуем:** AlfaCat. Личный мессенджер плюс рыночные цифры читаются как рассылка «сигналов», дисклеймер это не лечит. Если владелец всё же решит — только ссылка на YouTube с «Not investment advice»;
- **позже:** Lunario Duo, после запуска; файлов в репозитории нет.

Один канал на студию, два языка в одном посте: английский, ниже португальский. Отдельный канал Madeira Ativa на португальском — когда наберётся аудитория.

## Форматы и лимиты (проверено 1.12.2026)

| Что | Данные | Источник |
|---|---|---|
| Channel | односторонняя лента во вкладке Updates; подписчики ставят реакции и голосуют в опросах, отвечать не могут | справка WhatsApp |
| Что можно постить | текст, ссылки, фото, видео, голосовые, опросы | справка и блог WhatsApp |
| Админы | владелец + до 16 приглашённых | справка WhatsApp |
| Ссылка и QR | есть у каждого канала; можно делиться в чатах, Status и других приложениях | справка WhatsApp |
| Метрики | доступны админам в самом канале | справка WhatsApp |
| Верификация | «isn't publicly available yet» | справка WhatsApp |
| Приватность | подписчики не видят друг друга и номера телефонов | справка WhatsApp |
| Status | исчезает через 24 часа | условия WhatsApp |
| Реклама | в Status и Channels есть платные размещения и продвигаемые каналы | условия WhatsApp, 2025 |
| ИИ-метка | нет; правила каналов об ИИ не говорят | Channels Guidelines |

**Не подтверждено:**
- срок хранения постов канала (при запуске в 2023 — 30 дней; действует ли сейчас, не нашёл);
- длина видео в Status: 60 с, расширение до 90 с раскатывается с апреля 2025, официального подтверждения нет. Берём ролики до 60 с;
- предел размера и длины видео в канале. Исторический общий лимит медиа — 16 МБ; свежие сторонние данные называют 64–100 МБ для чатов. Проверить первым же постом;
- число вариантов в опросе канала;
- нужен ли WhatsApp Business для канала (сторонние гиды советуют его; заводить на отдельный номер студии).

**Что из репозитория проходит наверняка (до 16 МБ, до 60 с):** все короткие ролики из `ready/shorts_9x16/`. **Под вопросом:** ролики левады и PR 23 (19,6–64,5 МБ; `pr23_levada_da_azenha_facts_walk` ещё и 66 с). Для них запасной вариант — обложка `cover_*.jpg` из той же папки плюс ссылка на YouTube, или заказать в Video Generation лёгкую версию.

## Календарь на 4 недели (ср 2.12 – вт 29.12)

Channel: 3–4 поста в неделю, 9:00 (до выхода на тропу; время — предположение). Status: повтор того же поста в тот же день. Правила каналов просят не слать слишком много обновлений. Всё — на следующий день после YouTube или позже.

| Дата | Файл | На YouTube с | ИИ | Заметка |
|---|---|---|---|---|
| Ср 2.12 | текст-приветствие + `ready/youtube_16x9/azenha_youtube_intro_cover_apps_1280x720.jpg` | — | нет | открытие канала; ссылку и QR поставить в Instagram и на сайт |
| Чт 3.12 | `ready/shorts_9x16/papagaio_coffee_1080x1920.mp4` | 2.12 | нет | слово недели |
| Пт 4.12 | `ready/shorts_9x16/ativa_tour_short_1080x1920.mp4` | 3.12 | **да** | в тексте `AI-generated scene`; план на выходные |
| Вс 6.12 | `ready/shorts_9x16/papagaio_comboio_1080x1920.mp4` | 5.12 | нет | |
| Вт 8.12 | `ready/shorts_9x16/bulldozer_guess_country_1080x1920.mp4` + опрос | 7.12 | нет | квиз недели (Финляндия) |
| Чт 10.12 | `ativa_levada_walk/cover_facts_walk_en.jpg` + ссылка на Short | 9.12 | нет | статус PR 10 утром; участок не называть |
| Пт 11.12 | `ready/shorts_9x16/papagaio_quiz_1080x1920.mp4` | 10.12 | нет | |
| Сб 12.12 | ссылка на `ativa_how_levadas_were_built` на YouTube + `video_madeira_docs/thumb_levadas_1280x720.jpg` | 11.12 | нет | чтение на выходные |
| Пн 14.12 | `ready/shorts_9x16/azenha_studio_reel_1080x1920.mp4` | 13.12 | нет | |
| Ср 16.12 | ссылка на `papagaio_day_in_madeira` (в описании канала отметить дубляж PT) | 15.12 | нет | |
| Чт 17.12 | `ready/shorts_9x16/ativa_guess_PR10_1080x1920.mp4` + статус дня | 16.12 | **да** | проверить «закрыта» и «15 из 44» |
| Сб 19.12 | ссылка на `azenha_water_mills_of_madeira` + `video_madeira_docs/thumb_mills_1280x720.jpg` | 18.12 | нет | автор фото в тексте |
| Вс 20.12 | `ativa_pr23_levada_da_azenha/cover_quiz_stone_en.jpg` + опрос «What is this stone?» + ссылка | 19.12 | нет | |
| Пн 21.12 | `ready/shorts_9x16/ativa_guess_PR9_1080x1920.mp4` | 20.12 | **да** | проверить, что PR 9 открыт |
| Вт 22.12 | `ativa_pr23_levada_da_azenha/cover_facts_walk_pt.jpg` + ссылка на Short | 21.12 | нет | статус PR 23; прогулка на праздники |
| Ср 23.12 | ссылка на `ativa_sport_and_outdoors` + `video_madeira_docs/thumb_sport_1280x720.jpg` | 22.12 | нет | |
| Сб 26.12 | ссылка на слоу-ТВ левады + `ativa_levada_walk/thumb_slow_walk_stories_1280x720.jpg` | 25.12 | нет | статус PR 10 |
| Пн 28.12 | `ativa_pr23_levada_da_azenha/cover_studio_pt.jpg` + ссылка на Short «Why we are called Azenha» | 27.12 | нет | |

Слоу-ТВ PR 23 (29.12, 19:00) — в канал ср 30.12, уже за окном. Ролик студии `azenha_studio_reel` раньше 13.12 не ставим, поэтому канал открывается картинкой.

## Готовые посты

**1. Студия, открытие канала**
```
Olá from Funchal! This is Azenha.AI, a small analytics studio in Madeira. Here: today's trail status, a Portuguese word a week, and one quiz.
We're named after the Levada da Azenha in Caniço: an azenha takes a flow and turns it into something useful. We do the same with data.
```
PT: `Olá do Funchal! Somos a Azenha.AI, um estúdio de analítica na Madeira. Aqui: o estado dos percursos, uma palavra por semana e um quiz. A azenha pega num caudal e transforma-o em algo útil. Fazemos o mesmo com os dados.`

**2. Madeira Ativa, статус (шаблон; заполнять по приложению в день поста)**
```
🥾 Before you go: PR 10 Levada do Furado is CLOSED today (checked <date>, Madeira Ativa). Closures follow storms and landslides and change without much warning.
All 44 official trails: azenha.ai/ativa
```
PT: `🥾 Antes de ir: o PR 10 Levada do Furado está FECHADO hoje (visto a <data>, Madeira Ativa). Os 44 percursos oficiais: azenha.ai/ativa`

**3. Madeira Ativa, PR 23**
```
A walk for the holidays: PR 23 Levada da Azenha, Caniço. 1.3 km, about 20 minutes. Buses 110, 113 and 155 stop near the start, no entry fee. Look for the millstones on the path.
Check today's status: azenha.ai/ativa
```
PT: `Um passeio para as festas: PR 23 Levada da Azenha, Caniço. 1,3 km, cerca de 20 minutos. Autocarros 110, 113 e 155 perto do início, sem taxa. As mós ainda estão na vereda. Estado de hoje: azenha.ai/ativa`

**4. PapaGaio, слово недели**
```
Word of the week: comboio 🚆 That's a train in Portugal. In Brazil it's a trem. PapaGaio speaks only the Portuguese of Portugal and Madeira, and it's free: azenha.ai/papagaio
```
PT: `Palavra da semana: comboio 🚆 No Brasil diz-se trem. O PapaGaio só fala o português de Portugal e da Madeira: azenha.ai/papagaio`

**5. BullDozer, опрос-квиз**
Вопрос: `One number, one country. Number one in this year's World Happiness Report?` Варианты: `Finland` · `Denmark` · `Portugal` · `Switzerland`.
Через сутки: `It's Finland. More quizzes: azenha.ai/bulldozer`

**6. Опрос к PR 23**
Вопрос: `What is this stone doing on a Madeira trail?` Варианты: `A millstone` · `A boundary mark` · `A well cover`.
Через сутки: `A millstone from the azenha, the water mill the Levada da Azenha is named after.`

**7. Lunario Duo — держать до запуска**
```
New from the studio: Lunario Duo, a star atlas and birth chart that works with no signal. Good for a night above the clouds.
```

## Правила
- **ИИ-метка:** в WhatsApp её нет. У роликов с «да» первой строкой текста: `AI-generated scene`.
- **AlfaCat:** не публикуем; при исключении — «Not investment advice».
- **Левада от 9.12:** участок не называем, геометку и маршрут не даём.
- **PR 9, PR 10, PR 23:** статус проверяем утром в день поста; шаблон №2 без проверки не выходит.
- **Подписка только добровольная:** никого не добавляем, номера клиентов не собираем.
- Раньше даты YouTube не публикуем; цифры только из роликов и README.

## Что измерять
- подписчики канала;
- просмотры и реакции на пост (метрики канала);
- голоса в опросах;
- переходы на azenha.ai/ativa (`utm_source=whatsapp`).

**Цель на первый месяц (предположение):** 50–200 подписчиков, 20–80 голосов в лучшем опросе, 100–400 переходов.
