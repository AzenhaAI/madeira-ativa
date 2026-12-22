import os; H = os.path.dirname(os.path.abspath(__file__)); O = H + "/../../out/ativa_miut_by_the_numbers/"
ch = open(O + "chapters.txt").read().strip(); c = "miut"
top = """How 141 runners became more than 3,300. Eighteen years of the Madeira Island Ultra-Trail in data: who starts, who stops, and how three in four finishers at 100 km or more run into a second night.
The full course from Porto Moniz to Machico: 110 km, 7,200 m of climbing, five distances compared."""
src = """Sources
Race results 2008–2026: Madeira Ativa, compiled from public race records.
Course profiles, distances and climb: miutmadeira.com.
Trail lines: © OpenStreetMap contributors.
Finish-time chart: all Madeira races of 100 km or more, 97% of them MIUT.
2026 figures may still be revised. This is an independent video, not affiliated with the race organisers.
Narration: Kokoro TTS (Apache 2.0). Flags: circle-flags (MIT)."""
links = f"""Madeira Ativa: race results, course profiles and official trail status
Web: https://azenha.ai/ativa?utm_source=youtube&utm_medium=social&utm_campaign={c}
iPhone: https://apps.apple.com/app/id6796836699?pt=129240922&ct=youtube_{c}
Android: https://play.google.com/store/apps/details?id=ai.azenha.ativa&referrer=utm_source%3Dyoutube%26utm_medium%3Dsocial%26utm_campaign%3D{c}"""
note = "Planning to walk part of the course? Check the official trail status on the day you go."
T = ["MIUT by the Numbers: How 141 Runners Became 3,300+ (Madeira Island Ultra-Trail 2008–2026)", "Madeira Island Ultra-Trail (MIUT) in Data: The Course, the DNFs, the Second Night", "MIUT Madeira: 110 km, 7,200 m Up, and 1 in 5 Don't Finish | 18 Years of Data"]
assert all(len(t) <= 100 for t in T)
tags = "MIUT, Madeira Island Ultra Trail, MIUT 2026, MIUT Madeira, Madeira ultra trail, trail running Madeira, ultra trail running, MIUT course, MIUT Legend, Pico do Areeiro to Pico Ruivo, PR1 Madeira, Madeira hiking, DNF ultramarathon, Porto Moniz to Machico, trail running statistics"
F = "```"
open(H + "/UPLOAD.md", "w").write(f"""# Загрузка: MIUT by the Numbers

Файл видео: `out/ativa_miut_by_the_numbers/ativa_miut_by_the_numbers_1920x1080.mp4` 
Субтитры: `out/ativa_miut_by_the_numbers/ativa_miut_by_the_numbers.en.srt` (English)
Обложка: `out/ativa_miut_by_the_numbers/thumb_miut_1280x720.jpg`
Язык видео: English. Не для детей.

## Заголовок
{F}
{T[0]}
{F}
Запасные варианты:
{F}
{T[1]}
{T[2]}
{F}

## Описание
{F}
{top}

{links}

Chapters
{ch}

{note}

{src}
{F}

## Описание без ссылок (если канал ещё не может ставить ссылки)
{F}
{top}

Madeira Ativa: race results, course profiles and official trail status, in one app. Search for "Madeira Ativa" on the App Store or Google Play.

Chapters
{ch}

{note}

{src}
{F}

## Теги
{F}
{tags}
{F}

## Плейлист
{F}
Madeira: trails, races and numbers
{F}

## Закреплённый комментарий
{F}
Which of the five distances would you sign up for: 17, 40, 56, 80 or 110 km? And if you've already run one, how far did you get before the first swear word?
{F}

## Конечная заставка
Последние 20 секунд: две пустые рамки. Слева видео «Guess the Madeira Trail from Its Elevation Profile» (подпись уже нарисована; если его ещё нет на канале, загрузите его первым). Справа плейлист или «Лучшее для зрителя». Кнопку подписки можно поставить внизу по центру.
""")
