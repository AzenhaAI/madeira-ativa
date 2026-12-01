#!/usr/bin/env python3
"""PR 23 Levada da Azenha — vertical shorts: voiced story, voiced studio short, two text quizzes. EN/PT/DE/RU.
Reuses the picture/voice/subtitle functions of the first levada builder. All clip sound is muted; quiet CC0 music runs under the voice.
Usage: az_short.py [story|studio|quiz_trail|quiz_stone ...]"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); SPD = os.path.dirname(HERE)
src = open(f"{SPD}/levserra/lev_build.py").read(); src = src[:src.index("TITLE = {")]
src = src.replace('elif s == "end":', 'elif s in ("end", "endstudio"):').replace('"-i", endcard(), "-f"', '"-i", endcard(s), "-f"')
__file__ = f"{HERE}/az_short.py"; exec(src)
PH = {"board": f"{SPD}/alb2/fr/b/020.png", "capit": f"{SPD}/alb2/fr/capit.png"}
_ativa_end = endcard


def photo_jpg(key):
    p = f"{OUT}/ph_{key}.jpg"
    if not os.path.exists(p):
        im = Image.open(PH[key]).convert("RGB").resize((int(W_ * 1.15), int(H_ * 1.15)), Image.LANCZOS); im.save(p, quality=94)
    return p


def endcard(kind="end"):
    if kind == "end": return _ativa_end()
    p = f"{OUT}/endstudio.png"
    if os.path.exists(p): return p
    fr = Image.new("RGB", (W_, H_), "#16382A"); d = ImageDraw.Draw(fr)
    av = Image.open("/home/user/wt-cultural/youtube/01_avatar_800.png").convert("RGBA").resize((360, 360), Image.LANCZOS)
    m = Image.new("L", (360, 360), 0); ImageDraw.Draw(m).ellipse([0, 0, 359, 359], fill=255); fr.paste(av, (W_ // 2 - 180, 470), m)
    d.text((W_ / 2, 960), "Azenha.AI", font=F("InterDisplay-Black", 130), fill="#EAE3D2", anchor="mm")
    d.text((W_ / 2, 1070), "Apps and AI analytics, from Funchal", font=F("Inter-SemiBold", 46), fill="#C9A227", anchor="mm")
    d.text((W_ / 2, 1250), "azenha.ai", font=F("Inter-Bold", 64), fill="#EAE3D2", anchor="mm")
    fr.save(p); return p


def music(T, gain_db):
    o = f"{OUT}/_music_{int(T * 10)}_{abs(gain_db)}.wav"
    run("ffmpeg", "-loglevel", "error", "-y", "-i", f"{HERE}/music/calm_game.mp3", "-af", f"atrim=0:{T:.3f},volume={gain_db}dB,afade=t=in:d=0.6,afade=t=out:st={T - 2.2:.2f}:d=2.2", "-ac", "1", "-ar", str(SR), o)
    return np.frombuffer(subprocess.run(["ffmpeg", "-loglevel", "error", "-i", o, "-f", "f32le", "-ac", "1", "-ar", str(SR), "-"], capture_output=True).stdout, np.float32)


TITLES = {"story": {"en": ("PR 23 · CANIÇO, MADEIRA", "The levada we are named after"), "pt": ("PR 23 · CANIÇO, MADEIRA", "A levada que nos deu o nome"),
                    "de": ("PR 23 · CANIÇO, MADEIRA", "Die Levada, nach der wir heißen"), "ru": ("PR 23 · КАНИСУ, МАДЕЙРА", "Левада, давшая нам имя")},
          "studio": {"en": ("AZENHA.AI", "Why we are called Azenha"), "pt": ("AZENHA.AI", "Porque nos chamamos Azenha"),
                     "de": ("AZENHA.AI", "Warum wir Azenha heißen"), "ru": ("AZENHA.AI", "Почему мы Azenha")}}
FOOT = {"en": "Filmed 30 Nov 2026 · own footage", "pt": "Filmado a 30 nov 2026 · imagens próprias", "de": "Gefilmt am 30.11.2026 · eigene Aufnahmen", "ru": "Снято 30.11.2026 · своя съёмка"}
NAMES = {"story": "pr23_levada_da_azenha_story", "studio": "azenha_studio_why_the_name"}


def narrated(name):
    scenes = SC["videos"][name]["scenes"]
    vo = {lg: [tts(lg, sc["line"], SC["lines"][lg][sc["line"]]) for sc in scenes] for lg in LANGS}; durs = []
    for i, sc in enumerate(scenes):
        need = max(len(vo[lg][i]) / SR / (1.0 if lg == "en" else 1.12) for lg in LANGS) + 0.9
        durs.append(max(3.2, need + (1.0 if sc["src"].startswith("end") else 0)))
    pic = build_picture(name, [(sc["src"], d, True) for sc, d in zip(scenes, durs)]); T = sum(durs); t0s = np.cumsum([0] + durs[:-1]); mus = music(T, -24)
    for lg in LANGS:
        mix = np.zeros(int((T + 1) * SR), np.float32); mix[:len(mus)] += mus[:len(mix)]; items = []
        for i, sc in enumerate(scenes):
            a = vo[lg][i]; slot = durs[i] - 0.6; d = len(a) / SR
            if d > slot:
                tmp = f"{OUT}/_t.wav"
                with wave.open(tmp, "wb") as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(a, -1, 1) * 32767).astype(np.int16).tobytes())
                a = np.frombuffer(subprocess.run(["ffmpeg", "-loglevel", "error", "-i", tmp, "-af", f"atempo={min(1.15, d / slot):.3f}", "-f", "f32le", "-ac", "1", "-ar", str(SR), "-"], capture_output=True).stdout, np.float32)
            s0 = t0s[i] + 0.35; i0 = int(s0 * SR); mix[i0:i0 + len(a)] += a[:len(mix) - i0]; items.append((s0, s0 + len(a) / SR, SC["lines"][lg][sc["line"]]))
        wav = f"{OUT}/_{name}_{lg}.wav"
        with wave.open(wav, "wb") as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(mix[:int(T * SR)], -1, 1) * 32767).astype(np.int16).tobytes())
        k, t = TITLES[name][lg]
        ev = [(0.2, 4.2, "Kick", k), (0.2, 4.2, "Big", "{\\fs62}" + t), (0.2, 4.2, "Kick", "{\\an8\\fs30\\c&HEAF2F5&\\pos(540,410)}" + FOOT[lg])]
        endtxt = items[-1][2]
        if scenes[-1]["src"] == "end": ev.append((t0s[-1] + 0.3, T, "End", endtxt))
        ev += [(a, b, "Sub", "\\N".join(l)) for a, b, l in make_cues(items[:-1])]
        ass = f"{OUT}/{name}_{lg}.ass"; write_ass(ass, ev); srt(make_cues(items), f"{OUT}/{NAMES[name]}_{lg}.srt")
        burn(pic, ass, wav, f"{OUT}/{NAMES[name]}_{lg}_1080x1920.mp4"); print(name, lg, f"{T:.1f}s", flush=True)


QUIZ = {
 "quiz_trail": {"seq": [("hills", 2.8), ("start", 3.2), ("terr", 3.2), ("wall", 3.4), ("stones", 3.6), ("photo:board", 4.6), ("end", 3.2)], "out": "pr23_guess_the_trail",
  "en": ["GUESS THE TRAIL", "Clue 1", "1.3 km · about 20 minutes", "Clue 2", "Caniço, east of Funchal", "Clue 3", "Named after a water mill", "Clue 4", "The ruins of that mill are on the path", "Answer", "PR 23 Levada da Azenha", "Guess before the answer", "Official trail · open · check today's status in Madeira Ativa"],
  "pt": ["ADIVINHA O PERCURSO", "Pista 1", "1,3 km · cerca de 20 minutos", "Pista 2", "Caniço, a leste do Funchal", "Pista 3", "Tem o nome de um moinho de água", "Pista 4", "As ruínas desse moinho estão na vereda", "Resposta", "PR 23 Levada da Azenha", "Adivinha antes da resposta", "Percurso oficial · aberto · vê o estado de hoje na Madeira Ativa"],
  "de": ["ERRATE DEN WEG", "Hinweis 1", "1,3 km · etwa 20 Minuten", "Hinweis 2", "Caniço, östlich von Funchal", "Hinweis 3", "Benannt nach einer Wassermühle", "Hinweis 4", "Die Ruine dieser Mühle steht am Weg", "Antwort", "PR 23 Levada da Azenha", "Rate vor der Auflösung", "Offizieller Weg · offen · heutiger Status in Madeira Ativa"],
  "ru": ["УГАДАЙ ТРОПУ", "Подсказка 1", "1,3 км · около 20 минут", "Подсказка 2", "Канису, к востоку от Фуншала", "Подсказка 3", "Названа в честь водяной мельницы", "Подсказка 4", "Руины этой мельницы стоят на тропе", "Ответ", "PR 23 Levada da Azenha", "Угадай до ответа", "Официальная тропа · открыта · статус на сегодня в Madeira Ativa"]},
 "quiz_stone": {"seq": [("stones", 3.0), ("curve", 3.2), ("fall", 3.4), ("mill", 3.4), ("photo:board", 3.4), ("stones", 4.6), ("end", 3.2)], "out": "pr23_what_is_this_stone",
  "en": ["WHAT IS THIS STONE?", "Clue 1", "It lies on a levada path in Madeira", "Clue 2", "Water once turned it", "Clue 3", "It ground grain into flour", "Clue 4", "The trail is named after its mill", "Answer", "A millstone from an azenha, a water mill", "Guess before the answer", "PR 23 Levada da Azenha · Caniço · Madeira Ativa"],
  "pt": ["QUE PEDRA É ESTA?", "Pista 1", "Está numa vereda de levada na Madeira", "Pista 2", "A água fazia-a girar", "Pista 3", "Moía o grão em farinha", "Pista 4", "O percurso tem o nome do seu moinho", "Resposta", "Uma mó de uma azenha, um moinho de água", "Adivinha antes da resposta", "PR 23 Levada da Azenha · Caniço · Madeira Ativa"],
  "de": ["WAS IST DAS FÜR EIN STEIN?", "Hinweis 1", "Er liegt an einem Levada-Pfad auf Madeira", "Hinweis 2", "Wasser hat ihn einst gedreht", "Hinweis 3", "Er mahlte Korn zu Mehl", "Hinweis 4", "Der Weg ist nach seiner Mühle benannt", "Antwort", "Ein Mühlstein einer Azenha, einer Wassermühle", "Rate vor der Auflösung", "PR 23 Levada da Azenha · Caniço · Madeira Ativa"],
  "ru": ["ЧТО ЭТО ЗА КАМЕНЬ?", "Подсказка 1", "Он лежит на тропе вдоль левады на Мадейре", "Подсказка 2", "Когда-то его крутила вода", "Подсказка 3", "Он молол зерно в муку", "Подсказка 4", "Тропа названа в честь его мельницы", "Ответ", "Жёрнов азеньи, водяной мельницы", "Угадай до ответа", "PR 23 Levada da Azenha · Канису · Madeira Ativa"]}}


def quiz(name):
    Q = QUIZ[name]; seq = [(s, d, True) for s, d in Q["seq"]]; pic = build_picture(name, seq); t = np.cumsum([0] + [d for _, d, _ in seq]); T = t[-1]
    mus = music(T, -3); wav = f"{OUT}/_{name}.wav"
    with wave.open(wav, "wb") as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(mus[:int(T * SR)], -1, 1) * 32767).astype(np.int16).tobytes())
    for lg in LANGS:
        q = Q[lg]; ev = [(0.1, t[1], "Clue", "{\\fs92\\c&H0029D2FF&}" + q[0] + "\\N{\\fs50\\c&HEAF2F5&}" + q[11])]
        for k in range(4): ev.append((t[1 + k] + 0.1, t[2 + k], "Kick", q[1 + 2 * k])); ev.append((t[1 + k] + 0.1, t[2 + k], "Clue", q[2 + 2 * k]))
        ev.append((t[5] + 0.2, t[6], "Kick", q[9])); ev.append((t[5] + 0.2, t[6], "Clue", "{\\fs78\\c&H0029D2FF&}" + q[10] + "\\N{\\fs44\\c&HEAF2F5&}" + q[12]))
        ass = f"{OUT}/{name}_{lg}.ass"; write_ass(ass, ev); burn(pic, ass, wav, f"{OUT}/{Q['out']}_{lg}_1080x1920.mp4"); print(name, lg, f"{T:.1f}s", flush=True)


for what in (sys.argv[1:] or ["story", "studio", "quiz_trail", "quiz_stone"]):
    narrated(what) if what in NAMES else quiz(what)
