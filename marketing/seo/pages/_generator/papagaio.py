from urllib.parse import quote
from common import write_page, crumbs, SITE, DRAFT_DATE

P = f"{SITE}/papagaio"
VOCAB = "Vocabulário Popular da Madeira (1950)"
VOCAB_FULL = ("Vocabulário Popular da Madeira, P.e Fernando Augusto da Silva, Junta Geral do Funchal, 1950 "
              "(public domain). English and Russian renderings of the meanings: Madeira Ativa.")

# Meanings: ativa/words/word_of_the_day.json (en, pt, ru), same text as madeira_vocab.json.
# live: True = /papagaio/palavra/<word>/ already answers 200 (checked 1 Dec 2026).
WORDS = [
    dict(word="levada", file="levada", qid="papagaio_word_levada", live=True,
         en="irrigation water channel", pt="Aqueduto que conduz a água para a irrigação.", ru="левада: оросительный канал",
         gloss="irrigation water channel",
         where="""<p>Levadas carry water across Madeira: started in the 1460s, they add up to over 3,000 km of hand-cut channels. The path beside each channel, once walked daily by the <em>levadeiro</em> to keep the water flowing, is what people hike today. Many of Madeira's 44 official walking trails follow one, such as <a href="/ativa/trail/pr-23-levada-da-azenha">PR 23 Levada da Azenha</a>.</p>
<p>Two more levada words from the same dictionary: <em>mainel</em>, the wall that forms the channel above the surrounding ground, and <a href="/papagaio/palavra/adufa/">adufa</a>, the small gate in that wall.</p>""",
         links=[("All 44 trails and today's status", "/ativa/levada"), ("History of Madeira", "/ativa/madeira_history")]),
    dict(word="furado", file="furado", qid="papagaio_word_furado", live=True,
         en="tunnel", pt="Túnel.", ru="туннель", gloss="tunnel",
         where="""<p>On Madeira a <em>furado</em> is a tunnel. Levadas run through many of them, and some walking trails do too: PR 10 Levada do Furado has seven unlit tunnels, 115 m in total. Bring a torch.</p>""",
         links=[("Madeira trails with tunnels", "/ativa/trails/tunnels"), ("PR 10 Levada do Furado", "/ativa/trail/pr-10-levada-do-furado")]),
    dict(word="poio", file="poio", qid="papagaio_word_poio", live=True,
         en="small plot of land (terrace)", pt="Pequeno trato de terreno.", ru="небольшой участок земли (терраса)",
         gloss="small plot of land, a terrace",
         where="""<p>Madeira is farmed in <em>poios</em>, terraces stepped up the slopes and held by stone walls. On <a href="/ativa/trail/pr-23-levada-da-azenha">PR 23 Levada da Azenha</a> the official board lists terrace walls in rough and dressed stone as one of its six points of interest.</p>""",
         links=[("History of Madeira", "/ativa/madeira_history")]),
    dict(word="fajã", file="faja", qid="papagaio_word_faja", live=False,
         en="fertile flat land formed by a landslide from above; common in place names",
         pt="Terreno de maior ou menor extensão formado pela queda de terrenos situados a montante, sendo geralmente bastante produtivo. Muito empregado toponimicamente.",
         ru="фажан: плодородный участок, образованный оползнем сверху; часто в топонимах",
         gloss="flat land made by a landslide",
         where="""<p>A <em>fajã</em> is flat land built by earth that fell from the slope above, usually very productive. The 1950 dictionary notes it is much used in place names, as in the name of the official trail PR 16 Levada Fajã do Rodrigues.</p>""",
         links=[("Achada", "/papagaio/palavra/achada/"), ("Lombo", "/papagaio/palavra/lombo/")]),
    dict(word="achada", file="achada", qid="papagaio_word_achada", live=False,
         en="small plateau among rugged terrain; very common in place names (Achada de…)",
         pt="Pequena planície entre terrenos acidentados. Muito empregado toponimicamente. Achada de...",
         ru="небольшая равнина среди пересечённой местности; часто в топонимах (Achada de…)",
         gloss="small plateau among rugged land",
         where="""<p>An <em>achada</em> is a small flat among steep, broken ground. The dictionary calls it very common in place names, usually as <em>Achada de…</em>.</p>""",
         links=[("Fajã", "/papagaio/palavra/faj%C3%A3/"), ("Lombo", "/papagaio/palavra/lombo/")]),
    dict(word="lombo", file="lombo", qid="papagaio_word_lombo", live=True,
         en="hillside or ridge slope of high ground; common in place names ('Lombo de…')",
         pt="Encosta ou vertente de terrenos elevados. É muito usado toponimicamente. Lombo de...",
         ru="склон или гребень возвышенности; часто в топонимах ('Lombo de…')",
         gloss="hillside, ridge slope",
         where="""<p>In everyday Portuguese <em>lombo</em> is the back, or a loin of meat. On Madeira it is also the slope of high ground, and the dictionary notes it is much used in place names, as <em>Lombo de…</em>.</p>""",
         links=[("Achada", "/papagaio/palavra/achada/"), ("Fajã", "/papagaio/palavra/faj%C3%A3/")]),
    dict(word="adufa", file="adufa", qid="papagaio_word_adufa", live=False,
         en="small sluice gate or opening in a levada wall to release water for irrigation",
         pt="Pequena comporta ou abertura no «mainel» das levadas para dar vasão à água nos pontos de irrigação.",
         ru="небольшой шлюз или отверстие в стенке левады для выпуска воды на полив",
         gloss="small sluice gate in a levada wall",
         where="""<p>The <em>adufa</em> is the small gate or opening in the <em>mainel</em>, the wall of a <a href="/papagaio/palavra/levada/">levada</a>, that lets water out at each irrigation point.</p>""",
         links=[("Levada", "/papagaio/palavra/levada/"), ("Poio", "/papagaio/palavra/poio/")]),
    dict(word="leste", file="leste", qid="papagaio_word_leste", live=True,
         en="hot, dry, sometimes violent east wind from the African coast; sirocco",
         pt="Vento, por vezes violento, que sopra dos lados da costa africana com grande aumento da temperatura e da secura atmosférica. Siroco.",
         ru="горячий сухой, порой сильный ветер со стороны Африки; сирокко",
         gloss="hot, dry east wind, the sirocco",
         where="""<p>In standard Portuguese <em>leste</em> is simply east (and also “you read”, from <em>ler</em>). On Madeira <em>o leste</em> is the wind from the African coast that sends the temperature up and the air very dry: the sirocco.</p>""",
         links=[("Live webcams", "/ativa/webcams")]),
    dict(word="bisbis", file="bisbis", qid="papagaio_word_bisbis", live=False,
         en="Madeira firecrest, the small bird endemic to Madeira",
         pt="Nome do pequeno e único pássaro peculiar da Madeira.", ru="мадейрский королёк, маленькая птица-эндемик Мадейры",
         gloss="Madeira firecrest, a small endemic bird",
         where="""<p>The <em>bisbis</em> is the Madeira firecrest. The 1950 dictionary describes it as the small bird found only on Madeira.</p>""",
         links=[("Levada walks", "/ativa/levada")]),
    dict(word="espetada", file="espetada", qid="papagaio_word_espetada", live=True,
         en="chunks of meat on a skewer, roasted over a fire",
         pt="Pequenos nacos de carne enfiados num «espeto» e postos a assar numa fogueira.", ru="эспетада: кусочки мяса на вертеле, жаренные на костре",
         gloss="meat on a skewer, roasted over a fire",
         where="""<p>The 1950 dictionary describes the <em>espetada</em> as small chunks of meat threaded on an <em>espeto</em>, a skewer, and roasted over a fire.</p>""",
         links=[("Festas calendar", "/ativa/madeira_festas"), ("Semilha", "/papagaio/palavra/semilha/")]),
    dict(word="semilha", file="semilha", qid="papagaio_word_semilha", live=True,
         en="potato (not sweet potato); slap on the torso",
         pt="Batata, com exclusão da batata doce. Pancada com a mão no tronco.", ru="картофель (не батат); удар рукой по туловищу",
         gloss="potato (not sweet potato)",
         where="""<p>The 1950 dictionary defines <em>semilha</em> as <em>batata</em>, the ordinary Portuguese word for potato, and is precise about it: any potato except the sweet potato. It also records a second sense, a slap with the hand on the torso.</p>""",
         links=[("Espetada", "/papagaio/palavra/espetada/")]),
    dict(word="amecê", file="amece", qid="papagaio_word_amece", live=False,
         en="you (polite address, from old 'Vossa Mercê', 'your grace')",
         pt="Vossemecê (Do antigo Vossa Mercê).", ru="вы, ваша милость (вежливое обращение, от старинного 'Vossa Mercê')",
         gloss="you, the old polite form",
         where="""<p><em>Amecê</em> is a polite “you”, worn down from <em>vossemecê</em> and, before that, the old <em>Vossa Mercê</em>, “your grace”.</p>""",
         links=[("Madeiran words, A–Z", "/papagaio/madeirense/")]),
]


def slug_url(word):
    return f"{P}/palavra/{quote(word)}/"


def word_page(w):
    word = w["word"]
    url = slug_url(word)
    letter = word[0].lower()
    title = f"{word} — {w['gloss']} · Madeiran Portuguese | PapaGaio"
    if len(title) > 60:
        title = f"{word} — {w['gloss']} | PapaGaio"
    desc = (f"{word}: {w['en']}. A Madeiran word from the {VOCAB}, with the original Portuguese definition "
            "and where you meet it on the island.")
    if len(desc) > 165:
        desc = f"{word}: {w['en']}. A Madeiran word from the {VOCAB}, with the original definition."
    if len(desc) > 165:
        desc = f"{word}: {w['en']}. Madeiran Portuguese, from the {VOCAB}. PapaGaio."
    term = {
        "@context": "https://schema.org",
        "@graph": [
            {"@type": "DefinedTerm", "name": word, "inLanguage": "pt-PT", "description": w["en"], "url": url,
             "inDefinedTermSet": {"@type": "DefinedTermSet", "name": "PapaGaio — European Portuguese dictionary", "url": f"{P}/dictionary/"},
             "subjectOf": {"@type": "Book", "name": "Vocabulário Popular da Madeira", "datePublished": "1950",
                           "author": {"@type": "Person", "name": "Fernando Augusto da Silva"}}},
            crumbs([("Dictionary", f"{P}/dictionary/"), ("Words", f"{P}/palavra/"),
                    (letter.upper(), f"{P}/palavras/{letter}/"), (word, url)]),
        ],
    }
    others = [x for x in WORDS if x["word"] != word]
    more = " · ".join(f'<a href="{slug_url(x["word"])}">{x["word"]}</a>' for x in others)
    links = "".join(f'<li><a href="{h}">{n}</a></li>' for n, h in w["links"])
    live_note = ("Page already live: merge the Madeiran sense into the existing generated entry, do not overwrite it."
                 if w["live"] else "New URL (404 on 1 Dec 2026): add to /papagaio/sitemap.xml.")
    body = f"""
<header><a href="/papagaio/dictionary/">Dictionary</a> › <a href="/papagaio/palavra/">Words</a> › <a href="/papagaio/palavras/{letter}/">{letter.upper()}</a> › {word}</header>
<main>
<article>
<h1 lang="pt-PT">{word}</h1>
<p class="lead"><strong>{w['en'][0].upper() + w['en'][1:]}.</strong> A Madeiran word.</p>
<p>🇷🇺 <span lang="ru">{w['ru']}</span></p>

<h2>In the 1950 dictionary</h2>
<blockquote lang="pt-PT"><p><strong>{word[0].upper() + word[1:]}.</strong> {w['pt']}</p></blockquote>
<p class="muted"><small>Source: {VOCAB_FULL}</small></p>

<h2>On Madeira</h2>
{w['where']}
<ul>{links}</ul>

<!-- VIDEO: youtube id -->
<!-- Short: quiz3/out/quiz_{w['qid']}_en_1080x1920.mp4 ("word of the day" card). -->

<h2>More Madeiran words</h2>
<p>{more} · <a href="/papagaio/palavra/azenha/">azenha</a></p>
<p><a href="/papagaio/madeirense/">All 1,782 Madeiran words from the 1950 Vocabulário Popular</a></p>

<h2>Learn it with PapaGaio</h2>
<p>PapaGaio teaches the European Portuguese you hear in Portugal: dictionary with audio, verbs, translator and an AI coach, free and without an account. <a href="/papagaio/">Open PapaGaio</a> · <a href="/apps/">all Azenha.AI apps</a>.</p>
</article>
</main>"""
    og = f"https://audio.azenha.ai/og/{word}.png" if w["live"] else f"{P}/og.png?v=2"
    return write_page(
        f"papagaio/palavra/{w['file']}.html", title=title, desc=desc, canonical=url,
        og_image=og, site_name="PapaGaio", og_type="website", itunes="app-id=6802084974",
        jsonld=[term], body=body,
        draft_notes=f"Meaning: ativa/words/word_of_the_day.json and madeira_vocab.json. {live_note}")


def azenha():
    word = "azenha"
    url = slug_url(word)
    title = "azenha — water mill: meaning and origin | PapaGaio"
    desc = ("azenha (European Portuguese): a water mill. From Arabic as-sāniya, like Spanish aceña. "
            "Madeira's mills used a horizontal wheel, the rodízio. Levada da Azenha, PR 23.")
    term = {
        "@context": "https://schema.org",
        "@graph": [
            {"@type": "DefinedTerm", "name": "azenha", "inLanguage": "pt-PT", "description": "water mill", "url": url,
             "inDefinedTermSet": {"@type": "DefinedTermSet", "name": "PapaGaio — European Portuguese dictionary", "url": f"{P}/dictionary/"}},
            crumbs([("Dictionary", f"{P}/dictionary/"), ("Words", f"{P}/palavra/"), ("A", f"{P}/palavras/a/"), ("azenha", url)]),
        ],
    }
    body = """
<header><a href="/papagaio/dictionary/">Dictionary</a> › <a href="/papagaio/palavra/">Words</a> › <a href="/papagaio/palavras/a/">A</a> › azenha</header>
<main>
<article>
<h1 lang="pt-PT">azenha</h1>
<p class="lead"><strong>A water mill.</strong> <span lang="pt-PT">Uma azenha</span> is a mill driven by water.</p>

<h2>Origin</h2>
<p>The word comes from Arabic <em>as-sāniya</em>. Spanish has a related word, <em>aceña</em>.</p>

<h2>Azenha or rodízio?</h2>
<p>Dictionaries describe an azenha as a mill with a large vertical water wheel. Madeira's own mills were built another way: research published by the Arquivo Histórico da Madeira (2021) describes them as <em>rodízios</em>, mills with a horizontal wheel. On the island the name and the machine do not quite match.</p>

<h2>Azenha on Madeira</h2>
<p>According to tradition, recorded in the Elucidário Madeirense, Madeira's first water mill stood at Caniço. A place there is still called Azenha, and the official walking trail <a href="/ativa/trail/pr-23-levada-da-azenha">PR 23 Levada da Azenha</a> starts from it: 1.3 km and about 20 minutes on the official board, past the ruins of the mill the levada is named after. The panel at the Ponte da Azenha on that trail says the levada's water once drove several azenhas.</p>

<h2>Why a data studio is called Azenha</h2>
<p>Azenha.AI, the studio that makes PapaGaio, is named after that levada. An azenha takes a flow and turns it into something useful; the studio tries to do the same with data. <a href="/studio/">About the studio</a>.</p>

<!-- VIDEO: youtube id -->
<!-- Short: youtube/ativa_pr23_levada_da_azenha/azenha_studio_why_the_name_en_1080x1920.mp4 ("Why we are called Azenha", 0:29).
     Optional second embed: the water mills documentary (azenha_water_mills_of_madeira) once published. -->

<h2>Related words</h2>
<p><a href="/papagaio/palavra/levada/">levada</a> · <a href="/papagaio/palavra/adufa/">adufa</a> · <a href="/papagaio/palavra/poio/">poio</a> · <a href="/papagaio/palavra/furado/">furado</a> · <a href="/papagaio/madeirense/">all Madeiran words</a></p>

<h2>Learn it with PapaGaio</h2>
<p>PapaGaio teaches the European Portuguese you hear in Portugal: dictionary with audio, verbs, translator and an AI coach, free and without an account. <a href="/papagaio/">Open PapaGaio</a> · <a href="/apps/">all Azenha.AI apps</a>.</p>

<p class="muted"><small>Sources: Arquivo Histórico da Madeira (2021) on Madeiran mills; Elucidário Madeirense on the first mill at Caniço; the official PR 23 board and the Ponte da Azenha panel, filmed 30 November 2026.</small></p>
</article>
</main>"""
    return write_page(
        "papagaio/palavra/azenha.html", title=title, desc=desc, canonical=url,
        og_image=f"{P}/og.png?v=2", site_name="PapaGaio", og_type="website", itunes="app-id=6802084974",
        jsonld=[term], body=body,
        draft_notes="New URL (404 on 1 Dec 2026, SEO_PLAN P0 #5). No pronunciation/IPA and no gender given: not in the allowed sources. Add audio from the dictionary pipeline.")


if __name__ == "__main__":
    print(azenha())
    for w in WORDS:
        print(word_page(w))
