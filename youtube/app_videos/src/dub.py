#!/usr/bin/env python3
"""Dubbed audio tracks + subtitles for an app video.
Each translated line is spoken (Piper, CC0 voices) and placed at the English line's start; if it is longer than its slot
it is sped up (max x1.3) and may push the next line slightly. The FX stem (app audio + room tone) is shared by all tracks.
Outputs per language: <name>.<lang>.m4a, <name>.<lang>.srt, and a burned-subtitle MP4 <name>_<lang>.mp4.
Usage: dub.py <app> <name> [langs=pt,de,ru]
"""
import json, os, re, subprocess, sys, wave
import numpy as np
H_ = os.path.dirname(os.path.abspath(__file__)); SP = os.path.dirname(H_)
APP, NAME = sys.argv[1:3]; LANGS = (sys.argv[3] if len(sys.argv) > 3 else "pt,de,ru").split(",")
OUT = f"{H_}/out_{APP}"; SR = 48000
L = json.load(open(f"{OUT}/{NAME}_lines.json")); TOTAL = L["total"]
VOICES = {"pt": "pt_PT-tugão-medium", "de": "de_DE-thorsten-high", "ru": "ru_RU-dmitri-medium"}
LS = {"pt": 1.0, "de": 0.9, "ru": 0.92}
CAP = {"pt": 1.15, "de": 1.25, "ru": 1.25}
sys.path.insert(0, H_); from subs import make_cues, srt
SAY = {
    "pt": [(r"(?:em |no |na )?azenha\.ai/\w+", "no link da descrição"), (r"azenha\.ai", "azenha ponto ai"), (r"App Store", "Ép Stór"), (r"Google Play", "Gúgol Plêi"), (r"\bbrowser\b", "bráuzer"), (r"Kuwait", "Koweit"), (r"\bNVDA\b", "ene vê dê á"), (r"\bAMD\b", "á eme dê"), (r"\bMIUT\b", "M I U T"),
           (r"\bAI\b", "ai"), (r"PapaGaio", "Papagaio"), (r"BullDozer", "Buldôzer"), (r"AlfaCat", "Alfa Cat"), (r"S&P 500", "S and P quinhentos")],
    "de": [(r"(?:auf |unter )?azenha\.ai/\w+", "über den Link in der Beschreibung"), (r"Reader", "Rieder"), (r"\bScore\b", "Punktestand"), (r"azenha\.ai", "azenha punkt ai"), (r"\bNVDA\b", "N V D A"), (r"\bAMD\b", "A M D"), (r"\bMIUT\b", "M I U T"),
           (r"\bAI\b", "Ei Ei"), (r"PapaGaio", "Papagaio"), (r"BullDozer", "Bulldohser"), (r"AlfaCat", "Alfa Kett"), (r"S&P 500", "S und P fünfhundert"), (r"Madeira", "Madeira")],
    "ru": [(r"(?:на |по адресу )?azenha\.ai/\w+", "по ссылке в описании"), (r"(\d+),(\d)\b", r"\1 и \2 десятых"), (r"(\d+),(\d\d)\b", r"\1 и \2 сотых"), (r"Reader", "Ридер"), (r"Telegram", "Телеграм"), (r"iPhone", "айфон"), (r"Android", "андроид"), (r"Windows", "виндоус"), (r"App Store", "эп стор"), (r"Google Play", "гугл плэй"), (r"Mac\b", "мак"), (r"azenha\.ai", "азенья точка эй-ай"), (r"Azenha\.AI", "Азенья эй-ай"), (r"\bNVDA\b", "эн-ви-ди-эй"), (r"\bAMD\b", "эй-эм-ди"),
           (r"\bMIUT\b", "ми-ют"), (r"\bAI\b", "эй-ай"), (r"PapaGaio", "Папагайу"), (r"BullDozer", "Бульдозер"), (r"AlfaCat", "Альфакэт"), (r"Madeira Ativa", "Мадейра Атива"),
           (r"S&P 500", "эс-энд-пи пятьсот"), (r"bulldozer", "бульдозер"), (r"papagaio", "папагайу"), (r"alfacat", "альфакэт"), (r"Madeira", "Мадейра"), (r"Porto Santo", "Порту-Санту")],
}


def say(t, lang):
    for a, b in SAY[lang]: t = re.sub(a, b, t)
    return t


def load(path, rate=1.0):
    af = f"atempo={rate:.3f}," if rate > 1.001 else ""
    a = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", path, "-af", af + "aresample=48000", "-f", "f32le", "-ac", "1", "-ar", str(SR), "-"], capture_output=True, check=True).stdout
    return np.frombuffer(a, np.float32)


def wrap(text, n=42):
    words, lines, cur = text.split(), [], ""
    for w in words:
        c = (cur + " " + w).strip()
        if len(c) <= n: cur = c
        else: lines.append(cur); cur = w
    if cur: lines.append(cur)
    return lines


def ts(x):
    h, r = divmod(x, 3600); m, s_ = divmod(r, 60); return f"{int(h):02d}:{int(m):02d}:{int(s_):02d},{int((s_ - int(s_)) * 1000):03d}"


fx = np.load(f"{OUT}/{NAME}_fx.npy")
cs = np.concatenate([[0], np.cumsum(np.abs(fx))]); env = np.zeros_like(fx); k = 2400; env[k // 2:k // 2 + len(fx) - k + 1] = (cs[k:] - cs[:-k]) / k
duck = np.where(env > 0.01, 0.35, 1.0).astype(np.float32)
lines = L["lines"]; cnt = {}
for ln in lines:
    sid = ln["scene"]; ln["key"] = f"{sid}_{cnt.get(sid, 0)}"; cnt[sid] = cnt.get(sid, 0) + 1
for lang in LANGS:
    tr = json.load(open(f"{SP}/i18n/{APP}_{lang}.json"))["lines"]
    sp_ = f"{SP}/i18n/{APP}_{lang}_say.json"; SAYF = json.load(open(sp_))["lines"] if os.path.exists(sp_) else {}
    vd = f"{OUT}/dub_{lang}"; os.makedirs(vd, exist_ok=True)
    vo = np.zeros(int((TOTAL + 2) * SR), np.float32); items = []; prev_end = 0.0; over = []
    for i, ln in enumerate(lines):
        text = tr[ln["key"]]; spoken = say(SAYF.get(ln["key"], text), lang)
        p = f"{vd}/{ln['key']}.wav"; key = spoken + "|" + VOICES[lang] + f"|{LS[lang]}"
        if not (os.path.exists(p) and open(p + ".txt").read() == key):
            subprocess.run(["python3", "-m", "piper", "-m", f"{SP}/tts/voices/{VOICES[lang]}.onnx", "-f", p, "--length-scale", str(LS[lang]), "--sentence-silence", "0.12"],
                           input=spoken.encode(), check=True, capture_output=True)
            open(p + ".txt", "w").write(key)
        w = wave.open(p); d = w.getnframes() / w.getframerate()
        nxt = lines[i + 1]["t0"] if i + 1 < len(lines) else TOTAL - 0.3
        start = max(ln["t0"], prev_end + 0.08)
        slot = max(0.5, nxt - 0.1 - start)
        rate = min(CAP[lang], d / slot) if d > slot else 1.0
        a = load(p, rate); end = start + len(a) / SR
        if end > nxt + 0.05: over.append((ln["key"], round(end - nxt, 2)))
        i0 = int(start * SR); vo[i0:i0 + len(a)] += a[:len(vo) - i0]; prev_end = end
        items.append((start, end, text))
    cues = make_cues(items, L.get("top", []))
    n = min(len(vo), len(fx)); mix = vo[:n] * duck[:n] + fx[:n]
    wav = f"{OUT}/{NAME}.{lang}.wav"
    with wave.open(wav, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(mix, -1, 1) * 32767).astype(np.int16).tobytes())
    m4a = f"{OUT}/{NAME}.{lang}.m4a"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", wav, "-af", "highpass=f=70,acompressor=threshold=-20dB:ratio=2.5:attack=8:release=120,loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000,aformat=channel_layouts=stereo",
                    "-c:a", "aac", "-b:a", "192k", m4a], check=True)
    os.remove(wav)
    srt(cues, f"{OUT}/{NAME}.{lang}.srt")
    print(lang, "lines", len(lines), "overruns", len(over), over[:6])
