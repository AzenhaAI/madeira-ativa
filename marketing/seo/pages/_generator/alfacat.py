from common import write_page, crumbs, SITE, DRAFT_DATE

A = f"{SITE}/alfacat"
G = f"{A}/glossary"

# Definitions: live https://azenha.ai/alfacat/glossary/ (1 Dec 2026), quoted as published.
# Worked examples: round, made-up numbers, labelled illustrative on the page.
TERMS = [
    dict(
        slug="pe-ratio", qid="alfacat_jargon_pe", anchor="g-price-earnings",
        name="P/E ratio", full="Price / Earnings", h1="P/E ratio (price / earnings)",
        title="P/E Ratio Explained: Price ÷ Earnings per Share · AlfaCat",
        desc="What the P/E ratio means: share price ÷ earnings per share, the years of current profit you pay for one share. Reference definition with a worked example.",
        definition="Share price ÷ earnings per share. How many years of current profit you pay for one share. Lower can mean cheaper — or a struggling business.",
        formula="P/E = share price ÷ earnings per share (EPS)",
        example="""<p>A company's share trades at <strong>€50</strong>. Over the last year it earned <strong>€2.50</strong> of profit per share.</p>
<p>P/E = €50 ÷ €2.50 = <strong>20</strong>. At today's profit, one share costs 20 years of earnings.</p>
<p>If the price stays at €50 and earnings per share fall to €2.00, the P/E rises to 25: the same share now costs 25 years of the lower profit.</p>""",
        reading="A lower P/E means you pay fewer years of current profit for a share. The glossary's caution applies both ways: lower can mean cheaper, or a business whose profits are struggling.",
        related=[("Earnings per share (EPS)", "/alfacat/glossary/#g-earnings-per-share"), ("Earnings", "/alfacat/glossary/#g-earnings"),
                 ("Price / book (P/B)", "/alfacat/glossary/#g-price-book"), ("Market cap", "/alfacat/glossary/market-cap/")],
    ),
    dict(
        slug="rsi", qid="alfacat_jargon_rsi", anchor="g-relative-strength-index",
        name="RSI", full="Relative Strength Index", h1="RSI (Relative Strength Index)",
        title="RSI Explained: What 30 and 70 Mean · AlfaCat Reference",
        desc="What RSI means: a 0–100 momentum oscillator. Above 70 is often called overbought, below 30 oversold: a tendency, not a signal. Reference definition.",
        definition="Momentum oscillator, 0–100. Above 70 is often called overbought, below 30 oversold. A tendency, not a signal.",
        formula="RSI is read on a fixed scale from 0 to 100, with the 30 and 70 lines as the usual reference bands.",
        example="""<p>Three stocks, three readings on the same day:</p>
<table>
  <thead><tr><th>Stock</th><th class="num">RSI</th><th>Where it sits</th></tr></thead>
  <tbody>
    <tr><td>Stock A</td><td class="num">75</td><td>above 70: the zone often called overbought</td></tr>
    <tr><td>Stock B</td><td class="num">50</td><td>between the bands</td></tr>
    <tr><td>Stock C</td><td class="num">25</td><td>below 30: the zone often called oversold</td></tr>
  </tbody>
</table>""",
        reading="RSI describes momentum, nothing more. A reading above 70 or below 30 shows a tendency; it is not a signal to buy or sell.",
        related=[("Moving average", "/alfacat/glossary/#g-moving-average"), ("Volatility", "/alfacat/glossary/#g-volatility"),
                 ("Bollinger Bands", "/alfacat/glossary/#g-bollinger-bands"), ("Beta", "/alfacat/glossary/beta/")],
    ),
    dict(
        slug="beta", qid="alfacat_jargon_beta", anchor="g-beta",
        name="Beta", full="Beta", h1="Beta (stock vs market)",
        title="Beta in Stocks Explained: Swings vs the Market · AlfaCat",
        desc="What beta means: how much a stock moves relative to the market. Beta 1 moves with it; above 1 swings more. Reference definition with a worked example.",
        definition="How much a stock moves relative to the market. Beta 1 = moves with it; above 1 = swings more.",
        formula="Beta compares a stock's moves with the market's moves: 1 is the market's own rhythm.",
        example="""<p>The market rises <strong>10%</strong> over a period.</p>
<ul>
  <li>A stock with beta <strong>1</strong> has tended to move about as much: around 10%.</li>
  <li>A stock with beta <strong>1.5</strong> has tended to swing more: around 15%.</li>
  <li>A stock with beta <strong>0.5</strong> has tended to swing less: around 5%.</li>
</ul>
<p>The same holds on the way down: with a 10% market fall, beta 1.5 suggests a fall of around 15%.</p>""",
        reading="Beta is about the size of the swings compared with the market, in both directions. It says nothing about whether a stock is good or bad value.",
        related=[("Volatility", "/alfacat/glossary/#g-volatility"), ("Drawdown", "/alfacat/glossary/drawdown/"),
                 ("Diversification", "/alfacat/glossary/#g-diversification"), ("Index", "/alfacat/glossary/#g-index")],
    ),
    dict(
        slug="drawdown", qid="alfacat_jargon_drawdown", anchor="g-drawdown",
        name="Drawdown", full="Drawdown", h1="Drawdown and max drawdown",
        title="Drawdown Explained: Peak-to-Trough Drop · AlfaCat",
        desc="What drawdown means: the peak-to-trough drop of a portfolio or asset. Max drawdown is the worst such fall over a period. Reference definition, worked example.",
        definition="Peak-to-trough drop of a portfolio or asset. Max drawdown is the worst such fall over a period.",
        formula="Drawdown = (peak − trough) ÷ peak, as a percent",
        example="""<p>A portfolio grows to <strong>€10,000</strong>, falls to <strong>€7,000</strong>, recovers to €11,000, then dips to €9,350.</p>
<ul>
  <li>First drawdown: (€10,000 − €7,000) ÷ €10,000 = <strong>30%</strong>.</li>
  <li>Second drawdown: (€11,000 − €9,350) ÷ €11,000 = <strong>15%</strong>.</li>
</ul>
<p>Max drawdown over the whole period is the worse of the two: <strong>30%</strong>.</p>""",
        reading="Drawdown measures how deep a fall went from the last high, not how long it lasted. Max drawdown picks the single worst fall in the period you look at.",
        related=[("Bear market", "/alfacat/glossary/bear-market/"), ("Volatility", "/alfacat/glossary/#g-volatility"),
                 ("Stop-loss", "/alfacat/glossary/#g-stop-loss"), ("Beta", "/alfacat/glossary/beta/")],
    ),
    dict(
        slug="market-cap", qid="alfacat_jargon_marketcap", anchor="g-market-capitalisation",
        name="Market cap", full="Market Capitalisation", h1="Market cap (market capitalisation)",
        title="Market Cap Explained: Price × Shares Outstanding · AlfaCat",
        desc="What market cap means: share price × shares outstanding, the market's price tag for the whole company. Reference definition with a worked example.",
        definition="Share price × shares outstanding. The market’s price tag for the whole company.",
        formula="Market cap = share price × shares outstanding",
        example="""<p>A company has <strong>50 million</strong> shares outstanding, and each trades at <strong>€40</strong>.</p>
<p>Market cap = €40 × 50,000,000 = <strong>€2 billion</strong>.</p>
<p>If the share price rises to €44 and the number of shares stays the same, the market cap becomes €2.2 billion.</p>""",
        reading="Market cap moves with the share price every trading day. It is the price the market puts on the company, not the money the company has.",
        related=[("P/E ratio", "/alfacat/glossary/pe-ratio/"), ("Stock · share", "/alfacat/glossary/#g-stock"),
                 ("Blue chip", "/alfacat/glossary/#g-blue-chip"), ("Price / book (P/B)", "/alfacat/glossary/#g-price-book")],
    ),
    dict(
        slug="etf", qid="alfacat_jargon_etf", anchor="g-exchange-traded-fund",
        name="ETF", full="Exchange-Traded Fund", h1="ETF (exchange-traded fund)",
        title="What Is an ETF? Exchange-Traded Fund Explained · AlfaCat",
        desc="What an ETF is: a basket of assets that trades like a single stock, the one-click way to own a whole index or theme. Reference definition and example.",
        definition="A basket of assets that trades like a single stock. The cheap, one-click way to own a whole index or theme.",
        formula="One ETF share = a slice of everything in the basket",
        example="""<p>An ETF holds shares of <strong>100 companies</strong> that make up an index. One ETF share trades at <strong>€25</strong>.</p>
<p>With €1,000 you can buy 40 ETF shares in a single order, and through them own a small slice of all 100 companies, instead of placing 100 separate orders.</p>""",
        reading="An ETF is bought and sold on an exchange during the trading day, like a stock. What you own is the basket inside it.",
        related=[("Index", "/alfacat/glossary/#g-index"), ("Index fund", "/alfacat/glossary/#g-index-fund"),
                 ("Diversification", "/alfacat/glossary/#g-diversification"), ("Ticker", "/alfacat/glossary/#g-ticker")],
    ),
    dict(
        slug="bear-market", qid="alfacat_jargon_bear", anchor="g-bear-market",
        name="Bear market", full="Bear Market", h1="Bear market",
        title="What Is a Bear Market? The 20% Rule Explained · AlfaCat",
        desc="What a bear market is: a sustained fall, usually 20% or more from the peak. 'Being bearish' means expecting things to go down. Reference definition, example.",
        definition="A sustained fall, usually 20%+ from the peak. “Being bearish” = expecting things to go down.",
        formula="Fall from the peak = (peak − current level) ÷ peak",
        example="""<p>An index peaks at <strong>5,000</strong> points.</p>
<ul>
  <li>At <strong>4,500</strong> it is 10% below the peak: a fall, but short of the usual 20% line.</li>
  <li>At <strong>4,000</strong> it is 20% below the peak: if the fall is sustained, this is what is usually called a bear market.</li>
</ul>""",
        reading="The 20% line is a convention (“usually”), and the fall has to be sustained. The opposite is a bull market: a sustained rise in prices and optimism.",
        related=[("Bull market", "/alfacat/glossary/#g-bull-market"), ("Drawdown", "/alfacat/glossary/drawdown/"),
                 ("Index", "/alfacat/glossary/#g-index"), ("Volatility", "/alfacat/glossary/#g-volatility")],
    ),
    dict(
        slug="dividend-yield", qid="alfacat_jargon_dividendyield", anchor="g-dividend-yield",
        name="Dividend yield", full="Dividend Yield", h1="Dividend yield",
        title="Dividend Yield Explained: Dividend ÷ Price · AlfaCat",
        desc="What dividend yield means: annual dividend per share ÷ share price, as a percent. Income return before any price change. Reference definition and example.",
        definition="Annual dividend per share ÷ price, as a percent. Income return before any price change.",
        formula="Dividend yield = annual dividend per share ÷ share price × 100%",
        example="""<p>A share trades at <strong>€50</strong> and pays <strong>€2</strong> of dividends per share over a year.</p>
<p>Dividend yield = €2 ÷ €50 = <strong>4%</strong>.</p>
<p>If the price falls to €40 and the dividend stays at €2, the yield becomes 5%. The yield rose because the price fell, not because the company paid more.</p>""",
        reading="Dividend yield is the income part of the return only. Any rise or fall in the share price comes on top of it.",
        related=[("Dividend", "/alfacat/glossary/#g-dividend"), ("P/E ratio", "/alfacat/glossary/pe-ratio/"),
                 ("Earnings", "/alfacat/glossary/#g-earnings"), ("Compound interest", "/alfacat/glossary/#g-compound-interest")],
    ),
]


def page(t):
    url = f"{G}/{t['slug']}/"
    term = {
        "@context": "https://schema.org",
        "@type": "DefinedTerm",
        "name": t["name"],
        "alternateName": t["full"],
        "description": t["definition"],
        "url": url,
        "inLanguage": "en",
        "inDefinedTermSet": {"@type": "DefinedTermSet", "name": "AlfaCat reference glossary", "url": f"{G}/"},
    }
    webpage = {
        "@context": "https://schema.org", "@type": "WebPage", "name": t["title"], "url": url,
        "description": t["desc"], "dateModified": DRAFT_DATE, "inLanguage": "en",
        "isPartOf": {"@type": "WebSite", "name": "AlfaCat", "url": f"{A}/"},
    }
    rel = " · ".join(f'<a href="{h}">{n}</a>' for n, h in t["related"])
    body = f"""
<header><a href="/alfacat/">AlfaCat</a> › <a href="/alfacat/glossary/">Glossary</a> › {t['name']}</header>
<main>
<article>
<h1>{t['h1']}</h1>
<p class="note"><strong>Not investment advice.</strong> A reference definition: what the number means, not what to do about it.</p>

<h2>Definition</h2>
<blockquote cite="{G}/#{t['anchor']}"><p>{t['definition']}</p></blockquote>
<p class="muted"><small>From the <a href="/alfacat/glossary/#{t['anchor']}">AlfaCat glossary</a>.</small></p>

<h2>How it is worked out</h2>
<p><strong>{t['formula']}</strong></p>

<h2>Worked example (illustrative)</h2>
<p class="muted"><small>Illustrative numbers, not a real company or index, and not a forecast.</small></p>
{t['example']}

<h2>How to read it</h2>
<p>{t['reading']}</p>

<!-- VIDEO: youtube id -->
<!-- Short: quiz3/out/quiz_{t['qid']}_en_1080x1920.mp4. YouTube description must start with "Not investment advice. Data as of <date>" (SEO_PLAN §5). -->

<h2>Related terms</h2>
<p>{rel} · <a href="/alfacat/glossary/">all terms</a></p>

<h2>See it in AlfaCat</h2>
<p>AlfaCat is a markets workbench on end-of-day data: a <a href="/alfacat/screener/">stock screener</a>, a <a href="/alfacat/portfolio/">portfolio</a> and this reference glossary, with no account. <a href="/alfacat/">Open AlfaCat</a> · <a href="/apps/">all Azenha.AI apps</a>.</p>

<p class="muted"><small>Not investment advice. A research tool; data may be delayed. You decide, you trade.</small></p>
</article>
</main>"""
    return write_page(
        f"alfacat/glossary/{t['slug']}.html", title=t["title"], desc=t["desc"], canonical=url,
        og_image=f"{A}/og.png?v=2", og_image_size=(1200, 630), site_name="AlfaCat", og_type="website",
        itunes="app-id=6797792137",
        jsonld=[term, webpage, crumbs([("AlfaCat", f"{A}/"), ("Glossary", f"{G}/"), (t["name"], url)])],
        body=body, draft_notes=f"Definition quoted from {G}/#{t['anchor']}; example numbers are invented and labelled.")


if __name__ == "__main__":
    for t in TERMS:
        print(page(t))
