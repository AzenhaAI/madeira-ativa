"""Shared long-video engine: narration -> timeline -> HTML scenes captured frame by frame -> 1920x1080 MP4.

A video is a folder with make.py (uses this module) and scenes.js (templates). See README.md.
"""
import hashlib, json, os, re, shutil, subprocess, sys, time, wave
import numpy as np, soundfile as sf

HERE = os.path.dirname(os.path.abspath(__file__)); LV = os.path.dirname(HERE)
sys.path.insert(0, LV)
__all__ = ["Video", "say", "pause", "synth", "LV", "SR"]
SR, FPS = 48000, 30
CACHE = f"{LV}/vocache"; os.makedirs(CACHE, exist_ok=True)
_K = None

# spoken respellings for the English narrator only; captions keep the original spelling
PRON = {"MIUT": "M I U T", "PapaGaio": "Papa-guy-oo", "azenha": "a-zenya", "Azenha": "a-zenya", "Azenha.AI": "a-zenya dot A I",
        "Funchal": "Foon-shahl", "Machico": "Mah-sheek-oo", "Porto Moniz": "Porto Moneesh"}


def _say(t, pron):
    p = dict(PRON); p.update(pron or {})
    for k in sorted(p, key=len, reverse=True):
        t = re.sub(r"(?<![\w-])" + re.escape(k) + r"(?![\w-])", p[k], t)
    return re.sub(r"\bPR (\d)", r"P R \1", t)


def _trim(a, sr, th=0.008, pre=0.02, post=0.06):
    i = np.where(np.abs(a) > th)[0]
    return a if len(i) == 0 else a[max(0, i[0] - int(pre * sr)):min(len(a), i[-1] + int(post * sr))]


def synth(text, voice, speed, pron=None, spoken=None):
    """Returns (path, seconds). voice: a Kokoro voice, or 'pt:<Gemini voice>' for European Portuguese,
    or 'br:<Kokoro p* voice>' for Brazilian Portuguese. `spoken` overrides what is said (caption stays `text`)."""
    global _K
    s = spoken or text
    if voice.startswith("pt:"):
        from ptvoice import pt
        src = pt(s, voice[3:]); a, sr = sf.read(src, dtype="float32")
    else:
        br = voice.startswith("br:"); v = voice[3:] if br else voice
        said = s if br else _say(s, pron)
        src = f"{CACHE}/{hashlib.md5(f'{said}|{v}|{speed}'.encode()).hexdigest()[:14]}.wav"
        if not os.path.exists(src):
            if _K is None:
                from kokoro_onnx import Kokoro
                _K = Kokoro(f"{LV}/tts/kokoro-v1.0.onnx", f"{LV}/tts/voices-v1.0.bin")
            a, sr = _K.create(said, voice=v, speed=speed, lang="pt-br" if br else ("en-gb" if v[0] == "b" else "en-us"))
            sf.write(src, a, sr)
        a, sr = sf.read(src, dtype="float32")
    a = _trim(a, sr)
    n = int(len(a) * SR / sr); a = np.interp(np.linspace(0, len(a) - 1, n), np.arange(len(a)), a).astype(np.float32) if sr != SR else a
    act = a[np.abs(a) > 0.02]; rms = float(np.sqrt((act ** 2).mean())) if len(act) else 0.1
    a = a * (0.125 / max(rms, 1e-4)); pk = np.abs(a).max()
    if pk > 0.89:
        a = np.tanh(a / 0.89 * 0.95) * 0.89
    return a, len(a) / SR


# ---- items of a scene's soundtrack
def say(text, v=None, cue=None, gap=0.32, speed=None, spoken=None, cap=True):
    return dict(k="say", text=text, v=v, cue=cue, gap=gap, speed=speed, spoken=spoken, cap=cap)


def pause(sec, cue=None):
    return dict(k="pause", sec=sec, cue=cue)


# ---- synthesised sound effects (our own waves, nothing sampled)
def _env(n, a, d):
    t = np.arange(n) / SR; return np.minimum(1, t / a) * np.exp(-t / d)


def _fx(name):
    if name == "tick":
        n = int(.09 * SR); t = np.arange(n) / SR; return .20 * np.sin(2 * np.pi * 1150 * t) * _env(n, .002, .016)
    if name == "tock":
        n = int(.12 * SR); t = np.arange(n) / SR; return .24 * np.sin(2 * np.pi * 820 * t) * _env(n, .002, .022)
    if name == "ding":
        n = int(1.1 * SR); t = np.arange(n) / SR
        return .16 * (np.sin(2 * np.pi * 880 * t) + .5 * np.sin(2 * np.pi * 1318.5 * t) + .22 * np.sin(2 * np.pi * 2637 * t)) * _env(n, .004, .26)
    if name == "rise":
        o = np.zeros(int(1.3 * SR))
        for i, f in enumerate((523.25, 659.25, 783.99)):
            n = int(.9 * SR); t = np.arange(n) / SR; s = int(i * .11 * SR)
            o[s:s + n] += .13 * (np.sin(2 * np.pi * f * t) + .3 * np.sin(4 * np.pi * f * t)) * _env(n, .005, .25)
        return o
    if name == "whoosh":
        n = int(.42 * SR); r = np.random.default_rng(4).standard_normal(n); r = np.convolve(r, np.ones(22) / 22, "same")
        return .30 * r * np.sin(np.pi * np.arange(n) / n) ** 2
    if name == "pop":
        n = int(.12 * SR); t = np.arange(n) / SR; return .20 * np.sin(2 * np.pi * (420 + 900 * t / .12) * t) * _env(n, .003, .03)
    raise KeyError(name)


def srt_time(t):
    ms = int(round(t * 1000)); return "%02d:%02d:%02d,%03d" % (ms // 3600000, ms // 60000 % 60, ms // 1000 % 60, ms % 1000)


def mmss(t):
    t = int(t); return "%d:%02d" % (t // 60, t % 60)


class Video:
    def __init__(self, name, folder, voice="af_heart", speed=1.05, pron=None, theme=None):
        self.name, self.dir, self.voice, self.speed, self.pron, self.theme = name, os.path.abspath(folder), voice, speed, pron, theme or {}
        self.scenes = []; self.t = 0.0; self.audio = []; self.caps = []; self.chapters = []
        self.out = f"{LV}/out/{name}"; os.makedirs(self.out, exist_ok=True)

    def scene(self, tpl, data=None, vo=(), chapter=None, lead=0.45, tail=0.55, min=0, fx=()):
        """Adds one scene. fx: (sound, anchor, offset); anchor is a cue name, 'cue.end', or a number of seconds from scene start.
        'ticks' as sound lays one tick per second over the cue."""
        t, cues, lines = lead, {}, []
        for it in vo:
            if it["k"] == "pause":
                if it["cue"]: cues[it["cue"]] = [round(t, 3), round(t + it["sec"], 3)]
                t += it["sec"]; continue
            a, d = synth(it["text"], it["v"] or self.voice, it["speed"] or self.speed, self.pron, it["spoken"])
            self.audio.append((self.t + t, a)); lines.append([round(t, 3), round(t + d, 3)])
            if it["cue"]: cues[it["cue"]] = lines[-1]
            if it["cap"]: self.caps.append((self.t + t, self.t + t + d, it["text"]))
            t += d + it["gap"]
        dur = max(t + tail, min); dur = round(dur * FPS) / FPS
        for f in fx:
            nm, anc, off = (list(f) + [0])[:3]
            if isinstance(anc, (int, float)): at = anc
            else: at = cues[anc.replace(".end", "")][1 if anc.endswith(".end") else 0]
            if nm == "ticks":
                a, b = cues[anc]; k = 0
                while a + k < b - 0.05:
                    self.audio.append((self.t + a + k, _fx("tock" if b - (a + k) <= 1.05 else "tick"))); k += 1
            else: self.audio.append((self.t + at + off, _fx(nm)))
        if chapter: self.chapters.append((0.0 if not self.chapters else self.t, chapter))
        self.scenes.append(dict(tpl=tpl, t0=round(self.t, 4), dur=round(dur, 4), lines=lines, cues=cues, data=data or {}, i=len(self.scenes)))
        self.t += dur
        return self

    # ---- outputs
    def _write_audio(self):
        n = int((self.t + .1) * SR); mix = np.zeros(n + SR * 3, np.float32)
        for at, a in self.audio:
            i = int(at * SR); mix[i:i + len(a)] += a
        mix = mix[:n]; pk = np.abs(mix).max()
        if pk > .97: mix *= .97 / pk
        raw = f"{self.out}/mix.wav"; sf.write(raw, mix, SR)
        r = subprocess.run(["ffmpeg", "-hide_banner", "-i", raw, "-af", "loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json", "-f", "null", "-"], capture_output=True, text=True).stderr
        m = json.loads(r[r.rindex("{"):r.rindex("}") + 1])
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", raw, "-af",
                        f"loudnorm=I=-14:TP=-1.5:LRA=11:measured_I={m['input_i']}:measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}:measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true",
                        "-ar", "48000", "-ac", "2", "-c:a", "aac", "-b:a", "192k", f"{self.out}/audio.m4a"], check=True)

    def _write_text(self):
        out = []
        for a, b, text in self.caps:
            parts, cur = [], ""
            for w in text.split():
                if len(cur) + len(w) + 1 > 80 or (len(cur) > 42 and cur[-1:] in ".,;:?!"): parts.append(cur); cur = w
                else: cur = (cur + " " + w).strip()
            if cur: parts.append(cur)
            if len(parts) > 1 and len(parts[-1]) < 14 and len(parts[-2]) + len(parts[-1]) < 84: parts[-2:] = [parts[-2] + " " + parts[-1]]
            tot = sum(map(len, parts)); t = a
            for p in parts:
                d = (b - a) * len(p) / tot
                if len(p) > 42:
                    k = min((i for i, c in enumerate(p) if c == " "), key=lambda i: abs(i - len(p) / 2)); p = p[:k] + "\n" + p[k + 1:]
                out.append([t, t + d, p]); t += d
        for x, y in zip(out, out[1:]):
            x[1] = min(max(x[1], x[0] + .7), y[0] - .02) if y[0] > x[0] + .1 else x[1]
        open(f"{self.out}/{self.name}.en.srt", "w").write("".join(f"{i}\n{srt_time(a)} --> {srt_time(b)}\n{p}\n\n" for i, (a, b, p) in enumerate(out, 1)))
        open(f"{self.out}/chapters.txt", "w").write("\n".join(f"{mmss(t)} {c}" for t, c in self.chapters) + "\n")
        json.dump(dict(name=self.name, dur=self.t, fps=FPS, theme=self.theme, scenes=self.scenes), open(f"{self.out}/timeline.json", "w"), ensure_ascii=False)

    def _page(self):
        """player page = engine core + the video's scenes.js + the timeline, written beside the output"""
        css = open(f"{HERE}/base.css").read(); core = open(f"{HERE}/core.js").read(); sc = open(f"{self.dir}/scenes.js").read()
        x = f"{self.dir}/scenes.css"; css += open(x).read() if os.path.exists(x) else ""
        tl = open(f"{self.out}/timeline.json").read().replace("</", "<\\/")
        p = f"{self.out}/player.html"
        open(p, "w").write(f"<!doctype html><meta charset=utf-8><style>{css}</style><div id=bg></div><div id=stage></div><script>const TL={tl};</script><script>{core}</script><script>{sc}</script><script>BOOT()</script>")
        return p

    def build(self):
        """CLI: make.py [audio|shots t1,t2,..|shots all|render]"""
        cmd = sys.argv[1] if len(sys.argv) > 1 else "audio"
        self._write_text(); page = self._page()
        print(f"{self.name}: {mmss(self.t)} ({self.t:.1f} s), {len(self.scenes)} scenes"); print(open(f"{self.out}/chapters.txt").read())
        if cmd == "audio":
            self._write_audio()
        elif cmd == "shots":
            a = sys.argv[2] if len(sys.argv) > 2 else "all"
            if a == "all": ts = [s["t0"] + s["dur"] * .86 for s in self.scenes]
            elif a.startswith("s"): ts = [self.scenes[int(k)]["t0"] + self.scenes[int(k)]["dur"] * float(f or .86) for k, _, f in (q.partition("@") for q in a.replace("s", "").split(","))]
            else: ts = [float(x) for x in a.split(",")]
            d = f"{self.out}/shots"; shutil.rmtree(d, ignore_errors=True); os.makedirs(d)
            subprocess.run(["node", f"{HERE}/capture.js", "shots", page, d, ",".join("%.3f" % t for t in ts)], check=True)
            if len(ts) > 1:
                subprocess.run(["ffmpeg", "-v", "error", "-y", "-framerate", "1", "-pattern_type", "glob", "-i", f"{d}/*.jpg", "-vf", f"scale=640:-1,tile=4x{-(-min(len(ts), 24) // 4)}:padding=6:margin=6", f"{d}/sheet_%d.jpg"], check=True)
            print("shots in", d)
        elif cmd == "render":
            t0 = time.time(); self._write_audio(); W = int(os.environ.get("WORKERS", 4)); N = round(self.t * FPS)
            seg = f"{self.out}/seg"; shutil.rmtree(seg, ignore_errors=True); os.makedirs(seg)
            cuts = [round(N * k / W) for k in range(W + 1)]
            ps = [subprocess.Popen(["node", f"{HERE}/capture.js", "video", page, f"{seg}/{k}.mp4", str(cuts[k]), str(cuts[k + 1])]) for k in range(W)]
            if any(p.wait() for p in ps): raise SystemExit("capture failed")
            open(f"{seg}/list.txt", "w").write("".join(f"file '{k}.mp4'\n" for k in range(W)))
            mp4 = f"{self.out}/{self.name}_1920x1080.mp4"
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", f"{seg}/list.txt", "-i", f"{self.out}/audio.m4a", "-map", "0:v", "-map", "1:a", "-c", "copy", "-t", f"{self.t:.3f}", "-movflags", "+faststart", mp4], check=True)
            shutil.rmtree(seg); print("done", mp4, os.path.getsize(mp4) // 1048576, "MB in", round(time.time() - t0), "s")
