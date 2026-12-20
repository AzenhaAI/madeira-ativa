import json, sys, base64, urllib.request, os
OUT = os.path.dirname(os.path.abspath(__file__)) + "/out"; os.makedirs(OUT, exist_ok=True)
MODEL = os.environ.get("MODEL", "google/gemini-3.1-flash-image")
def gen(name, prompt):
    body = {"model": MODEL, "modalities": ["image", "text"], "messages": [{"role": "user", "content": prompt}],
            "image_config": {"aspect_ratio": "9:16"}, "usage": {"include": True}}
    req = urllib.request.Request("https://openrouter.ai/api/v1/chat/completions", data=json.dumps(body).encode(),
          headers={"Content-Type": "application/json", "Authorization": "Bearer sk-or-v1-dummy"})
    r = json.load(urllib.request.urlopen(req, timeout=180))
    msg = r["choices"][0]["message"]; imgs = msg.get("images") or []
    cost = (r.get("usage") or {}).get("cost")
    for i, im in enumerate(imgs[:1]):
        url = im["image_url"]["url"]; data = base64.b64decode(url.split(",", 1)[1])
        ext = "png" if "png" in url[:30] else "jpg"
        open(f"{OUT}/{name}.{ext}", "wb").write(data)
    print(name, "images:", len(imgs), "cost:", cost, (msg.get("content") or "")[:80].replace("\n", " "), flush=True)
    return cost
if __name__ == "__main__":
    P = json.load(open(sys.argv[1])); total = 0
    for name, prompt in P.items():
        if os.path.exists(f"{OUT}/{name}.png") or os.path.exists(f"{OUT}/{name}.jpg"): continue
        try: total += gen(name, prompt) or 0
        except Exception as e: print(name, "ERROR", e, flush=True)
    print("TOTAL", round(total, 4))
