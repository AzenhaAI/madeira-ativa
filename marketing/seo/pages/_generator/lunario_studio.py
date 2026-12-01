from common import write_page, crumbs, SITE, DRAFT_DATE

L = f"{SITE}/lunario"
LUN_APP = {"@type": "MobileApplication", "name": "Lunário", "alternateName": "Lunario Duo",
           "operatingSystem": "iOS, Android", "applicationCategory": "EducationalApplication",
           "url": f"{L}/", "installUrl": "https://apps.apple.com/app/id6819652268"}
LUN_ITUNES = "app-id=6819652268"
LUN_OG = f"{SITE}/og.png"  # Lunário has no og:image yet (SEO_PLAN P0 #1): replace with /lunario/og.png once made.

LUN_APP_BLOCK = """<h2>Lunário</h2>
<p>Lunário is a star atlas and a birth chart in one offline almanac: no account, nothing you enter leaves the phone, and no network requests. On the App Store it is listed as Lunario Duo. <a href="/lunario/">About Lunário</a> · <a href="https://apps.apple.com/app/id6819652268" rel="nofollow">App Store</a> · <a href="/apps/">all Azenha.AI apps</a>.</p>"""


def time_zones():
    url = f"{L}/birth-time-zone/"
    title = "Portugal and Madeira Time Zones for a Birth Chart · Lunário"
    desc = ("Born in Lisbon in July 1993? Clocks ran at UTC+2; in Funchal, UTC+1. Why the time zone of a birth "
            "moves a chart, and how Lunário applies the rules for that date.")
    article = {
        "@context": "https://schema.org", "@type": "Article",
        "headline": "Portugal and Madeira time zones for a birth chart",
        "description": desc, "url": url, "image": LUN_OG, "inLanguage": "en", "dateModified": DRAFT_DATE,
        "author": {"@type": "Organization", "name": "Azenha.AI", "url": f"{SITE}/studio/"},
        "publisher": {"@type": "Organization", "name": "Azenha.AI", "url": f"{SITE}/"},
        "about": LUN_APP,
    }
    body = """
<header><a href="/lunario/">Lunário</a> › Birth time zones</header>
<main>
<article>
<h1>Portugal and Madeira time zones for a birth chart</h1>
<p class="lead">Born in Lisbon in July 1993? The clocks were set to <strong>UTC+2</strong>. Born in Funchal the same month? <strong>UTC+1</strong>. Get the zone wrong by an hour and the ascendant moves by roughly a whole sign.</p>

<h2>Why the clock is where charts go wrong</h2>
<p>A birth time is a reading of a local clock, and the calculation of a chart needs universal time. The gap between the two depends on the town and on the year. That is why Lunário does not ask you for an offset: it takes the town's time zone and applies the rules as they stood on that date, from the IANA Time Zone Database.</p>

<h2>Examples: what the clocks ran at</h2>
<table>
  <thead><tr><th>Born in</th><th>When</th><th>Clocks ran at</th><th>Why it is easy to get wrong</th></tr></thead>
  <tbody>
    <tr><td>Lisbon</td><td>July 1993</td><td>UTC+2</td><td>Portugal kept Central European time from 1992 to 1996</td></tr>
    <tr><td>Funchal</td><td>July 1993</td><td>UTC+1</td><td>Madeira did not follow the mainland</td></tr>
    <tr><td>Lisbon</td><td>1900</td><td>UTC−0:36:45</td><td>No standard time yet: clocks kept the town's own Sun</td></tr>
    <tr><td>Moscow</td><td>January 2012</td><td>UTC+4</td><td>Permanent summer time, 2011 to 2014</td></tr>
    <tr><td>London</td><td>January 1970</td><td>UTC+1</td><td>Summer time was kept all winter, 1968 to 1971</td></tr>
  </tbody>
</table>
<p>The first two rows are the trap for anyone born in Portugal in those years: in the same month, Lisbon and Funchal were an hour apart.</p>

<h2>How much a few minutes move a chart</h2>
<ul>
  <li><strong>An hour wrong</strong> moves the ascendant by roughly a whole sign.</li>
  <li><strong>Four minutes wrong</strong> move the ascendant about one degree.</li>
  <li><strong>No birth time at all:</strong> Lunário leaves the houses and angles out rather than guess.</li>
</ul>

<h2>When the clocks changed that night</h2>
<p>If a birth time falls on a night the clocks changed, it may name an hour that happened twice, or one that never happened. Lunário says so instead of quietly picking one.</p>

<h2>Finding the town</h2>
<p>Lunário knows 34,000 towns, found by name in their own language: Lisbon, Lisboa and Москва all work. Places come from GeoNames; time zone history from the IANA Time Zone Database.</p>

<!-- VIDEO: youtube id -->
<!-- Shorts: quiz4/out/quiz_lunario_clock_lisbon_1993_en_1080x1920.mp4, quiz_lunario_clock_funchal_1993_en_1080x1920.mp4,
     quiz_lunario_clock_lisbon_1900_en_1080x1920.mp4, quiz_lunario_four_minutes_en_1080x1920.mp4. Embed the Lisbon 1993 one first. -->

<p>Astronomy says where everything was; astrology says what people have read in it for millennia. One sky, read two ways: a chart for one person, not a forecast for a twelfth of everyone alive.</p>

""" + LUN_APP_BLOCK + """

<p class="muted"><small>Source: azenha.ai/lunario (read 1 December 2026). Time zone history: IANA Time Zone Database. Places: GeoNames, CC BY 4.0.</small></p>
</article>
</main>"""
    return write_page(
        "lunario/portugal-madeira-time-zones-birth-chart.html", title=title, desc=desc, canonical=url,
        og_image=LUN_OG, site_name="Lunário", itunes=LUN_ITUNES,
        jsonld=[article, crumbs([("Lunário", f"{L}/"), ("Birth time zones", url)])], body=body,
        draft_notes="URL follows SEO_PLAN §7 (/lunario/birth-time-zone/). Every fact is from the live /lunario/ page. og:image is the studio default until Lunário has its own.")


def perpetuo():
    url = f"{L}/lunario-perpetuo/"
    title = "Lunário Perpétuo: the Almanac Behind the Name · Lunário"
    desc = ("For three centuries the Lunário Perpétuo told Portuguese households when the Moon turned "
            "and when to sow. Lunário, the offline sky app, is named after it.")
    article = {
        "@context": "https://schema.org", "@type": "Article",
        "headline": "Lunário Perpétuo: the almanac behind the name",
        "description": desc, "url": url, "image": LUN_OG, "inLanguage": "en", "dateModified": DRAFT_DATE,
        "author": {"@type": "Organization", "name": "Azenha.AI", "url": f"{SITE}/studio/"},
        "publisher": {"@type": "Organization", "name": "Azenha.AI", "url": f"{SITE}/"},
        "about": [{"@type": "Book", "name": "Lunário Perpétuo"}, LUN_APP],
    }
    body = """
<header><a href="/lunario/">Lunário</a> › Lunário Perpétuo</header>
<main>
<article>
<h1>Lunário Perpétuo: the almanac behind the name</h1>
<p class="lead">For three centuries the <em lang="pt">Lunário Perpétuo</em> told Portuguese households when the Moon turned, when to sow and what the sky had in store.</p>

<h2>What the almanac did</h2>
<p>Households turned to it to learn when the Moon would turn, when it was time to sow, and what the sky had in store. It did that job for three centuries.</p>

<h2>Why an app is called Lunário</h2>
<p>Lunário, pronounced /luˈnaɾju/, takes its name from that almanac. Like the old book, it answers questions about the sky in one place, and it answers two of them with one engine:</p>
<ul>
  <li><strong>The sky tonight.</strong> Hold the phone up and the screen matches the sky: 15,598 stars down to magnitude 7, the planets, the Moon through its phases, and 89 constellation figures drawn star by star.</li>
  <li><strong>The sky you were born under.</strong> A date, a time and a town give the chart: the wheel, the planets by sign and house, the aspects, and the Vedic panchang. The tropical signs of Western astrology and the sidereal signs of the Indian tradition have drifted about 24° apart, and Lunário shows both side by side.</li>
</ul>
<p>Both come out of the same calculation, made on the phone from where and when, not looked up. It also has a first lesson in finding your position the way a pilot did in 1500: take a sight of Polaris, and the app tells you how many nautical miles you missed by.</p>

<!-- VIDEO: youtube id -->
<!-- Short: quiz4/out/quiz_lunario_almanac_en_1080x1920.mp4 ("For how long?" answer: three centuries). -->

<p>Astronomy says where everything was; astrology says what people have read in it for millennia. One sky, read two ways: a chart for one person, not a forecast for a twelfth of everyone alive.</p>

""" + LUN_APP_BLOCK + """

<p class="muted"><small>Source: azenha.ai/lunario (read 1 December 2026).</small></p>
</article>
</main>"""
    return write_page(
        "lunario/lunario-perpetuo.html", title=title, desc=desc, canonical=url,
        og_image=LUN_OG, site_name="Lunário", itunes=LUN_ITUNES,
        jsonld=[article, crumbs([("Lunário", f"{L}/"), ("Lunário Perpétuo", url)])], body=body,
        draft_notes="THIN: the Lunário page says only one sentence about the almanac. No author, first edition or dates are given on purpose. Add sourced history before publishing, or keep this page unpublished.")


def studio():
    url = f"{SITE}/studio/"
    title = "About Azenha.AI: a data studio in Funchal, named after a levada"
    desc = ("Azenha.AI is a small data studio in Funchal, Madeira, named after the Levada da Azenha (PR 23) "
            "in Caniço. Five apps built on open, sourced data.")
    org = {
        "@context": "https://schema.org",
        "@type": "Organization",
        "@id": f"{SITE}/#organization",
        "name": "Azenha.AI",
        "alternateName": "Azenha AI",
        "url": f"{SITE}/",
        "logo": f"{SITE}/favicon.svg",
        "email": "agent@azenha.ai",
        "description": "A small data studio in Funchal, Madeira, named after the Levada da Azenha (PR 23) in Caniço.",
        "foundingLocation": {"@type": "Place", "name": "Funchal, Madeira, Portugal"},
        "address": {"@type": "PostalAddress", "addressLocality": "Funchal", "addressRegion": "Madeira", "addressCountry": "PT"},
        "sameAs": ["https://www.instagram.com/azenha.ai/", "https://www.facebook.com/Azenha.AI"],
    }
    about = {
        "@context": "https://schema.org", "@type": "AboutPage", "name": title, "url": url,
        "description": desc, "inLanguage": "en", "dateModified": DRAFT_DATE,
        "mainEntity": {"@id": f"{SITE}/#organization"},
    }
    body = """
<header><a href="/">Azenha.AI</a> › About</header>
<main>
<article>
<h1>About Azenha.AI</h1>
<p class="lead">An azenha takes a flow and turns it into something useful. We do the same with data.</p>
<p>Azenha.AI is a small data studio in Funchal, Madeira. We build free apps on open data, and every figure in them names its source.</p>

<h2>The name: a levada in Caniço</h2>
<p>The studio is named after <a href="/ativa/trail/pr-23-levada-da-azenha">PR 23 Levada da Azenha</a>, an official walking trail in Caniço. The board at its start gives 1.3 km and about 20 minutes, from the ER 204 road at Azenha to the Caminho Velho do Castelo, past a stone washhouse, the stone arch of the Ponte da Azenha and the ruins of the water mill the levada is named after.</p>
<!-- VIDEO: youtube id -->
<!-- Short: youtube/ativa_pr23_levada_da_azenha/azenha_studio_why_the_name_en_1080x1920.mp4 ("Why we are called Azenha", 0:29). -->
<!-- VIDEO: youtube id -->
<!-- Slow walk: ativa_pr23_levada_da_azenha_slow_walk_1920x1080.mp4 (5:04), "PR 23 Levada da Azenha: A Slow Walk to the Mill Behind Our Name (Madeira)". Add VideoObject JSON-LD when published. -->

<h2>The word</h2>
<p><a href="/papagaio/palavra/azenha/">Azenha</a> is Portuguese for a water mill, from Arabic <em>as-sāniya</em>, related to Spanish <em>aceña</em>. Dictionaries describe an azenha as a mill with a large vertical wheel; Madeira's mills, as research by the Arquivo Histórico da Madeira (2021) describes them, were <em>rodízios</em> with a horizontal wheel. According to tradition, recorded in the Elucidário Madeirense, the island's first water mill stood at Caniço.</p>
<!-- VIDEO: youtube id -->
<!-- Documentary on Madeira's water mills: youtube/video_madeira_docs/azenha_water_mills_of_madeira_1920x1080.mp4, once published. -->

<h2>What we make</h2>
<ul>
  <li><a href="/ativa/"><strong>Madeira Ativa</strong></a>: Madeira's 44 official trails, open or closed today, with buses, weather and the island's events.</li>
  <li><a href="/bulldozer/"><strong>BullDozer Stats</strong></a>: world data by country, rankings, maps and a quiz. Every figure names its source.</li>
  <li><a href="/alfacat/"><strong>AlfaCat</strong></a>: a markets workbench on end-of-day data: screener, portfolio and a reference glossary. Not investment advice.</li>
  <li><a href="/papagaio/"><strong>PapaGaio</strong></a>: European Portuguese as it is spoken in Portugal, with a dictionary, verbs, a translator, an AI coach and 1,782 Madeiran words from the 1950 Vocabulário Popular da Madeira.</li>
  <li><a href="/lunario/"><strong>Lunário</strong></a>: a star atlas and a birth chart in one offline almanac.</li>
</ul>
<p>Also: <a href="/games/">levada games</a> built on the same trail data, and <a href="/modellab/">Model Lab</a>. Every app in one place: <a href="/apps/">azenha.ai/apps</a>.</p>

<h2>How we work</h2>
<ul>
  <li><strong>Open data, with the source named.</strong> Every figure says where it came from.</li>
  <li><strong>No ads and no accounts.</strong></li>
  <li><strong>Our own footage.</strong> The trail videos are filmed by us on the island.</li>
</ul>

<h2>Contact</h2>
<p>Email <a href="mailto:agent@azenha.ai">agent@azenha.ai</a> · <a href="https://www.instagram.com/azenha.ai/">Instagram</a> · <a href="https://www.facebook.com/Azenha.AI">Facebook</a><!-- · YouTube: CHANNEL_URL · GitHub: ORG_URL (add to Organization.sameAs too) --></p>
<p>Funchal, Madeira, Portugal.</p>
</article>
</main>"""
    return write_page(
        "studio/about.html", title=title, desc=desc, canonical=url,
        og_image=f"{SITE}/og.png", site_name="Azenha.AI", og_type="website",
        jsonld=[org, about, crumbs([("Azenha.AI", f"{SITE}/"), ("About", url)])], body=body,
        draft_notes="Replaces /studio/ (SEO_PLAN §8). Dedicated og:image still to make. YouTube and GitHub URLs unknown: placeholders in the contact line.")


if __name__ == "__main__":
    for f in (time_zones, perpetuo, studio):
        print(f())
