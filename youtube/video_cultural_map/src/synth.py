import json, os, re, subprocess, wave, sys
L = os.path.dirname(os.path.abspath(__file__))
M = f"{L}/../tts/voices/en_US-libritts_r-medium.onnx"
PRON = {"BullDozer": "Bulldozer", "Welzel": "Veltsel", "Sixty-three": "Sixty three", "sixty-three": "sixty three"}
def say(t):
    for k, v in PRON.items(): t = re.sub(r"\b" + re.escape(k) + r"\b", v, t)
    # read decimals like "zero point five seven four"
    t = re.sub(r"\b0\.(\d+)\b", lambda m: "zero point " + " ".join("zero one two three four five six seven eight nine".split()[int(c)] for c in m.group(1)), t)
    return t
sc = json.load(open(f"{L}/script.json")); out = []
for ci, ch in enumerate(sc["chapters"]):
    for si, (text, cue) in enumerate(ch["sentences"]):
        p = f"{L}/vo/c{ci}_s{si:02d}.wav"; key = say(text) + "|14"
        if not (os.path.exists(p) and os.path.exists(p + ".txt") and open(p + ".txt").read() == key):
            subprocess.run(["python3", "-m", "piper", "-m", M, "--speaker", "14", "-f", p, "--length-scale", "0.97"], input=say(text).encode(), check=True, capture_output=True)
            open(p + ".txt", "w").write(key)
        w = wave.open(p); out.append((ci, si, w.getnframes() / w.getframerate()))
json.dump(out, open(f"{L}/vo/durs.json", "w"))
GAP = 0.75
for ci, ch in enumerate(sc["chapters"]):
    d = [x[2] for x in out if x[0] == ci]; tot = sum(d) + GAP * len(d) + 0.8
    nxt = sc["chapters"][ci + 1]["start"] if ci + 1 < len(sc["chapters"]) else ch["start"] + 30
    print(f"{ch['start']:4d}s {ch['title'][:34]:34s} vo {tot:6.1f}s / slot {nxt - ch['start']:4d}s  {'OVER' if tot > nxt - ch['start'] else ''}")
