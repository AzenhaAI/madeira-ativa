#!/usr/bin/env python3
"""Dub tracks + subtitles for the Cultural Map video: cm_{lang}.json -> .{lang}.m4a, .{lang}.srt, _{lang}.mp4 (burned subs)."""
import json, os, subprocess, sys, wave
import numpy as np
H = os.path.dirname(os.path.abspath(__file__)); SP = os.path.dirname(H)
sys.path.insert(0, f"{SP}/apprec")
from subs import make_cues, srt
VID = "/home/user/wt-cultural/youtube/video_cultural_map/bulldozer_cultural_map_1920x1080.mp4"
VOICES = {"pt": "pt_PT-tugão-medium", "de": "de_DE-thorsten-high", "ru": "ru_RU-dmitri-medium"}
LS = {"pt": 1.0, "de": 0.9, "ru": 0.92}; CAP = {"pt": 1.15, "de": 1.25, "ru": 1.25}
SR = 48000; EN = json.load(open(f"{H}/cm_en.json"))
TOTAL = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", VID], capture_output=True, text=True).stdout)


def load(p, rate):
    af = f"atempo={rate:.4f}," if rate > 1.001 else ""
    a = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", p, "-af", f"{af}aresample={SR}", "-f", "f32le", "-ac", "1", "-"], capture_output=True, check=True).stdout
    a = np.frombuffer(a, np.float32); idx = np.where(np.abs(a) > 10 ** (-45 / 20))[0]
    return a[max(0, idx[0] - 600): idx[-1] + 1500] if len(idx) else a


for lang in sys.argv[1:] or ["pt", "de", "ru"]:
    tr = json.load(open(f"{H}/cm_{lang}.json")); assert [t["id"] for t in tr] == [e["id"] for e in EN]
    vd = f"{H}/vo_{lang}"; os.makedirs(vd, exist_ok=True)
    vo = np.zeros(int((TOTAL + 2) * SR), np.float32); items = []; prev_end = 0.0; over = []; rates = []
    for i, (e, t) in enumerate(zip(EN, tr)):
        p = f"{vd}/{e['id']:03d}.wav"; key = t["say"] + "|" + VOICES[lang] + f"|{LS[lang]}"
        if not (os.path.exists(p) and open(p + ".txt").read() == key):
            subprocess.run(["python3", "-m", "piper", "-m", f"{SP}/tts/voices/{VOICES[lang]}.onnx", "-f", p, "--length-scale", str(LS[lang]), "--sentence-silence", "0.12"],
                           input=t["say"].encode(), check=True, capture_output=True)
            open(p + ".txt", "w").write(key)
        w = wave.open(p); d = w.getnframes() / w.getframerate()
        nxt = EN[i + 1]["start"] if i + 1 < len(EN) else TOTAL - 20.5
        start = max(e["start"], prev_end + 0.12); slot = max(0.5, nxt - 0.12 - start)
        rate = min(CAP[lang], d / slot) if d > slot else 1.0; rates.append(rate)
        a = load(p, rate); end = start + len(a) / SR
        if end > nxt + 0.05: over.append((e["id"], round(end - nxt, 2)))
        i0 = int(start * SR); vo[i0:i0 + len(a)] += a[:len(vo) - i0]; prev_end = end
        items.append((start, end, t["text"]))
    vo = vo[:int(TOTAL * SR)]
    wav = f"{H}/_{lang}.wav"
    with wave.open(wav, "wb") as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(vo, -1, 1) * 32767).astype(np.int16).tobytes())
    base = f"{H}/out/bulldozer_cultural_map_1920x1080"; os.makedirs(f"{H}/out", exist_ok=True)
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", wav, "-af", f"highpass=f=60,acompressor=threshold=-20dB:ratio=2.5,loudnorm=I=-14:TP=-1.5:LRA=11,aresample={SR},aformat=channel_layouts=stereo",
                    "-c:a", "aac", "-b:a", "192k", "-metadata:s:a:0", f"language={ {'pt':'por','de':'deu','ru':'rus'}[lang] }", f"{base}.{lang}.m4a"], check=True)
    srt(make_cues(items), f"{base}.{lang}.srt")
    print(lang, "overruns:", over, "| sped-up lines:", sum(r > 1.001 for r in rates), "max rate", round(max(rates), 3), flush=True)
