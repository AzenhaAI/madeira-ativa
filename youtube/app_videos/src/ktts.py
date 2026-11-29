"""Kokoro TTS helper (Apache-2.0 model + voices). synth(text, path, voice) -> seconds; cached by text+voice."""
import os, re, soundfile as sf
from kokoro_onnx import Kokoro
_K = None
D = os.path.dirname(os.path.abspath(__file__))
PRON = {}
def say(t, pron=None):
    for k in sorted((pron or PRON), key=len, reverse=True):
        t = re.sub(r"(?<!\w)" + re.escape(k) + r"(?!\w)", (pron or PRON)[k], t)
    return t
def synth(text, path, voice="af_heart", speed=1.0, pron=None):
    global _K
    key = f"{say(text, pron)}|{voice}|{speed}"
    if os.path.exists(path) and os.path.exists(path + ".txt") and open(path + ".txt").read() == key:
        return sf.info(path).duration
    if _K is None:
        _K = Kokoro(f"{D}/kokoro/kokoro-v1.0.onnx", f"{D}/kokoro/voices-v1.0.bin")
    a, sr = _K.create(say(text, pron), voice=voice, speed=speed, lang="en-gb" if voice[0] == "b" else "en-us")
    sf.write(path, a, sr); open(path + ".txt", "w").write(key)
    return len(a) / sr
