from common import write_page, crumbs, SITE, DRAFT_DATE

ITUNES = "app-id=6796836699, app-argument={}"


def fireworks():
    url = f"{SITE}/ativa/new-year-fireworks-funchal-2026"
    title = "New Year Fireworks in Funchal 2026: Time and Places"
    desc = ("Madeira's New Year's Eve fireworks: 31 December 2026, listed from 23:59, "
            "in Funchal and Porto Santo. About eight minutes, 58 firing positions.")
    event = {
        "@context": "https://schema.org",
        "@type": "Event",
        "name": "New Year's Eve Show (Espetáculo de Fim de Ano) 2026",
        "description": "New Year's Eve fireworks in Funchal and Porto Santo, Madeira. "
                       "The organiser's listing describes a show of about eight minutes from 58 firing positions, "
                       "26 of them in Funchal's amphitheatre.",
        "startDate": "2026-12-31T23:59:00+00:00",
        "endDate": "2027-01-01T00:15:00+00:00",
        "eventStatus": "https://schema.org/EventScheduled",
        "eventAttendanceMode": "https://schema.org/OfflineEventAttendanceMode",
        "location": [
            {"@type": "Place", "name": "Funchal",
             "address": {"@type": "PostalAddress", "addressLocality": "Funchal", "addressRegion": "Madeira", "addressCountry": "PT"}},
            {"@type": "Place", "name": "Porto Santo",
             "address": {"@type": "PostalAddress", "addressLocality": "Porto Santo", "addressRegion": "Madeira", "addressCountry": "PT"}},
        ],
        "organizer": {"@type": "Organization", "name": "Secretaria Regional de Turismo, Ambiente e Cultura"},
        "url": url,
        "sameAs": "https://eventsmadeira.com/en/event/new-years-eve-show/",
    }
    body = f"""
<header><a href="/ativa/">Madeira Ativa</a> › <a href="/ativa/events">Events</a> › New Year 2026</header>
<main>
<article>
<h1>New Year's Eve fireworks in Funchal and Porto Santo, 2026</h1>
<p class="lead">The New Year's Eve show is listed for <strong>Thursday 31 December 2026, from 23:59</strong>, in <strong>Funchal and Porto Santo</strong>. The listing runs to 00:15 on 1 January 2027.</p>

<table>
  <tr><th scope="row">Official name</th><td>Espetáculo de Fim de Ano (New Year's Eve Show)</td></tr>
  <tr><th scope="row">Date</th><td>31 December 2026</td></tr>
  <tr><th scope="row">Listed time</th><td>23:59 to 00:15 (1 January 2027), Madeira time</td></tr>
  <tr><th scope="row">Where</th><td>Funchal and Porto Santo</td></tr>
  <tr><th scope="row">Organiser</th><td>Secretaria Regional de Turismo, Ambiente e Cultura</td></tr>
</table>

<h2>What the official listing says about the show</h2>
<p>The organiser's description, in Portuguese, says the show lasts about eight minutes and is fired from 58 positions, 26 of them in Funchal's amphitheatre:</p>
<blockquote lang="pt-PT">“O espetáculo de fogo-de-artifício para a passagem do ano, com a duração de cerca de oito minutos, está distribuído por 58 postos de queima de fogo localizados no anfiteatro do Funchal (26 postos), entre o Cais 8 e a Praia…”</blockquote>
<p class="note">The description on the listing was last edited on 12 January 2026, so these figures may describe the previous edition. The full text is cut off in the feed. Check the <a href="https://eventsmadeira.com/en/event/new-years-eve-show/" rel="nofollow">official listing on eventsmadeira.com</a> closer to the night.</p>

<h2>Also on the calendar</h2>
<ul>
  <li><strong>Festas de Natal e Fim de Ano</strong> (Christmas and New Year festivities): 1 December 2026 to 10 January 2027, in Funchal, Porto Moniz and Santana. The official start on 1 December is marked by switching on the Christmas lights in downtown Funchal.</li>
  <li><strong>New Year Concert</strong> by the Orquestra Clássica da Madeira: 1 January 2027, 17:00, Teatro Municipal Baltazar Dias, Funchal.</li>
</ul>
<p>See every event for the coming weeks in <a href="/ativa/events">Madeira Ativa: events</a> and the <a href="/ativa/madeira_festas">festas calendar</a>.</p>

<!-- VIDEO: youtube id -->
<!-- No New Year video is planned in youtube/. Leave this slot empty or drop it. -->

<h2>Madeira Ativa</h2>
<p>Madeira Ativa gathers Madeira's events, festas, races and the daily status of the 44 official walking trails in one free app. <a href="/ativa/">Open Madeira Ativa</a> or see <a href="/apps/">all Azenha.AI apps</a>.</p>

<p class="muted"><small>Source: eventsmadeira.com event listing “Espetáculo de Fim de Ano” (read 15 November 2026) and the Madeira Ativa events feed (23 November 2026). Times as listed by the organiser.</small></p>
</article>
</main>"""
    return write_page(
        "ativa/new-year-fireworks-funchal-2026.html", title=title, desc=desc, canonical=url,
        og_image=f"{SITE}/ativa/og-card.png", site_name="Madeira Ativa", itunes=ITUNES.format(url),
        jsonld=[event, crumbs([("Madeira Ativa", f"{SITE}/ativa/"), ("Events", f"{SITE}/ativa/events"),
                               ("New Year fireworks 2026", url)])],
        body=body, draft_notes="Facts: ativa/events.json [133] and ativa/eventsmadeira.json id 7601. Price omitted on purpose: events.json says Free, eventsmadeira.json says free=false.")


def pr23():
    url = f"{SITE}/ativa/trail/pr-23-levada-da-azenha"
    title = "Levada da Azenha (PR 23), Caniço: the 1.3 km Mill Walk"
    desc = ("PR 23 Levada da Azenha in Caniço, Madeira: 1.3 km and 20 minutes on the official board, "
            "six points of interest, the mill ruins, buses 110, 113 and 155.")
    attraction = {
        "@context": "https://schema.org",
        "@type": ["TouristAttraction", "Place"],
        "name": "PR 23 Levada da Azenha",
        "alternateName": ["Levada da Azenha", "Vereda da Levada da Azenha"],
        "description": "Official walking trail PR 23 in Caniço, Madeira: 1.3 km and 20 minutes on the official board, "
                       "271–304 m, from the ER 204 road at Azenha to the Caminho Velho do Castelo. Six points of interest, "
                       "including the Ponte da Azenha and the ruins of a water mill.",
        "url": url,
        "image": f"{SITE}/ativa/og/trail/pr-23-levada-da-azenha.png",
        "isAccessibleForFree": True,
        "publicAccess": True,
        "touristType": "Hiking",
        "address": {"@type": "PostalAddress", "addressLocality": "Caniço", "addressRegion": "Madeira", "addressCountry": "PT"},
        "geo": {"@type": "GeoCoordinates", "latitude": 32.6572334, "longitude": -16.8436873},
        "additionalProperty": [
            {"@type": "PropertyValue", "name": "Distance (official board)", "value": 1.3, "unitCode": "KMT"},
            {"@type": "PropertyValue", "name": "Distance (mapped path)", "value": 0.9, "unitCode": "KMT"},
            {"@type": "PropertyValue", "name": "Duration (official board)", "value": 20, "unitCode": "MIN"},
            {"@type": "PropertyValue", "name": "Waymark", "value": "yellow"},
        ],
    }
    body = f"""
<header><a href="/ativa/">Madeira Ativa</a> › <a href="/ativa/levada">Levada trails</a> › PR 23</header>
<main>
<article>
<h1>PR 23 Levada da Azenha, Caniço</h1>
<!-- STATUS: fill from trails_status.json at build time. Value on 23 Nov 2026: open. -->
<p class="note"><strong>Last published status: open.</strong> Trails on Madeira close after storms and landslides, without much warning. <a href="/ativa/trails/open">Check today's status</a> before you go, or open the trail in the <a href="/ativa/">Madeira Ativa app</a>.</p>

<p class="lead">A short walk along a levada in Caniço, past a stone washhouse, a stone arch bridge and the ruins of the water mill that gave the levada its name. The official board gives <strong>1.3 km and about 20 minutes</strong>.</p>

<h2>PR 23 at a glance</h2>
<table>
  <tr><th></th><th>Official PR 23 board</th><th>Mapped path in Madeira Ativa</th></tr>
  <tr><th scope="row">Distance</th><td>1.3 km</td><td>0.9 km</td></tr>
  <tr><th scope="row">Time</th><td>20 min</td><td>not given</td></tr>
  <tr><th scope="row">Height</th><td>271 m lowest, 304 m highest</td><td>about 17 m of climb</td></tr>
  <tr><th scope="row">Route</th><td colspan="2">From the ER 204 road at Azenha to the Caminho Velho do Castelo, one way</td></tr>
  <tr><th scope="row">Waymark</th><td colspan="2">Yellow</td></tr>
  <tr><th scope="row">Fee</th><td colspan="2">None</td></tr>
</table>
<p><strong>Why two distances?</strong> The board at the trailhead gives 1.3 km. The path as mapped in OpenStreetMap, which Madeira Ativa uses for the profile, measures 0.9 km. Use the board's figure to plan; the shorter one is the mapped line, not a shortcut.</p>

<h2>Six points of interest</h2>
<p>The official board lists six stops, in walking order:</p>
<ol>
  <li><strong>Stone washhouse.</strong></li>
  <li><strong>Well dug into volcanic slag.</strong></li>
  <li><strong>Stone bridge with a round arch: the Ponte da Azenha.</strong> Its panel says the bridge carries the levada over the Córrego do Vale Paraíso, and that its water once drove several azenhas.</li>
  <li><strong>Mill ruins.</strong> These are the azenha the levada is named after. The mill's own name on the board is not legible, so we do not give one.</li>
  <li><strong>Terrace walls</strong> in rough and dressed stone.</li>
  <li><strong>Wooden bridge: the Ponte das Capitanias.</strong> Its panel says the Ribeira do Caniço drew the dividing line between the captaincies of Funchal and Machico.</li>
</ol>
<p>A plaque at the start names the route: <em>Percurso Cultural · Rota da Azenha · Veredas do Caniço</em>, an initiative of the parish of Caniço.</p>

<h2>The azenha and the rodízio</h2>
<p><a href="/papagaio/palavra/azenha/">Azenha</a> is Portuguese for a water mill; the word comes from Arabic <em>as-sāniya</em>. Dictionaries describe an azenha as a mill with a large vertical wheel. Madeira's mills were built differently: research published by the Arquivo Histórico da Madeira (2021) describes them as <em>rodízios</em>, with a horizontal wheel. According to tradition, recorded in the Elucidário Madeirense, Madeira's first water mill stood at Caniço.</p>
<p>The levadas themselves were started in the 1460s: over 3,000 km of hand-cut channels that carry water from the rainy north to the farms of the south. The path beside each channel is the one the <a href="/papagaio/palavra/levada/">levadeiro</a> walked to keep the water flowing. Read more in the <a href="/ativa/madeira_history">history of Madeira</a>.</p>

<!-- VIDEO: youtube id -->
<!-- Slow walk, 5:04: youtube/ativa_pr23_levada_da_azenha/ativa_pr23_levada_da_azenha_slow_walk_1920x1080.mp4
     YouTube title: "PR 23 Levada da Azenha: A Slow Walk to the Mill Behind Our Name (Madeira)" (UPLOAD.md).
     When published, add VideoObject JSON-LD:
     {{"@context":"https://schema.org","@type":"VideoObject","name":"PR 23 Levada da Azenha: A Slow Walk to the Mill Behind Our Name (Madeira)",
      "description":"A slow, quiet walk along PR 23, the Levada da Azenha in Caniço, Madeira: 1.3 km, about 20 minutes.",
      "thumbnailUrl":"https://i.ytimg.com/vi/YOUTUBE_ID/maxresdefault.jpg","uploadDate":"YYYY-MM-DD","duration":"PT5M4S",
      "embedUrl":"https://www.youtube.com/embed/YOUTUBE_ID"}} -->
<!-- PHOTO: 1-3 own photos from the 30 Nov 2026 shoot (board, Ponte da Azenha, mill ruins), with alt text and width/height (SEO_PLAN P1 #15). No people in frame. -->

<h2>How to get there</h2>
<ul>
  <li><strong>By bus:</strong> lines 110, 113 and 155 stop near the start at Azenha (line 113 about 1 m from the path, 110 and 155 about 140 m). Timetables: <a href="https://siga.madeira.gov.pt/horarios/79" rel="nofollow">110</a>, <a href="https://siga.madeira.gov.pt/horarios/4007" rel="nofollow">113</a>, <a href="https://siga.madeira.gov.pt/horarios/3006" rel="nofollow">155</a>, or plan the trip in <a href="/ativa/bus">Madeira Ativa: buses</a>.</li>
  <li><strong>By car:</strong> parking about 69 m from the path at the start; at the other end, about 384 m away.</li>
  <li><strong>One way:</strong> PR 23 is point to point, and no bus route is mapped at the far end. Walk back the same way, or arrange a lift or a taxi.</li>
</ul>

<h2>Common questions</h2>
<dl>
  <dt>How long is PR 23?</dt><dd>1.3 km and about 20 minutes, according to the official board.</dd>
  <dt>Is there a fee for PR 23?</dt><dd>No. Many other official trails on Madeira charge one; see <a href="/ativa/trails/paid">which trails charge a fee</a>.</dd>
  <dt>Is PR 23 open today?</dt><dd>The last published status is shown at the top of this page. Check it on the morning you walk: <a href="/ativa/madeira-trails-status-explained">how trail status works</a>.</dd>
  <dt>Why is the studio called Azenha?</dt><dd>Azenha.AI is named after this levada. <a href="/studio/">About the studio</a>.</dd>
</dl>

<p>More short walks: <a href="/ativa/trails/short">short and easy trails</a> · <a href="/ativa/trails/by-bus">trails you can reach by bus</a> · <a href="/ativa/levada">all 44 official trails and the map</a> · <a href="/apps/">Azenha.AI apps</a>.</p>

<p class="muted"><small>Sources: the official PR 23 board and the Ponte da Azenha and Ponte das Capitanias panels on the trail, filmed 30 November 2026; Madeira Ativa trail data (status, fee, buses, parking; trails © OpenStreetMap contributors); Madeira Ativa, history of Madeira; Arquivo Histórico da Madeira (2021); Elucidário Madeirense.</small></p>
</article>
</main>"""
    hreflang = [("en", url), ("pt-PT", f"{SITE}/ativa/pt/trail/pr-23-levada-da-azenha"),
                ("de", f"{SITE}/ativa/de/trail/pr-23-levada-da-azenha"),
                ("ru", f"{SITE}/ativa/ru/trail/pr-23-levada-da-azenha"), ("x-default", url)]
    return write_page(
        "ativa/pr-23-levada-da-azenha.html", title=title, desc=desc, canonical=url,
        og_image=f"{SITE}/ativa/og/trail/pr-23-levada-da-azenha.png", og_image_size=(1200, 630),
        site_name="Madeira Ativa", itunes=ITUNES.format(url), hreflang=hreflang,
        jsonld=[attraction, crumbs([("Madeira Ativa", f"{SITE}/ativa/"), ("Levada walks", f"{SITE}/ativa/levada"),
                                    ("PR 23 Levada da Azenha", url)])],
        body=body, draft_notes="Content block for the EXISTING trail page; PT/DE/RU translations still needed before the hreflang set carries this text.")


def status_explained():
    url = f"{SITE}/ativa/madeira-trails-status-explained"
    title = "Are Madeira's Trails Open? How Trail Status Works"
    desc = ("Why Madeira's 44 official walking trails close, what open, partially open and closed mean, "
            "and how to check today's status before you go. PR 10 as an example.")
    article = {
        "@context": "https://schema.org",
        "@type": "Article",
        "headline": "Madeira trail status, explained: why trails close and how to check",
        "description": desc,
        "url": url,
        "image": f"{SITE}/ativa/og/trail/pr-10-levada-do-furado.png",
        "inLanguage": "en",
        "dateModified": DRAFT_DATE,
        "author": {"@type": "Organization", "name": "Azenha.AI", "url": f"{SITE}/studio/"},
        "publisher": {"@type": "Organization", "name": "Azenha.AI", "url": f"{SITE}/"},
        "about": [{"@type": "TouristAttraction", "name": "PR 10 Levada do Furado",
                   "url": f"{SITE}/ativa/trail/pr-10-levada-do-furado"}],
    }
    body = """
<header><a href="/ativa/">Madeira Ativa</a> › <a href="/ativa/levada">Levada trails</a> › Trail status explained</header>
<main>
<article>
<h1>Madeira trail status, explained: why trails close and how to check</h1>
<p class="lead">Madeira and Porto Santo have 44 official walking trails, the PR routes. Each one is open, partially open or closed, and that can change from one week to the next. Check the status on the morning you walk.</p>
<p><a href="/ativa/trails/open"><strong>See which trails are open now →</strong></a> · <a href="/ativa/levada">All 44 trails with their status and the map →</a></p>

<h2>Who decides whether a trail is open</h2>
<p>The status of the official routes is published by the IFCN on its page of recommended walking routes, <a href="https://ifcn.madeira.gov.pt/pt/atividades-de-natureza/percursos-pedestres-recomendados/percursos-pedestres-recomendados.html" rel="nofollow">ifcn.madeira.gov.pt</a>. Madeira Ativa reads that list and shows the result on every trail page and in the app, together with the date of the last published update.</p>

<h2>Open, partially open, closed</h2>
<dl>
  <dt>Open</dt><dd>The whole route can be walked.</dd>
  <dt>Partially open</dt><dd>Only part of the route can be walked, or only in one direction, or on a changed line. Examples from the IFCN notes in November 2026: PR 1 Vereda do Areeiro was one-way only between the Pedra Rija viewpoint and Pico Ruivo; PR 12 Caminho Real da Encumeada was passable from Boca da Corrida to km 3.5 only; PR 4 Levada do Barreiro was rerouted from Poço da Neve to Ribeira das Cales.</dd>
  <dt>Closed</dt><dd>The route should not be walked. At the trailhead this usually means an official sign, <em>Percurso encerrado / Trail closed</em>, and often tape.</dd>
</dl>

<h2>Why trails close</h2>
<p>Closures follow storms, landslides and fallen trees, and they change without much warning. A trail that was open last week can be closed today, and a closed one can reopen. That is why a status is a snapshot, not a guarantee.</p>

<h2>How to check before you go</h2>
<ol>
  <li><strong>On the morning you walk,</strong> open the trail's page in <a href="/ativa/levada">Madeira Ativa</a> or the list of <a href="/ativa/trails/open">trails open now</a>.</li>
  <li><strong>Look at the date</strong> of the last published update. The official list is not updated every day: on 23 November 2026 its most recent update was dated 18 November.</li>
  <li><strong>In the app</strong>, each trail also shows IPMA weather warnings and how to get there by bus, and the trail info stays on your phone for when there is no signal.</li>
  <li><strong>At the trailhead,</strong> the sign wins. If it says closed, the trail is closed.</li>
</ol>

<h2>Example: PR 10 Levada do Furado, closed</h2>
<p><a href="/ativa/trail/pr-10-levada-do-furado">PR 10 Levada do Furado</a> runs 11 km from Ribeiro Frio to Portela: about 5 hours, moderate, between 880 m and 645 m, with 7 unlit tunnels (115 m in total) and an entry fee. Madeira Ativa's status export of 23 November 2026 listed it as closed.</p>
<p>On 29 November 2026 we walked to the point where PR 10 begins. The bridge was taped off, with the official four-language sign <em>Percurso encerrado / Trail closed</em>. Madeira Ativa already showed PR 10 as closed: a quick look before leaving would have saved the trip.</p>

<!-- VIDEO: youtube id -->
<!-- Short: youtube/ativa_levada_walk/pr10_closed_quiz_en_1080x1920.mp4 ("Why is there tape here?", 0:24).
     Longer option: ativa_madeira_levada_slow_walk_stories_1920x1080.mp4 (4:28).
     EDITORIAL RULE (README): never name the unclassified levada walked before PR 10, show no sign with its name, give no start point. Before publishing, re-check PR 10's status; if it reopened, date the past-tense lines. -->

<h2>Fees and booking</h2>
<p>Since 1 January 2026 a new model of fees and reservations applies to the classified trails (IFCN notice). In Madeira Ativa's data, 37 of the 44 official trails have an entry fee and 7 are free. Amounts and booking are on the IFCN site; see <a href="/ativa/trails/paid">which trails charge a fee</a>.</p>

<h2>More answers</h2>
<ul>
  <li><a href="/ativa/trails/open">Which Madeira trails are open?</a></li>
  <li><a href="/ativa/trails/by-bus">Which trails can I reach by bus?</a></li>
  <li><a href="/ativa/trails/tunnels">Which trails have tunnels?</a></li>
  <li><a href="/ativa/trails/exposed">Which trails are narrow or without railings?</a></li>
  <li><a href="/ativa/trails/short">Which trails are short and easy?</a></li>
</ul>
<p>Get <a href="/ativa/">Madeira Ativa</a> for iPhone and Android, or see <a href="/apps/">all Azenha.AI apps</a>.</p>

<p class="muted"><small>Sources: IFCN list of recommended walking routes, as read by Madeira Ativa (trails_status.json, 23 November 2026, and ifcn_notes.json); Madeira Ativa trail data for PR 10 (Visit Madeira official figures, OpenStreetMap); our own footage of 29 November 2026.</small></p>
</article>
</main>"""
    return write_page(
        "ativa/madeira-trails-status-explained.html", title=title, desc=desc, canonical=url,
        og_image=f"{SITE}/ativa/og/trail/pr-10-levada-do-furado.png", og_image_size=(1200, 630),
        site_name="Madeira Ativa", itunes=ITUNES.format(url),
        jsonld=[article, crumbs([("Madeira Ativa", f"{SITE}/ativa/"), ("Levada walks", f"{SITE}/ativa/levada"),
                                 ("Trail status explained", url)])],
        body=body, draft_notes="Partial-closure examples are a Nov 2026 snapshot: refresh from ifcn_notes.json at publish time.")


if __name__ == "__main__":
    for f in (fireworks, pr23, status_explained):
        print(f())
