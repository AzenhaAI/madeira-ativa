import subprocess, sys, glob, json, numpy as np
from faster_whisper import WhisperModel
m = WhisperModel("small", compute_type="int8")
out = {}
for f in sorted(glob.glob(sys.argv[1] + "/levada_serra_*_1080x1920.mp4")):
    if "quiz" in f: continue
    lg = f.split("_")[-2]
    a = np.frombuffer(subprocess.run(["ffmpeg", "-loglevel", "error", "-i", f, "-f", "f32le", "-ac", "1", "-ar", "16000", "-"], capture_output=True).stdout, np.float32)
    segs, _ = m.transcribe(a, language=lg)
    txt = " ".join(s.text.strip() for s in segs)
    lu = subprocess.run(["ffmpeg", "-i", f, "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True).stderr.split("Summary:")[-1]
    I = [l for l in lu.splitlines() if l.strip().startswith("I:")][0].strip()
    out[f.split("/")[-1]] = {"loud": I, "text": txt}
    print(f.split("/")[-1], I, "\n ", txt, "\n", flush=True)
json.dump(out, open(sys.argv[1] + "/qa_whisper.json", "w"), ensure_ascii=False, indent=1)
