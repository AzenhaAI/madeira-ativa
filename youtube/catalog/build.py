import os, re, json, subprocess, base64, sys
R = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')); HERE = os.path.dirname(os.path.abspath(__file__))
G = json.load(open(f'{HERE}/groups.json'))
BR = 'youtube-cultural-map-video'
BLOB = f'https://github.com/AzenhaAI/madeira-ativa/blob/{BR}/'
RAW = f'https://raw.githubusercontent.com/AzenhaAI/madeira-ativa/{BR}/'

def norm(b):
    b = os.path.basename(b).replace('{lang}', '{lg}')
    return re.sub(r'_(en|pt|de|ru)(?=[_.])', '_{lg}', b)

# ---------- calendar dates + notes from UPLOAD_GUIDE and quizzes README
CAL = {}
def rows(md):
    for line in open(md, encoding='utf-8'):
        if line.startswith('|') and '`' in line:
            yield [c.strip() for c in line.strip().strip('|').split('|')]
for c in rows(f'{R}/youtube/UPLOAD_GUIDE.md'):
    if not re.match(r'^(Пн|Вт|Ср|Чт|Пт|Сб|Вс) \d', c[0]): continue
    for f in re.findall(r'`([^`]+\.mp4)`', ' '.join(c)):
        CAL.setdefault(norm(f), []).append({'date': c[0], 'ai': re.sub(r'\*', '', c[3]) if len(c) > 3 else '', 'note': re.sub(r'\*\*', '', c[-1])})
Q = {}
for c in rows(f'{R}/youtube/quizzes/README.md'):
    fs = re.findall(r'`(quiz_[^`]+\.mp4)`', ' '.join(c))
    if fs and len(c) >= 4:
        Q[norm(fs[0])] = {'date': c[0], 'q': c[2], 'a': c[3]}
CL = {}
for c in rows(f'{R}/youtube/clips/README.md'):
    fs = re.findall(r'`([^`]+\.mp4)`', c[1] if len(c) > 1 else '')
    if fs and len(c) >= 4: CL[norm(fs[0])] = c[3]
CUTS = json.load(open(f'{R}/youtube/ativa_pr23_levada_da_azenha/src/cuts.json'))
MICRO = {}
for x in CUTS['facts']: MICRO['fact_' + x['id']] = ('Факт', x['ru'][0] + ' — ' + x['ru'][1])
for x in CUTS['tf']: MICRO['quest_' + x['id']] = ('Правда или нет', x['ru'][0] + ' Ответ: ' + ('правда. ' if x['ans'] else 'нет. ') + x['ru'][1])

# ---------- curated descriptions (RU)
PEOPLE = 'Не использовать: ИИ-человек в кадре (снято 2.12 по вашему правилу).'
D = {
 'bulldozer_cultural_map_1920x1080.mp4': ('Культурная карта мира', 'Длинное видео BullDozer: где каждая страна на карте ценностей Inglehart–Welzel (World Values Survey, волна 7). Звуковые дорожки EN/PT/DE/RU добавляются в YouTube отдельно, субтитры на 4 языках. Первое длинное видео канала.'),
 'ativa_how_levadas_were_built_1920x1080.mp4': ('Как строили левады', 'Документальный ролик Madeira Ativa: 600 лет левад за 2,5 минуты — архивные фото, карты, голос за кадром (синтетический).'),
 'ativa_how_levadas_were_built_1920x1080_{lg}_subs.mp4': ('Как строили левады — с субтитрами', 'Та же версия с вшитыми английскими субтитрами: для соцсетей, где смотрят без звука.'),
 'ativa_sport_and_outdoors_1920x1080.mp4': ('Спорт и природа на Мадейре', 'Документальный ролик Madeira Ativa: забеги, тропы, календарь событий, цифры из архива результатов.'),
 'ativa_sport_and_outdoors_1920x1080_{lg}_subs.mp4': ('Спорт и природа — с субтитрами', 'Версия с вшитыми английскими субтитрами.'),
 'azenha_water_mills_of_madeira_1920x1080.mp4': ('Водяные мельницы Мадейры', 'Документальный ролик студии: ручные мельницы, сахарные engenhos, rodízio с горизонтальным колесом, первая мельница в Канису и PR 23. Сцена «Azenha or moinho?» переозвучена 2.12: только горизонтальное колесо.'),
 'azenha_water_mills_of_madeira_1920x1080_{lg}_subs.mp4': ('Водяные мельницы — с субтитрами', 'Версия с вшитыми английскими субтитрами (уже с исправленной сценой).'),
 'alfacat_nvidia_case_file_1920x1080_{lg}.mp4': ('AlfaCat: дело Nvidia', 'Длинный ролик-расследование по данным AlfaCat на 27.11.2026. Отдельные файлы на каждый язык. Везде «Not investment advice».'),
 'alfacat_nvidia_case_file_1920x1080_multitrack.mp4': ('AlfaCat: дело Nvidia — все дорожки', 'Один файл с 4 звуковыми дорожками (EN/PT/DE/RU) для YouTube.'),
 'bulldozer_chimp_quiz_1920x1080_{lg}.mp4': ('BullDozer: обыграешь шимпанзе?', 'Длинный квиз по мировым данным: пять цифр — угадай страну, статистические близнецы, рейтинги в движении.'),
 'bulldozer_chimp_quiz_1920x1080_multitrack.mp4': ('BullDozer: шимпанзе — все дорожки', 'Один файл с 4 звуковыми дорожками для YouTube.'),
 'papagaio_day_in_madeira_1920x1080_{lg}.mp4': ('PapaGaio: день на Мадейре', 'Длинный ролик: день на острове в фразах на европейском португальском — кафе, автобус, рынок.'),
 'papagaio_day_in_madeira_1920x1080_multitrack.mp4': ('PapaGaio: день на Мадейре — все дорожки', 'Один файл с 4 звуковыми дорожками для YouTube.'),
 'ativa_madeira_levada_slow_walk_stories_1920x1080.mp4': ('Медленная прогулка по леваде — с историями', 'Слоу-моушн по леваде (ваша съёмка), по ходу карточки с историей левад, садов и природы. Без голоса, только музыка. Название левады не упоминается.'),
 'ativa_madeira_levada_slow_walk_music_only_1920x1080.mp4': ('Медленная прогулка — только музыка', 'Тот же поход без текста: «чилл» в духе слоу-поезда по Норвегии, в конце — про приложение.'),
 'ativa_pr23_levada_da_azenha_slow_walk_1920x1080.mp4': ('PR 23 Levada da Azenha — медленная прогулка', '5:04 по леваде, в честь которой названа студия: 22 карточки (мосты Azenha и Capitanias, мельница, традиция rodízio), только музыка. Полный комплект для YouTube в UPLOAD.md.'),
 'levada_story_{lg}_1080x1920.mp4': ('Левада: идём и STOP у закрытой PR 10', 'Шорт: идём по леваде, рассказ о левадах, на STOP — PR 10 закрыта, проверяйте статус в приложении.'),
 'levada_history_{lg}_1080x1920.mp4': ('История левад', 'Шорт с голосом: зачем и как строили левады.'),
 'levada_facts_walk_{lg}_1080x1920.mp4': ('Левада: факты на ходу', 'Карточки с фактами поверх слоу-моушн, только музыка. Для TikTok и Reels.'),
 'pr10_closed_quiz_{lg}_1080x1920.mp4': ('Квиз: закрытая PR 10', 'Угадай тропу — ответ: PR 10 Levada do Furado, сейчас закрыта.'),
 'pr23_levada_da_azenha_story_{lg}_1080x1920.mp4': ('PR 23: левада, в честь которой мы названы', 'Шорт с голосом, 52 с.'),
 'azenha_studio_why_the_name_{lg}_1080x1920.mp4': ('Почему студия называется Azenha', 'Шорт студии, 29 с, концовка с брендом студии.'),
 'pr23_guess_the_trail_{lg}_1080x1920.mp4': ('Квиз: угадай тропу (PR 23)', '4 подсказки, ответ — плитка «Vereda da Levada da Azenha». Только музыка.'),
 'pr23_what_is_this_stone_{lg}_1080x1920.mp4': ('Квиз: что это за камень?', 'Ответ — жернов мельницы на PR 23. Только музыка.'),
 'pr23_levada_da_azenha_facts_walk_{lg}_1080x1920.mp4': ('PR 23: факты на ходу', '1:06, карточки поверх полноэкранного слоу-моушн, только музыка.'),
 'alfacat_guess_stock_1080x1920.mp4': ('AlfaCat: угадай акцию', 'NVDA по данным на 23.11 — перед публикацией (17.12) нужно пересобрать на свежих данных.'),
 'alfacat_tour_1080x1920.mp4': ('AlfaCat: тур по приложению', 'Без людей и без ИИ: заставка-титр и запись экрана. Заменяет тур с ИИ-человеком (6.12).'),
 'alfacat_tour_balcony_1080x1920.mp4': ('AlfaCat: тур с балконом', PEOPLE),
 'alfacat_tour_short_1080x1920.mp4': ('AlfaCat: короткий тур', PEOPLE),
 'ativa_guess_PR10_1080x1920.mp4': ('Ativa: угадай леваду (PR 10)', 'ИИ-анимация реального фото, людей нет. PR 10 закрыта — проверить статус в день публикации. AI-метка: да.'),
 'ativa_guess_PR9_1080x1920.mp4': ('Ativa: угадай леваду (PR 9)', 'ИИ-анимация реального фото, людей нет. PR 9 закрыта на 1.12 — если 20.12 всё ещё закрыта, ставим замену из календаря.'),
 'ativa_tour_1080x1920.mp4': ('Ativa: тур по приложению', 'Без людей и без ИИ. Заменяет тур с ИИ-туристом (3.12).'),
 'ativa_tour_hiker_1080x1920.mp4': ('Ativa: тур с туристкой', PEOPLE),
 'ativa_tour_short_1080x1920.mp4': ('Ativa: короткий тур', PEOPLE),
 'azenha_studio_reel_1080x1920.mp4': ('Azenha.AI: все приложения', 'Карточка студии, 13 с — хорошо закрепить в профиле.'),
 'bulldozer_guess_country_1080x1920.mp4': ('BullDozer: угадай страну (Финляндия)', 'Подсказки цифрами, ответ — Финляндия.'),
 'bulldozer_guess_country_prt_1080x1920.mp4': ('BullDozer: угадай страну (Португалия)', 'Подсказки: продолжительность жизни, интернет, индекс мира, возобновляемая энергия.'),
 'bulldozer_tour_1080x1920.mp4': ('BullDozer: тур по приложению', 'Без людей и без ИИ. Заменяет тур с ИИ-человеком (12.12).'),
 'bulldozer_tour_library_1080x1920.mp4': ('BullDozer: тур с библиотекой', PEOPLE),
 'bulldozer_tour_short_1080x1920.mp4': ('BullDozer: короткий тур', PEOPLE),
 'papagaio_coffee_1080x1920.mp4': ('PapaGaio: как заказать кофе', 'Bica, cimbalino, chinesa — по регионам.'),
 'papagaio_comboio_1080x1920.mp4': ('PapaGaio: comboio или trem', 'Португалия против Бразилии, 13 с, мультяшный попугай.'),
 'papagaio_quiz_1080x1920.mp4': ('PapaGaio: Португалия или Бразилия?', 'Квиз, 19 с — просить счёт в комментариях.'),
 'papagaio_tour_1080x1920.mp4': ('PapaGaio: тур по приложению', 'Без людей и без ИИ. Заменяет тур с ИИ-девушкой в кафе (14.12).'),
 'papagaio_tour_cafe_1080x1920.mp4': ('PapaGaio: тур с кафе', PEOPLE),
 'papagaio_tour_short_1080x1920.mp4': ('PapaGaio: короткий тур', PEOPLE),
 'azenha_youtube_intro_1920x1080.mp4': ('Интро канала: сгенерированная мельница', '10 с, альтернативный трейлер. AI-метка: да. Людей нет.'),
 'azenha_youtube_intro_5s_1920x1080.mp4': ('Интро 5 с', 'Перед каждым длинным видео. ИИ-движение на реальном фото rodízio. AI-метка: да.'),
 'azenha_youtube_intro_rodizio_1920x1080.mp4': ('Трейлер канала: rodízio', '16 с. AI-метка: да. Фото CC BY-SA 4.0 (Bene Riobó) — указать в описании.'),
 'azenha_youtube_intro_rodizio_short_1920x1080.mp4': ('Интро rodízio, 11 с', 'Длинная заставка. AI-метка: да.'),
 'azenha_youtube_intro_site_1920x1080.mp4': ('Трейлер без ИИ', '13 с, только сайт и приложения.'),
 'azenha_youtube_intro_site_short_1920x1080.mp4': ('Интро без ИИ, 8 с', 'Короткая заставка без генерации.'),
 '12_ativa_pr6_profile_anim.mp4': ('PR 6: анимация профиля высот', 'Программная анимация профиля Levada das 25 Fontes для поста или сторис.'),
 'trails_week_2026-12-01_{lg}_1080x1920.mp4': ('Тропы недели — 1.12', 'Живой статус IFCN: 24 открыты, 1 частично, 19 закрыты. Каждый понедельник новый выпуск собирается сам.'),
}

def probe(p):
    o = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=width,height:format=duration', '-of', 'json', f'{R}/{p}'], capture_output=True, text=True).stdout
    j = json.loads(o); s = j['streams'][0]
    return float(j['format']['duration']), s['width'], s['height']

def thumb(p, dur, w, h):
    out = f'{HERE}/thumbs/' + re.sub(r'[^\w.-]', '_', p) + '.jpg'
    os.makedirs(f'{HERE}/thumbs', exist_ok=True)
    if not os.path.exists(out):
        sc = 'scale=168:-2' if h > w else 'scale=300:-2'
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', f'{dur * 0.4:.2f}', '-i', f'{R}/{p}', '-frames:v', '1', '-vf', sc, '-q:v', '6', out])
    return 'data:image/jpeg;base64,' + base64.b64encode(open(out, 'rb').read()).decode()

def section(k):
    if k.startswith('marketing/weekly'): return 'weekly'
    if '/quizzes/' in k: return 'quiz'
    if '/clips/' in k: return 'clips'
    if '/micro/' in k: return 'micro'
    if '/ready/youtube_16x9/' in k or '12_ativa' in k: return 'intro'
    if '/ready/shorts_9x16/' in k: return 'ready'
    if k.endswith('1920x1080.mp4') or '1920x1080_' in k: return 'long'
    return 'shorts'

items = []
for k, langs in G.items():
    first = langs.get('en') or next(iter(langs.values()))
    dur, w, h = probe(first)
    nb = norm(k) if '{lg}' not in k else os.path.basename(k)
    sec = section(k)
    title, desc, extra = None, '', ''
    if nb in D: title, desc = D[nb]
    elif sec == 'quiz' and nb in Q:
        title = Q[nb]['q']; desc = 'Ответ: ' + Q[nb]['a']
    elif sec == 'micro':
        stem = re.sub(r'_\{lg\}_1080x1920\.mp4$', '', nb)
        kind, txt = MICRO.get(stem, ('', ''))
        title = kind + ': ' + txt.split(' — ')[0].split(' Ответ:')[0]; desc = txt
    elif sec == 'clips':
        BRAND = {'alfacat': 'AlfaCat', 'bulldozer': 'BullDozer', 'papagaio': 'PapaGaio', 'cultural': 'Культурная карта', 'levadas': 'Как строили левады', 'mills': 'Мельницы', 'sport': 'Спорт и природа'}
        num = (re.search(r'_(\d\d)_', nb) or re.search(r'(\d\d)', nb)).group(1)
        ch = CL.get(nb, '')
        title = BRAND.get(nb.split('_')[0], nb.split('_')[0]) + ' · клип ' + str(int(num)) + ': ' + (ch.split(' · ')[0].capitalize() if ch else nb)
        desc = 'Глава из длинного видео, 16:9 со вшитыми субтитрами. Публиковать в день выхода длинного видео или позже. ' + ('Главы: ' + ch if ch else '')
    if not title: title = nb
    cal = CAL.get(nb, [])
    dates = [c['date'] for c in cal]
    if sec == 'quiz' and nb in Q and not dates: dates = [Q[nb]['date']]
    notes = [c['note'] for c in cal if c['note']]
    ai = 'да' if any(c['ai'].strip().startswith('да') for c in cal) else ''
    status = 'withdrawn' if desc == PEOPLE else ('check' if any(s in (desc + ' '.join(notes)) for s in ('проверить', 'пересобрать', 'НЕ ПУБЛИК', 'закрыт')) else '')
    order = ['en', 'pt', 'de', 'ru', '—']
    links = [{'lg': lg.upper() if lg != '—' else 'Видео', 'view': BLOB + p, 'dl': RAW + p} for lg in order for lgk, p in langs.items() if lgk == lg]
    items.append({'s': sec, 't': title, 'd': desc, 'n': ' · '.join(dict.fromkeys(notes)), 'dates': dates, 'ai': ai, 'st': status,
                  'dur': round(dur), 'fmt': '9:16' if h > w else '16:9', 'img': thumb(first, dur, w, h), 'links': links, 'file': nb})
json.dump(items, open(f'{HERE}/catalog.json', 'w'), ensure_ascii=False, separators=(',', ':'))
print(len(items), os.path.getsize(f'{HERE}/site/catalog.json') // 1024, 'KB')
from collections import Counter; print(Counter(i['s'] for i in items)); print(sum(1 for i in items if i['t'] == i['file']), 'untitled:', [i['file'] for i in items if i['t'] == i['file']][:10])
