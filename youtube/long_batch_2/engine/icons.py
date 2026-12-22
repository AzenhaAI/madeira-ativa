"""icons(names) -> dict name -> inline svg markup. 'flag:pt' = circle-flags (MIT), 'noto:x' = Noto (Apache 2.0), else Fluent Emoji (MIT)."""
import json, os, re
B = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "icons")
F = {"flag": "iconify-json-circle-flags-1.2.15", "noto": "iconify-json-noto-1.2.10", "": "iconify-json-fluent-emoji-1.2.7"}
_c = {}
def icons(names):
    out = {}
    for q in names:
        s, _, n = q.rpartition(":")
        if s not in _c: _c[s] = json.load(open(f"{B}/{F[s]}/package/icons.json"))
        d = _c[s]; i = d["icons"].get(n) or d["icons"][d.get("aliases", {})[n]["parent"]]
        w, h = i.get("width", d.get("width", 16)), i.get("height", d.get("height", 16)); u = re.sub(r"\W", "", q)
        body = re.sub(r'(id="|url\(#|href="#)', lambda m: m.group(1) + u + "_", i["body"])
        out[q] = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="100%" height="100%">{body}</svg>'
    return out
