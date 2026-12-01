import json, os, subprocess, sys, numpy as np, onnxruntime as ort
from PIL import Image
S = ort.InferenceSession(sys.argv[1]); f = sys.argv[2]; out = sys.argv[3]; os.makedirs(out + "/flag", exist_ok=True)
def det(img):
    w, h = img.size; r = 640 / max(w, h); im = img.resize((int(w * r), int(h * r))); c = Image.new("RGB", (640, 640), (114, 114, 114)); c.paste(im, (0, 0))
    p = S.run(None, {"images": (np.asarray(c, np.float32) / 255).transpose(2, 0, 1)[None]})[0][0]
    return float(p[4].max()), float(max(p[6].max(), p[7].max(), p[9].max(), p[11].max()))   # person; car/motorcycle/bus/truck
pr = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-i", f, "-vf", "fps=2,scale=540:960", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
i = 0; hits = []; n = 540 * 960 * 3
while True:
    b = pr.stdout.read(n)
    if len(b) < n: break
    img = Image.frombytes("RGB", (540, 960), b); p, v = det(img)
    if p > 0.3 or v > 0.4:
        hits.append((i / 2, round(p, 2), round(v, 2)))
        if p > 0.3: img.save(f"{out}/flag/p_{i/2:06.1f}_{p:.2f}.jpg")
    i += 1
json.dump(hits, open(out + "/detect.json", "w")); print(i, "frames; hits:", hits)
