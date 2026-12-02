import os, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
SP = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); FD = "/usr/share/fonts/opentype/inter/"; F = lambda n, s: ImageFont.truetype(FD + n + ".otf", s)
OUT = "store"; os.makedirs(OUT, exist_ok=True)
B = {"ativa": ((31, 77, 50), (255, 210, 41), (245, 242, 234), ("Madeira ", "Ativa"), {"en": "Madeira's trails, events and the island today", "pt": "Percursos, eventos e a ilha hoje", "de": "Madeiras Wege, Events und die Insel heute", "ru": "Тропы, события и остров сегодня"}),
     "bulldozer": ((26, 19, 0), (255, 176, 0), (255, 246, 224), ("Bull", "Dozer"), {"en": "The world in numbers, sourced", "pt": "O mundo em números, com fontes"}),
     "alfacat": ((11, 31, 29), (45, 212, 191), (234, 250, 247), ("Alfa", "Cat"), {"en": "Markets without the noise", "pt": "Mercados sem ruído"}),
     "papagaio": ((14, 26, 20), (52, 209, 123), (242, 245, 240), ("Papa", "Gaio"), {"en": "European Portuguese as Portugal speaks it", "pt": "O português europeu como se fala em Portugal", "ru": "Европейский португальский, как говорят в Португалии"}),
     "lunario": ((11, 20, 38), (201, 162, 74), (232, 228, 216), ("Lunario", " Duo"), {"en": "The sky above you and the sky you were born under", "pt": "O céu por cima de si e o céu em que nasceu"})}
CAP = {"ativa": [{"en": "Madeira today, at a glance", "pt": "A Madeira hoje, num relance", "de": "Madeira heute auf einen Blick", "ru": "Мадейра сегодня — с одного взгляда"},
                 {"en": "Which trails are open right now", "pt": "Que percursos estão abertos agora", "de": "Welche Wege jetzt offen sind", "ru": "Какие тропы открыты прямо сейчас"},
                 {"en": "All 44 official trails, with today's status", "pt": "Os 44 percursos oficiais, com o estado de hoje", "de": "Alle 44 offiziellen Wege mit heutigem Status", "ru": "Все 44 официальные тропы со статусом на сегодня"},
                 {"en": "Events across the island", "pt": "Eventos em toda a ilha", "de": "Events auf der ganzen Insel", "ru": "События по всему острову"}],
       "bulldozer": [{"en": "The world in numbers, sourced", "pt": "O mundo em números, com fontes"}, {"en": "Data stories, like the cultural map", "pt": "Histórias com dados, como o mapa cultural"},
                     {"en": "Every source and licence shown", "pt": "Cada fonte e licença à vista"}, {"en": "Economies, updated every week", "pt": "Economias, atualizadas todas as semanas"}],
       "alfacat": [{"en": "Markets without the noise", "pt": "Mercados sem ruído"}, {"en": "Charts with the indicators you know", "pt": "Gráficos com os indicadores que conhece"},
                   {"en": "Screen 2,600+ instruments", "pt": "Filtre mais de 2600 instrumentos"}, {"en": "Market jargon, in plain words", "pt": "O jargão do mercado em palavras simples"}],
       "papagaio": [{"en": "Translate into European Portuguese", "pt": "Traduza para português europeu", "ru": "Перевод на европейский португальский"}, {"en": "Every verb, every tense", "pt": "Todos os verbos, todos os tempos", "ru": "Все глаголы, все времена"},
                    {"en": "1,782 Madeiran words", "pt": "1782 palavras madeirenses", "ru": "1782 мадейрских слова"}, {"en": "A dictionary with audio", "pt": "Um dicionário com áudio", "ru": "Словарь с озвучкой"}]}
FOOT = {"alfacat": {"en": "Not investment advice", "pt": "Não é aconselhamento de investimento"}}
def rounded(im, r):
    m = Image.new("L", im.size, 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, im.size[0] - 1, im.size[1] - 1], r, fill=255); o = im.convert("RGBA"); o.putalpha(m); return o
def icon(name, s):
    ic = Image.open(f"{SP}/icons/{name}.png").convert("RGBA").resize((s, s), Image.LANCZOS); return rounded(ic, int(s * 0.22))
def wrap(d, t, f, w):
    out, cur = [], ""
    for x in t.split():
        if d.textlength((cur + " " + x).strip(), font=f) <= w: cur = (cur + " " + x).strip()
        else: out.append(cur); cur = x
    return out + [cur]
for app, caps in CAP.items():
    bg, ac, tx, nm, _ = B[app]
    for lg in caps[0]:
        for i, c in enumerate(caps):
            im = Image.new("RGB", (1080, 1920), bg); d = ImageDraw.Draw(im)
            f = F("InterDisplay-Black", 78); y = 120
            for line in wrap(d, c[lg], f, 940): d.text((540, y), line, font=f, fill=tx, anchor="ma"); y += 92
            if app in FOOT: d.text((540, y + 14), FOOT[app][lg], font=F("Inter-SemiBold", 34), fill=ac, anchor="ma")
            sh = Image.open(f"raw/{app}_{i + 1}_{lg}.png" if os.path.exists(f"raw/{app}_{i + 1}_{lg}.png") else f"raw/{app}_{i + 1}.png").convert("RGB").resize((820, 1640), Image.LANCZOS)
            top = 420; frame = Image.new("RGBA", (860, 1680), (0, 0, 0, 0)); ImageDraw.Draw(frame).rounded_rectangle([0, 0, 859, 1679], 70, fill=(10, 10, 10, 255))
            glow = Image.new("RGBA", im.size, (0, 0, 0, 0)); ImageDraw.Draw(glow).rounded_rectangle([110, top + 20, 970, top + 1700], 70, fill=(0, 0, 0, 140)); glow = glow.filter(ImageFilter.GaussianBlur(30))
            im = Image.alpha_composite(im.convert("RGBA"), glow); im.paste(frame, (110, top), frame); im.paste(rounded(sh, 52), (130, top + 20), rounded(sh, 52))
            im.convert("RGB").save(f"{OUT}/{app}_screenshot_{i + 1}_{lg}_1080x1920.png")
for app, (bg, ac, tx, nm, tag) in B.items():
    for lg, t in tag.items():
        im = Image.new("RGB", (1024, 500), bg); d = ImageDraw.Draw(im)
        for k in range(10): d.ellipse([700 + k * 18 - 300, -200 + k * 30, 1300 + k * 18, 700 + k * 30], outline=tuple(min(255, c + 10 + k * 2) for c in bg), width=2)
        ic = icon(nm and app, 190); im.paste(ic, (70, 155), ic)
        f = F("InterDisplay-Black", 96); w1 = d.textlength(nm[0], font=f)
        d.text((300, 200), nm[0], font=f, fill=tx, anchor="ls"); d.text((300 + w1, 200), nm[1], font=f, fill=ac, anchor="ls")
        y = 262
        for line in wrap(d, t, F("Inter-SemiBold", 40), 650): d.text((302, y), line, font=F("Inter-SemiBold", 40), fill=tx, anchor="ls"); y += 52
        d.text((302, y + 30), "azenha.ai/" + app, font=F("Inter-Bold", 34), fill=ac, anchor="ls")
        im.save(f"{OUT}/{app}_feature_graphic_{lg}_1024x500.png")
print(len(os.listdir(OUT)), "files")
