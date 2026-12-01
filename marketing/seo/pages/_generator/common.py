"""Shared head/footer builder for the SEO page drafts."""
import html
import json
import os

OUT = "/home/user/wt-cultural/marketing/seo/pages"
SITE = "https://azenha.ai"
DRAFT_DATE = "2026-12-01"

CSS = """:root{--bg:#faf8f3;--ink:#17201b;--muted:#5b665f;--accent:#1f4d32;--line:#ddd6c8;--note:#fff4d6}
@media (prefers-color-scheme:dark){:root:not([data-theme="light"]){--bg:#141b16;--ink:#e7e1d6;--muted:#9aa59c;--accent:#8fbf9a;--line:#2c352c;--note:#2b2a1d}}
:root[data-theme="dark"]{--bg:#141b16;--ink:#e7e1d6;--muted:#9aa59c;--accent:#8fbf9a;--line:#2c352c;--note:#2b2a1d}
*{box-sizing:border-box}
body{margin:0;background:var(--bg);color:var(--ink);font:17px/1.6 Inter,system-ui,-apple-system,sans-serif}
header,main,footer{max-width:720px;margin:0 auto;padding:0 16px}
header{padding-top:16px;font-size:14px;color:var(--muted)}
a{color:var(--accent)}
h1{font-size:30px;line-height:1.2;margin:12px 0 8px}
h2{font-size:21px;margin:32px 0 8px}
.lead{font-size:19px}
.note{background:var(--note);border:1px solid var(--line);border-radius:8px;padding:10px 14px}
.muted,small{color:var(--muted)}
table{border-collapse:collapse;width:100%;margin:8px 0}
th,td{border-bottom:1px solid var(--line);padding:6px 8px;text-align:left;vertical-align:top}
td.num,th.num{text-align:right;font-variant-numeric:tabular-nums}
dl dt{font-weight:600;margin-top:8px}
dl dd{margin:0 0 4px}
blockquote{margin:12px 0;padding:4px 14px;border-left:3px solid var(--line);color:var(--muted)}
footer{margin-top:40px;padding-bottom:40px;border-top:1px solid var(--line);font-size:14px;color:var(--muted)}
@media (max-width:480px){h1{font-size:25px}table{font-size:15px}}"""

FOOTER = """<footer>
  <p><a href="/">Azenha.AI</a>: <a href="/ativa/">Madeira Ativa</a> · <a href="/bulldozer/">BullDozer</a> · <a href="/alfacat/">AlfaCat</a> · <a href="/papagaio/">PapaGaio</a> · <a href="/lunario/">Lunário</a> · <a href="/apps/">All apps</a> · <a href="/studio/">About the studio</a></p>
  <p>A small data studio in Funchal, Madeira. Every figure names its source.</p>
</footer>"""


def esc(s):
    return html.escape(s, quote=True)


def ld(obj):
    return '<script type="application/ld+json">' + json.dumps(obj, ensure_ascii=False, separators=(",", ":")) + "</script>"


def crumbs(items):
    return {
        "@context": "https://schema.org",
        "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "name": n, "item": u}
            for i, (n, u) in enumerate(items)
        ],
    }


def write_page(rel, *, title, desc, canonical, og_image, body, jsonld=(), lang="en",
               og_type="article", site_name="Azenha.AI", hreflang=None, itunes=None,
               og_image_size=None, robots="index, follow, max-snippet:-1, max-image-preview:large",
               draft_notes=""):
    """Write one complete HTML draft. `body` is the inner HTML of <body> before the footer."""
    if len(title) > 70:
        raise ValueError(f"title too long ({len(title)}): {title}")
    head = [
        "<!DOCTYPE html>",
        f'<html lang="{lang}">',
        "<head>",
        '<meta charset="utf-8">',
        '<meta name="viewport" content="width=device-width, initial-scale=1">',
        f"<title>{esc(title)}</title>",
        f'<meta name="description" content="{esc(desc)}">',
        f'<link rel="canonical" href="{esc(canonical)}">',
    ]
    if hreflang:
        for code, url in hreflang:
            head.append(f'<link rel="alternate" hreflang="{code}" href="{esc(url)}">')
    head += [
        f'<meta name="robots" content="{robots}">',
        f'<meta property="og:type" content="{og_type}">',
        f'<meta property="og:site_name" content="{esc(site_name)}">',
        f'<meta property="og:title" content="{esc(title)}">',
        f'<meta property="og:description" content="{esc(desc)}">',
        f'<meta property="og:url" content="{esc(canonical)}">',
        f'<meta property="og:image" content="{esc(og_image)}">',
    ]
    if og_image_size:
        head.append(f'<meta property="og:image:width" content="{og_image_size[0]}">')
        head.append(f'<meta property="og:image:height" content="{og_image_size[1]}">')
    head += [
        '<meta name="twitter:card" content="summary_large_image">',
        f'<meta name="twitter:title" content="{esc(title)}">',
        f'<meta name="twitter:description" content="{esc(desc)}">',
    ]
    if itunes:
        head.append(f'<meta name="apple-itunes-app" content="{esc(itunes)}">')
    for obj in jsonld:
        head.append(ld(obj))
    head.append(f"<style>\n{CSS}\n</style>")
    head.append("</head>")
    notes = f"<!-- DRAFT {DRAFT_DATE}. Not published. {draft_notes} -->\n" if draft_notes else f"<!-- DRAFT {DRAFT_DATE}. Not published. -->\n"
    doc = "\n".join(head) + "\n<body>\n" + notes + body.strip() + "\n" + FOOTER + "\n</body>\n</html>\n"
    path = os.path.join(OUT, rel)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(doc)
    return path
