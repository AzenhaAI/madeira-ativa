# SEO landing pages: drafts (1 December 2026)

Nothing here is published or committed. Each `.html` is a complete page: `<title>`, meta description, canonical, Open Graph, Twitter card, App Store banner meta, JSON-LD, a clean semantic body with one `<h1>`, a `<!-- VIDEO: youtube id -->` slot and the shared footer that links all five products, `/apps/` and `/studio/` (SEO_PLAN P1 #23). The inline CSS is minimal and only there so the drafts read well on their own; when you move a page into its product, use that product's template instead.

**Facts.** Every number comes from the sources listed in the brief: quiz `episodes.json` (quiz2–4), the PR 23 and PR 10 READMEs and UPLOAD.md, the Ativa mirror (`levadas.json`, `trails_status.json`, `ifcn_notes.json`, `events.json`, `eventsmadeira.json`, `words/*.json`, `madeira_history.html`), the live `/lunario/` page and the live `/alfacat/glossary/`. The BullDozer definitions are restated from each live dataset page (`/bulldozer/dataset/<slug>/`), and the quiz numbers were checked against those pages' rankings on 1 December 2026. They match.

**Videos.** None of the videos is on YouTube yet, so there are no IDs. All 8 higher-or-lower shorts, the 8 AlfaCat jargon shorts, the 12 word cards and the Lunario Duo quizzes are rendered in `quiz3/out` and `quiz4/out`. Each slot has a comment naming the file that goes there. Add `VideoObject` JSON-LD once an ID exists; the PR 23 page has a ready template in a comment.

**Links.** All internal links were checked live on 1 December 2026. Every one returns 200 except the URLs of this batch itself, which do not exist yet.

## Files

| File | Target URL on azenha.ai | Target query (volume not checked) | Repo / section | Status |
|---|---|---|---|---|
| `ativa/new-year-fireworks-funchal-2026.html` | `/ativa/new-year-fireworks-funchal-2026` | funchal new year fireworks 2026; madeira new year's eve fireworks time (not in SEO_PLAN's map) | Ativa site, events | needs owner check: (1) the listing's description was last edited on 12 Jan 2026, so "about eight minutes, 58 positions, 26 in the amphitheatre" may describe last year's show. The page says so. (2) The feed text is cut off ("entre o Cais 8 e a Praia…"). (3) Price is left out because the feeds disagree: `events.json` says "Free", `eventsmadeira.json` says `free: false`. Publish before 31 Dec; after the event, update it for 2027 or drop it from the sitemap |
| `ativa/pr-23-levada-da-azenha.html` | `/ativa/trail/pr-23-levada-da-azenha` (existing page) | levada da azenha; PR 23 caniço | Ativa site, trail page generator (content block for the EN page) | needs owner check: this is extra content for an existing generated page, so merge it, don't replace the page. PT/DE/RU need translating, because the hreflang set points at them. The status line should come from `trails_status.json` at build time (open on 23 Nov). Wording of 1.3 km (board) vs 0.9 km (mapped). Add 1–3 photos from the 30 Nov shoot |
| `ativa/madeira-trails-status-explained.html` | `/ativa/madeira-trails-status-explained` | madeira trails open today; madeira levada closed; PR 10 levada do furado closed | Ativa site, trails answers (`/ativa/trails/*` cluster) | ready. Before publishing: re-check PR 10's status, and refresh the three partial-closure examples from `ifcn_notes.json`. There is no separate "closed trails" list page, so the page links `/ativa/trails/open` and `/ativa/levada` (all 44 with status). The editorial rule is kept: the unclassified levada from the 29 Nov walk is never named |
| `bulldozer/big-mac-price-japan-vs-usa.html` | `/bulldozer/compare/big-mac-price-japan-vs-usa/` | big mac price japan vs usa | BullDozer site, new `/compare/` section | needs owner check: the `/bulldozer/compare/` section does not exist yet (SEO_PLAN suggests creating it). Decide the section and add it to `sitemap-0.xml` |
| `bulldozer/internet-download-speed-romania-vs-germany.html` | `/bulldozer/compare/internet-download-speed-romania-vs-germany/` | internet speed romania vs germany | BullDozer, `/compare/` | needs owner check: same section question. 2023 is the latest year (M-Lab API stopped March 2024); the page says so |
| `bulldozer/renewable-electricity-portugal-vs-germany.html` | `/bulldozer/compare/renewable-electricity-portugal-vs-germany/` | portugal renewable electricity share vs germany | BullDozer, `/compare/` | needs owner check: section |
| `bulldozer/renewable-electricity-brazil-vs-france.html` | `/bulldozer/compare/renewable-electricity-brazil-vs-france/` | brazil vs france renewable electricity | BullDozer, `/compare/` | needs owner check: section |
| `bulldozer/life-expectancy-south-korea-vs-germany.html` | `/bulldozer/compare/life-expectancy-south-korea-vs-germany/` | life expectancy south korea vs germany | BullDozer, `/compare/` | needs owner check: section |
| `bulldozer/gdp-per-person-ireland-vs-usa.html` | `/bulldozer/compare/gdp-per-person-ireland-vs-usa/` | ireland vs usa gdp per capita | BullDozer, `/compare/` | needs owner check: section. The quiz's 2026 values are **IMF projections**, which the dataset page's method line states; the page labels them that way. The ranking on the dataset page uses 2025 (last observed year) |
| `bulldozer/fixed-broadband-china-vs-usa.html` | `/bulldozer/compare/fixed-broadband-china-vs-usa/` | broadband subscriptions china vs usa | BullDozer, `/compare/` | needs owner check: section. The quiz says "home broadband lines", but the source counts fixed subscriptions for homes and businesses together; the page uses the source's wording |
| `bulldozer/military-spending-poland-vs-usa.html` | `/bulldozer/compare/military-spending-poland-vs-usa/` | poland military spending % of gdp vs usa | BullDozer, `/compare/` | needs owner check: section |
| `alfacat/glossary/pe-ratio.html` | `/alfacat/glossary/pe-ratio/` | what is P/E ratio | AlfaCat site, glossary | ready (create the route and add it to the sitemap) |
| `alfacat/glossary/rsi.html` | `/alfacat/glossary/rsi/` | what is RSI; RSI 30 70 meaning | AlfaCat, glossary | ready. The glossary gives no RSI formula, so the example shows three readings against the 30/70 bands, not a calculation |
| `alfacat/glossary/beta.html` | `/alfacat/glossary/beta/` | what is beta in stocks | AlfaCat, glossary | ready |
| `alfacat/glossary/drawdown.html` | `/alfacat/glossary/drawdown/` | what is drawdown; max drawdown meaning | AlfaCat, glossary | ready |
| `alfacat/glossary/market-cap.html` | `/alfacat/glossary/market-cap/` | what is market cap | AlfaCat, glossary | ready |
| `alfacat/glossary/etf.html` | `/alfacat/glossary/etf/` | what is an ETF | AlfaCat, glossary | ready |
| `alfacat/glossary/bear-market.html` | `/alfacat/glossary/bear-market/` | what is a bear market | AlfaCat, glossary | ready |
| `alfacat/glossary/dividend-yield.html` | `/alfacat/glossary/dividend-yield/` | what is dividend yield | AlfaCat, glossary | ready |
| `papagaio/palavra/azenha.html` | `/papagaio/palavra/azenha/` | azenha meaning; o que é uma azenha; significado de azenha | PapaGaio site, palavra pages | needs owner check: "azenha" is not in the 1950 Vocabulário. The etymology (as-sāniya, aceña), the vertical vs horizontal wheel point (Arquivo Histórico da Madeira 2021) and the Elucidário tradition come from SEO_PLAN §8 and the PR 23 README (the studio's mills research). Name the exact dictionary on the page if you can. No pronunciation, gender or audio is given, because none is in the sources. Add the page to the sitemap (P0 #5) |
| `papagaio/palavra/faja.html` | `/papagaio/palavra/fajã/` (`faj%C3%A3`) | fajã meaning; madeiran words | PapaGaio, palavra | ready (new URL, 404 today) |
| `papagaio/palavra/achada.html` | `/papagaio/palavra/achada/` | achada meaning madeira | PapaGaio, palavra | ready (new URL) |
| `papagaio/palavra/adufa.html` | `/papagaio/palavra/adufa/` | adufa levada | PapaGaio, palavra | ready (new URL) |
| `papagaio/palavra/bisbis.html` | `/papagaio/palavra/bisbis/` | bisbis madeira bird | PapaGaio, palavra | ready (new URL) |
| `papagaio/palavra/amece.html` | `/papagaio/palavra/amecê/` (`amec%C3%AA`) | amecê meaning | PapaGaio, palavra | ready (new URL) |
| `papagaio/palavra/levada.html` | `/papagaio/palavra/levada/` | levada meaning | PapaGaio, palavra | needs owner check: **already live** and generated, with a Madeiran block. Merge the useful parts; do not overwrite |
| `papagaio/palavra/furado.html` | `/papagaio/palavra/furado/` | furado meaning madeira | PapaGaio, palavra | needs owner check: already live; merge |
| `papagaio/palavra/poio.html` | `/papagaio/palavra/poio/` | poio madeira terrace | PapaGaio, palavra | needs owner check: already live; merge |
| `papagaio/palavra/lombo.html` | `/papagaio/palavra/lombo/` | lombo madeira meaning | PapaGaio, palavra | needs owner check: already live, and it leads with "back; loin". Consider adding the Madeiran sense higher up |
| `papagaio/palavra/leste.html` | `/papagaio/palavra/leste/` | leste wind madeira | PapaGaio, palavra | needs owner check: already live (leads with "east"); merge |
| `papagaio/palavra/espetada.html` | `/papagaio/palavra/espetada/` | espetada meaning | PapaGaio, palavra | needs owner check: already live; merge |
| `papagaio/palavra/semilha.html` | `/papagaio/palavra/semilha/` | semilha meaning | PapaGaio, palavra | needs owner check: already live; merge |
| `lunario/portugal-madeira-time-zones-birth-chart.html` | `/lunario/birth-time-zone/` (SEO_PLAN §7) | what time zone was I born in; historical time zone birth chart; portugal time zone history 1992 1996 | Lunario Duo site | ready. Lunario Duo has no og:image yet, so the studio's `/og.png` stands in until `/lunario/og.png` exists (P0 #1) |
| `lunario/lunario-perpetuo.html` | `/lunario/lunario-perpetuo/` | lunário perpétuo; lunario perpetuo o que é (PT) | Lunario Duo site | needs owner check: **thin**. The Lunario Duo page says only that the almanac told Portuguese households for three centuries when the Moon turned, when to sow and what the sky had in store. Author, editions and dates are deliberately not given. Add sourced history, or hold the page. A PT version is wanted (the main query is Portuguese) |
| `studio/about.html` | `/studio/` (replaces the current page) | azenha ai; azenha.ai; madeira data studio | studio / root site | needs owner check: (1) "No ads and no accounts" is SEO_PLAN's principle; confirm it holds for all five apps. (2) YouTube channel and GitHub URLs are unknown, so they are placeholders in the contact line and missing from `Organization.sameAs`. (3) The email `agent@azenha.ai` was decoded from the live site's protected link. (4) The page needs its own og:image. (5) The current page is EN+PT; this draft is EN only. (6) The current page's claims (15+ years, 40+ countries, Infante D. Henrique) are left out because they are not in the allowed sources |

## Could not source, so not on any page

- Any YouTube video ID or channel URL (nothing is published yet); a GitHub URL.
- Pronunciation, gender or audio for "azenha" and the new Madeiran words.
- Author, first edition and dates of the Lunário Perpétuo.
- The name of the mill at PR 23 (not legible on the board, not confirmed, per the README).
- A price for the New Year fireworks (the feeds disagree), and the end of the cut-off description.
- Status counts (open/partial/closed) on the status page: `trails_status.json` (25/4/15 on 23 Nov) and the mirrored `/ativa/trails/open` (22/4/18) disagree, so the page gives no counts.
