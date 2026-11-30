#!/usr/bin/env python3
"""Levada da Serra do Faial shorts (9:16) from the owner's own footage: tour, history, quiz — EN/PT/DE/RU.
One picture edit per video; per language: voice (EN Kokoro bf_emma, PT/DE/RU Piper CC0), burned ASS titles + subtitles, SRT.
Usage: lev_build.py [tour|history|quiz ...]"""
import json, os, re, subprocess, sys, wave
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
H = os.path.dirname(os.path.abspath(__file__)); SP = os.path.dirname(H)
sys.path.insert(0, f"{SP}/tts"); sys.path.insert(0, f"{SP}/apprec")
from ktts import synth
from subs import make_cues, srt
RAW = f"{SP}/icloud/raw"; CL = f"{H}/clips"; OUT = f"{H}/out"; os.makedirs(OUT, exist_ok=True)
W_, H_, FPS, SR = 1080, 1920, 30, 48000
SC = json.load(open(f"{H}/script.json")); LANGS = ["en", "pt", "de", "ru"]
BG, CR, AC = "#1f4d32", "#f5f2ea", "#ffd229"
FD = "/usr/share/fonts/opentype/inter/"; F = lambda n, s: ImageFont.truetype(FD + n + ".otf", s)
PIPER = {"pt": "pt_PT-tugão-medium", "de": "de_DE-thorsten-high", "ru": "ru_RU-dmitri-medium"}
LS = {"pt": 1.0, "de": 0.92, "ru": 0.95}


def run(*a): subprocess.run(list(a), check=True)


def say(text, lang):
    for k in sorted(SC["say"][lang], key=len, reverse=True):
        if SC["say"][lang][k]: text = text.replace(k, SC["say"][lang][k])
    return text


def tts(lang, key, text):
    d = f"{OUT}/vo_{lang}"; os.makedirs(d, exist_ok=True); p = f"{d}/{key}.wav"; s = say(text, lang)
    if lang == "en":
        synth(text, p, "bf_emma", 1.08, SC["say"]["en"])
    else:
        k = s + "|" + PIPER[lang]
        if not (os.path.exists(p) and open(p + ".txt").read() == k):
            subprocess.run(["python3", "-m", "piper", "-m", f"{SP}/tts/voices/{PIPER[lang]}.onnx", "-f", p, "--length-scale", str(LS[lang])], input=s.encode(), check=True, capture_output=True)
            open(p + ".txt", "w").write(k)
    a = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", p, "-f", "f32le", "-ac", "1", "-ar", str(SR), "-"], capture_output=True, check=True).stdout
    a = np.frombuffer(a, np.float32); idx = np.where(np.abs(a) > 10 ** (-45 / 20))[0]
    return a[max(0, idx[0] - 1000): idx[-1] + 2000] if len(idx) else a


def clipdur(name):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f"{CL}/{name}.mp4"], capture_output=True, text=True).stdout)


# ---------------------------------------------------------------- stills: sign photo + end card
def photo_jpg(src):
    import pillow_heif; pillow_heif.register_heif_opener()
    p = f"{OUT}/{os.path.basename(src)}.jpg"
    if not os.path.exists(p):
        im = Image.open(f"{RAW}/{src}").convert("RGB"); r = max(W_ * 1.15 / im.size[0], H_ * 1.15 / im.size[1])
        im = im.resize((int(im.size[0] * r), int(im.size[1] * r)), Image.LANCZOS)
        x = (im.size[0] - int(W_ * 1.15)) // 2; y = (im.size[1] - int(H_ * 1.15)) // 2
        im.crop((x, y, x + int(W_ * 1.15), y + int(H_ * 1.15))).save(p, quality=94)
    return p


def endcard():
    p = f"{OUT}/endcard.png"
    if os.path.exists(p): return p
    fr = Image.new("RGB", (W_, H_), BG); d = ImageDraw.Draw(fr)
    ic = Image.open(f"{SP}/icons/ativa.png").convert("RGBA").resize((300, 300), Image.LANCZOS)
    m = Image.new("L", (300, 300), 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, 299, 299], 66, fill=255)
    ic.putalpha(Image.fromarray((np.asarray(m) * (np.asarray(ic.getchannel("A")) / 255)).astype("uint8"))); fr.paste(ic, (W_ // 2 - 150, 430), ic)
    f = F("InterDisplay-Black", 120); w1 = d.textlength("Madeira ", font=f); w2 = d.textlength("Ativa", font=f); x = (W_ - w1 - w2) / 2
    d.text((x, 880), "Madeira ", font=f, fill=CR, anchor="lm"); d.text((x + w1, 880), "Ativa", font=f, fill=AC, anchor="lm")
    bs = [Image.open(f"{SP}/badges/b_appstore.png").convert("RGBA"), Image.open(f"{SP}/badges/b_gplay.png").convert("RGBA")]
    bs = [b.resize((round(b.size[0] * 110 / b.size[1]), 110), Image.LANCZOS) for b in bs]; tot = sum(b.size[0] for b in bs) + 30; x = (W_ - tot) // 2
    for b in bs: fr.paste(b, (x, 1240), b); x += b.size[0] + 30
    d.text((W_ / 2, 1440), "azenha.ai/ativa", font=F("Inter-Bold", 54), fill=AC, anchor="mm")
    fr.save(p); return p


# ---------------------------------------------------------------- picture edit
def build_picture(name, scenes):
    """scenes: [(src, dur)] -> silent-ish mp4 with ambient audio track."""
    parts = []
    for i, (s, dur, mute) in enumerate(scenes):
        o = f"{OUT}/_{name}_{i:02d}.mp4"; parts.append(o)
        if s.startswith("photo:"):
            jp = photo_jpg(s[6:]); n = int(dur * FPS)
            run("ffmpeg", "-loglevel", "error", "-y", "-loop", "1", "-i", jp, "-f", "lavfi", "-i", f"anullsrc=r={SR}:cl=stereo", "-t", f"{dur:.3f}",
                "-vf", f"scale={int(W_*1.15)}:{int(H_*1.15)},zoompan=z='1+0.08*on/{n}':x='(iw-iw/zoom)/2':y='(ih-ih/zoom)/2':d={n}:s={W_}x{H_}:fps={FPS},format=yuv420p",
                "-c:v", "libx264", "-crf", "17", "-c:a", "aac", "-ar", str(SR), "-shortest", o)
        elif s == "end":
            run("ffmpeg", "-loglevel", "error", "-y", "-loop", "1", "-i", endcard(), "-f", "lavfi", "-i", f"anullsrc=r={SR}:cl=stereo", "-t", f"{dur:.3f}",
                "-vf", f"fps={FPS},format=yuv420p", "-c:v", "libx264", "-crf", "17", "-c:a", "aac", "-ar", str(SR), o)
        else:
            cd = clipdur(s); k = dur / cd                  # >1 = slow motion
            vf = f"setpts={min(k, 1.5):.4f}*PTS" + (f",tpad=stop_mode=clone:stop_duration={dur:.2f}" if k > 1.5 else "") + f",trim=duration={dur:.3f},fps={FPS},format=yuv420p"
            af = (f"volume=0," if mute else "volume=0.35,") + (f"atempo={1/min(k,1.5):.4f}," if 0.5 <= 1 / min(k, 1.5) <= 2 else "") + f"apad,atrim=duration={dur:.3f},afade=t=in:d=0.3,afade=t=out:st={max(0,dur-0.4):.2f}:d=0.4,aresample={SR}"
            run("ffmpeg", "-loglevel", "error", "-y", "-i", f"{CL}/{s}.mp4", "-vf", vf, "-af", af, "-c:v", "libx264", "-crf", "17", "-c:a", "aac", "-ac", "2", o)
    lst = f"{OUT}/_{name}.txt"; open(lst, "w").write("".join(f"file '{p}'\n" for p in parts))
    out = f"{OUT}/_{name}_pic.mp4"
    run("ffmpeg", "-loglevel", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", out)
    for p in parts: os.remove(p)
    return out


# ---------------------------------------------------------------- ASS overlays
def ass_time(x):
    h, r = divmod(max(0, x), 3600); m, s = divmod(r, 60); return f"{int(h)}:{int(m):02d}:{s:05.2f}"


def write_ass(path, events):
    head = f"""[Script Info]
ScriptType: v4.00+
PlayResX: {W_}
PlayResY: {H_}
WrapStyle: 0

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Sub,Inter SemiBold,52,&H00FFFFFF,&H00FFFFFF,&H00000000,&H50000000,0,0,0,0,100,100,0,0,4,14,0,2,80,80,470,1
Style: Kick,Inter Black,44,&H0029D2FF,&H00FFFFFF,&H00000000,&H6A000000,0,0,0,0,100,100,1,0,4,18,0,8,70,70,190,1
Style: Big,Inter Black,92,&H00EAF2F5,&H00FFFFFF,&H00000000,&H6A000000,0,0,0,0,100,100,0,0,4,22,0,8,70,70,280,1
Style: Clue,Inter Black,78,&H00EAF2F5,&H00FFFFFF,&H00000000,&H78000000,0,0,0,0,100,100,0,0,4,22,0,5,80,80,0,1
Style: End,Inter SemiBold,48,&H00EAF2F5,&H00FFFFFF,&H00000000,&H00000000,0,0,0,0,100,100,0,0,1,0,0,8,90,90,1040,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
    with open(path, "w") as f:
        f.write(head)
        for a, b, st, txt in events:
            f.write(f"Dialogue: 0,{ass_time(a)},{ass_time(b)},{st},,0,0,0,,{{\\fad(250,250)}}{txt}\n")


def burn(pic, ass, audio_wav, out):
    run("ffmpeg", "-loglevel", "error", "-y", "-i", pic, "-i", audio_wav, "-filter_complex",
        f"[0:v]ass={ass}:fontsdir={FD}[v];[0:a][1:a]amix=inputs=2:normalize=0,highpass=f=60,acompressor=threshold=-20dB:ratio=2.5,loudnorm=I=-14:TP=-1.5:LRA=11,aresample={SR},aformat=channel_layouts=stereo[a]",
        "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-crf", "21", "-maxrate", "8M", "-bufsize", "16M", "-preset", "medium", "-profile:v", "high", "-pix_fmt", "yuv420p",
        "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", "-shortest", out)


TITLE = {"en": ("MADEIRA · 550 YEARS OF WATER", "Why Madeira has levadas"), "pt": ("MADEIRA · 550 ANOS DE ÁGUA", "Porque há levadas na Madeira"),
         "de": ("MADEIRA · 550 JAHRE WASSER", "Warum Madeira Levadas hat"), "ru": ("МАДЕЙРА · 550 ЛЕТ ВОДЫ", "Зачем Мадейре левады")}
HTITLE = {"en": ("HOW THEY WERE BUILT", "550 years of levadas"), "pt": ("COMO FORAM FEITAS", "550 anos de levadas"),
          "de": ("WIE SIE GEBAUT WURDEN", "550 Jahre Levadas"), "ru": ("КАК ИХ СТРОИЛИ", "550 лет левад")}
FOOT = {"en": "Filmed 29 Nov 2026 · own footage", "pt": "Filmado a 29 nov 2026 · imagens próprias", "de": "Gefilmt am 29.11.2026 · eigene Aufnahmen", "ru": "Снято 29.11.2026 · своя съёмка"}


def narrated(name):
    vid = SC["videos"][name]; scenes = vid["scenes"]
    vo = {lg: [tts(lg, sc["line"], SC["lines"][lg][sc["line"]]) for sc in scenes] for lg in LANGS}
    durs = []
    for i, sc in enumerate(scenes):
        need = max(len(vo[lg][i]) / SR / (1.0 if lg == "en" else 1.12) for lg in LANGS) + 0.9
        durs.append(max(3.2, need + (0.8 if sc["src"] == "end" else 0)))
    pic = build_picture(name, [(sc["src"], d, sc.get("mute", False)) for sc, d in zip(scenes, durs)])
    T = sum(durs); t0s = np.cumsum([0] + durs[:-1])
    for lg in LANGS:
        mix = np.zeros(int((T + 1) * SR), np.float32); items = []
        for i, sc in enumerate(scenes):
            a = vo[lg][i]; slot = durs[i] - 0.6; d = len(a) / SR
            if d > slot:  # fit by tempo (max 1.15)
                tmp = f"{OUT}/_t.wav"
                with wave.open(tmp, "wb") as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(a, -1, 1) * 32767).astype(np.int16).tobytes())
                a = np.frombuffer(subprocess.run(["ffmpeg", "-loglevel", "error", "-i", tmp, "-af", f"atempo={min(1.15, d / slot):.3f}", "-f", "f32le", "-ac", "1", "-ar", str(SR), "-"], capture_output=True).stdout, np.float32)
            s0 = t0s[i] + 0.35; i0 = int(s0 * SR); mix[i0:i0 + len(a)] += a[:len(mix) - i0]
            items.append((s0, s0 + len(a) / SR, SC["lines"][lg][sc["line"]]))
        wav = f"{OUT}/_{name}_{lg}.wav"
        with wave.open(wav, "wb") as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(mix[:int(T * SR)], -1, 1) * 32767).astype(np.int16).tobytes())
        cues = make_cues(items[:-1])  # end card line shown as end text instead of a subtitle
        k, t = (TITLE if name == "tour" else HTITLE)[lg]
        ev = [(0.2, 4.2, "Kick", k), (0.2, 4.2, "Big", "{\\fs66}" + t), (t0s[-1] + 0.3, T, "End", items[-1][2])]
        ev += [(a, b, "Sub", "\\N".join(l)) for a, b, l in cues]
        if name == "tour":
            si = next(i for i, sc in enumerate(scenes) if sc["line"] == "t10")
            ev.append((t0s[si] + 0.15, t0s[si] + 2.4, "Clue", "{\\an5\\pos(540,820)\\fs190\\c&HFFFFFF&\\3c&H4545D6&\\4c&H4545D6&}" + {"en": "STOP", "pt": "PARE", "de": "STOPP", "ru": "СТОП"}[lg]))
        ev.append((0.2, 4.2, "Kick", "{\\an8\\fs30\\c&HEAF2F5&\\pos(540,410)}" + FOOT[lg]))
        ass = f"{OUT}/{name}_{lg}.ass"; write_ass(ass, ev)
        srt(make_cues(items), f"{OUT}/levada_serra_{name}_{lg}.srt")
        burn(pic, ass, wav, f"{OUT}/levada_serra_{name}_{lg}_1080x1920.mp4")
        print(name, lg, f"{T:.1f}s", flush=True)


QUIZ = {"en": ["WHY IS THERE TAPE HERE?", "Clue 1", "East Madeira, about 830 m up", "Clue 2", "A water house where three levadas meet", "Clue 3", "A sign in four languages", "Clue 4", "Beyond it: an official PR trail", "Answer", "PR 10 Levada do Furado is closed", "Guess before the answer", "Officially closed · filmed 29 Nov 2026 · check today's status in Madeira Ativa"],
        "pt": ["PORQUE HÁ FITA AQUI?", "Pista 1", "Leste da Madeira, a cerca de 830 m", "Pista 2", "Uma casa da água onde se juntam três levadas", "Pista 3", "Um aviso em quatro línguas", "Pista 4", "Para lá: um percurso PR oficial", "Resposta", "O PR 10 Levada do Furado está fechado", "Adivinha antes da resposta", "Fechado oficialmente · filmado a 29 nov 2026 · vê o estado de hoje na Madeira Ativa"],
        "de": ["WARUM HÄNGT HIER ABSPERRBAND?", "Hinweis 1", "Ost-Madeira, etwa 830 m hoch", "Hinweis 2", "Ein Wasserhaus, an dem drei Levadas zusammentreffen", "Hinweis 3", "Ein Schild in vier Sprachen", "Hinweis 4", "Dahinter: ein offizieller PR-Weg", "Antwort", "PR 10 Levada do Furado ist gesperrt", "Rate vor der Auflösung", "Offiziell gesperrt · gefilmt am 29.11.2026 · heutiger Status in Madeira Ativa"],
        "ru": ["ПОЧЕМУ ЗДЕСЬ ЛЕНТА?", "Подсказка 1", "Восток Мадейры, высота около 830 м", "Подсказка 2", "Водный домик, где сходятся три левады", "Подсказка 3", "Табличка на четырёх языках", "Подсказка 4", "За ней: официальная тропа PR", "Ответ", "PR 10 Levada do Furado закрыта", "Угадай до ответа", "Закрыта официально · снято 29.11.2026 · статус на сегодня в Madeira Ativa"]}


def quiz():
    seq = [("closed2", 2.8, True), ("straight", 3.2, True), ("water2", 3.2, True), ("closed1", 3.4, True), ("closed2", 3.4, True), ("closed1", 4.4, True), ("end", 3.2, True)]
    pic = build_picture("quiz", seq); t = np.cumsum([0] + [d for _, d, _ in seq]); T = t[-1]
    sil = f"{OUT}/_qmusic.wav"
    run("ffmpeg", "-loglevel", "error", "-y", "-i", f"{H}/music/calm_game.mp3", "-af", f"atrim=0:{T:.3f},afade=t=in:d=0.5,afade=t=out:st={T - 2:.2f}:d=2", "-ac", "1", "-ar", str(SR), sil)
    for lg in LANGS:
        q = QUIZ[lg]
        ev = [(0.1, t[1], "Clue", "{\\fs96\\c&H0029D2FF&}" + q[0] + "\\N{\\fs50\\c&HEAF2F5&}" + q[11])]
        for k in range(4):
            ev.append((t[1 + k] + 0.1, t[2 + k], "Kick", q[1 + 2 * k])); ev.append((t[1 + k] + 0.1, t[2 + k], "Clue", q[2 + 2 * k]))
        ev.append((t[5] + 0.2, t[6], "Kick", q[9])); ev.append((t[5] + 0.2, t[6], "Clue", "{\\fs80\\c&H0029D2FF&}" + q[10] + "\\N{\\fs44\\c&HEAF2F5&}" + q[12]))
        ass = f"{OUT}/quiz_{lg}.ass"; write_ass(ass, ev)
        burn(pic, ass, sil, f"{OUT}/levada_serra_quiz_{lg}_1080x1920.mp4"); print("quiz", lg, f"{T:.1f}s", flush=True)


for what in (sys.argv[1:] or ["tour", "history", "quiz"]):
    narrated(what) if what != "quiz" else quiz()
