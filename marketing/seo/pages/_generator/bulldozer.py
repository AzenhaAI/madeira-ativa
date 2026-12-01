import json
from common import write_page, crumbs, SITE, DRAFT_DATE

EP = {e["id"]: e for e in json.load(open("/tmp/claude-0/-home-user-madeira-ativa/0b37284d-3138-54e5-9d8f-2bc5464a548a/scratchpad/quiz3/out/episodes.json"))}
LANGS = [("pt", "pt-PT", "Português"), ("de", "de", "Deutsch"), ("ru", "ru", "Русский")]

B = f"{SITE}/bulldozer"

# Numbers: quiz3/out/episodes.json (checked against the live dataset pages on 1 Dec 2026).
# Definitions: the dataset page of each indicator (Dataset.description / "Method" line), restated only.
EPISODES = [
    dict(
        slug="big-mac-price-japan-vs-usa", diff="$3.14 more in the USA, about twice the price in Japan", qid="bulldozer_hl_bigmac",
        title="Big Mac Price, Japan vs USA (2026) · BullDozer",
        h1="Big Mac price: is Japan or the USA higher?",
        indicator="Big Mac price", dataset="bigmac-dollar-price", dataset_name="Big Mac Price",
        a=("Japan", "japan", "$3.08"), b=("USA", "united-states", "$6.22"), winner="b", year="2026",
        source="The Economist, Big Mac Index", source_url="https://github.com/TheEconomist/big-mac-data",
        licence="open data published by The Economist on GitHub", coverage="53 countries, 2019–2026",
        answer="The USA. In 2026 a Big Mac cost <strong>$6.22 in the USA</strong> and <strong>$3.08 in Japan</strong>, about twice as much in the USA.",
        definition=("The figure is the price of a Big Mac converted to US dollars at market exchange rates. "
                    "The Economist presents it as a light-hearted gauge of price levels, and publishes it as a semiannual index; "
                    "BullDozer shows the years 2019 to 2026."),
        desc="Big Mac price 2026: USA $6.22, Japan $3.08 (The Economist Big Mac Index, in US dollars at market rates). The answer, both numbers and the source.",
    ),
    dict(
        slug="internet-download-speed-romania-vs-germany", diff="23.6 Mbps faster in Romania, about 1.7 times the German figure", qid="bulldozer_hl_download",
        title="Download Speed, Romania vs Germany (2023) · BullDozer",
        h1="Internet download speed: is Romania or Germany faster?",
        indicator="internet download speed", dataset="mlab-download-speed", dataset_name="Internet Download Speed (M-Lab)",
        a=("Germany", "germany", "31.8 Mbps"), b=("Romania", "romania", "55.4 Mbps"), winner="b", year="2023",
        source="M-Lab (Measurement Lab) NDT data set", source_url="https://statistics.measurementlab.net/",
        licence="CC0 1.0", coverage="199 countries, 2020–2023",
        answer="Romania. In 2023 the typical download speed in M-Lab's tests was <strong>55.4 Mbps in Romania</strong> and <strong>31.8 Mbps in Germany</strong>.",
        definition=("The figure is the typical download speed in M-Lab's open NDT speed test, in megabits per second: the geometric mean of the year's tests in the country, "
                    "with one randomly chosen test per IP address per day and at least 1,000 tests for a country-year. "
                    "The tests are run by people who choose to, over whatever link and device they use, so it is the speed people experience, not the speed of the plans on sale. "
                    "NDT measures a single connection to the nearest M-Lab server, so its figures run well below multi-connection tests such as Speedtest and should not be compared with them. "
                    "2023 is the latest year: M-Lab's statistics API stopped in March 2024."),
        desc="Internet download speed 2023: Romania 55.4 Mbps, Germany 31.8 Mbps in M-Lab's NDT tests. The answer, both numbers, the year and what the test measures.",
    ),
    dict(
        slug="renewable-electricity-portugal-vs-germany", diff="26.6 percentage points higher in Portugal, about 1.45 times the German share", qid="bulldozer_hl_renewables",
        title="Renewable Electricity, Portugal vs Germany 2024 · BullDozer",
        h1="Renewable electricity: is Portugal or Germany higher?",
        indicator="share of electricity from renewables", dataset="owid-renewables", dataset_name="Renewable Electricity",
        a=("Portugal", "portugal", "85.2%"), b=("Germany", "germany", "58.6%"), winner="a", year="2024",
        source="Our World in Data", source_url="https://ourworldindata.org/grapher/share-electricity-renewables",
        licence="CC BY 4.0", coverage="195 countries, 2017–2024",
        answer="Portugal. In 2024 <strong>85.2%</strong> of Portugal's electricity came from renewable sources, against <strong>58.6%</strong> in Germany.",
        definition=("The figure is the share of electricity generated from renewable sources, as published by Our World in Data."),
        desc="Share of electricity from renewables in 2024: Portugal 85.2%, Germany 58.6% (Our World in Data). The answer, both numbers and what the share measures.",
    ),
    dict(
        slug="renewable-electricity-brazil-vs-france", diff="60.1 percentage points higher in Brazil, more than three times the French share", qid="bulldozer_hl_renewables_br",
        title="Renewable Electricity, Brazil vs France 2024 · BullDozer",
        h1="Renewable electricity: is Brazil or France higher?",
        indicator="share of electricity from renewables", dataset="owid-renewables", dataset_name="Renewable Electricity",
        a=("France", "france", "27.2%"), b=("Brazil", "brazil", "87.3%"), winner="b", year="2024",
        source="Our World in Data", source_url="https://ourworldindata.org/grapher/share-electricity-renewables",
        licence="CC BY 4.0", coverage="195 countries, 2017–2024",
        answer="Brazil. In 2024 <strong>87.3%</strong> of Brazil's electricity came from renewable sources, against <strong>27.2%</strong> in France.",
        definition=("The figure is the share of electricity generated from renewable sources, as published by Our World in Data."),
        desc="Share of electricity from renewables in 2024: Brazil 87.3%, France 27.2% (Our World in Data). The answer, both numbers and what the share measures.",
    ),
    dict(
        slug="life-expectancy-south-korea-vs-germany", diff="2.8 years longer in South Korea", qid="bulldozer_hl_life",
        title="Life Expectancy, South Korea vs Germany (2024) · BullDozer",
        h1="Life expectancy: is South Korea or Germany higher?",
        indicator="life expectancy", dataset="wb-life-expectancy", dataset_name="Life Expectancy",
        a=("South Korea", "south-korea", "83.6 years"), b=("Germany", "germany", "80.8 years"), winner="a", year="2024",
        source="World Bank Open Data", source_url="https://data.worldbank.org/",
        licence="CC BY 4.0", coverage="216 countries, 1990–2024",
        answer="South Korea. In 2024 life expectancy at birth was <strong>83.6 years in South Korea</strong> and <strong>80.8 years in Germany</strong>.",
        definition=("The figure is life expectancy at birth, total, in years: World Bank World Development Indicators series SP.DYN.LE00.IN, "
                    "which comes from the UN World Population Prospects. BullDozer uses it for annual values since 1990; it is fresher than the long Gapminder series, which ends in 2020."),
        desc="Life expectancy at birth in 2024: South Korea 83.6 years, Germany 80.8 years (World Bank, from UN World Population Prospects). The answer and the source.",
    ),
    dict(
        slug="gdp-per-person-ireland-vs-usa", diff="$32,625 more per person in Ireland, about 1.34 times the US figure", qid="bulldozer_hl_gdp",
        title="GDP per Person, Ireland vs USA (2026) · BullDozer",
        h1="GDP per person: is Ireland or the USA higher?",
        indicator="GDP per person", dataset="imf-gdp-per-capita", dataset_name="GDP per Capita",
        a=("USA", "united-states", "$95,212"), b=("Ireland", "ireland", "$127,837"), winner="b", year="2026 (IMF projection)",
        source="IMF World Economic Outlook (October 2026)", source_url="https://www.imf.org/external/datamapper/",
        licence="IMF terms, public data", coverage="195 countries, 2019–2026",
        answer="Ireland. For 2026 the IMF puts GDP per person at <strong>$127,837 in Ireland</strong> and <strong>$95,212 in the USA</strong>. These 2026 values are IMF projections, not final figures.",
        definition=("The figure is gross domestic product per capita in current US dollars, from the IMF World Economic Outlook of October 2026. "
                    "Years after the latest actual are IMF estimates or projections, not outturns, so the 2026 values in this comparison are projections."),
        desc="GDP per person 2026, IMF projection: Ireland $127,837, USA $95,212 (IMF World Economic Outlook, Oct 2026). The answer, both numbers and the source.",
    ),
    dict(
        slug="fixed-broadband-china-vs-usa", diff="8.3 more subscriptions per 100 people in China", qid="bulldozer_hl_broadband",
        title="Fixed Broadband per 100 People, China vs USA (2024)",
        h1="Broadband lines per 100 people: is China or the USA higher?",
        indicator="fixed broadband subscriptions per 100 people", dataset="wb-fixed-broadband", dataset_name="Fixed Broadband Subscriptions",
        a=("USA", "united-states", "38.9"), b=("China", "china", "47.2"), winner="b", year="2024",
        source="World Bank Open Data (World Development Indicators)", source_url="https://data.worldbank.org/indicator/IT.NET.BBND.P2",
        licence="CC BY 4.0", coverage="151 countries, 2010–2024",
        answer="China. In 2024 there were <strong>47.2 fixed broadband subscriptions per 100 people in China</strong> and <strong>38.9 in the USA</strong>.",
        definition=("The figure counts fixed internet subscriptions of at least 256 kbit/s per 100 people: DSL, cable, fibre, satellite and fixed wireless, "
                    "homes and businesses together; mobile data is not included. A subscription usually serves a whole household, so 40 per 100 can mean nearly every home is connected. "
                    "The numbers are reported by national regulators and operators to the ITU, and the most recent years are missing for many countries until the ITU fills them in."),
        desc="Fixed broadband subscriptions per 100 people in 2024: China 47.2, USA 38.9 (World Bank WDI, from ITU). The answer, both numbers and what is counted.",
    ),
    dict(
        slug="military-spending-poland-vs-usa", diff="1.38 percentage points higher in Poland, about 1.44 times the US share", qid="bulldozer_hl_military",
        title="Military Spending % of GDP, Poland vs USA (2025) · BullDozer",
        h1="Military spending as a share of GDP: is Poland or the USA higher?",
        indicator="military spending as a share of GDP", dataset="owid-military", dataset_name="Military Spending",
        a=("USA", "united-states", "3.12%"), b=("Poland", "poland", "4.50%"), winner="b", year="2025",
        source="Our World in Data", source_url="https://ourworldindata.org/grapher/military-expenditure-as-a-share-of-gdp",
        licence="CC BY 4.0", coverage="150 countries, 2018–2025",
        answer="Poland. In 2025 Poland spent <strong>4.50% of its GDP</strong> on the military, the USA <strong>3.12%</strong>.",
        definition=("The figure is military expenditure as a share of gross domestic product, as published by Our World in Data."),
        desc="Military spending as % of GDP in 2025: Poland 4.50%, USA 3.12% (Our World in Data). The answer, both numbers and what the share measures.",
    ),
]


def page(e):
    url = f"{B}/compare/{e['slug']}/"
    ds_url = f"{B}/dataset/{e['dataset']}/"
    (an, aslug, av), (bn, bslug, bv) = e["a"], e["b"]
    w_name = an if e["winner"] == "a" else bn
    article = {
        "@context": "https://schema.org",
        "@type": "Article",
        "headline": e["h1"],
        "description": e["desc"],
        "url": url,
        "image": f"{B}/og.png?v=2",
        "inLanguage": "en",
        "dateModified": DRAFT_DATE,
        "author": {"@type": "Organization", "name": "Azenha.AI", "url": f"{SITE}/studio/"},
        "publisher": {"@type": "Organization", "name": "BullDozer Stats (Azenha AI)", "url": f"{B}/"},
        "isBasedOn": {"@type": "Dataset", "name": e["dataset_name"], "url": ds_url},
        "citation": f"{e['source']}. {e['source_url']}",
    }
    ep = EP[e["qid"]]
    items = "".join(
        f'<li lang="{code}"><strong>{name}:</strong> {ep[k]["q"]} <span class="muted">{ep[k]["opts"][ep[k]["ok"]]}: {ep[k]["why"]}</span></li>'
        for k, code, name in LANGS)
    langs = f"<h2>The same question in other languages</h2>\n<ul>{items}</ul>"
    body = f"""
<header><a href="/bulldozer/">BullDozer Stats</a> › <a href="/bulldozer/quiz/">Quiz</a> › Higher or lower</header>
<main>
<article>
<h1>{e['h1']}</h1>
<p class="lead"><strong>Answer:</strong> {e['answer']}</p>

<h2>The two numbers</h2>
<table>
  <thead><tr><th>Country</th><th class="num">Value</th><th>Year</th></tr></thead>
  <tbody>
    <tr><td><a href="/bulldozer/country/{aslug}/{e['dataset']}/">{an}</a></td><td class="num">{av}</td><td>{e['year']}</td></tr>
    <tr><td><a href="/bulldozer/country/{bslug}/{e['dataset']}/">{bn}</a></td><td class="num">{bv}</td><td>{e['year']}</td></tr>
  </tbody>
</table>
<p><strong>Difference:</strong> {e['diff']}.</p>
<p class="muted"><small>Source: <a href="{e['source_url']}" rel="nofollow">{e['source']}</a>, licence {e['licence']}. Higher here: {w_name}.</small></p>

<h2>What the number measures</h2>
<p>{e['definition']}</p>

<h2>Data note</h2>
<dl>
  <dt>Indicator</dt><dd>{e['dataset_name']}</dd>
  <dt>Year compared</dt><dd>{e['year']}</dd>
  <dt>Source</dt><dd>{e['source']}</dd>
  <dt>Licence</dt><dd>{e['licence']}</dd>
  <dt>Coverage in BullDozer</dt><dd>{e['coverage']}</dd>
</dl>
<p>Year by year: <a href="/bulldozer/country/{aslug}/{e['dataset']}/">{an}'s {e['indicator']}</a> · <a href="/bulldozer/country/{bslug}/{e['dataset']}/">{bn}'s {e['indicator']}</a>.</p>

<h2>Where this question comes from</h2>
<p>This is one of the <em>Higher or lower</em> questions from BullDozer Stats, where two countries are compared on one indicator and you pick the higher. The answer card shows both numbers, the year and the source line; this page adds what the indicator measures. Every figure in BullDozer names its source, and the same numbers sit in the full ranking on the dataset page, which covers {e['coverage']}.</p>

{langs}

<!-- VIDEO: youtube id -->
<!-- Short: quiz3/out/quiz_{e['qid']}_en_1080x1920.mp4 (PT/DE/RU versions use the same id with _pt_/_de_/_ru_). -->

<h2>Explore the data</h2>
<ul>
  <li><a href="/bulldozer/dataset/{e['dataset']}/">{e['dataset_name']} by country: full ranking, map and trends</a></li>
  <li>Country profiles: <a href="/bulldozer/country/{aslug}/">{an}</a> · <a href="/bulldozer/country/{bslug}/">{bn}</a></li>
  <li><a href="/bulldozer/quiz/">Play the country quiz</a></li>
  <li><a href="/bulldozer/">BullDozer Stats</a>, the world in numbers, also as an app: <a href="/apps/">all Azenha.AI apps</a></li>
</ul>

<p class="muted"><small>Cite this: BullDozer Stats (Azenha AI), {e['dataset_name']}, from {e['source']}, {ds_url}</small></p>
</article>
</main>"""
    return write_page(
        f"bulldozer/{e['slug']}.html", title=e["title"], desc=e["desc"], canonical=url,
        og_image=f"{B}/og.png?v=2", site_name="BullDozer Stats",
        itunes=f"app-id=6797664814, app-argument={url}",
        jsonld=[article, crumbs([("BullDozer", f"{B}/"), ("Quiz", f"{B}/quiz/"), (e["h1"], url)])],
        body=body,
        draft_notes=f"Numbers: quiz3/out/episodes.json id {e['qid']}; definition restated from {ds_url}. Target section /bulldozer/compare/ does not exist yet.")


if __name__ == "__main__":
    for e in EPISODES:
        print(page(e))
