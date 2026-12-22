# Что, куда и когда загружать

Все файлы лежат в ветке `youtube-cultural-map-video`, в папке `youtube/`. Пока ничего не опубликовано.
Каждый ролик загружается в YouTube Studio заранее: «Видимость → Запланировать», дата и время выбираются там же. Время везде указано по Лиссабону и Мадейре; лучшее окно для выхода — 18:00–20:00.
Названия ниже даны как черновые. Финальные описания и хэштеги готовятся в SMM-сессиях.

---

## 0. Один раз перед стартом (настройка канала)

| Что | Файл | Куда в Studio |
|---|---|---|
| Трейлер канала | `ready/youtube_16x9/azenha_youtube_intro_site_1920x1080.mp4` (13 с, **без ИИ**). Есть вариант `azenha_youtube_intro_rodizio_1920x1080.mp4` (16 с), но ему **нужна ИИ-метка**. | Загрузить с доступом «По ссылке», затем «Настройка канала → Макет → Трейлер для новых зрителей» |
| Баннер и обложка-превью | `ready/youtube_16x9/azenha_youtube_intro_cover_apps_1280x720.jpg` (или `_logo`) | Обложка трейлера. Для баннера канала нужен файл 2560×1440; скажите, и я его сделаю. |
| Водяной знак | — | Правый нижний угол во всех роликах оставлен пустым, туда можно поставить логотип: «Настройка → Брендинг» |
| 5-секундная заставка | `azenha_youtube_intro_5s_1920x1080.mp4` (ИИ-метка) | Не публикуется отдельно. Её можно вклеить в начало длинных роликов в редакторе Studio. |

---

## 1. Как загружать длинный ролик (16:9)

1. **Создать → Загрузить видео.**
   - Для роликов приложений (BullDozer, AlfaCat, PapaGaio) выбрать файл `*_multitrack.mp4`. В нём чистое видео без вшитых субтитров, по умолчанию звучит английская дорожка.
   - Для документальных роликов и Cultural Map выбрать основной `*.mp4` без суффикса `_en_subs`.
2. **Детали:**
   - Вставить название и описание.
   - В конец описания вставить главы из `*_chapters.txt` (строки вида `0:00 …`).
   - Загрузить обложку `thumb_*.jpg`.
   - Указать: «Не для детей».
3. **Изменённый или синтетический контент.** Да или нет — по таблицам ниже.
4. **Элементы видео.** Конечная заставка на последние 10–20 секунд: подписка и следующее видео.
5. **Видимость.** «Запланировать» на дату из календаря.
6. **Субтитры** («Субтитры» в меню слева):
   - Добавить язык English и загрузить файл `.en.srt` с таймингом.
   - Так же добавить Portuguese (Portugal) — `.pt.srt`, German — `.de.srt`, Russian — `.ru.srt`. Эти файлы есть только у роликов приложений.
7. **Дубляж** (только ролики приложений). «Языки → Добавить язык → Добавить дубляж», загрузить `.pt.m4a`, `.de.m4a`, `.ru.m4a`. Если на канале этой кнопки ещё нет (функция включается не у всех), пропустить этот шаг: зрители увидят перевод в субтитрах.

Файлы `*_{en,pt,de,ru}.mp4` со вшитыми субтитрами предназначены не для YouTube, а для сайта, Instagram, LinkedIn и отправки по ссылке.

## 2. Как загружать Shorts (9:16)

- **Загрузка.** Через Studio или приложение YouTube. Вертикальное видео до 3 минут автоматически становится Shorts.
- **Обложка.** Для Shorts она выбирается кадром в мобильном приложении YouTube. Файлы `*_cover.jpg` нужны для Instagram Reels и TikTok.
- **Субтитры** вшиты в картинку там, где нужны. Дубляжа у Shorts нет.
- **Те же файлы** подходят для Instagram Reels и TikTok. В TikTok ИИ-метка называется «AI-generated content», в Instagram — «AI label».

---

## 3. Календарь (первым идёт квиз про Португалию, первый длинный ролик — Cultural Map)

| Дата | Тип | Файл | ИИ-метка | Заметка |
|---|---|---|---|---|
| **Пн 30.11, 19:00** | Short | `ready/shorts_9x16/bulldozer_guess_country_prt_1080x1920.mp4` | нет (мультяшный бульдозер) | **Португалия, старт канала.** В описании: «Guess the country from 5 real statistics: azenha.ai/bulldozer» |
| **Вт 1.12, 19:00** | Длинный | `video_cultural_map/bulldozer_cultural_map_1920x1080.mp4` | нет (голос синтетический) | **Первый длинный ролик.** Главы в `chapters.txt`. В описании ссылка на квиз про Португалию, в квизе закреплённый комментарий со ссылкой сюда. |
| Ср 2.12 | Short | `papagaio_coffee_1080x1920.mp4` | нет | |
| Чт 3.12 | Short | `ativa_tour_1080x1920.mp4` | нет | без людей; ИИ-версия с человеком в кадре снята 2.12 |
| Пт 4.12, 19:00 | Длинный | `app_videos/alfacat/alfacat_nvidia_case_file_1920x1080_multitrack.mp4` | нет | Данные на 27 ноября. Если позже 5.12, сначала перезапишу. Дисклеймер «Not investment advice» добавить и в описание. |
| Сб 5.12 | Short | `papagaio_comboio_1080x1920.mp4` | нет | |
| Вс 6.12 | Short | `alfacat_tour_1080x1920.mp4` | нет | без людей; ИИ-версия с человеком в кадре снята 2.12 |
| Пн 7.12 | Short | `bulldozer_guess_country_1080x1920.mp4` (Финляндия) | нет | |
| Вт 8.12, 19:00 | Длинный | `app_videos/bulldozer/bulldozer_chimp_quiz_1920x1080_multitrack.mp4` | нет | В описании: «Post your score in the comments» |
| Ср 9.12 | Short | `ativa_levada_walk/levada_story_en_1080x1920.mp4` (TikTok/Reels: `levada_facts_walk_en_1080x1920.mp4`) | нет | Левада и STOP у закрытой PR 10. Тексты в `ativa_levada_walk/UPLOAD.md`. Утром проверить статус PR 10 |
| Чт 10.12 | Short | `papagaio_quiz_1080x1920.mp4` | нет | |
| Пт 11.12, 19:00 | Длинный | `video_madeira_docs/ativa_how_levadas_were_built_1920x1080.mp4` | нет | |
| Сб 12.12 | Short | `bulldozer_tour_1080x1920.mp4` | нет | без людей; ИИ-версия с человеком в кадре снята 2.12 |
| Вс 13.12 | Short | `azenha_studio_reel_1080x1920.mp4` | нет | Можно закрепить в профиле |
| Пн 14.12 | Short | `papagaio_tour_1080x1920.mp4` | нет | без людей; ИИ-версия с человеком в кадре снята 2.12 |
| Вт 15.12, 19:00 | Длинный | `app_videos/papagaio/papagaio_day_in_madeira_1920x1080_multitrack.mp4` | нет | |
| Ср 16.12 | Short | `ativa_guess_PR10_1080x1920.mp4` | **да** | В ролике PR 10 «закрыт» (15 из 44). Перед выходом проверить статус и число; если изменились, пересоберу. |
| Чт 17.12 | Short | `alfacat_guess_stock_1080x1920.mp4` | нет | **Перед выходом пересобрать**: данные NVDA на 23 ноября |
| Пт 18.12, 19:00 | Длинный | `video_madeira_docs/azenha_water_mills_of_madeira_1920x1080.mp4` | нет | Лицензия CC BY-SA 4.0 из-за фото rodízio, автора указать в описании. Сцена «Azenha or moinho?» переозвучена 2.12: только горизонтальное колесо |
| Сб 19.12 | Short | `ativa_pr23_levada_da_azenha/pr23_what_is_this_stone_en_1080x1920.mp4` | нет | Квиз про жёрнов. Тексты в `ativa_pr23_levada_da_azenha/UPLOAD.md` |
| Вс 20.12 | Short | `ativa_guess_PR9_1080x1920.mp4` (перенесён с 9.12) | **да** | **1.12 PR 9 закрыт** (статус в Madeira Ativa). Если 20.12 он всё ещё закрыт, не публиковать: заменить на `quizzes/quiz_trail_highest_en_1080x1920.mp4` |
| Пн 21.12 | Short | `ativa_pr23_levada_da_azenha/pr23_levada_da_azenha_story_en_1080x1920.mp4` (TikTok/Reels: `pr23_levada_da_azenha_facts_walk_en`) | нет | Левада, в честь которой названа студия |
| Пн 21.12, 12:30 | Short (герой) | `characters/teira_trails_status_en_1080x1920.mp4` | **да** | Герой: ящерица Teira. Числа на 20.12 (27 открыто, 16 закрыто) — утром сверить со статусом. Запуск героев 21–26.12, отдельный пост в 12:30 |
| Пн 21.12, 16:00 | Short (серия) | `characters/alfacat_series/alfacat_1_anthropic_market_cap_en_1080x1920.mp4` | **да** | «AlfaCat explains» 1/3: Anthropic и $2 трлн (заголовок из ленты, 18.12). «Not investment advice» в подписи. Anthropic в приложении пока нет |
| Пн 21.12, 19:00 | Short (мультик) | `characters/newyear/newyear_in_madeira_full_music_en_1080x1920.mp4` | **да** | «New Year in Madeira» с щелкунчиком, 47 с, версия с Чайковским. В подписи: "Dance of the Sugar Plum Fairies" Kevin MacLeod (incompetech.com), CC BY 4.0. Во всех сетях в один день: первая дата в ролике — 23.12. После 23.12 полный фильм не публиковать |
| Вт 22.12, 19:00 | Длинный | `video_madeira_docs/ativa_sport_and_outdoors_1920x1080.mp4` | нет | |
| Вт 22.12, 12:30 | Short (герой) | `characters/tentilhao_crumbs_en_1080x1920.mp4` | **да** | Герой: зяблик Tentilhão. Запуск героев 21–26.12, отдельный пост в 12:30 |
| Вт 22.12, 16:00 | Short (серия) | `characters/alfacat_series/alfacat_2_nvidia_drawdown_en_1080x1920.mp4` | **да** | «AlfaCat explains» 2/3: Nvidia −42 % от максимума (данные AlfaCat на 18.12). **Утром сверить цифру в приложении**. «Not investment advice» в подписи. Anthropic в приложении пока нет |
| Ср 23.12 | Short | `ativa_pr23_levada_da_azenha/micro/fact_what_azenha_means_en_1080x1920.mp4` | нет | Микро-факт 10 с: что значит azenha |
| Ср 23.12, 12:30 | Short (герой) | `characters/papagaio_comboio_en_1080x1920.mp4` | **да** | Герой: попугай PapaGaio, comboio или trem. Запуск героев 21–26.12, отдельный пост в 12:30 |
| Ср 23.12, 16:00 | Short (серия) | `characters/alfacat_series/alfacat_3_anthropic_nvidia_chips_en_1080x1920.mp4` | **да** | «AlfaCat explains» 3/3: Anthropic и чипы Nvidia на $17 млрд (заголовки из ленты, 17.12). «Not investment advice» в подписи. Anthropic в приложении пока нет |
| Чт 24.12, 12:30 | Short (герой) | `characters/alfacat_drawdown_en_1080x1920.mp4` | **да** | Герой: кот AlfaCat. «Not investment advice» в кадре и в подписи. Запуск героев 21–26.12, отдельный пост в 12:30 |
| **Пт 25.12, 19:00** | Длинный | `ativa_levada_walk/ativa_madeira_levada_slow_walk_stories_1920x1080.mp4` | нет | Слоу-ТВ с историями. Всё для загрузки: `ativa_levada_walk/UPLOAD.md`. Утром проверить статус PR 10 |
| Пт 25.12, 12:30 | Short (герой) | `characters/chimp_close_enough_en_1080x1920.mp4` | **да** | Герой: шимпанзе BullDozer. Запуск героев 21–26.12, отдельный пост в 12:30 |
| Сб 26.12 | Short | `ativa_pr23_levada_da_azenha/micro/quest_tf_vertical_wheels_en_1080x1920.mp4` | нет | Квест «правда или ложь» 12 с: колёса мельниц |
| Сб 26.12, 12:30 | Short (герой) | `characters/owl_birth_time_en_1080x1920.mp4` | **да** | Герой: сова Lunario Duo. Ссылка только на App Store. Запуск героев 21–26.12, отдельный пост в 12:30 |
| Сб 26.12, 19:00 | Short | `characters/newyear/newyear_dance_music_en_1080x1920.mp4` | **да** | Щелкунчик танцует под Чайковского, 11,5 с, без слов. В подписи строка с автором музыки |
| Вс 27.12 | Short | `ativa_pr23_levada_da_azenha/azenha_studio_why_the_name_en_1080x1920.mp4` | нет | Ролик студии, подходит для закрепа в профиле |
| Пн 28.12 | Short | `ativa_pr23_levada_da_azenha/micro/fact_how_madeira_mills_worked_en_1080x1920.mp4` | нет | Микро-факт: как работали мельницы (родизиу) |
| Пн 28.12, 12:30 | Short (сериал) | `characters/levadas_series/levadas_1_forest_en_1080x1920.mp4` | **да** | «How the levadas were made» 1/6: 1419, остров-лес. Отдельный пост в 12:30 |
| **Вт 29.12, 19:00** | Длинный | `ativa_pr23_levada_da_azenha/ativa_pr23_levada_da_azenha_slow_walk_1920x1080.mp4` | нет | Слоу-ТВ по PR 23. Всё для загрузки: `ativa_pr23_levada_da_azenha/UPLOAD.md`. Утром проверить статус PR 23 |
| Вт 29.12, 12:30 | Short (сериал) | `characters/levadas_series/levadas_2_water_en_1080x1920.mp4` | **да** | «How the levadas were made» 2/6: дождь на севере, поля на юге. Отдельный пост в 12:30 |
| Ср 30.12 | Short | `ativa_levada_walk/levada_history_en_1080x1920.mp4` | нет | Как строили левады, 0:39 |
| Ср 30.12, 12:30 | Short (сериал) | `characters/levadas_series/levadas_3_terraces_en_1080x1920.mp4` | **да** | «How the levadas were made» 3/6: террасы. Отдельный пост в 12:30 |
| Чт 31.12 | Short | `ativa_pr23_levada_da_azenha/micro/fact_what_is_a_levada_en_1080x1920.mp4` | нет | Микро-факт: что такое левада |
| Чт 31.12, 12:30 | Short (сериал) | `characters/levadas_series/levadas_4_baskets_en_1080x1920.mp4` | **да** | «How the levadas were made» 4/6: строители в корзинах. Отдельный пост в 12:30 |
| Чт 31.12, 18:00 | Short | `characters/newyear/newyear_fireworks_music_en_1080x1920.mp4` | **да** | Фейерверк с щелкунчиком под Чайковского, 11,5 с. В подписи строка с автором музыки (см. выше) |
| Пт 1.1, 12:30 | Short (сериал) | `characters/levadas_series/levadas_5_scale_en_1080x1920.mp4` | **да** | «How the levadas were made» 5/6: больше 3 000 км. Отдельный пост в 12:30 |
| Сб 2.1 | Short | `ativa_pr23_levada_da_azenha/pr23_guess_the_trail_en_1080x1920.mp4` | нет | Квиз «Угадай тропу» |
| Сб 2.1, 12:30 | Short (сериал) | `characters/levadas_series/levadas_6_today_en_1080x1920.mp4` | **да** | «How the levadas were made» 6/6: тропа levadeiro сегодня. Утром проверить, что приложение показывает статус троп. Отдельный пост в 12:30 |
| Вс 3.1 | Short | `ativa_levada_walk/pr10_closed_quiz_en_1080x1920.mp4` | нет | Квиз «Почему здесь лента?». **Утром проверить, что PR 10 всё ещё закрыта**; если открыта, не публиковать |
| Пн 4.1 | Short | `ativa_pr23_levada_da_azenha/micro/quest_tf_rain_in_south_en_1080x1920.mp4` | нет | Квест: где на Мадейре больше дождей |
| **Вт 5.1, 19:00** | Длинный | `long_batch_2/1_papagaio_portugal_or_brazil/papagaio_portugal_or_brazil_quiz_1920x1080.mp4` (ветка `youtube-channel-kit`) | нет | Portugal or Brazil? 24 слова. Всё для загрузки: `UPLOAD.md` в той же папке |
| Ср 6.1 | Short | `ativa_pr23_levada_da_azenha/micro/fact_first_mill_of_madeira_en_1080x1920.mp4` | нет | Микро-факт: первая мельница острова |
| Чт 7.1 | Short | `ativa_pr23_levada_da_azenha/micro/fact_twenty_minute_trail_en_1080x1920.mp4` | нет | Микро-факт: тропа за 20 минут. Проверить статус PR 23 |
| **Пт 8.1, 19:00** | Длинный | `long_batch_2/2_ativa_guess_the_trail/ativa_guess_the_madeira_trail_1920x1080.mp4` (ветка `youtube-channel-kit`) | нет | Guess the Madeira Trail. Всё для загрузки: `UPLOAD.md` в той же папке |
| Сб 9.1 | Short | `ativa_pr23_levada_da_azenha/micro/quest_tf_levadas_by_hand_en_1080x1920.mp4` | нет | Квест: левады вручную |
| Пн 11.1 | Short | `ativa_pr23_levada_da_azenha/micro/fact_stream_between_captaincies_en_1080x1920.mp4` | нет | Микро-факт: ручей-граница капитаний |
| **Вт 12.1, 19:00** | Длинный | `long_batch_2/3_ativa_miut_by_the_numbers/ativa_miut_by_the_numbers_1920x1080.mp4` (ветка `youtube-channel-kit`) | нет | MIUT by the Numbers. Всё для загрузки: `UPLOAD.md` в той же папке |
| Ср 13.1 | Short | `ativa_pr23_levada_da_azenha/micro/fact_stone_washhouse_en_1080x1920.mp4` | нет | Микро-факт: каменная прачечная |
| Пт 15.1 | Short | `ativa_pr23_levada_da_azenha/micro/fact_why_studio_is_azenha_en_1080x1920.mp4` | нет | Микро-факт студии: почему Azenha |
| Сб 16.1 | Short | `ativa_pr23_levada_da_azenha/micro/quest_tf_twenty_minutes_en_1080x1920.mp4` | нет | Квест: официальная тропа за 20 минут. Проверить статус PR 23 |
| Вс 17.1 | Short | `quizzes/quiz_word_olreite_en_1080x1920.mp4` | нет | Квиз: What does “Olreite” mean in Madeira? |
| Пн 18.1 | Short | `quizzes/quiz_trail_longer_2_13_en_1080x1920.mp4` | нет | Квиз: Which official trail is longer? |
| Вт 19.1 | Short | `quizzes/quiz_madeira_vs_portugal_gdp_en_1080x1920.mp4` | нет | Квиз: GDP per person (PPS): is Madeira higher or lower than Portugal? |
| Ср 20.1 | Short | `quizzes/quiz_word_gengebia_en_1080x1920.mp4` | нет | Квиз: What does “Gengebia” mean in Madeira? |
| Чт 21.1 | Short | `quizzes/quiz_trail_highest_en_1080x1920.mp4` | нет | Квиз: Which official trail climbs highest? |
| Пт 22.1 | Short | `quizzes/quiz_miut_first_finishers_en_1080x1920.mp4` | нет | Квиз: How many runners finished the very first MIUT, in 2008? |
| Сб 23.1 | Short | `quizzes/quiz_word_bsenes_en_1080x1920.mp4` | нет | Квиз: What does “Bísenes” mean in Madeira? |
| Вс 24.1 | Short | `quizzes/quiz_madeira_vs_portugal_unemployment_en_1080x1920.mp4` | нет | Квиз: Unemployment rate: is Madeira higher or lower than Portugal? |
| Пн 25.1 | Short | `quizzes/quiz_trail_45_minutes_en_1080x1920.mp4` | нет | Квиз: Which official walk takes about 45 minutes? |
| Вт 26.1 | Short | `quizzes/quiz_word_chassepana_en_1080x1920.mp4` | нет | Квиз: What does “Chassepana” mean in Madeira? |
| Ср 27.1 | Short | `quizzes/quiz_trail_how_many_en_1080x1920.mp4` | нет | Квиз: How many official walking trails (PR) do Madeira and Porto Santo have? |
| Чт 28.1 | Short | `quizzes/quiz_madeira_vs_portugal_internet_en_1080x1920.mp4` | нет | Квиз: Homes with internet: is Madeira higher or lower than Portugal? |
| Пт 29.1 | Short | `quizzes/quiz_word_bicueites_en_1080x1920.mp4` | нет | Квиз: What does “Bicueites” mean in Madeira? |
| Сб 30.1 | Short | `quizzes/quiz_trail_longer_17_12_en_1080x1920.mp4` | нет | Квиз: Which official trail is longer? |
| Вс 31.1 | Short | `quizzes/quiz_word_maneja_en_1080x1920.mp4` | нет | Квиз: What does “Maneja” mean in Madeira? |
| Пн 1.2 | Short | `quizzes/quiz_madeira_vs_portugal_life_en_1080x1920.mp4` | нет | Квиз: Life expectancy: is Madeira higher or lower than Portugal? |
| Вт 2.2 | Short | `quizzes/quiz_word_afenafe_en_1080x1920.mp4` | нет | Квиз: What does “Afe-nafe” mean in Madeira? |
| Ср 3.2 | Short | `quizzes/quiz_trail_longer_11_5_en_1080x1920.mp4` | нет | Квиз: Which official trail is longer? |
| Чт 4.2 | Short | `quizzes/quiz_word_chiqoemane_en_1080x1920.mp4` | нет | Квиз: What does “Chiqoemane” mean in Madeira? |
| Пт 5.2 | Short | `quizzes/quiz_bulldozer_hl_bigmac_en_1080x1920.mp4` | нет | Квиз: Big Mac price: which country is higher? |
| Сб 6.2 | Short | `quizzes/quiz_papagaio_word_levada_en_1080x1920.mp4` | нет | Слово дня: Levada |
| Вс 7.2 | Short | `quizzes/quiz_alfacat_jargon_pe_en_1080x1920.mp4` | нет | Квиз: What does “P/E” mean? · «Not investment advice» в подписи |
| Пн 8.2 | Short | `quizzes/quiz_lunario_clock_lisbon_1993_en_1080x1920.mp4` | нет | Квиз: Born in Lisbon in July 1993. What were the clocks set to? |
| Вт 9.2 | Short | `quizzes/quiz_bulldozer_hl_download_en_1080x1920.mp4` | нет | Квиз: Internet download speed: which country is higher? |
| Ср 10.2 | Short | `quizzes/quiz_papagaio_word_furado_en_1080x1920.mp4` | нет | Слово дня: Furado |
| Чт 11.2 | Short | `quizzes/quiz_alfacat_jargon_rsi_en_1080x1920.mp4` | нет | Квиз: What does “RSI” mean? · «Not investment advice» в подписи |
| Пт 12.2 | Short | `quizzes/quiz_lunario_clock_funchal_1993_en_1080x1920.mp4` | нет | Квиз: Same month, July 1993, but in Funchal. The clocks? |
| Сб 13.2 | Short | `quizzes/quiz_bulldozer_hl_renewables_en_1080x1920.mp4` | нет | Квиз: Share of electricity from renewables: which country is higher? |
| Вс 14.2 | Short | `quizzes/quiz_papagaio_word_poio_en_1080x1920.mp4` | нет | Слово дня: Poio |
| Пн 15.2 | Short | `quizzes/quiz_alfacat_jargon_beta_en_1080x1920.mp4` | нет | Квиз: What does “Beta” mean? · «Not investment advice» в подписи |
| Вт 16.2 | Short | `quizzes/quiz_lunario_clock_lisbon_1900_en_1080x1920.mp4` | нет | Квиз: Lisbon, 1900. What time zone were the clocks on? |
| Ср 17.2 | Short | `quizzes/quiz_bulldozer_hl_renewables_br_en_1080x1920.mp4` | нет | Квиз: Share of electricity from renewables: which country is higher? |
| Чт 18.2 | Short | `quizzes/quiz_papagaio_word_faja_en_1080x1920.mp4` | нет | Слово дня: Fajã |
| Пт 19.2 | Short | `quizzes/quiz_alfacat_jargon_drawdown_en_1080x1920.mp4` | нет | Квиз: What does “Drawdown” mean? · «Not investment advice» в подписи |
| Сб 20.2 | Short | `quizzes/quiz_lunario_two_zodiacs_en_1080x1920.mp4` | нет | Квиз: How far apart have the Western and the Indian zodiac drifted? |
| Вс 21.2 | Short | `quizzes/quiz_bulldozer_hl_life_en_1080x1920.mp4` | нет | Квиз: Life expectancy: which country is higher? |
| Пн 22.2 | Short | `quizzes/quiz_papagaio_word_achada_en_1080x1920.mp4` | нет | Слово дня: Achada |
| Вт 23.2 | Short | `quizzes/quiz_alfacat_jargon_marketcap_en_1080x1920.mp4` | нет | Квиз: What does “Market cap” mean? · «Not investment advice» в подписи |
| Ср 24.2 | Short | `quizzes/quiz_lunario_four_minutes_en_1080x1920.mp4` | нет | Квиз: A birth time is 4 minutes off. How far does the ascendant move? |
| Чт 25.2 | Short | `quizzes/quiz_bulldozer_hl_gdp_en_1080x1920.mp4` | нет | Квиз: GDP per person: which country is higher? |
| Пт 26.2 | Short | `quizzes/quiz_papagaio_word_lombo_en_1080x1920.mp4` | нет | Слово дня: Lombo |
| Сб 27.2 | Short | `quizzes/quiz_alfacat_jargon_etf_en_1080x1920.mp4` | нет | Квиз: What does “ETF” mean? · «Not investment advice» в подписи |
| Вс 28.2 | Short | `quizzes/quiz_lunario_almanac_en_1080x1920.mp4` | нет | Квиз: The Lunário Perpétuo told Portuguese households when to sow. For how long? |
| Пн 1.3 | Short | `quizzes/quiz_bulldozer_hl_broadband_en_1080x1920.mp4` | нет | Квиз: Home broadband lines per 100 people: which country is higher? |
| Вт 2.3 | Short | `quizzes/quiz_papagaio_word_adufa_en_1080x1920.mp4` | нет | Слово дня: Adufa |
| Ср 3.3 | Short | `quizzes/quiz_alfacat_jargon_bear_en_1080x1920.mp4` | нет | Квиз: What does “Bear market” mean? · «Not investment advice» в подписи |
| Чт 4.3 | Short | `quizzes/quiz_lunario_stars_en_1080x1920.mp4` | нет | Слово дня: 15,598 |
| Пт 5.3 | Short | `quizzes/quiz_bulldozer_hl_military_en_1080x1920.mp4` | нет | Квиз: Military spending, % of GDP: which country is higher? |
| Сб 6.3 | Short | `quizzes/quiz_papagaio_word_leste_en_1080x1920.mp4` | нет | Слово дня: Leste |
| Вс 7.3 | Short | `quizzes/quiz_alfacat_jargon_dividendyield_en_1080x1920.mp4` | нет | Квиз: What does “Dividend yield” mean? · «Not investment advice» в подписи |
| Пн 8.3 | Short | `quizzes/quiz_lunario_polaris_en_1080x1920.mp4` | нет | Слово дня: Polaris |
| Вт 9.3 | Short | `quizzes/quiz_bulldozer_company_spacex_en_1080x1920.mp4` | нет | Квиз: Which company is this? |
| Ср 10.3 | Short | `quizzes/quiz_papagaio_word_bisbis_en_1080x1920.mp4` | нет | Слово дня: Bisbis |
| Чт 11.3 | Short | `quizzes/quiz_bulldozer_company_nvidia_en_1080x1920.mp4` | нет | Квиз: Which company is this? |
| Пт 12.3 | Short | `quizzes/quiz_papagaio_word_espetada_en_1080x1920.mp4` | нет | Слово дня: Espetada |
| Сб 13.3 | Short | `quizzes/quiz_bulldozer_company_saudiaramco_en_1080x1920.mp4` | нет | Квиз: Which company is this? |
| Вс 14.3 | Short | `quizzes/quiz_papagaio_word_semilha_en_1080x1920.mp4` | нет | Слово дня: Semilha |
| Пн 15.3 | Short | `quizzes/quiz_bulldozer_company_tsmc_en_1080x1920.mp4` | нет | Квиз: Which company is this? |
| Вт 16.3 | Short | `quizzes/quiz_papagaio_word_amece_en_1080x1920.mp4` | нет | Слово дня: Amecê |
| после похода | Длинный | Ativa PR 6 (ролика пока нет) | нет, если только своя съёмка | Через ~2 недели после Cultural Map или когда будет материал |

Полные версии туров (`*_tour_1080x1920.mp4`, `*_tour_cafe/balcony/library/hiker_*.mp4`, 45–65 с) лучше не публиковать как Shorts рядом с короткими версиями, иначе одно и то же видео выйдет дважды. Их место на сайте, в Instagram и в YouTube-плейлисте «App tours».

---

## 4. Что указать в описаниях (credits)

- **Ролики с голосом за кадром:**
  - приложения и документальные: «Voice: Kokoro TTS (Apache 2.0)»;
  - Cultural Map: «Voice: Piper TTS, LibriTTS-R (CC BY 4.0)»;
  - дубляж на португальском, немецком и русском: «Piper TTS, CC0 voices».
- **Карты в документальных роликах:** «Routes © OpenStreetMap contributors».
- **Мельницы:** «Rodízio mill, Marín (Galicia) · Photo: Bene Riobó, CC BY-SA 4.0». То же нужно в описании интро с rodízio.
- **Архивные изображения** (public domain): список в `video_madeira_docs/README.md`.
- **Cultural Map:** «Source: World Values Survey wave 7, Welzel's SACSECVAL & RESEMAVAL indices».
- **Квиз про Португалию:** «Data: World Bank, Global Peace Index (IEP), Our World in Data, via BullDozer».
- **AlfaCat:** «Not investment advice. Data as of 27 Nov 2026».
- **Музыка.** В роликах приложений и документальных её нет: добавить можно в редакторе Studio («Аудио → Фонотека YouTube»), тихо под голос. В роликах левад, PR 23 и микро-роликах уже стоят CC0-треки, авторы указаны в README папок.

## 5. ИИ-метка: правило

Галочку «Изменённый или синтетический контент: Да» ставить, если в ролике есть реалистичная сгенерированная сцена или оживлённое реальное фото:
- хуки с телефоном (турист, кафе, балкон, библиотека);
- интро с rodízio;
- Ativa PR 9 и PR 10.

Записи экрана, рисованная графика, мультяшные попугай и бульдозер метки не требуют. Синтетический голос — по политике канала; в текущих правилах YouTube это не обязательно.
