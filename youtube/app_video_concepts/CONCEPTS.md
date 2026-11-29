# Azenha.AI long-form YouTube videos: concepts and shooting scripts

Three long videos (16:9, 4 to 8 min) plus one 9:16 cut-down each, for PapaGaio, AlfaCat and BullDozer. Everything below is based on the live web apps, explored with Playwright on 28 and 29 November 2026 at 1440x900 and 432x768. Nothing was rendered.

## How to read the scripts

- **Scene types.** `rec` = screen recording of the live app. `gfx` = programmatic graphic (code-rendered, values typed from the recorded session). `photo` = real photo. `gen` = optional generated hook clip, must carry an AI label, at most 2 per video, never containing text, numbers, charts or real people. Each one gets a burned-in "AI-generated" label in the top-left corner for its full duration, YouTube's altered or synthetic content disclosure is ticked, and the description repeats it. `end` = end card.
- **Numbers.** No figure is written into any narration. Every figure is a placeholder such as `{NVDA_PE}`. Record first, read each value off the recorded frame (the table under each script says where), then fill the placeholders and render the TTS. If a value is awkward to speak, round it the way the app shows it. The only numbers left in the narration are fixed interface labels, not data: the quiz format (ten rounds, fifty points, five clues), chart conventions (fifty day average, fifty two week high, rebased to one hundred, the zero to one hundred RSI scale), the example inputs typed on camera (ten shares), "hundreds of datasets" and the 1950 publication year printed on the Madeirense page. Check each is still on screen when recording.
- **Narration** is plain spoken English for a TTS voice. Tickers and abbreviations are spelled the way they should be read ("A M D", "R S I", "azenha dot A I"). Portuguese words are left to the app's own audio wherever possible: scenes marked "capture app audio" pause the narrator while the app speaks.
- **Pacing.** Every scene is 6 to 28 s, so the shot changes at least every 30 s. Inside longer scenes the listed zoom and scroll actions give an extra visual change.
- **Selectors** are Playwright selectors checked against the live pages. Hover targets inside charts, and anything with a note, are approximate and should be adjusted on the day.
- **Before recording.** Banner dismissals are conditional: click each close button only if it is present and visible. `css` actions inject a style rule (used to blur third-party text and hide stray lines); confirm on the recorded frame that the rule applied. Decide on light or dark theme once per video (each site has a theme toggle; dark matches the brand colours best). Use a fresh browser profile so watchlists, decks and recent searches start empty.

## JSON files

One file per recommended video, same scene list as below:

- `/tmp/claude-0/-home-user-madeira-ativa/0b37284d-3138-54e5-9d8f-2bc5464a548a/scratchpad/apps_concepts/papagaio.json`
- `/tmp/claude-0/-home-user-madeira-ativa/0b37284d-3138-54e5-9d8f-2bc5464a548a/scratchpad/apps_concepts/alfacat.json`
- `/tmp/claude-0/-home-user-madeira-ativa/0b37284d-3138-54e5-9d8f-2bc5464a548a/scratchpad/apps_concepts/bulldozer.json`

Shape: `{app, title, brand, format, totalDurSec, placeholders, endCard, scenes:[{id, type, url, actions:[...], dur, chip, title, vo:[...], transition}], cutdown:{scenes:[...]}}`. Action verbs: `goto, dismiss` (conditional), `css` (inject a style rule), `click, type, paste, fill, select, press, wait, scroll, hover, drag, setRange, clear, zoom` (post-production punch-in), `continue` (same page as the previous scene), `return` (back to an earlier tab), `loop`, `overlay`, `optional`.

---

# 1. PapaGaio (European Portuguese)

Live at https://azenha.ai/papagaio/ (the bare URL redirects to `/papagaio/translate/`; the landing page is `/papagaio/?home`). Interface in EN, PT and RU. Brand: #0e1a14, #34d17b, accent #c8102e, green parrot.

## Features found (all URLs opened and tested)

| Feature | URL | What it does | Good recording moment |
|---|---|---|---|
| Home | `/papagaio/?home` | Hero for the AI Coach, tile grid of all tools, "What's new" log | The "Portugal or Brazil, can you tell?" 5-question mini quiz (click `autocarro` vs `ônibus`) |
| Translator | `/papagaio/translate/` | EN/RU/PT, always answers in pt-PT; literal version; box "Portugal, not Brazil" listing Brazilian variants; single words get meanings, synonyms, dictionary entries and Tatoeba sentences; typo fixes with reasons; audio and copy; word of the day | Type a sentence with "bus" and "breakfast", wait about 6 s, punch in on the Portugal/Brazil box |
| AI Coach | `/papagaio/coach/` | 15 roleplay scenes (Café, Autocarro, Banco, Médico, Vizinho, Farmácia, Cabeleireiro, Administração do prédio, Arrendar casa, AIMA, Táxi, Mercado, Suporte, Barulho, Casa de fados), 3 speeds (Slow and simple, Normal, Street), typed or spoken input, voiced replies, inline correction notes, "Finish and recap" | Pick Café then Normal, type an order, then a deliberate error ("Eu quer pagar..."): the correction note and the recap with wrong/right pair both rendered in our test |
| Cards | `/papagaio/practice/` | Spaced-repetition queue, multiple choice, audio, Again/Hard/Good/Easy | Listen, pick, rate; speed-ramp a run of cards |
| Dictionary | `/papagaio/dictionary/` | Teaching deck plus 110,000+ headwords, search without accents, about 50 tag chips including `madeira` and `regional`, per-card audio, "more" panel with Dictionary/Examples tabs | Click the `madeira` chip, then `regional`: cards such as levada, poncha, bolo do caco, chinesa, semilha, pepinela, each with a "Madeira only, on the mainland this is..." note |
| Word pages | `/papagaio/palavra/<word>/` (index `/papagaio/palavra/`, letters `/papagaio/palavras/p/`) | One page per word: meanings, collocations, synonyms, grammar note, an "On Madeira" block for island words, related words | `/palavra/semilha/` and `/palavra/poncha/` |
| Madeirense | `/papagaio/madeirense/` (search `?q=poncha`) | The 1950 "Vocabulário Popular da Madeira" as a searchable A to Z list with English meanings and links to standard Portuguese | Scroll the list, search a word, jump by letter |
| Verbs | `/papagaio/verbs/` | 15 "essentials" plus an A to Z list; type any verb; Past/Present/Future tabs; each tense has a use note, marker words, English equivalent and per-form audio; includes the future subjunctive | Type `pôr`, Enter, flip the three tabs |
| Reader | `/papagaio/read/` | Paste any Portuguese text; words coloured new / in deck / learned with a counter; click a word for a gloss, audio and "Learn this word" | Paste a building notice, click one long word |
| Island news | `/papagaio/news/` | Today's Madeira news rewritten at A2/B1/B2 with a "Words worth keeping" list | Toggle A2 and B2 |
| Phrasebook | `/papagaio/phrasebook/` | 170+ everyday phrases with audio and usage notes; search of 181,000 Tatoeba sentence pairs (PT to EN, PT to RU, EN to RU) | Play two phrases, then search "saudade" |
| Progress | `/papagaio/progress/` | Words recalled, due now, accuracy, 14-day review load, CIPLE A2 readiness proxy, trouble words; explicitly no streaks | Only meaningful after a practice session (empty for a fresh profile) |
| Settings | `/papagaio/settings/` | Russian meanings toggle, theme (System/Dark/Light), device link, delete account | Theme switch |
| What it does / About / Apps | `/papagaio/features/`, `/about/`, `/apps/` | Feature list including offline behaviour ("On a levada with no signal"), platforms: iPhone and iPad, Android, Mac, Windows, browser, Chrome extension, Safari, Telegram bot | Platform grid for the outro |
| Telegram bot | https://t.me/papagaio_ebot | Cards every 15 minutes, voice dialogs, /translate, /news, /course | Not recorded (outside the site) |

**Mobile (432x768):** single column, no horizontal scroll, fixed bottom tab bar (AI Coach, Cards, Translate, Dictionary, Progress, Settings), language switch and burger at the top. The translator, coach and cards all fit the 9:16 frame without cropping. The dictionary and madeirense pages are extremely long on mobile, so use search rather than scrolling.

## Concept angles

**Angle A (recommended): "A day in Madeira with only a parrot".** A day-in-the-life survival story. Each hour of the day creates a real problem (news, coffee, bus, market, a notice in the lift, verbs homework, evening review) and one PapaGaio tool solves it. It covers every function the brief lists (madeirense, verb forms, AI, cards) without feeling like a feature tour, the clock gives a natural shot change every 20 s, and the payoff is a ticked-off day plus real progress numbers.

**Angle B: "Your translator is teaching you Brazilian".** A myth-buster built on the pt-PT versus pt-BR flags: ten everyday words side by side, then the tools as the cure. Strong hook, but it leans on one feature and puts the Madeira material and the coach in second place.

**Angle C: "10 Madeiran words the mainland does not know".** A listicle straight from the `madeira` and `regional` tags and the 1950 dictionary. Very local and shareable, but narrow; better as Shorts (see below).

**Thumbnail (A):** cartoon green parrot wearing a tiny backpack, holding a phone; real photo of a Funchal street or a levada behind it; big text "1 DAY" in #34d17b and a red (#c8102e) stamp "NO BRAZILIAN". Text and parrot are composited programmatically, not generated.

### Recommended video: full shooting script

- Working title: **I Tried to Survive a Day in Madeira With Only a Parrot**
- Alternative titles: "One Day in Madeira, Zero Brazilian Portuguese: Every PapaGaio Feature"; "Your Translator Is Teaching You the Wrong Portuguese. This Parrot Fixes It"
- Length: 6:15 (19 scenes, average 20 s per shot). Format: 16:9, 1920x1080, viewport 1440x900 scaled, about 6 min 15 s.
- Machine-readable version: `/tmp/claude-0/-home-user-madeira-ativa/0b37284d-3138-54e5-9d8f-2bc5464a548a/scratchpad/apps_concepts/papagaio.json`

#### P01 [0:00 to 0:06, 6 s] ONE DAY. ONE ISLAND. ONE PARROT.

- Type: generated hook clip (NEEDS AI LABEL)
- Visual: Optional generated hook clip. Cartoon green parrot on a cafe table in a sunny Funchal-style street, holding a phone with a plain green screen (screen replaced in post with the PapaGaio translate page). No text, no logos, no real people in the generated frames.
- Generation prompt (label the clip as AI-generated): 3D cartoon green parrot with a small red neck feather, standing on a round cafe table on a sunny Atlantic island street with black-and-white cobblestones, holding a smartphone with a solid chroma-green screen towards the camera, cheeky confident expression, gentle handheld camera push-in, shallow depth of field, no text, no logos, no people, 5 seconds
- Fallback without generated video: Programmatic graphic: parrot mascot PNG slides in over #0e1a14 with the title in #34d17b.
- AI label placement: Burn an 'AI-generated' label into the top-left corner for the full duration of the clip, tick YouTube's altered or synthetic content disclosure, and repeat it in the description.
- On-screen title: "ONE DAY. ONE ISLAND. ONE PARROT." / chip: "AI-generated clip"
- Narration:
  - My translator taught me the wrong Portuguese.
  - So today, a parrot does the talking.
- Transition: whip pan to screen recording

#### P02 [0:06 to 0:23, 17 s] Can you tell?

- Type: screen recording
- URL: https://azenha.ai/papagaio/?home
- Actions: open https://azenha.ai/papagaio/?home; dismiss banners if present (#consent-no, #pg-appbar-x, #a2hs-x); scroll to `text=can you tell?`; wait 0.6 s; click `button:has-text("autocarro")`; wait 0.9 s; click `button:has-text("telemóvel")`; wait 0.9 s; loop: answer the remaining 3 questions, picking the pt-PT word each time
- On-screen title: "Can you tell?" / chip: "Portugal or Brazil?"
- Narration:
  - Quick test. Two words for the same thing. One is from Portugal, one is from Brazil.
  - Many translators default to Brazilian.
  - PapaGaio only speaks the Portuguese you hear in Portugal and Madeira. And it is free.
- Transition: cut on the last correct answer

#### P03 [0:23 to 0:31, 8 s] One day. Twelve tools.

- Type: programmatic graphic
- Visual: Programmatic timeline graphic on #0e1a14: a clock dial from 08:00 to 20:00 with icons (news, coffee, bus, market, letter, verbs, cards). Parrot mascot perched on the dial. Accent line #c8102e.
- On-screen title: "One day. Twelve tools." / chip: "The plan"
- Narration:
  - Here is the plan. One ordinary day on the island, and every tool in the app gets a job.
- Transition: clock hand sweeps to 08:00

#### P04 [0:31 to 0:53, 22 s] Today on the island

- Type: screen recording
- URL: https://azenha.ai/papagaio/news/
- Actions: open https://azenha.ai/papagaio/news/; inject CSS `#out{filter:blur(7px)}` (blur the article body for the whole shot: real local politicians are named. Level buttons and #words stay sharp. Re-check after each level click that the blur is still applied.); dismiss banners if present (#consent-no, #pg-appbar-x, #a2hs-x); wait 0.8 s; click `main button:has-text("A2")`; wait 1.2 s; click `main button:has-text("B2")`; wait 1.2 s; click `main button:has-text("A2")`; scroll to `text=Words worth keeping`; punch in on `text=Words worth keeping`
- On-screen title: "Today on the island" / chip: "08:00 Island news"
- Narration:
  - Eight in the morning. This is today's Madeira news, dated {PG_NEWS_DATE}, rewritten for learners.
  - Tap a level and the same story gets easier or harder.
  - Underneath, it picks out the words worth keeping. Breakfast and vocabulary, done.
- Transition: slide left

#### P05 [0:53 to 1:23, 30 s] Order coffee from an AI barista

- Type: screen recording; capture app audio (narration pauses while the app speaks)
- URL: https://azenha.ai/papagaio/coach/
- Actions: open https://azenha.ai/papagaio/coach/; dismiss banners if present (#consent-no, #pg-appbar-x, #a2hs-x); punch in on `text=Pick a scene`; click `button:has-text("Café")`; wait 0.6 s; click `button:has-text("Normal")`; wait 5 s; type "Bom dia! Queria uma bica e um pastel de nata, se faz favor." into `#say`; click `#send`; wait 9 s; click `main button:has-text("🔊") >> nth=-1` (play the reply aloud; capture app audio)
- On-screen title: "Order coffee from an AI barista" / chip: "09:00 AI Coach: the cafe"
- Narration:
  - Nine o'clock, coffee. The AI coach plays the barista. There are {PG_SCENES} scenes, from the bank to the immigration office.
  - I pick a speed, and it opens the conversation.
  - I type my order, or I can tap the microphone and say it out loud. It answers in a European Portuguese voice.
- Transition: cut
- Note: Replies are generated live and vary. Record P05 and P06 two or three times and keep the best take; the 30 s slot has about 5 s of slack for a slow reply.

#### P06 [1:23 to 1:47, 24 s] Make a mistake on purpose

- Type: screen recording
- URL: https://azenha.ai/papagaio/coach/
- Actions: continue: same session as P05; type "Eu quer pagar com cartão, pode ser?" into `#say`; click `#send`; wait 9 s; punch in on `text=✏️ >> nth=-1`; click `#finish`; wait 10 s; punch in on `text=🏁 Recap`
- On-screen title: "Make a mistake on purpose" / chip: "Gentle corrections"
- Narration:
  - Now I make a mistake on purpose. Wrong verb ending.
  - The barista stays in character and keeps serving. But under my line, a small note explains the fix.
  - When I finish the scene, I get a recap with every slip, wrong version and right version side by side.
- Transition: push up

#### P07 [1:47 to 2:12, 25 s] Portugal, not Brazil

- Type: screen recording; capture app audio (narration pauses while the app speaks)
- URL: https://azenha.ai/papagaio/translate/
- Actions: open https://azenha.ai/papagaio/translate/; dismiss banners if present (#consent-no, #pg-appbar-x, #a2hs-x); type "I take the bus to the supermarket and then have breakfast" into `#src`; click `#go`; wait 7 s; punch in on `text=Portugal, not Brazil`; click `#speak`
- On-screen title: "Portugal, not Brazil" / chip: "10:30 Translator, pt-PT only"
- Narration:
  - Ten thirty, the bus. I type a normal English sentence.
  - The answer comes back in European Portuguese, with a literal version underneath.
  - And look at this box. Every word a Brazilian would say differently gets flagged, with the Brazilian word next to it.
- Transition: cut

#### P08 [2:12 to 2:32, 20 s] One word, the full picture

- Type: screen recording
- URL: https://azenha.ai/papagaio/translate/
- Actions: continue; click `#clear`; type "saudade" into `#src`; click `#go`; wait 8 s; scroll to `text=Meanings`; wait 1.5 s; scroll to `text=From real texts`; wait 1.5 s
- On-screen title: "One word, the full picture" / chip: "Word = mini dictionary"
- Narration:
  - Type a single word and the translator turns into a dictionary.
  - You get separate meanings, synonyms, the dictionary entry, and real sentences written by real people.
- Transition: slide left
- Note: Do NOT use the built-in "gato" example chip: the result lists vulgar slang meanings. Do NOT type Madeiran words here (see Issues).

#### P09 [2:32 to 2:58, 26 s] The island has its own vocabulary

- Type: screen recording; capture app audio (narration pauses while the app speaks)
- URL: https://azenha.ai/papagaio/dictionary/
- Actions: open https://azenha.ai/papagaio/dictionary/; dismiss banners if present (#consent-no, #pg-appbar-x, #a2hs-x); punch in on `button:has-text("madeira · ")`; click `button:has-text("madeira · ")`; wait 1.2 s; scroll by 500 px; click `main button:has-text("🔊") >> nth=1` (poncha audio); wait 1.5 s; click `button:has-text("regional · ")`; wait 1.2 s; scroll by 400 px
- On-screen title: "The island has its own vocabulary" / chip: "12:00 Madeira words"
- Narration:
  - Noon, the market. This is where Madeira stops matching the textbook.
  - The dictionary has a Madeira tag with {PG_MADEIRA_TAG_COUNT} cards, and a regional tag with {PG_REGIONAL_TAG_COUNT} more.
  - Each card tells you what the mainland says instead, and when it is safe to use the island word yourself.
- Transition: cut

#### P10 [2:58 to 3:28, 30 s] Potato, but make it Madeiran

- Type: screen recording; capture app audio (narration pauses while the app speaks)
- URL: https://azenha.ai/papagaio/palavra/semilha/
- Actions: open https://azenha.ai/papagaio/palavra/semilha/; dismiss banners if present (#consent-no, #pg-appbar-x, #a2hs-x); click `main button:has-text("🔊") >> nth=0`; wait 1.5 s; scroll to `text=ON MADEIRA`; punch in on `text=ON MADEIRA`; wait 2.5 s; open https://azenha.ai/papagaio/madeirense/; wait 0.8 s; scroll by 600 px; wait 0.8 s; scroll to `top`; type "poncha" into `#q`; wait 1.5 s; punch in on `text=Found:`
- On-screen title: "Potato, but make it Madeiran" / chip: "Word page + Madeirense, 1950"
- Narration:
  - Every word has its own page. This one is the Madeiran word for potato.
  - The On Madeira note comes from a dictionary of island speech printed in nineteen fifty.
  - And here is that whole book. {PG_MADEIRENSE_ENTRIES} entries, searchable, with English meanings, and each word links to its standard Portuguese equivalent.
  - So when your neighbour uses a word no app has heard of, the parrot probably has.
- Transition: slide left
- Note: Merged from the former P10 and P11. The page change at about 12 s is the shot change.

#### P12 [3:28 to 3:53, 25 s] A letter from the building

- Type: screen recording; capture app audio (narration pauses while the app speaks)
- URL: https://azenha.ai/papagaio/read/
- Actions: open https://azenha.ai/papagaio/read/; dismiss banners if present (#consent-no, #pg-appbar-x, #a2hs-x); paste text into `#src`: "Aviso aos moradores: no próximo sábado haverá um corte de água entre as nove e as doze horas devido a obras na canalização do prédio. Pedimos desculpa pelo incómodo."; click `#go`; wait 5 s; punch in on `#legend`; click `span.w[data-k="canalização"]`; wait 1.5 s; click `#pop >> text=🔊`; click `text=➕ Learn this word`
- On-screen title: "A letter from the building" / chip: "15:00 Reader"
- Narration:
  - Three in the afternoon. A notice appears in the lift, and I understand none of it.
  - I paste it into the Reader. It marks {PG_READER_NEW} words as new and {PG_READER_DECK} as already in the deck.
  - Tap any word for the meaning and the sound. One more tap and it becomes a flashcard.
- Transition: cut

#### P13 [3:53 to 4:21, 28 s] Every tense, laid out

- Type: screen recording; capture app audio (narration pauses while the app speaks)
- URL: https://azenha.ai/papagaio/verbs/
- Actions: open https://azenha.ai/papagaio/verbs/; dismiss banners if present (#consent-no, #pg-appbar-x, #a2hs-x); punch in on `text=All verbs`; type "pôr" into `#q`; press Enter; inject CSS `main p.muted:has-text("No verb matches."){display:none}` (hide the stray "No verb matches." line that stays under a correct table; if the :has-text CSS is not supported in the recorder, hide it with a locator evaluate or crop it); wait 1.5 s; click `main button:has-text("🔊") >> nth=1`; click `main button:has-text("Past")`; wait 1.2 s; scroll by 500 px; click `main button:has-text("Future")`; wait 1.2 s; scroll to `text=Futuro do Conjuntivo`; punch in on `text=Futuro do Conjuntivo`
- On-screen title: "Every tense, laid out" / chip: "17:00 Verbs"
- Narration:
  - Five o'clock, the hard part. Verbs.
  - There are {PG_VERB_COUNT} verbs here, and you can type any other one.
  - Past, present, future. Each tense comes with a plain explanation of when to use it, the signal words, and an English equivalent.
  - Including the future subjunctive, which Portugal really uses and many conjugators skip.
- Transition: push up

#### P14 [4:21 to 4:45, 24 s] Twenty seconds at a time

- Type: screen recording; capture app audio (narration pauses while the app speaks)
- URL: https://azenha.ai/papagaio/practice/
- Actions: open https://azenha.ai/papagaio/practice/; dismiss banners if present (#consent-no, #pg-appbar-x, #a2hs-x); click `#hear`; wait 1.2 s; click `main button:has-text("hello")` (the correct meaning; a fresh session starts with the card "olá". If the card differs, click the right answer by hand.); wait 1.2 s; punch in on `text=Again`; click `main button:has-text("Good")`; loop x14: answer 14 more cards at natural speed; speed up x6 in post. This also seeds the Progress page for P15.
- On-screen title: "Twenty seconds at a time" / chip: "18:00 Cards"
- Narration:
  - Six o'clock. Cards. The deck has {PG_DECK_CARDS} of them.
  - Listen, guess, then tell it honestly how it went. Again, hard, good or easy.
  - A scheduler decides when each word comes back, right before you would forget it.
- Transition: speed ramp, then cut

#### P15 [4:45 to 5:03, 18 s] No guilt. Just the load ahead.

- Type: screen recording
- URL: https://azenha.ai/papagaio/progress/
- Actions: open https://azenha.ai/papagaio/progress/; wait 1.5 s; punch in on `main >> text=words recalled`; scroll to `text=CIPLE A2 readiness`; wait 1.5 s
- On-screen title: "No guilt. Just the load ahead." / chip: "Progress, no streaks"
- Narration:
  - Progress looks different here. No streaks, and no guilt if you miss a day.
  - Today I recalled {PG_WORDS_RECALLED} words.
  - And this bar is a rough proxy for exam readiness, read off my own answers. Not a prediction.
- Transition: cut

#### P16 [5:03 to 5:23, 20 s] What people really say

- Type: screen recording; capture app audio (narration pauses while the app speaks)
- URL: https://azenha.ai/papagaio/phrasebook/
- Actions: open https://azenha.ai/papagaio/phrasebook/; dismiss banners if present (#consent-no, #pg-appbar-x, #a2hs-x); click `main button:has-text("🔊") >> nth=0`; wait 1.5 s; click `main button:has-text("🔊") >> nth=4`; wait 1.5 s; scroll to `top`; type "saudade" into `#sq`; press Enter; wait 4 s
- On-screen title: "What people really say" / chip: "20:00 Phrasebook"
- Narration:
  - Evening. The phrasebook is the stuff textbooks leave for chapter twelve and people say before breakfast.
  - And you can search {PG_SENTENCES} real sentence pairs to see any word in the wild.
- Transition: slide left

#### P17 [5:23 to 5:37, 14 s] Works where the signal does not

- Type: real photo + screen recording inset
- Visual: Real photo: a levada trail in the Madeira mountains (own or licensed photo, no identifiable people). Overlay: programmatic phone frame showing a screen recording of /papagaio/features/ scrolled to "On a levada with no signal".
- Actions: open https://azenha.ai/papagaio/features/; scroll to `text=On a levada with no signal`; scroll by 300 px
- On-screen title: "Works where the signal does not" / chip: "Offline on the levada"
- Narration:
  - One more thing for hikers. In the phone app, the cards, the audio and the dictionary keep working with no signal.
  - Your answers sync later, when the mountain lets you.
- Transition: cross dissolve

#### P18 [5:37 to 5:49, 12 s] One parrot, every screen

- Type: screen recording
- URL: https://azenha.ai/papagaio/apps/
- Actions: open https://azenha.ai/papagaio/apps/; wait 1.5 s; punch in on `main`
- On-screen title: "One parrot, every screen" / chip: "Everywhere, free"
- Narration:
  - It runs on iPhone, Android, Mac, Windows, the browser and a Telegram bot.
  - No account, no subscription, no premium tier.
- Transition: cut

#### P19 [5:49 to 6:03, 14 s] Day survived.

- Type: programmatic graphic
- Visual: Programmatic recap card: the day timeline from P03 with every stop ticked green. Counters animate in from the placeholder values read during the session (words recalled, new words from the Reader). Parrot mascot does a small victory hop.
- On-screen title: "Day survived." / chip: "The payoff"
- Narration:
  - So, did the parrot get me through the day? I ordered coffee, caught the bus, decoded the notice and learned a word my Lisbon friends do not know.
  - Not bad for a bird.
- Transition: zoom into the phone

#### P20 [6:03 to 6:15, 12 s] PapaGaio. European Portuguese as Portugal speaks it.

- Type: end card
- Visual: End card on #0e1a14: app icon and parrot mascot, phone mockup showing the translate screen (screen recording at 432x768), official App Store and Google Play badges, link azenha.ai/papagaio in #34d17b.
- On-screen title: "PapaGaio. European Portuguese as Portugal speaks it." / chip: "Free on iPhone and Android"
- Narration:
  - PapaGaio is free on the App Store and Google Play.
  - Or open it right now at azenha dot A I slash papagaio. Até já.
- Transition: hold 3 s for end screen elements

### 9:16 cut-down (1:20, viewport 432x768)

Hook on the Portugal/Brazil test, three proof points, end card. Record on the mobile layout so the bottom tab bar is visible; keep captions above it.

| # | Time | Dur | URL | Chip | Narration |
|---|---|---|---|---|---|
| PS1 | 0:00 | 9 s | https://azenha.ai/papagaio/?home | Portugal or Brazil? | Two words, same meaning. One is Portugal, one is Brazil. Your translator probably picks the wrong one. |
| PS2 | 0:09 | 13 s | https://azenha.ai/papagaio/translate/ | pt-PT only | PapaGaio always answers in European Portuguese, and flags every word Brazil says differently. |
| PS3 | 0:22 | 16 s | https://azenha.ai/papagaio/coach/ | AI barista | Practise with an AI barista. It stays in character, and corrects you gently when you slip. |
| PS4 | 0:38 | 12 s | https://azenha.ai/papagaio/palavra/semilha/ | Madeira words | It even knows Madeiran words the mainland does not use. This one means potato. |
| PS5 | 0:50 | 12 s | https://azenha.ai/papagaio/verbs/ | Verbs | Every verb, every tense, with a plain note on when to use it. |
| PS6 | 1:02 | 10 s | https://azenha.ai/papagaio/practice/ | Cards | Flashcards that come back right before you forget them. No streaks, no guilt. |
| PS7 | 1:12 | 8 s | (graphic) | Free | PapaGaio. Free on iPhone and Android. Link below. |

### Placeholders and where each value is read

| Placeholder | Read from |
|---|---|
| `{PG_NEWS_DATE}` | /news/ : the date line above the article |
| `{PG_DECK_CARDS}` | /?home : Cards tile text ("spaced repetition on a ...-card pt-PT deck") |
| `{PG_MADEIRA_TAG_COUNT}` | /dictionary/ : number on the "madeira" tag chip |
| `{PG_REGIONAL_TAG_COUNT}` | /dictionary/ : number on the "regional" tag chip |
| `{PG_MADEIRENSE_ENTRIES}` | /madeirense/ : intro line ("... entries") |
| `{PG_VERB_COUNT}` | /verbs/ : "All verbs" counter |
| `{PG_SCENES}` | /coach/ : count the scene buttons under "Pick a scene" |
| `{PG_READER_NEW}` | /read/ : legend after "Read it" ("new N") |
| `{PG_READER_DECK}` | /read/ : legend ("in your deck N") |
| `{PG_SENTENCES}` | /phrasebook/ : "Search real sentences" blurb |
| `{PG_WORDS_RECALLED}` | /progress/ : first tile, after the practice session of scene P14 |

### Shorts spin-offs (PapaGaio)

1. **"Portugal or Brazil?"** (20 s). The five-question home quiz played against a countdown; viewer guesses before each reveal. URL `/papagaio/?home`.
2. **"Madeiran word of the day"** (15 s, a series). One word page per episode (`/palavra/semilha/`, `/palavra/poncha/`, the `regional` tag): app audio, the mainland equivalent, the 1950 dictionary line.
3. **"I made a mistake on purpose"** (30 s). The coach's Café scene with the deliberate error, the inline correction and the recap. URL `/papagaio/coach/`.

### Recording notes (PapaGaio)

- Avoid the built-in `gato` example chip in the translator: the result includes vulgar slang meanings.
- Do not type Madeiran words into the translator (see Issues at the end). Use the dictionary, the word pages and `/madeirense/` for those.
- Scene P15 needs data: play the 15 cards of P14 in the same browser profile first.
- The verbs page has no deep link; always type the verb and press Enter. Without Enter no table renders (re-tested), and with it a stray "No verb matches." line stays under the table, so P13 hides that line with CSS.
- The island news is real local news and names real politicians. P04 blurs the article body (`#out`) for the whole shot; only the level buttons and the word list are readable.
- Coach replies are generated live. Record P05 and P06 two or three times and keep the best take.

---

# 2. AlfaCat (market data and AI analysis)

Live at https://azenha.ai/alfacat/. End-of-day data only (the header shows "Closes as of <date>"). Brand: #0b1f1d, #2dd4bf, cat.

## Features found (all URLs opened and tested)

| Feature | URL | What it does | Good recording moment |
|---|---|---|---|
| Home / News | `/alfacat/` | Headline ticker, "Market movement" chart indexed to 100 (Composite, AlfaCat AI, S&P, Nasdaq, Gold, BTC, Oil, Wheat; 1M to 10Y; add any line), AI-written "The week in the baskets", latest headlines with sources | Toggle lines on the indexed chart |
| Markets | `/alfacat/markets/` | Data date and sources, instrument count, best/worst of the day, macro backdrop tiles (from BullDozer), watchlist, today's movers as List or Heatmap, upcoming earnings, 7 theme baskets, asset classes | `/markets/?view=heat`: sector heatmap, tiles link to tickers |
| Ticker page | `/alfacat/ticker/NVDA/` | Price, 1D, chart with 1M/3M/6M/YTD/1Y, Bollinger, RSI, MACD, Log toggles, hover read-out per day, tiles (1D, YTD, P/E, P/B, ROE, dividend yield, beta, market cap, RSI, next earnings), sector peers, "The economy behind it", previous session OHLC and volume, headlines, SEC filings, research links, watchlist star | Hover sweep across the chart; toggle the three indicators one by one |
| Ask AI (beta) | `/alfacat/ask/` (`?q=NVDA`, `?q=NVDA vs AMD`) | Answers assembled from the data and glossary: per-ticker fact sheet with percentile context ("lower than N% of the book"), side-by-side table for "X vs Y", metric explainers with highest/lowest lists, plain-language screens ("Oversold US stocks"). Button "Ask AI for a summary". Buy/sell/hold questions are declined | "Should I buy NVDA?" then the AI button: the red "Not something I answer" card (verified) |
| Compare | `/alfacat/compare/?symbols=NVDA,AMD,AVGO,TSM` | Overlay chart rebased to 100, 1M/3M/6M/YTD/1Y, legend with period performance | Period toggles redraw the lines |
| Screener | `/alfacat/screener/` (`?class=%23semis&pe=30`) | 2,600+ instruments; region, theme and asset-class chips; exchange filters; max P/E, min dividend yield, RSI band; sortable columns (P/E, P/B, ROE, div, RSI, beta, 52-week high, market cap); presets; CSV export; watchlist stars | Click Semis, set max P/E, sort by market cap |
| Themes | `/alfacat/themes/ai/` (also semis, defence, power, cyber, glp1, crypto-stocks) | Equal-weight basket vs Nasdaq and S&P, breadth tiles, "Who moved it today" contribution bars, member tables by group, AI-written weekly note | Contribution bars, with NVDA among them |
| Earnings calendar | `/alfacat/calendar/` | Upcoming reports by day with before/after close and EPS estimates | Scroll one week |
| Portfolio | `/alfacat/portfolio/` | Positions with quantity and cost, value, P&L, weights, allocation by class; stored only in the browser | Add 10 NVDA: totals appear instantly |
| Lab | `/alfacat/lab/` | Position sizer (account, risk %, entry, stop), reward-to-risk multiple, portfolio backtest (about 1 year: return, CAGR, volatility, max drawdown, Sharpe) and a 500-path Monte-Carlo projection | "Load from Portfolio" then "Run backtest": equity curve and fan chart draw |
| Glossary | `/alfacat/glossary/` | Plain-English terms by group, "Start here" chips | Click the P/E chip |
| All instruments | `/alfacat/tickers/` | Directory by class (US, ETF, Canada, Europe, Asia, indexes, commodities, FX, crypto) | Not needed |
| Search | header magnifier | Ticker or company name, Enter opens the ticker page | Type "nvidia" |
| Apps | `/alfacat/apps/` | iOS, Android, Mac, Windows, APK, Telegram bot ("send a ticker, get a card") | Outro |

**Mobile (432x768):** no horizontal page scroll, fixed bottom nav (Markets, Ask AI, Screener, Portfolio, News, Glossary), charts scale to the column. The screener table is wide and scrolls inside its own container, so for 9:16 prefer the ticker page, Ask, Compare and Lab.

## Concept angles

**Angle A (recommended): "I asked a cat if I should buy Nvidia. It refused."** The hook is a real product behaviour: the buy question gets a polite refusal. Then the cat, as a detective, opens the "case file": nine exhibits, one per tool (price, chart, momentum, fundamentals, context, rival, basket, paper trail, risk). The payoff is "the verdict: no verdict", which turns the compliance rule into the brand message. Uses every AlfaCat feature on one ticker, as requested.

**Angle B: "Nvidia vs AMD: tale of the tape".** A boxing-card format built on the side-by-side table and the compare chart, round by round (valuation, momentum, volatility, the year). Punchy, but it uses half the features and invites "who wins" framing that reads like advice.

**Angle C: "Read a stock page in 5 minutes".** A beginner class with Nvidia as the worked example, glossary first. Evergreen and safe, but the weakest hook.

**Thumbnail (A):** cartoon cat in a detective coat holding up a paw in a "stop" gesture next to a speech bubble "SHOULD I BUY NVIDIA?" and a red "NO ADVICE" stamp; teal #2dd4bf on #0b1f1d. Plain type for "NVDA", no company logo, no price, no chart.

**Compliance.** "Not investment advice. Data as of {DATA_DATE}." appears as a full card in A02, as a persistent lower-third on every recorded screen, in the spoken narration of A02 and A20, and in the video description. The portfolio and lab scenes are labelled "example position". No narration line says or implies buy, sell, hold, cheap or expensive. The example position is entered at the last close so no gain or loss is shown, the lab's stop and target are called default examples, and the Monte-Carlo figures are shown but never spoken.

### Recommended video: full shooting script

- Working title: **I Asked a Cat If I Should Buy Nvidia. It Refused. Then It Showed Me Everything.**
- Alternative titles: "Nvidia, Interrogated: One Stock, Every Tool, Zero Opinions"; "How to Read Nvidia Like an Analyst (Free, No Account)"
- Length: 7:01 (20 scenes, average 21 s per shot). Format: 16:9, 1920x1080, viewport 1440x900 scaled, about 7 min.
- Disclaimer: Not investment advice. Data as of {DATA_DATE}. A persistent lower-third on every AlfaCat screen recording, plus the full-screen card in scene A02 and the spoken line in A02 and A20. {DATA_DATE} is read from /markets/ ("End-of-day data as of ...").
- Machine-readable version: `/tmp/claude-0/-home-user-madeira-ativa/0b37284d-3138-54e5-9d8f-2bc5464a548a/scratchpad/apps_concepts/alfacat.json`

#### A01 [0:00 to 0:08, 8 s] SHOULD I BUY NVIDIA?

- Type: screen recording
- URL: https://azenha.ai/alfacat/ask/
- Actions: open https://azenha.ai/alfacat/ask/; dismiss banners if present (#ac-appbar-x); inject CSS `.tape{visibility:hidden}` (hide the scrolling third-party headline strip in the header, if present); type "Should I buy NVDA?" into `#ask-in`; press Enter; wait 1.2 s; click `#ask-aibtn`; wait 2.5 s; punch in on `text=Not something I answer`
- On-screen title: "SHOULD I BUY NVIDIA?" / chip: "Ask AI"
- Narration:
  - I asked a cat if I should buy Nvidia.
  - It refused to answer. Not yes, not no.
- Transition: smash cut on the red stop sign
- Note: Timing: the card must appear at 5 to 6 s, on the word "refused". Trim the typing in the edit if it lands late. Verified: the decline card "Not something I answer" renders after pressing the Ask AI button with a buy/sell/hold question.

#### A02 [0:08 to 0:26, 18 s] One stock. Every tool. Zero opinions.

- Type: programmatic graphic
- Visual: Programmatic title card on #0b1f1d: cartoon cat in a detective coat with a magnifying glass over the letters NVDA (plain type, not the company logo). Case-file folder motif in #2dd4bf. Full-width disclaimer line: "Not investment advice. Data as of {DATA_DATE}. End-of-day closes, not live quotes."
- Optional generated insert (NEEDS AI LABEL): 2D cartoon tabby cat wearing a detective trench coat, sitting at a desk lit by a teal desk lamp, sliding a blank manila folder across the desk towards the camera, dark teal background, film noir mood but playful, no text, no logos, no numbers, 4 seconds
- AI label placement: Burn an 'AI-generated' label into the top-left corner for the full duration of the clip, tick YouTube's altered or synthetic content disclosure, and repeat it in the description.
- On-screen title: "One stock. Every tool. Zero opinions." / chip: "Not investment advice. Data as of {DATA_DATE}."
- Narration:
  - AlfaCat does not give advice, and neither does this video.
  - Nothing here is investment advice, and every market price is an end-of-day close as of {DATA_DATE}.
  - What the cat will do is open the whole case file. Let us read it.
- Transition: folder opens to screen

#### A03 [0:26 to 0:48, 22 s] Where Nvidia sits today

- Type: screen recording
- URL: https://azenha.ai/alfacat/markets/?view=heat
- Actions: open https://azenha.ai/alfacat/markets/?view=heat; inject CSS `.tape{visibility:hidden}` (hide the scrolling third-party headline strip in the header, if present); dismiss banners if present (#ac-appbar-x); punch in on `main >> text=End-of-day data as of`; scroll to `text=Today’s movers`; wait 1.2 s; hover `a[href="/alfacat/ticker/NVDA/"]`; wait 1.2 s; click `main button:has-text("List")`; wait 1.5 s; click `main button:has-text("Heatmap")`
- On-screen title: "Where Nvidia sits today" / chip: "Exhibit 1: the market"
- Narration:
  - First, the room. AlfaCat shows closing prices only, updated every morning. The instrument count is on screen.
  - This heatmap is the largest dollar listings. Size is market value, colour is the day.
  - There is our subject, one of the largest tiles on the board.
- Transition: click through the tile

#### A04 [0:48 to 1:06, 18 s] NVDA at the close

- Type: screen recording
- URL: https://azenha.ai/alfacat/ticker/NVDA/
- Actions: continue: still on /markets/ from A03, headline strip hidden; click `#search-btn`; type "nvidia" into `#search-in`; wait 1 s; press Enter; wait 2 s; inject CSS `.tape{visibility:hidden}` (hide the scrolling third-party headline strip in the header, if present); punch in on `main >> text=NVDA NVIDIA`; click `main button:has-text("1Y")`; wait 1.2 s
- On-screen title: "NVDA at the close" / chip: "Exhibit 2: the price"
- Narration:
  - Search works by ticker or by name.
  - Nvidia closed at {NVDA_PRICE}, {NVDA_1D} on the day, and {NVDA_YTD} since January.
  - Every figure is a close, never a live quote.
- Transition: cut
- Note: Do not start this scene on the AlfaCat home page: its headline strip and news list show third-party headlines. If the strip cannot be hidden, open /alfacat/ticker/NVDA/ directly and drop the first narration line.

#### A05 [1:06 to 1:30, 24 s] Read any day on the line

- Type: screen recording
- URL: https://azenha.ai/alfacat/ticker/NVDA/
- Actions: continue; hover `main svg >> nth=0` (sweep left to right across the chart over 6 s); click `main button:has-text("6M")`; wait 1.2 s; click `main button:has-text("1Y")`; wait 0.8 s; click `label:has-text("Log")` (the Log control is a checkbox switch (#logtog) inside a label, not a button); wait 1.2 s; click `label:has-text("Log")`; overlay: code-rendered callout pinned to the chart top: "52-week high {NVDA_52W_HIGH}, now {NVDA_FROM_HIGH} below". These two values are NOT on this screen; read them from /alfacat/ask/?q=NVDA in the same session and typeset them in code.
- On-screen title: "Read any day on the line" / chip: "Exhibit 3: the chart"
- Narration:
  - The solid line is the close. The dashed line is the fifty day average. The bars are volume.
  - Drag across the chart and it reads out any single day.
  - The callout shows how far the price is from its fifty two week high.
- Transition: cut

#### A06 [1:30 to 1:54, 24 s] Bollinger, RSI, MACD

- Type: screen recording
- URL: https://azenha.ai/alfacat/ticker/NVDA/
- Actions: continue; click `main button:has-text("Bollinger")`; wait 2.5 s; click `main button:has-text("RSI")`; wait 2.5 s; click `main button:has-text("MACD")`; wait 2.5 s; punch in on `main >> text=RSI (14)`
- On-screen title: "Bollinger, RSI, MACD" / chip: "Exhibit 4: momentum"
- Narration:
  - Three toggles for the chart nerds. Bollinger bands show how stretched the price is.
  - R S I measures momentum on a scale of zero to one hundred. Nvidia reads {NVDA_RSI}, which the app describes as {NVDA_RSI_ZONE}. That is a description, not a signal.
  - And M A C D shows whether the trend is speeding up or fading.
- Transition: slide down the page

#### A07 [1:54 to 2:16, 22 s] The numbers under the price

- Type: screen recording
- URL: https://azenha.ai/alfacat/ticker/NVDA/
- Actions: continue; scroll to `main >> text=MARKET CAP`; punch in on `main >> text=P/E`; wait 3 s; punch in on `main >> text=NEXT EARNINGS`
- On-screen title: "The numbers under the price" / chip: "Exhibit 5: fundamentals"
- Narration:
  - Now the business. Price to earnings: {NVDA_PE}. Return on equity: {NVDA_ROE}.
  - Market value and beta are on the card too.
  - And the next earnings date is already there: {NVDA_NEXT_EARNINGS}. But a number alone means little. Compared to what?
- Transition: cut on the question

#### A08 [2:16 to 2:44, 28 s] Compared to the whole book

- Type: screen recording
- URL: https://azenha.ai/alfacat/ask/?q=NVDA
- Actions: open https://azenha.ai/alfacat/ask/; type "NVDA" into `#ask-in`; press Enter; wait 2 s; punch in on `main >> text=P/E >> nth=-1`; wait 3 s; punch in on `main >> text=Beta >> nth=-1`; optional: click `#ask-aibtn` (If the AI summary renders, hold 4 s on it. In our test run the button produced no output for factual questions (see Issues); the scene works without it.)
- On-screen title: "Compared to the whole book" / chip: "Exhibit 6: context"
- Narration:
  - Type a ticker into Ask, and every figure comes with its place in the crowd.
  - Nvidia's price to earnings sits {NVDA_PE_PCTL} of the companies in the book.
  - Lower or higher is not good or bad on its own. It often reflects expected growth.
  - Its beta is {NVDA_BETA_PCTL}. In the app's words: {NVDA_BETA_PLAIN}.
- Transition: cut

#### A09 [2:44 to 3:00, 16 s] Jargon, translated

- Type: screen recording
- URL: https://azenha.ai/alfacat/glossary/
- Actions: open https://azenha.ai/alfacat/glossary/; wait 0.8 s; click `main >> text="P/E" >> nth=0`; wait 2.5 s; scroll to `text=Beta`; wait 2 s
- On-screen title: "Jargon, translated" / chip: "Glossary"
- Narration:
  - Lost on a term? The glossary explains each one in a sentence.
  - It tells you what the number means. It never tells you what to do about it.
- Transition: slide left

#### A10 [3:00 to 3:20, 20 s] NVDA vs AMD, side by side

- Type: screen recording
- URL: https://azenha.ai/alfacat/ask/?q=NVDA%20vs%20AMD
- Actions: open https://azenha.ai/alfacat/ask/; click `main button:has-text("NVDA vs AMD")`; wait 2.5 s; punch in on `main >> text=Side by side`; wait 4 s; click `main >> text=Compare charts →`
- On-screen title: "NVDA vs AMD, side by side" / chip: "Exhibit 7: the rival"
- Narration:
  - Every case needs a comparison. Ask for Nvidia versus A M D and you get a table.
  - Price to earnings: {NVDA_PE} against {AMD_PE}. This year: {NVDA_YTD} against {AMD_YTD}.
  - Same sector, very different pictures.
- Transition: follow the link

#### A11 [3:20 to 3:44, 24 s] Four chip names, one start line

- Type: screen recording
- URL: https://azenha.ai/alfacat/compare/?symbols=NVDA,AMD,AVGO,TSM
- Actions: open https://azenha.ai/alfacat/compare/?symbols=NVDA,AMD,AVGO,TSM; wait 1.5 s; click `main button:has-text("1Y")`; wait 2 s; click `main button:has-text("YTD")`; wait 2 s; click `main button:has-text("3M")`; wait 2 s; click `main button:has-text("1Y")`; punch in on `main svg`
- On-screen title: "Four chip names, one start line" / chip: "Compare"
- Narration:
  - The compare chart puts everyone on the same start line, at one hundred.
  - So you compare the shape of the journey, not the price tag.
  - Over one year, Nvidia shows {CMP_NVDA_1Y}. The biggest gain in this group over the year is {CMP_BEST_NAME}.
- Transition: cut

#### A12 [3:44 to 4:12, 28 s] The AI build-out basket

- Type: screen recording
- URL: https://azenha.ai/alfacat/themes/ai/
- Actions: open https://azenha.ai/alfacat/themes/ai/; wait 1.2 s; punch in on `main >> text=The week in the baskets`; scroll to `main >> text=How broad`; wait 2.5 s; scroll to `main >> text=Who moved it today`; hover `.th-shares a.th-share:has-text("NVDA")`; wait 2.5 s; scroll to `main >> text=Chips & foundry`
- On-screen title: "The AI build-out basket" / chip: "Exhibit 8: the gang"
- Narration:
  - Nvidia does not move alone. AlfaCat tracks an A I basket of {AI_BASKET_NAMES} companies, equally weighted.
  - Over a year the basket shows {AI_BASKET_1Y}, against {SPX_1Y} for the S and P five hundred.
  - And this chart shows who moved the basket today. Nvidia's share of today's move: {NVDA_BASKET_POINTS} points.
- Transition: slide left

#### A13 [4:12 to 4:36, 24 s] Find the lookalikes

- Type: screen recording
- URL: https://azenha.ai/alfacat/screener/
- Actions: open https://azenha.ai/alfacat/screener/; inject CSS `.tape{visibility:hidden}` (hide the scrolling third-party headline strip in the header, if present); dismiss banners if present (#ac-appbar-x); click `main button:has-text("Semis")`; wait 1.2 s; if needed, click `details.filters > summary` (only when #pe is hidden: the filter panel is collapsed by default (verified)); wait 0.6 s; set slider `#pe` to 30 (#pe is a slider, range 0 to 60); wait 1.5 s; click `main th:has-text("MKT CAP")`; wait 1.2 s; punch in on `main button.star >> nth=0`; punch in on `#csv`
- On-screen title: "Find the lookalikes" / chip: "Screener"
- Narration:
  - Want the lookalikes? Open the screener, pick semiconductors, and cap the price to earnings ratio.
  - {SCREEN_MATCHES} names are left. Sort by any column.
  - The stars build a watchlist, and the whole table exports to a spreadsheet.
- Transition: cut
- Note: No star is clicked: starring one stock on camera could read as a pick.

#### A14 [4:36 to 4:58, 22 s] Headlines, filings, earnings

- Type: screen recording
- URL: https://azenha.ai/alfacat/ticker/NVDA/
- Actions: open https://azenha.ai/alfacat/ticker/NVDA/; inject CSS `.tape{visibility:hidden}` (hide the scrolling third-party headline strip in the header, if present); inject CSS `.news-list .news-t{filter:blur(6px)}` (blur every headline title: they name real people and lean towards buying. Source and date lines stay readable.); scroll to `main >> text=Latest headlines`; wait 2.5 s; scroll to `main >> text=Recent SEC filings`; wait 2.5 s; open https://azenha.ai/alfacat/calendar/; wait 2 s; scroll by 600 px
- On-screen title: "Headlines, filings, earnings" / chip: "Exhibit 9: the paper trail"
- Narration:
  - The paper trail. Recent headlines with source and date. I have blurred the titles, because they are other people's opinions.
  - Below that, the official filings, straight from the regulator.
  - And the earnings calendar shows who reports next, with the estimate for each.
- Transition: cut
- Note: Headline titles are blurred with CSS for the whole shot. Do not zoom on them and do not read them aloud.

#### A15 [4:58 to 5:12, 14 s] Macro, from sister app BullDozer

- Type: screen recording
- URL: https://azenha.ai/alfacat/ticker/NVDA/
- Actions: open https://azenha.ai/alfacat/ticker/NVDA/; scroll to `main >> text=The economy behind it`; punch in on `main >> text=The economy behind it`; wait 3 s
- On-screen title: "Macro, from sister app BullDozer" / chip: "The economy behind it"
- Narration:
  - One more piece of context. Growth, inflation, jobs and bond yields for the home economy, each with its period.
  - That panel comes from BullDozer, the sister app for world statistics.
- Transition: slide left

#### A16 [5:12 to 5:34, 22 s] A pretend position

- Type: screen recording
- URL: https://azenha.ai/alfacat/portfolio/
- Actions: open https://azenha.ai/alfacat/portfolio/; dismiss banners if present (#ac-appbar-x); select NVDA in `#pk`; set `#qty` = 10; set `#cost` = {NVDA_PRICE} (enter the last close, so the example shows no gain or loss; on screen only, never spoken); click `#add-btn`; wait 1.5 s; punch in on `main >> text=TOTAL P&L`; scroll to `main >> text=Allocation by class`
- On-screen title: "A pretend position" / chip: "Portfolio (example position)"
- Narration:
  - Now let us play pretend. Say you held ten shares, entered at the last close. This is an example, not a suggestion.
  - The portfolio page shows the value, the profit or loss, and the weight of each holding.
  - It all stays in your browser. Nothing is uploaded.
- Transition: cut

#### A17 [5:34 to 6:02, 28 s] The arithmetic before any trade

- Type: screen recording
- URL: https://azenha.ai/alfacat/lab/
- Actions: open https://azenha.ai/alfacat/lab/; dismiss banners if present (#ac-appbar-x); select NVDA in `#pick`; wait 1 s; set `#acct` = 10000; set `#risk` = 1; wait 1.5 s; punch in on `main >> text=POSITION SIZE`; scroll to `main >> text=Reward-to-risk`; punch in on `main >> text=R MULTIPLE`
- On-screen title: "The arithmetic before any trade" / chip: "Risk lab"
- Narration:
  - The lab is where it gets grown up. Pick the stock and it fills in the last close, plus a default example stop and target. Fixed percentages, not a prediction.
  - Tell it your account size and how much you are willing to lose on one idea.
  - It answers with pure arithmetic: a risk budget, a share count and a reward to risk ratio, all on screen.
- Transition: scroll on

#### A18 [6:02 to 6:28, 26 s] Replay a year. Then roll the dice.

- Type: screen recording
- URL: https://azenha.ai/alfacat/lab/
- Actions: continue; scroll to `main >> text=Portfolio backtest`; click `#bt-load` (loads the example position from A16); wait 1 s; click `#bt-run`; wait 5 s; punch in on `main >> text=MAX DRAWDOWN`; scroll to `main >> text=Monte-Carlo`; wait 3 s
- On-screen title: "Replay a year. Then roll the dice." / chip: "Backtest + Monte Carlo"
- Narration:
  - Last tool. Load the pretend portfolio and replay about a year of real prices.
  - The worst drop along the way was {BT_MAX_DD}.
  - Then it simulates hundreds of possible next years, and shows the range and how many of those paths ended lower.
  - History and dice. Not a forecast, and the page says so itself.
- Transition: cut to black, then graphic

#### A19 [6:28 to 6:48, 20 s] The verdict: no verdict.

- Type: programmatic graphic
- Visual: Programmatic case-file summary on #0b1f1d: nine stamped exhibit cards flip in (Price, Chart, Momentum, Fundamentals, Context, Rival, Basket, Paper trail, Risk). Each card shows its placeholder value typed in code from the recorded session, never generated by video AI. Cartoon cat closes the folder and shrugs.
- On-screen title: "The verdict: no verdict." / chip: "Not investment advice. Data as of {DATA_DATE}."
- Narration:
  - So, should you buy Nvidia? The cat still will not say. And honestly, that is the point.
  - In a few minutes you saw the price, the trend, the valuation, the rival, the basket, the filings and the risk.
  - The decision stays where it belongs. With you.
- Transition: folder closes into app icon

#### A20 [6:48 to 7:01, 13 s] AlfaCat. Market data with claws, not opinions.

- Type: end card
- Visual: End card on #0b1f1d: app icon and cat mascot, phone mockup with the NVDA ticker page recorded at 432x768, official App Store and Google Play badges, link azenha.ai/alfacat in #2dd4bf, disclaimer line at the bottom.
- On-screen title: "AlfaCat. Market data with claws, not opinions." / chip: "Not investment advice. Data as of {DATA_DATE}."
- Narration:
  - AlfaCat is free on the App Store and Google Play, with no account and no ads.
  - Try your own ticker at azenha dot A I slash alfacat. Information, not investment advice.
- Transition: hold 3 s for end screen elements

### 9:16 cut-down (1:25, viewport 432x768)

Same hook, four proof points, end card. The disclaimer stays on screen for the whole Short.

| # | Time | Dur | URL | Chip | Narration |
|---|---|---|---|---|---|
| AS1 | 0:00 | 9 s | https://azenha.ai/alfacat/ask/ | Should I buy NVDA? | I asked a cat if I should buy Nvidia. It refused to answer. |
| AS2 | 0:09 | 6 s | (graphic) | Not investment advice. Data as of {DATA_DATE}. | Not investment advice. Data as of {DATA_DATE}. But look what it does show. |
| AS3 | 0:15 | 14 s | https://azenha.ai/alfacat/ticker/NVDA/ | Price + chart | The close, the trend, and the momentum. Nvidia ended at {NVDA_PRICE}, {NVDA_YTD} this year. |
| AS4 | 0:29 | 17 s | https://azenha.ai/alfacat/ask/?q=NVDA | Context | Every figure with its place in the crowd. Price to earnings of {NVDA_PE}, {NVDA_PE_PCTL} of the book. Lower or higher is not good or bad on its own. It often reflects expected growth. |
| AS5 | 0:46 | 13 s | https://azenha.ai/alfacat/compare/?symbols=NVDA,AMD | NVDA vs AMD | Put it next to a rival, both starting at one hundred, and compare the journey. |
| AS6 | 0:59 | 17 s | https://azenha.ai/alfacat/lab/ | Risk lab | Then do the risk arithmetic. How many shares fit your risk budget, and what a bad year could look like. |
| AS7 | 1:16 | 9 s | (graphic) | Not investment advice. Data as of {DATA_DATE}. | No opinions. Just the file. AlfaCat, free on iPhone and Android. |

### Placeholders and where each value is read

| Placeholder | Read from |
|---|---|
| `{DATA_DATE}` | /markets/ : first line "End-of-day data as of ..." (also the header chip "Closes as of ...") |
| `{AC_INSTRUMENTS}` | /markets/ : INSTRUMENTS tile (on screen only, punch-in in A03) |
| `{NVDA_PRICE}` | /ticker/NVDA/ : headline price |
| `{NVDA_1D}` | /ticker/NVDA/ : 1D tile |
| `{NVDA_YTD}` | /ticker/NVDA/ : YTD tile |
| `{NVDA_52W_HIGH}` | /ask/?q=NVDA : line "...% below its 52-week high of ..." (code-rendered callout in A05, not spoken) |
| `{NVDA_FROM_HIGH}` | /ask/?q=NVDA : same line, the percentage (callout in A05, not spoken) |
| `{NVDA_PE}` | /ticker/NVDA/ : P/E tile |
| `{NVDA_PE_PCTL}` | /ask/?q=NVDA : "P/E ... lower/higher than N% of the ... in the book" |
| `{BOOK_PE_MEDIAN}` | /ask/?q=NVDA : same line, "(median ...)" (on screen only) |
| `{NVDA_ROE}` | /ticker/NVDA/ : ROE tile |
| `{NVDA_BETA}` | /ticker/NVDA/ : BETA tile (on screen only) |
| `{NVDA_BETA_PCTL}` | /ask/?q=NVDA : "Beta ... higher/lower than N% of ..." |
| `{NVDA_BETA_PLAIN}` | /ask/?q=NVDA : Beta line, the wording after the colon, read on the day (it changes with the value) |
| `{NVDA_RSI}` | /ticker/NVDA/ : RSI (14) tile |
| `{NVDA_RSI_ZONE}` | /ask/?q=NVDA : RSI line wording ("in neither zone" / overbought / oversold) |
| `{NVDA_MCAP}` | /ticker/NVDA/ : MARKET CAP tile (on screen only) |
| `{NVDA_NEXT_EARNINGS}` | /ticker/NVDA/ : NEXT EARNINGS tile |
| `{AMD_PE}` | /ask/?q=NVDA vs AMD : Side by side table, P/E row |
| `{AMD_YTD}` | /ask/?q=NVDA vs AMD : YTD row |
| `{CMP_NVDA_1Y}` | /compare/?symbols=NVDA,AMD,AVGO,TSM : legend value for NVDA on 1Y |
| `{CMP_BEST_NAME}` | /compare/ : legend, the name with the highest 1Y value |
| `{AI_BASKET_NAMES}` | /themes/ai/ : header "N names, equal weight" |
| `{AI_BASKET_1Y}` | /themes/ai/ : 1 YEAR tile |
| `{SPX_1Y}` | /themes/ai/ : S&P 500, 1 YEAR tile |
| `{NVDA_BASKET_POINTS}` | /themes/ai/ : "Who moved it today" bar for NVDA |
| `{SCREEN_MATCHES}` | /screener/?class=%23semis&pe=30 : counter "N of ..." |
| `{LAB_UNITS}` | /lab/ : POSITION SIZE tile (on screen and on the A19 recap card, not spoken) |
| `{LAB_RISK_BUDGET}` | /lab/ : RISK BUDGET tile (on screen and on the A19 recap card, not spoken) |
| `{LAB_R_MULTIPLE}` | /lab/ : R MULTIPLE tile (on screen and on the A19 recap card, not spoken) |
| `{BT_MAX_DD}` | /lab/ : backtest MAX DRAWDOWN tile |
| `{MC_PROB_LOSS}` | /lab/ : Monte-Carlo PROB. OF LOSS tile (on screen only, never spoken) |
| `{MC_RANGE}` | /lab/ : Monte-Carlo 10TH-90TH PCT tile (on screen only, never spoken) |

### Shorts spin-offs (AlfaCat)

1. **"The cat refuses"** (15 s). Just the hook: type the buy question, the refusal card, cut to the fact sheet. URL `/alfacat/ask/`.
2. **"One number, in context"** (25 s, a series). One metric per episode from the Ask fact sheet: the P/E with its percentile in the book, then beta, then distance from the 52-week high. URL `/alfacat/ask/?q=NVDA`.
3. **"How many shares is 1% of risk?"** (30 s). The position sizer on its own: account, risk, stop, result. URL `/alfacat/lab/`. Disclaimer on screen throughout.

### Recording notes (AlfaCat)

- Record the day after a US session so the close date is fresh; {DATA_DATE} must match on every screen, so record everything in one sitting.
- The header headline strip (`.tape`) and the news lists carry third-party headlines that name real people and lean towards buying. The scripts hide the strip and blur headline titles (`.news-list .news-t`) with CSS; never start a shot on the AlfaCat home page.
- Spoken numbers are kept to about half of what is on screen in A03 to A08; the rest are punch-ins or code-rendered callouts.
- The 52-week-high figures are not on the ticker page. A05 shows them as a code-rendered callout with values read from the Ask fact sheet.
- The screener's filter panel is collapsed by default and the max P/E control is a slider.
- The Ask AI summary button did not return text in our headless test (see Issues). Scene A08 is written to work without it.
- The compare page deep link is `?symbols=` (not `?s=`).

---

# 3. BullDozer (world statistics, quizzes, stories)

Live at https://azenha.ai/bulldozer/. Slogan "Bulldoze the noise. Mine the signal." Brand: #1a1300, #ffb000.

## Features found (all URLs opened and tested)

| Feature | URL | What it does | Good recording moment |
|---|---|---|---|
| Home ("New") | `/bulldozer/` | Data stories, interactive globe / flat map coloured by overall score or 8 single metrics, embedded country quiz, featured dashboards, newest datasets, data-release calendar | Drag the globe, switch metric chips, toggle Flat map, click a country |
| Country quiz | `/bulldozer/quiz/` | 10 rounds, 4 options, up to 5 clues (each costs a point, the last is the flag), feedback with a "Full profile" link, final score against a random "chimp" baseline, coloured-squares share text, personal best | Reveal a clue, pick, the result screen with its animation |
| Charts ("Top") | `/bulldozer/explore/` with anchors | One page of tools: `#bivariate` two-indicator map with presets; `#explorer` any indicator as bars/table/map/bubbles (deep link `?i=wb-life-expectancy&p=2024&v=map`); `#bubble` Gapminder-style animated chart with a Play button and year slider; `#correlation` correlation grid; `#distribution` beeswarm / slope / bar race; `#heatmap` countries by indicators by topic; `#path` trajectories; `#index` index builder with weights and "lower is better" (state saved in the URL) | Bubble chart Play (two centuries animate); bar race Play; index builder re-ranking live |
| Geo | `/bulldozer/geo/?c=PRT` | Country profile (tiles with world ranks, all statistics by topic, CSV), `#similar` most similar countries with match percent, `#compare` up to 5 countries side by side with CSV | Similar-countries cards |
| Static country pages | `/bulldozer/country/portugal/` (index `/country/`) | SEO profile per country with a link to the interactive one | Not needed |
| Cities | `/bulldozer/cities/` | 80 European cities ranked on livability and six dimensions, map of cities against their country's happiness | Metric chips resize the city dots |
| Macro | `/bulldozer/macro/`, `/bulldozer/economy/` | Dataset directory by source; Europe happiness map with 3-D relief; "Economy this week" table for 43 economies | Sort the weekly table |
| Biz | `/bulldozer/markets/` | Market cap by country (bars/table/map/bubbles), largest companies by cap vs revenue, user metrics, brands | Bubbles view |
| Polls | `/bulldozer/surveys/` | Survey directory, cultural map of the world (World Values Survey), per-study cards and dashboards | Hover the cultural map |
| Data stories | `/bulldozer/stories/happiest-countries/`, `/what-people-die-of/`, `/strongest-democracies/`, `/cultural-map/`, `/cultural-dimensions/`, `/russia-online/` | Scroll stories with a headline number, ranked bars and an annotated scatter, each with Copy link and PNG export | Scroll from the headline number into the scatter |
| Dataset pages | `/bulldozer/dataset/wb-life-expectancy/` | Source, licence, unit, parse date, CSV, "Copy citation", improving/worsening counts, period picker, bars/table/map/bubbles | Copy citation, switch to Map |
| Ask AI (beta) | `/bulldozer/ask/` | Country + question (4 presets), answer written only from the site's figures, link to every figure; AI reading list underneath | Portugal + "How rich is it compared to the world?" returned an answer in about 10 s |
| Edu | `/bulldozer/edu/` | Guides: survey programmes, AI on a student laptop, AI images and video, app analytics, dashboard types, BI tools | Not needed |
| Glossary, About, Licences, Dashboards | `/glossary/`, `/about/`, `/licences/`, `/dashboards/` | Metric definitions, method, per-source licences, downloadable full dashboards | Licences list for a trust beat |
| Search | header magnifier | Datasets and countries | Type "life expectancy" |
| Apps | `/bulldozer/apps/` | iOS, Android, macOS, Windows, PWA, APK, Telegram bot; offline | Outro |

**Mobile (432x768):** no horizontal scroll, fixed bottom nav (Home, Ask AI, Stats, Biz, Polls, Geo, Edu). The quiz fits one screen and is the best 9:16 material. The explore page is one very long column; use the anchor links to jump.

## Concept angles

**Angle A (recommended): "Can you beat a chimp? Guess the country from 5 numbers".** A play-along quiz show. The viewer plays three featured rounds; between rounds the video answers "where do these numbers come from" with the globe, the country profile and statistical twins, two centuries of bubbles, the correlation grid, a data story, the index builder and Ask AI. The remaining rounds run fast for a final score against the chimp. It is the equal of the Nvidia and Madeira ideas because it has a built-in hook, built-in stakes, a reason to comment (scores) and a reason to open the app straight after.

**Angle B: "Where should you actually live? I built my own best-country ranking".** The index builder as the spine: choose five things that matter, weight them, argue with the podium, check the winner's profile and twins, then the cities ranking. Strong and personal, but slower to hook, and it risks sounding like advice about real countries.

**Angle C: "200 years of the world in 6 minutes".** The bubble chart, bar race and trajectories narrated as history. Beautiful, but it shows one corner of the product and competes with many similar videos.

**Thumbnail (A):** cartoon chimp with a smug grin and a banana on the left, a big amber "?" over a blank country silhouette on the right, text "5 NUMBERS" in #ffb000 on #1a1300, small cartoon bulldozer in the corner. No real statistics on the thumbnail.

### Recommended video: full shooting script

- Working title: **Can You Beat a Chimp? Guess the Country From 5 Numbers**
- Alternative titles: "Most People Score Worse Than a Chimp on World Facts. Can You Beat One?"; "I Built My Own "Best Country" Ranking in 60 Seconds (and Lost a Quiz to a Monkey)"
- Length: 6:19 (19 scenes, average 20 s per shot). Format: 16:9, 1920x1080, viewport 1440x900 scaled, about 6 min 20 s.
- Recording order: The quiz is random on every load. Record the quiz session FIRST, write down the clues and the answers of the three featured rounds, then fill the R1/R2/R3 placeholders and render the TTS afterwards. The deep-dive scenes between rounds do not depend on which country came up, except B05 and B06, which open the round 1 country by its ISO-3 code.
- Machine-readable version: `/tmp/claude-0/-home-user-madeira-ativa/0b37284d-3138-54e5-9d8f-2bc5464a548a/scratchpad/apps_concepts/bulldozer.json`

#### B01 [0:00 to 0:08, 8 s] ONE COUNTRY. FIVE NUMBERS.

- Type: screen recording
- URL: https://azenha.ai/bulldozer/quiz/
- Actions: open https://azenha.ai/bulldozer/quiz/; dismiss banners if present (#bd-app-x, #a2hs-x); click `#q-start-btn`; wait 0.8 s; punch in on `main >> text=Worth: 5 pts`
- On-screen title: "ONE COUNTRY. FIVE NUMBERS." / chip: "Guess the country"
- Narration:
  - One number. One mystery country.
  - Most people score worse than a chimp on world facts. Can you beat one?
- Transition: freeze frame, title slams in

#### B02 [0:08 to 0:21, 13 s] You vs the chimp

- Type: programmatic graphic
- Visual: Programmatic scoreboard on #1a1300: left side "YOU", right side a cartoon chimp with a banana and the score the app quotes for random guessing. Amber #ffb000 type. Cartoon bulldozer pushes the title in.
- Optional generated insert (NEEDS AI LABEL): 3D cartoon chimpanzee sitting at a quiz-show desk, smugly holding a banana like a microphone, warm amber studio lighting, dark brown background, playful, no text, no logos, no numbers, 4 seconds
- AI label placement: Burn an 'AI-generated' label into the top-left corner for the full duration of the clip, tick YouTube's altered or synthetic content disclosure, and repeat it in the description.
- On-screen title: "You vs the chimp" / chip: "Play along"
- Narration:
  - Ten rounds, fifty points. A chimp picking at random scores about {CHIMP_SCORE}.
  - Play along, keep your score, and I will show you where every number comes from.
- Transition: wipe to quiz

#### B03 [0:21 to 0:49, 28 s] Lock in your answer

- Type: screen recording
- URL: https://azenha.ai/bulldozer/quiz/
- Actions: continue: round 1 is already on screen from B01; wait 5 s; click `#q-more`; wait 4 s; overlay: 3-second countdown graphic; click `.q-opt` (click the answer you believe is right; wrong answers are fine and make better TV); wait 2.5 s; punch in on `main >> text=It was`
- On-screen title: "Lock in your answer" / chip: "Round 1"
- Narration:
  - Round one. The first clue: {R1_CLUE1}.
  - Four options. Answer now for five points, or buy another clue for one point less.
  - Second clue: {R1_CLUE2}. Three, two, one.
  - It was {R1_COUNTRY}.
- Transition: cut
- Note: Do not click "Full profile" here; the quiz tab must stay on round 1 for B07. The profile in B05 is opened by URL.

#### B04 [0:49 to 1:09, 20 s] Spin the globe

- Type: screen recording
- URL: https://azenha.ai/bulldozer/
- Actions: open https://azenha.ai/bulldozer/; dismiss banners if present (#bd-app-x, #a2hs-x); scroll to `main >> text=Globe`; drag on `main canvas >> nth=0` from [0.3,0.5] to [0.8,0.5]; click `main button:has-text("Happiness")`; wait 1.3 s; click `main button:has-text("Corruption (CPI)")`; wait 1.3 s; click `main button:has-text("Life expectancy")`; wait 1.3 s; click `main button:has-text("Flat map")`; wait 1.5 s; click `main canvas >> nth=0` at [0.5,0.35] (click a country to open its indicator card)
- On-screen title: "Spin the globe" / chip: "The whole world, scored"
- Narration:
  - Where do those clues come from? This globe scores {BD_COUNTRIES_SCORED} countries on open data.
  - Switch the lens. Happiness. Corruption. Life expectancy.
  - Today's overall leaders are {GLOBE_LEADERS}. Click any country for its key numbers.
- Transition: zoom into the clicked country

#### B05 [1:09 to 1:35, 26 s] One country, every indicator

- Type: screen recording
- URL: https://azenha.ai/bulldozer/geo/
- Actions: open https://azenha.ai/bulldozer/geo/?c={R1_ISO3}; dismiss banners if present (#bd-app-x, #a2hs-x); wait 1.5 s; punch in on `main >> text=GDP PER CAPITA`; scroll to `main >> text=Statistics`; wait 2 s; scroll by 500 px; hover `#country table tr a >> nth=0`; punch in on `#cc-export`
- On-screen title: "One country, every indicator" / chip: "Country profile"
- Narration:
  - Here is the full file on {R1_COUNTRY}. A row of headline tiles, each with a world rank.
  - Then every statistic by topic. Economy, health, education, governance.
  - Every row links to its source. And you can download the lot as a spreadsheet.
- Transition: scroll on

#### B06 [1:35 to 1:53, 18 s] Statistical twins

- Type: screen recording
- URL: https://azenha.ai/bulldozer/geo/#similar
- Actions: continue; scroll to `#similar`; wait 1.5 s; punch in on `#similar`; scroll to `#compare`; wait 2.5 s
- On-screen title: "Statistical twins" / chip: "Similar countries"
- Narration:
  - My favourite trick: statistical twins. Across {R1_INDICATORS} indicators, the closest match to {R1_COUNTRY} is {R1_SIMILAR_TOP}.
  - Below, put up to five countries side by side, with the better value highlighted.
- Transition: whoosh back to quiz

#### B07 [1:53 to 2:13, 20 s] Double or nothing

- Type: screen recording
- URL: https://azenha.ai/bulldozer/quiz/
- Actions: return: back to the quiz tab; click `#q-next`; wait 5 s; overlay: 3-second countdown graphic; click `.q-opt` (answer on the first clue for 5 points); wait 2.5 s; punch in on `main >> text=It was`
- On-screen title: "Double or nothing" / chip: "Round 2"
- Narration:
  - Round two. One clue only this time: {R2_CLUE1}.
  - No help. Trust your gut. Three, two, one.
  - {R2_COUNTRY}. If you got that from a single number, you are officially ahead of the chimp.
- Transition: cut

#### B08 [2:13 to 2:41, 28 s] Press play on the world

- Type: screen recording
- URL: https://azenha.ai/bulldozer/explore/#bubble
- Actions: open https://azenha.ai/bulldozer/explore/#bubble; dismiss banners if present (#bd-app-x, #a2hs-x); set slider `#bub-year` to 0; wait 1 s; click `#bub-play`; wait 18 s; hover `#bubble svg circle >> nth=10`
- On-screen title: "Press play on the world" / chip: "200 years in 20 seconds"
- Narration:
  - Why is the quiz so hard? Because the world in our heads is out of date.
  - Each bubble is a country. Right is richer, up is longer lives, size is population.
  - We start in {BUBBLE_START_YEAR}. Press play.
  - Watch everybody drift up and to the right, all the way to {BUBBLE_END_YEAR}. The picture you learned at school has moved.
- Transition: match cut on the last frame

#### B09 [2:41 to 2:57, 16 s] Rankings that move

- Type: screen recording
- URL: https://azenha.ai/bulldozer/explore/#distribution
- Actions: open https://azenha.ai/bulldozer/explore/#distribution; click `#distribution button:has-text("Beeswarm")`; wait 2.5 s; click `#distribution button:has-text("Bar race")`; wait 0.8 s; click `#distribution button:has-text("Play")`; wait 8 s
- On-screen title: "Rankings that move" / chip: "Bar race"
- Narration:
  - Same idea, different view. Every country as a dot, or as an animated ranking.
  - Pick any of hundreds of datasets and watch the order change over the years.
- Transition: slide left

#### B10 [2:57 to 3:19, 22 s] The correlation grid

- Type: screen recording
- URL: https://azenha.ai/bulldozer/explore/#correlation
- Actions: open https://azenha.ai/bulldozer/explore/#correlation; wait 1.5 s; hover `#correlation table td >> nth=40` (sweep along one row); punch in on `#correlation >> text=Strongest link`; scroll to `#heatmap`; click `#heatmap button:has-text("Top 10")`; wait 2.5 s
- On-screen title: "The correlation grid" / chip: "What moves together"
- Narration:
  - Now the detective board. Green squares move together, red squares move apart.
  - The strongest link on the grid right now is {CORR_STRONGEST}.
  - Correlation is not cause. But it is a great place to find your next question.
- Transition: whoosh back to quiz

#### B11 [3:19 to 3:39, 20 s] Last featured round

- Type: screen recording
- URL: https://azenha.ai/bulldozer/quiz/
- Actions: return; click `#q-next`; wait 4 s; click `#q-more`; wait 2.5 s; click `#q-more`; wait 2.5 s; click `.q-opt`; wait 2.5 s; punch in on `main >> text=It was`
- On-screen title: "Last featured round" / chip: "Round 3"
- Narration:
  - Round three. First clue: {R3_CLUE1}.
  - Too hard? Reveal more. Each clue costs a point, and the fifth clue is the flag.
  - Final answer. It was {R3_COUNTRY}.
- Transition: cut

#### B12 [3:39 to 4:03, 24 s] The numbers, with a plot

- Type: screen recording
- URL: https://azenha.ai/bulldozer/stories/happiest-countries/
- Actions: open https://azenha.ai/bulldozer/stories/happiest-countries/; dismiss banners if present (#bd-app-x, #a2hs-x); wait 2 s; scroll to `main >> text=The top 20`; wait 2.5 s; scroll to `main >> text=Each doubling of income`; hover `main svg circle >> nth=20`; wait 2.5 s; open https://azenha.ai/bulldozer/stories/what-people-die-of/; wait 3 s
- On-screen title: "The numbers, with a plot" / chip: "Data stories"
- Narration:
  - Prefer a story? This one is the World Happiness Report.
  - Number one this year is {WHR_TOP}.
  - The chart shows what money has to do with it: {WHR_INCOME_GAIN}.
  - Another explains why a high share of deaths from cancer can be a sign of a long life.
- Transition: slide left

#### B13 [4:03 to 4:31, 28 s] Build your own "best country" ranking

- Type: screen recording
- URL: https://azenha.ai/bulldozer/explore/#index
- Actions: open https://azenha.ai/bulldozer/explore/#index; dismiss banners if present (#bd-app-x, #a2hs-x); wait 1.5 s; select whr-happiness in `#ixb-add`; wait 1.2 s; select wb-life-expectancy in `#ixb-add`; wait 1.2 s; select v-dem-v2x-libdem in `#ixb-add`; wait 1.2 s; set slider `#index input[type=range] >> nth=-1` to 3 (drag the weight of the last indicator up); wait 1.5 s; click `#index button:has-text("×") >> nth=0` (remove one default indicator to show the ranking reshuffle); wait 1.5 s; punch in on `#index >> text=Your index`; click `#index button:has-text("Copy link")`
- On-screen title: "Build your own "best country" ranking" / chip: "Index builder"
- Narration:
  - Now the part where you get to be the judge. The index builder.
  - Pick the things you care about. Happiness. Long lives. Democracy. Low inflation. Give each one a weight.
  - It ranks {IDX_RANKED} countries on my formula. My top three: {IDX_TOP3}.
  - Change one weight and the podium reshuffles. Then copy the link and start an argument with a friend.
- Transition: cut

#### B14 [4:31 to 4:55, 24 s] Ask a question about any country

- Type: screen recording
- URL: https://azenha.ai/bulldozer/ask/
- Actions: open https://azenha.ai/bulldozer/ask/; inject CSS `#ai-read{filter:blur(8px)}` (blur the "Read about AI" list under the form for the whole shot: it shows real names and third-party headlines. Or crop the frame above it.); dismiss banners if present (#bd-app-x, #a2hs-x); type "Portugal" into `#ask-country`; click `main button:has-text("How rich is it compared to the world?")`; click `#ask-go`; wait 12 s; punch in on `main >> text=AI ANSWER`; click `main >> text=See every figure for this country`
- On-screen title: "Ask a question about any country" / chip: "Ask AI (beta)"
- Narration:
  - Or just ask. Type a country, pick a question.
  - The A I writes the answer using only the site's own published figures, and holds back any number it cannot find there.
  - The answer on screen says: {ASK_ANSWER_GIST}.
  - One click takes you to every figure behind it.
- Transition: slide left
- Note: Verified working: Portugal + "How rich is it compared to the world?" returned an answer in about 10 s.

#### B15 [4:55 to 5:15, 20 s] Companies, opinions, economies

- Type: screen recording
- URL: https://azenha.ai/bulldozer/markets/
- Actions: open https://azenha.ai/bulldozer/markets/; dismiss banners if present (#bd-app-x, #a2hs-x); wait 2.5 s; scroll to `main >> text=Largest companies`; wait 2.5 s; open https://azenha.ai/bulldozer/surveys/; wait 3 s; open https://azenha.ai/bulldozer/economy/; wait 2.5 s
- On-screen title: "Companies, opinions, economies" / chip: "Biz + Polls + Macro"
- Narration:
  - There is more in the pit. Stock markets and the biggest companies by country.
  - A map of the world's values, built from opinion surveys.
  - And a weekly table of the economy for dozens of countries, each figure with its date.
- Transition: cut

#### B16 [5:15 to 5:31, 16 s] Source. Licence. Download.

- Type: screen recording
- URL: https://azenha.ai/bulldozer/dataset/wb-life-expectancy/
- Actions: open https://azenha.ai/bulldozer/dataset/wb-life-expectancy/; dismiss banners if present (#bd-app-x, #a2hs-x); punch in on `main >> text=Source:`; click `main button:has-text("Copy citation")`; click `main button:has-text("Map")`; wait 2.5 s
- On-screen title: "Source. Licence. Download." / chip: "Every number sourced"
- Narration:
  - And this is the promise behind all of it. Every dataset shows its source, its licence and the date it was read.
  - Download the data, or copy a ready-made citation.
- Transition: whoosh back to quiz

#### B17 [5:31 to 5:53, 22 s] You vs the chimp: result

- Type: screen recording
- URL: https://azenha.ai/bulldozer/quiz/
- Actions: return; loop x7: play rounds 4 to 10 at normal speed; speed up x8 in post with a round counter overlay; click `#q-next` (after the round 10 answer, this opens the result screen); wait 2 s; punch in on `main >> text=You scored`; click `#q-share`
- On-screen title: "You vs the chimp: result" / chip: "Final score"
- Narration:
  - Back to the game. Seven more rounds, fast.
  - Final score: {FINAL_SCORE}. The verdict on screen: {FINAL_VERDICT}.
  - Remember, the chimp gets about {CHIMP_SCORE}. Post your score in the comments. The copy button gives you the coloured squares.
- Transition: confetti or banana rain (the app shows its own animation), then cut

#### B18 [5:53 to 6:07, 14 s] The payoff

- Type: programmatic graphic
- Visual: Programmatic recap on #1a1300: three tiles animate in, "Play" (quiz), "See" (globe, bubbles, stories), "Build" (your own index). Cartoon bulldozer pushes a pile of grey noise off screen and leaves one amber nugget.
- On-screen title: "The payoff" / chip: "Bulldoze the noise. Mine the signal."
- Narration:
  - So that is BullDozer. Play with the numbers, see them move, then build your own ranking.
  - Every figure is public, sourced and explained. Bulldoze the noise. Mine the signal.
- Transition: nugget becomes the app icon

#### B19 [6:07 to 6:19, 12 s] BullDozer. The world in numbers, sourced.

- Type: end card
- Visual: End card on #1a1300: app icon, phone mockup with the quiz recorded at 432x768, official App Store and Google Play badges, link azenha.ai/bulldozer in #ffb000.
- On-screen title: "BullDozer. The world in numbers, sourced." / chip: "Free. No account. No ads."
- Narration:
  - BullDozer is free on the App Store and Google Play, and it works offline.
  - Or play right now at azenha dot A I slash bulldozer. Beat the chimp.
- Transition: hold 3 s for end screen elements

### 9:16 cut-down (1:16, viewport 432x768)

One full round as the hook, the bubble animation as the wow, the index builder as the hand-off, final score as the payoff.

| # | Time | Dur | URL | Chip | Narration |
|---|---|---|---|---|---|
| BS1 | 0:00 | 9 s | https://azenha.ai/bulldozer/quiz/ | Guess the country | One number. One mystery country. Most people score worse than a chimp on world facts. Can you beat one? |
| BS2 | 0:09 | 16 s | https://azenha.ai/bulldozer/quiz/ | Round 1 | Clue one: {R1_CLUE1}. Clue two: {R1_CLUE2}. Lock it in. It was {R1_COUNTRY}. |
| BS3 | 0:25 | 15 s | https://azenha.ai/bulldozer/explore/#bubble | 200 years, fast | Why is it hard? Because the world moved. Two centuries of income and life expectancy, in a few seconds. |
| BS4 | 0:40 | 14 s | https://azenha.ai/bulldozer/explore/#index | Build your index | Then build your own best country ranking. Pick what matters, set the weights, get a podium. |
| BS5 | 0:54 | 12 s | https://azenha.ai/bulldozer/quiz/ | Final score | My final score: {FINAL_SCORE}. The chimp gets about {CHIMP_SCORE}. Can you do better? |
| BS6 | 1:06 | 10 s | (graphic) | Free | BullDozer. Free on iPhone and Android. Bulldoze the noise. Mine the signal. |

### Placeholders and where each value is read

| Placeholder | Read from |
|---|---|
| `{BD_COUNTRIES_SCORED}` | / : line under the globe ("N countries scored across ...") |
| `{GLOBE_LEADERS}` | / : line under the globe ("leaders right now: ...") |
| `{CHIMP_SCORE}` | /quiz/ : intro text and result screen ("a random chimp gets ~N") |
| `{R1_CLUE1}` | /quiz/ round 1 : first clue line (indicator name, value and rank) |
| `{R1_CLUE2}` | /quiz/ round 1 : second clue after "Reveal another clue" |
| `{R1_COUNTRY}` | /quiz/ round 1 : feedback line "It was ..." |
| `{R1_ISO3}` | ISO-3 code of the round 1 country (for example PRT), used only in the URL /geo/?c=... |
| `{R1_SIMILAR_TOP}` | /geo/ #similar : first card (name and match percent) |
| `{R1_INDICATORS}` | /geo/ #similar footer ("across N indicators") or /country/<slug>/ header |
| `{R2_CLUE1}` | /quiz/ round 2 : first clue |
| `{R2_COUNTRY}` | /quiz/ round 2 : feedback line |
| `{BUBBLE_START_YEAR}` | /explore/#bubble : year label with the slider at the far left |
| `{BUBBLE_END_YEAR}` | /explore/#bubble : year label with the slider at the far right |
| `{CORR_STRONGEST}` | /explore/#correlation : caption "Strongest link: ... (r = ...)" |
| `{R3_CLUE1}` | /quiz/ round 3 : first clue |
| `{R3_COUNTRY}` | /quiz/ round 3 : feedback line |
| `{WHR_TOP}` | /stories/happiest-countries/ : headline country |
| `{WHR_INCOME_GAIN}` | /stories/happiest-countries/ : scatter caption ("a country with twice the income scores about ... higher"), shortened to at most 14 spoken words |
| `{IDX_TOP3}` | /explore/#index : first three rows of "Your index, top countries", read after the last edit in B13 |
| `{IDX_RANKED}` | /explore/#index : footer "N countries ranked", read after the last edit in B13 (the count changes with the indicators chosen) |
| `{ASK_ANSWER_GIST}` | /ask/ : at most 10 words quoted from the first sentence of the AI answer on screen, no numbers |
| `{FINAL_SCORE}` | /quiz/ : result screen "You scored N / 50" |
| `{FINAL_VERDICT}` | /quiz/ : result headline (for example "The chimps won this time") |

### Shorts spin-offs (BullDozer)

1. **"Guess the country" daily round** (20 s, a series). One quiz round per Short: clue, countdown, second clue, reveal. Viewers answer in the comments. URL `/bulldozer/quiz/` on the mobile layout.
2. **"Two centuries in 15 seconds"** (15 s). The bubble chart from the first year to the last with one line of narration. URL `/bulldozer/explore/#bubble`.
3. **"Your country's statistical twin"** (25 s, a series). Pick a country in Geo, reveal the top similar-country card and match percent, flash the compare table. URL `/bulldozer/geo/?c=PRT#similar`.

### Recording notes (BullDozer)

- The quiz is random: record it first and fill the R1, R2 and R3 placeholders from what came up. Getting a round wrong on camera is fine and helps the chimp joke.
- The index builder opens with five indicators already loaded; the script adds two and removes one. Its state is kept in the URL, so a prepared link can be reused for retakes.
- Country values on the globe open on click of a canvas, so the click is by coordinates, not by selector.
- The Ask AI page lists third-party AI headlines with real names under the form; B14 blurs that block (`#ai-read`).
- Do not click "Full profile" inside the quiz during the featured rounds, and do not expand "Show all" on the country profile (duplicate rows).
- Static country pages use name slugs (`/country/portugal/`); the interactive profile uses ISO-3 codes (`/geo/?c=PRT`).

---

# Things that did not work or need care

**PapaGaio**
- The translator does not know Madeiran regional words. Typing `semilha` was treated as a typo for `semente` and translated as "seed", while the dictionary block on the same result page, the `regional` tag and `/palavra/semilha/` all say "potato". The script keeps Madeiran words out of the translator.
- The translator's built-in example chip `gato` returns vulgar slang meanings as meanings 2 and 3. Not suitable for a brand video.
- Verbs have no deep link (the URL stays `/papagaio/verbs/`). Typing a verb without pressing Enter renders no table; with Enter the table renders but the text "No verb matches." still shows under it.
- Dictionary tag filters do not change the URL, and the unfiltered page is about 150,000 px tall at desktop width.
- The microphone input of the coach could not be tested in headless Chromium; typed input, voiced-reply buttons, corrections and the recap all worked.
- Progress is empty for a fresh profile, so it needs a practice session first.
- A consent banner (Decline / Allow), an app banner and an install prompt overlay the pages and must be dismissed before recording.

**AlfaCat**
- "Ask AI for a summary" produced no visible text and no network request in our headless runs for factual queries ("NVDA", "NVDA vs AMD", "what is Nvidia's beta?"). Only the refusal card for a buy question rendered. The data fact sheet under it always rendered. Check in a normal browser before relying on the AI summary on camera.
- `/compare/?s=...` is ignored; the working parameter is `?symbols=`.
- The markets page itself notes that some instruments lag behind the main close date; keep to NVDA and large US names.
- The portfolio and lab instrument pickers are plain selects with about 2,600 options; choose by value, do not scroll them on camera.
- "what is RSI?" also matched a company whose ticker is RSI. Harmless, but avoid that query on camera.

**BullDozer**
- `/bulldozer/country/PRT/` returns 404; the slug form `/country/portugal/` works.
- All chart tools live on one long page; the tab links are anchors and do not change what is rendered, so recordings must scroll to each section.
- The globe and flat map are a canvas. Clicking a country worked only by coordinates, and we could not confirm from text which country card opened, so check that shot by eye.
- The home page also embeds a quiz round, with a different random country from `/quiz/`.

**All three**
- The sites default to a light theme in a fresh browser, while the brand colours given are dark. Choose the theme deliberately with each site's toggle before recording.
- The CSS blur and hide rules added after review were written against the live DOM (element ids and classes checked) but not run in a recording.
- Nothing was rendered or recorded; durations are planned, and narration lengths were checked at roughly 2 to 2.5 words per second before placeholders are filled.

# Changelog after review

An independent reviewer checked the three scripts on the live sites. All must-fix items were applied to this file and to the three JSON files, with one exception noted below. All nice-to-have items were applied.

**PapaGaio**
- P04: the article body is blurred for the whole shot with a CSS rule on `#out`; level buttons and "Words worth keeping" stay sharp.
- P15: narration now says "a rough proxy for exam readiness, read off my own answers. Not a prediction." The percentage is no longer spoken and its placeholder is gone.
- P16: the line about audio and usage notes was cut to fit 20 s.
- P13: scrolls to "Futuro do Conjuntivo" before the punch-in. **Not applied as written:** dropping Enter. Re-tested on the live page: without Enter no conjugation table renders at all. Enter stays, and the stray "No verb matches." line is hidden with CSS (or cropped).
- P11 merged into P10 (30 s): word page first, then the 1950 dictionary, with the new line "each word links to its standard Portuguese equivalent". The video is 10 s shorter (6:15).
- Placeholder table: `{PG_WORDS_RECALLED}` now points at P14.
- P08: the "typos get fixed" line was cut. P02: softened to "Many translators default to Brazilian."
- Title changed from "24 Hours" to "a Day" (the story runs 08:00 to 20:00); hook card, thumbnail text and the timeline graphic follow.
- P05: lengthened to 30 s with a retake note.

**AlfaCat**
- Thumbnail stamp is now "NO ADVICE".
- A01: "It refused to answer. Not yes, not no." with a timing note so the card lands on "refused" at 5 to 6 s.
- A02: "every market price is an end-of-day close as of {DATA_DATE}"; "Fair enough." cut.
- A03, A10: "our subject", "Every case needs a comparison", "the largest dollar listings".
- A04: no longer touches the home page; search runs from the markets page with the headline strip hidden. New line "Every figure is a close, never a live quote."
- A05: Log toggle selector corrected to `label:has-text("Log")`; the 52-week-high values moved to a code-rendered callout and are no longer spoken.
- A06: added "That is a description, not a signal."
- A08, AS4: added the "not good or bad on its own" line; beta wording is now `{NVDA_BETA_PLAIN}`, read on the day. A08 is 28 s.
- A11: "The biggest gain in this group over the year".
- A12: hover selector fixed to the NVDA bar in "Who moved it today"; new line "Nvidia's share of today's move"; breadth sentence cut.
- A13: opens the Filters panel when the slider is hidden, treats max P/E as a slider, and no longer stars any stock.
- A14: headline titles blurred with CSS.
- A16: cost is the last close, and the profit or loss is not spoken.
- A17: stop and target described as default examples with fixed percentages, not a prediction; the three lab figures are on screen only.
- A18: Monte-Carlo figures are shown but not spoken.
- A03 to A08: about half of the figures moved from narration to screen only (instrument count, market value, beta, book median, 52-week high).

**BullDozer**
- B01, BS1 and the alternative title: "Most people score worse than a chimp on world facts. Can you beat one?"
- B02: "Here is the deal." cut.
- B03: lengthened to 28 s; the "Full profile" click was dropped and the scene cuts to B04.
- B04: added the "Life expectancy" click.
- B05: "Every row links to its source", "governance" instead of "trust", no "Show all" expansion.
- B09: "hundreds of datasets" (placeholder removed).
- B10: "Correlation is not cause. But it is a great place to find your next question."
- B12: "a high share of deaths from cancer"; opening line trimmed.
- B13: liberal democracy added to the index, "my formula", and both index placeholders are read after the last edit.
- B14: the AI reading list is blurred; the quoted gist is limited to 10 words with no numbers.
- B17: clicks `#q-next` before the "You scored" punch-in.

**All three**
- Banner dismissals are conditional.
- Every generated clip or insert (P01, A02, B02) now states where the AI-generated label goes.
